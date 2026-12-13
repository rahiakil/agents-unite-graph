"""Run the swarm, score the untouched holdout, and write the report and viewer JSON."""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path

import numpy as np
import pandas as pd

from augraph.backtest.metrics import (
    deflated_sharpe,
    max_drawdown,
    net_returns,
    sharpe,
    summarize,
    trade_stats,
)
from augraph.backtest.panel import Panel, load_panel
from augraph.backtest.split import holdout_start, walk_forward
from augraph.backtest.strategies import all_strategies
from augraph.backtest.verdict import RULES_TEXT, classify
from augraph.backtest.weights import decile_weights

log = logging.getLogger("augraph.backtest")

COST_BPS = 10.0
COST_SWEEP = (0.0, 5.0, 10.0, 25.0)
RANDOM_SEEDS = 300
HOLDOUT_MONTHS = 6
MIN_TRAIN = 252
TEST_LEN = 63


def _finite(value) -> bool:
    return value is not None and value == value and abs(value) != float("inf")


def _selection_index(dates: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """Drop the last two sessions so their exits are not inside the next block."""
    if len(dates) <= 2:
        return dates[:0]
    return dates[:-2]


def _best_param(nets: list[pd.Series], dates: pd.DatetimeIndex) -> int:
    best_at = 0
    best_score = float("-inf")
    usable = _selection_index(dates)
    for index, net in enumerate(nets):
        score = sharpe(net.reindex(usable)) if len(usable) else float("nan")
        if not _finite(score):
            score = float("-inf")
        if score > best_score:
            best_score = score
            best_at = index
    return best_at


def _align(weights: pd.DataFrame, panel: Panel) -> pd.DataFrame:
    return weights.reindex(index=panel.dates, columns=panel.symbols).fillna(0.0)


def evaluate_strategy(strategy, panel: Panel, fwd: pd.DataFrame, holdout: pd.Timestamp, folds, cost_bps: float) -> dict:
    grid = strategy.param_grid()
    weight_frames = []
    nets = []
    for params in grid:
        frame = _align(strategy.weights(panel, params), panel)
        weight_frames.append(frame)
        nets.append(net_returns(frame, fwd, cost_bps))
    pre = panel.dates[panel.dates < holdout]
    chosen = _best_param(nets, pre)
    oos = pd.Series(np.nan, index=panel.dates, dtype=float)
    for fold in folds:
        train = panel.dates[(panel.dates >= fold.train_start) & (panel.dates <= fold.train_end)]
        pick = _best_param(nets, train)
        test = (panel.dates >= fold.test_start) & (panel.dates <= fold.test_end)
        oos.loc[test] = nets[pick].loc[test]
    holdout_mask = panel.dates >= holdout
    oos.loc[holdout_mask] = nets[chosen].loc[holdout_mask]
    return {
        "id": strategy.id,
        "name": strategy.name,
        "params": grid[chosen],
        "n_params": len(grid),
        "weights": weight_frames[chosen],
        "net": nets[chosen],
        "oos": oos,
        "kind": "strategy",
    }


def spy_weights(panel: Panel) -> pd.DataFrame:
    frame = pd.DataFrame(0.0, index=panel.dates, columns=panel.symbols)
    if panel.spy in frame.columns:
        frame[panel.spy] = 1.0
    return frame


def always_bullish_weights(panel: Panel) -> pd.DataFrame:
    present = panel.score.notna()
    count = present.sum(axis=1).replace(0, np.nan)
    return present.astype(float).div(count, axis=0).fillna(0.0)


def equal_weight_returns(panel: Panel, cost_bps: float) -> pd.Series:
    """Drifted equal-weight book, entered at the second open and held.

    Gaps keep the last adjusted open, so a name that disappears is not marked to zero.
    """
    prices = panel.adj_open
    out = pd.Series(0.0, index=panel.dates, dtype=float)
    if len(prices) < 3:
        return out
    start = prices.iloc[1]
    names = start.index[(start > 0) & start.notna()]
    if len(names) == 0:
        return out
    relative = prices[names].div(start[names]).ffill()
    value = relative.mean(axis=1).to_numpy(dtype=float)
    returns = np.zeros(len(value))
    entry = value[1:-1]
    exit_ = value[2:]
    good = np.isfinite(entry) & np.isfinite(exit_) & (entry > 0)
    returns[:-2] = np.where(good, exit_ / entry - 1.0, 0.0)
    out[:] = returns
    out.iloc[0] -= cost_bps / 10000.0
    out.iloc[-1] -= cost_bps / 10000.0
    return out


def random_cloud(panel: Panel, fwd: pd.DataFrame, holdout: pd.Timestamp, n_seeds: int, cost_bps: float) -> list[dict]:
    """Placebo: keep each sentiment path, assign it to a random ticker, trade the long/short decile.

    A fresh noise draw every day would reshuffle the book completely and the 10 bp cost
    would dominate the null. A fixed reassignment keeps the same persistence as the ledger.
    """
    dates = panel.dates[panel.dates >= holdout]
    if len(dates) < 5:
        return []
    start = int(panel.dates.searchsorted(dates[0]))
    window = panel.dates[max(0, start - 1) :]
    base = panel.score.loc[window]
    values = base.to_numpy(dtype=float)
    width = values.shape[1]
    forward = fwd.loc[window]
    points = []
    for seed in range(n_seeds):
        perm = np.random.default_rng(seed).permutation(width)
        frame = pd.DataFrame(values[:, perm], index=base.index, columns=base.columns)
        weights = decile_weights(frame, "long_short").reindex(columns=panel.symbols).fillna(0.0)
        net = net_returns(weights, forward, cost_bps).reindex(dates)
        points.append({"sharpe": sharpe(net), "max_dd": max_drawdown(net)})
    return points


def _window_stats(net: pd.Series, weights: pd.DataFrame, fwd: pd.DataFrame, when: pd.DatetimeIndex) -> dict:
    sliced = net.reindex(when).dropna()
    stats = summarize(sliced)
    trades = trade_stats(weights, fwd, when=when)
    stats.update(trades)
    gross = weights.reindex(when).fillna(0.0).abs().sum(axis=1)
    stats["invested_days"] = int((gross > 1e-12).sum())
    invested = sliced.reindex(gross.index)[gross > 1e-12]
    stats["hit_rate"] = float((invested > 0).mean()) if len(invested) else float("nan")
    return stats


def _facts(panel: Panel) -> dict:
    reports = panel.n_reports.to_numpy()
    ticker_days = int((reports > 0).sum())
    single = int((reports == 1).sum())
    scored_days = panel.dates[panel.score.notna().any(axis=1)]
    symbols_with_sector = int(panel.sector.dropna().size)
    notes = panel.notes or {}
    report_rows = int(notes.get("report_rows") or reports.sum())
    top_reports = int(notes.get("top_contributor_reports") or 0)
    return {
        "sessions": int(len(panel.dates)),
        "symbols": int(len(panel.symbols)),
        "start": str(panel.dates.min().date()),
        "end": str(panel.dates.max().date()),
        "first_report": str(scored_days.min().date()) if len(scored_days) else None,
        "report_rows": report_rows,
        "ticker_days": ticker_days,
        "single_share": (single / ticker_days) if ticker_days else float("nan"),
        "sector_names": symbols_with_sector,
        "graph_names": int(len(panel.graph_names)),
        "n_contributors": int(notes.get("n_contributors") or 0),
        "top_contributor": notes.get("top_contributor"),
        "top_share": (top_reports / report_rows) if report_rows else float("nan"),
    }


def _fmt(value, digits=2, percent=False) -> str:
    if not _finite(value):
        return "n/a"
    if percent:
        pct = 100.0 * float(value)
        if abs(pct) >= 99.95:
            return f"{pct:.2f}%"
        return f"{pct:.1f}%"
    return f"{float(value):.{digits}f}"


def _explain(rows: list[dict], baselines: list[dict], facts: dict, holdout_label: str, cloud: list[dict]) -> list[str]:
    edges = [row for row in rows if row["verdict"] == "Consistent edge"]
    weak = [row for row in rows if row["verdict"] == "Weak or unstable"]
    none = [row for row in rows if row["verdict"] == "No edge"]
    ranked = sorted(rows, key=lambda row: row["holdout"]["sharpe"] if _finite(row["holdout"]["sharpe"]) else -1e9, reverse=True)
    best = ranked[0]
    spy = next(row for row in baselines if row["id"] == "spy_buy_hold")
    lines = [
        (
            "A signal uses reports and prices known at that session's close. "
            "The position is bought at the next open and sold at the following open. "
            f"The figures below charge {COST_BPS:.0f} bps per side, including the entry and the final liquidation."
        ),
        (
            f"The holdout is {holdout_label}. "
            "Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner."
        ),
        (
            f"Of {len(rows)} strategies, {len(edges)} meet the consistent-edge rule, "
            f"{len(weak)} are weak or unstable, and {len(none)} show no edge."
        ),
        (
            f"The highest holdout Sharpe after costs is {best['name']} at {_fmt(best['holdout']['sharpe'])}. "
            f"Buy and hold SPY over the same holdout days has Sharpe {_fmt(spy['holdout']['sharpe'])}."
        ),
    ]
    if edges:
        names = ", ".join(row["name"] for row in edges)
        lines.append(f"The strategies that clear every pre-declared rule are: {names}.")
    else:
        lines.append(
            "No strategy made consistently successful trades on the untouched holdout. "
            "A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge."
        )
    best_base = max(
        baselines,
        key=lambda row: row["holdout"]["sharpe"] if _finite(row["holdout"]["sharpe"]) else -1e9,
    )
    lines.append(
        f"Among the baselines, {best_base['name']} has the highest holdout Sharpe at {_fmt(best_base['holdout']['sharpe'])} "
        f"(t-stat {_fmt(best_base['holdout'].get('t_stat'))})."
    )
    if not _finite(best["holdout"]["sharpe"]) or best["holdout"]["sharpe"] < best_base["holdout"]["sharpe"]:
        lines.append(f"No sentiment strategy beat {best_base['name']} on this holdout.")
    wf_positive = [
        row for row in rows
        if _finite(row["walk_forward"].get("sharpe")) and row["walk_forward"]["sharpe"] > 0
    ]
    if wf_positive:
        detail = ", ".join(
            f"{row['name']} at {_fmt(row['walk_forward']['sharpe'])}" for row in wf_positive
        )
        lines.append(f"Walk-forward Sharpe is positive for {len(wf_positive)} of {len(rows)} strategies: {detail}.")
    else:
        lines.append("Walk-forward Sharpe is at or below zero for every strategy.")
    idle = [row for row in rows if int(row["holdout"].get("invested_days") or 0) < 30]
    if idle:
        idle_names = [row["name"] for row in idle]
        if len(idle_names) == 1:
            joined = idle_names[0]
        else:
            joined = ", ".join(idle_names[:-1]) + " and " + idle_names[-1]
        verb = "had a position" if len(idle_names) == 1 else "had positions"
        lines.append(
            f"{joined} {verb} on fewer than 30 holdout days, so that sample cannot support an edge."
        )
    if facts.get("top_contributor") and _finite(facts.get("top_share")):
        lines.append(
            f"{facts['top_contributor']} wrote {_fmt(facts['top_share'], percent=True)} of the reports used here. "
            "Strategies that need many independent contributors have little to work with."
        )
    if _finite(facts.get("single_share")):
        lines.append(
            f"{_fmt(facts['single_share'], percent=True)} of ticker-days with a report contain exactly one report."
        )
    placebo = [point["sharpe"] for point in cloud if _finite(point.get("sharpe"))]
    if placebo:
        lines.append(
            f"The placebo cloud has median holdout Sharpe {_fmt(float(np.median(placebo)))} "
            f"and its best seed is {_fmt(float(np.max(placebo)))}. "
            "A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge."
        )
    best_dsr = max(
        (row.get("deflated_sharpe") for row in rows if _finite(row.get("deflated_sharpe"))),
        default=float("nan"),
    )
    if _finite(best_dsr):
        lines.append(
            f"The highest deflated Sharpe probability in the swarm is {_fmt(best_dsr, digits=3)}. "
            "Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null."
        )
    return lines


def _caveats(facts: dict, n_strategies: int, n_params: int, n_seeds: int) -> list[str]:
    lines = [
        (
            "The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. "
            "A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. "
            "Both choices are survivorship bias."
        ),
        (
            "The published correlation and lead edges are one window that ends on the report date. "
            "Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, "
            f"refreshed every 21 sessions, and keeps at most {facts['graph_names']} names with enough history (cap {500})."
        ),
        (
            f"Sector labels cover {facts['sector_names']} of {facts['symbols']} symbols. "
            "Sector rotation trades only the labeled names."
        ),
        (
            "Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap."
        ),
        (
            "Costs are a flat fee per unit of weight change, not a model of spread or impact. "
            "The cost sweep replays the frozen weights. It does not choose a new parameter."
        ),
        (
            f"The random null is {n_seeds} seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, "
            "then trades the long/short score decile after the same 10 bps cost. "
            "The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. "
            f"Bonferroni multiplies each strategy's null p-value by {n_strategies}. "
            f"Deflated Sharpe uses {n_params} parameter settings, which is every grid point that was estimated."
        ),
    ]
    if facts.get("first_report") and facts["first_report"] != facts["start"]:
        lines.append(
            f"The price calendar starts on {facts['start']}, and the first report is on {facts['first_report']}. "
            "Strategies stay in cash until a score exists. The holdout is after both dates."
        )
    return lines


def _record(result: dict, stats: dict, wf_stats: dict, verdict: str, reason: str, extra: dict) -> dict:
    return {
        "id": result["id"],
        "name": result["name"],
        "kind": result["kind"],
        "params": result.get("params") or {},
        "verdict": verdict,
        "reason": reason,
        "holdout": stats,
        "walk_forward": {"sharpe": wf_stats.get("sharpe"), "cagr": wf_stats.get("cagr"), "max_drawdown": wf_stats.get("max_drawdown")},
        **extra,
    }


def _markdown(rows, baselines, facts, holdout_label, explanation, caveats, elapsed, heading: str | None = None, preamble: str = "") -> str:
    def line(row, with_verdict=True):
        hold = row["holdout"]
        cells = [
            row["name"],
            _fmt(hold.get("sharpe")),
            _fmt(row["walk_forward"].get("sharpe")),
            _fmt(hold.get("cagr"), percent=True),
            _fmt(hold.get("sortino")),
            _fmt(hold.get("max_drawdown"), percent=True),
            _fmt(hold.get("hit_rate"), percent=True),
            _fmt(hold.get("turnover"), digits=3),
            str(int(hold.get("n_trades") or 0)),
            _fmt(hold.get("avg_trade"), digits=4, percent=False),
            _fmt(hold.get("positive_months"), percent=True),
            _fmt(hold.get("positive_quarters"), percent=True),
            _fmt(hold.get("rolling_6m_sharpe_positive"), percent=True),
            _fmt(hold.get("t_stat")),
        ]
        if with_verdict:
            cells.extend(
                [
                    _fmt(row.get("p_bonferroni"), digits=3),
                    str(row.get("rank") if row.get("rank") is not None else "n/a"),
                    row["verdict"],
                ]
            )
        return "| " + " | ".join(cells) + " |"

    header = (
        "| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | "
        "Turnover | Trades | Avg trade | Positive months | Positive quarters | "
        "Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |"
    )
    sep = "|" + " --- |" * 17
    body = "\n".join(line(row) for row in rows)
    base_header = (
        "| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | "
        "Turnover | Trades | Avg trade | Positive months | Positive quarters | "
        "Rolling 6-month Sharpe > 0 | t-stat |"
    )
    base_sep = "|" + " --- |" * 14
    base_body = "\n".join(line(row, with_verdict=False) for row in baselines)
    explanation_text = "\n\n".join(explanation)
    caveat_text = "\n".join(f"- {item}" for item in caveats)
    rules = RULES_TEXT
    title = heading or "Sentiment swarm backtest"
    lead = f"# {title}\n\n"
    if preamble:
        lead += preamble.strip() + "\n\n"
    return lead + f"""{explanation_text}

Holdout window: {holdout_label}. Sample: {facts['start']} to {facts['end']}, {facts['sessions']} sessions, {facts['symbols']} symbols, {facts['report_rows']} reports. Runtime {elapsed:.1f} seconds.

## Verdict rule

{rules}

## Out of sample after 10 bps per side

{header}
{sep}
{body}

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

{base_header}
{base_sep}
{base_body}

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

{caveat_text}
"""


def _json_default(value):
    if isinstance(value, (np.floating, float)):
        if not _finite(float(value)):
            return None
        return round(float(value), 6)
    if isinstance(value, (np.integer, int)):
        return int(value)
    if isinstance(value, dict):
        return {str(key): _json_default(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_default(item) for item in value]
    return value


def _dump(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_json_default(payload), indent=2), encoding="utf-8")


def _series_payload(series: pd.Series, dates: pd.DatetimeIndex) -> list:
    aligned = series.reindex(dates)
    out = []
    for value in aligned.to_numpy(dtype=float):
        if _finite(value):
            out.append(round(float(value), 6))
        else:
            out.append(None)
    return out


def write_outputs(out: Path, panel: Panel, bundle: dict) -> None:
    data = out / "web" / "data"
    dates = [str(day.date()) for day in panel.dates]
    period = []
    holdout = bundle["holdout"]
    wf_dates = bundle["wf_dates"]
    for day in panel.dates:
        if day >= holdout:
            period.append("holdout")
        elif day in wf_dates:
            period.append("walk_forward")
        else:
            period.append("train")
    equity = {"dates": dates, "period": period, "holdout_start": str(holdout.date()), "series": {}}
    for row in bundle["rows"] + bundle["baselines"]:
        equity["series"][row["id"]] = {
            "name": row["name"],
            "kind": row["kind"],
            "verdict": row["verdict"],
            "in_sample": _series_payload(row["net"].where(panel.dates < holdout), panel.dates),
            "out_of_sample": _series_payload(row["oos"], panel.dates),
        }
    _dump(data / "backtest_equity.json", equity)

    metrics = []
    for row in bundle["rows"] + bundle["baselines"]:
        metrics.append(
            {
                "id": row["id"],
                "name": row["name"],
                "kind": row["kind"],
                "verdict": row["verdict"],
                "reason": row["reason"],
                "params": row.get("params") or {},
                "holdout": row["holdout"],
                "walk_forward": row["walk_forward"],
                "p_value": row.get("p_value"),
                "p_bonferroni": row.get("p_bonferroni"),
                "rank": row.get("rank"),
                "beats_median": row.get("beats_median"),
                "deflated_sharpe": row.get("deflated_sharpe"),
            }
        )
    _dump(data / "backtest_metrics.json", metrics)

    quarter_index = []
    for row in bundle["rows"]:
        for key in row["oos_quarters"]:
            if key not in quarter_index:
                quarter_index.append(key)
    quarter_index = sorted(quarter_index)
    quarters = {"quarters": quarter_index, "rows": []}
    for row in bundle["rows"] + bundle["baselines"]:
        values = row.get("oos_quarters") or {}
        quarters["rows"].append(
            {
                "id": row["id"],
                "name": row["name"],
                "verdict": row["verdict"],
                "returns": [values.get(key) for key in quarter_index],
            }
        )
    _dump(data / "backtest_quarters.json", quarters)
    _dump(
        data / "backtest_costs.json",
        {"bps": list(COST_SWEEP), "rows": bundle["costs"]},
    )
    _dump(data / "backtest_random.json", {"points": bundle["cloud"]})
    _dump(
        data / "backtest_meta.json",
        {
            "cost_bps": COST_BPS,
            "holdout_start": str(holdout.date()),
            "holdout_end": bundle["facts"]["end"],
            "sample_start": bundle["facts"]["start"],
            "rules": RULES_TEXT,
            "explanation": bundle["explanation"],
            "caveats": bundle["caveats"],
            "elapsed_seconds": bundle["elapsed"],
            "n_strategies": len(bundle["rows"]),
            "n_random": len(bundle["cloud"]),
            "verdicts": {
                "consistent_edge": sum(row["verdict"] == "Consistent edge" for row in bundle["rows"]),
                "weak_or_unstable": sum(row["verdict"] == "Weak or unstable" for row in bundle["rows"]),
                "no_edge": sum(row["verdict"] == "No edge" for row in bundle["rows"]),
            },
            "facts": bundle["facts"],
            "timing": (
                "Entry is the next session open after the signal close. "
                "Exit is the following session open. Opens are split-adjusted with that session's close-to-adjusted-close ratio. "
                "If the open is missing, the adjusted close is used."
            ),
        },
    )
    report = out / "backtest" / "RESULTS.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(bundle["markdown"], encoding="utf-8")
    log.info("wrote %s and %s", report, data)


def _quarters(series: pd.Series) -> dict:
    clean = series.dropna()
    if clean.empty:
        return {}
    grouped = (1.0 + clean).groupby(pd.Grouper(freq="QE")).prod() - 1.0
    out = {}
    for stamp, value in grouped.items():
        if not _finite(value):
            continue
        out[f"{stamp.year}Q{stamp.quarter}"] = float(value)
    return out


def run_backtest(db_path: Path, out: Path, random_seeds: int = RANDOM_SEEDS, strategies=None) -> dict:
    started = time.perf_counter()
    out = Path(out)
    panel = load_panel(db_path)
    return run_on_panel(panel, out, random_seeds=random_seeds, strategies=strategies, started=started)


def run_on_panel(
    panel: Panel,
    out: Path,
    random_seeds: int = RANDOM_SEEDS,
    strategies=None,
    started: float | None = None,
    heading: str | None = None,
    preamble: str = "",
    extra_caveats: list[str] | None = None,
) -> dict:
    if started is None:
        started = time.perf_counter()
    fwd = panel.label
    holdout = holdout_start(panel.dates, HOLDOUT_MONTHS)
    folds = walk_forward(panel.dates, holdout, MIN_TRAIN, TEST_LEN)
    log.info("holdout starts %s, walk-forward folds %s", holdout.date(), len(folds))
    strategies = list(strategies) if strategies is not None else all_strategies()
    results = []
    for strategy in strategies:
        tick = time.perf_counter()
        results.append(evaluate_strategy(strategy, panel, fwd, holdout, folds, COST_BPS))
        log.info("strategy %s in %.1fs, param %s", strategy.id, time.perf_counter() - tick, results[-1]["params"])

    baselines = []
    spy = spy_weights(panel)
    baselines.append(
        {
            "id": "spy_buy_hold",
            "name": "Buy and hold SPY",
            "kind": "baseline",
            "params": {},
            "weights": spy,
            "net": net_returns(spy, fwd, COST_BPS),
            "n_params": 0,
        }
    )
    always = always_bullish_weights(panel)
    baselines.append(
        {
            "id": "always_bullish",
            "name": "Always bullish",
            "kind": "baseline",
            "params": {},
            "weights": always,
            "net": net_returns(always, fwd, COST_BPS),
            "n_params": 0,
        }
    )
    equal = equal_weight_returns(panel, COST_BPS)
    baselines.append(
        {
            "id": "equal_weight",
            "name": "Equal-weight buy and hold",
            "kind": "baseline",
            "params": {},
            "weights": pd.DataFrame(0.0, index=panel.dates, columns=panel.symbols),
            "net": equal,
            "n_params": 0,
            "skip_trades": True,
        }
    )

    wf_dates = set()
    for fold in folds:
        in_fold = panel.dates[(panel.dates >= fold.test_start) & (panel.dates <= fold.test_end)]
        wf_dates.update(in_fold)
    holdout_dates = panel.dates[panel.dates >= holdout]
    oos_dates = panel.dates[(panel.dates >= holdout) | panel.dates.isin(wf_dates)]

    for item in baselines:
        oos = pd.Series(np.nan, index=panel.dates, dtype=float)
        oos.loc[oos_dates] = item["net"].loc[oos_dates]
        item["oos"] = oos

    log.info("random null, %s seeds", random_seeds)
    cloud = random_cloud(panel, fwd, holdout, random_seeds, COST_BPS)
    null_sharpe = np.array([point["sharpe"] for point in cloud], dtype=float)
    finite_null = null_sharpe[np.isfinite(null_sharpe)]
    median_null = float(np.median(finite_null)) if finite_null.size else float("nan")
    n_strategies = len(results)
    n_params = sum(item["n_params"] for item in results)

    def pack(item, score_it: bool) -> dict:
        hold_stats = _window_stats(item["net"], item["weights"], fwd, holdout_dates)
        wf_only = panel.dates[panel.dates.isin(wf_dates)]
        wf_stats = summarize(item["oos"].reindex(wf_only).dropna()) if len(wf_only) else {"sharpe": float("nan"), "cagr": float("nan"), "max_drawdown": float("nan")}
        extra = {}
        if score_it and finite_null.size and _finite(hold_stats["sharpe"]):
            beats = int(np.sum(finite_null > hold_stats["sharpe"]))
            ties = int(np.sum(finite_null >= hold_stats["sharpe"]))
            p_value = (1 + ties) / (1 + finite_null.size)
            p_bonf = min(1.0, p_value * n_strategies)
            beats_median = bool(hold_stats["sharpe"] > median_null)
            rank = 1 + beats
            verdict, reason = classify(hold_stats, hold_stats["invested_days"], p_bonf, beats_median)
            extra = {
                "p_value": p_value,
                "p_bonferroni": p_bonf,
                "rank": rank,
                "beats_median": beats_median,
                "deflated_sharpe": deflated_sharpe(item["net"].reindex(holdout_dates), max(n_params, 1)),
            }
        elif score_it:
            verdict, reason = classify(hold_stats, hold_stats["invested_days"], float("nan"), False)
            extra = {"p_value": None, "p_bonferroni": None, "rank": None, "beats_median": False, "deflated_sharpe": None}
        else:
            verdict, reason = "baseline", "Baseline, not part of the swarm test."
            extra = {}
        if item.get("skip_trades"):
            names = panel.adj_open.iloc[1]
            bought = int(((names > 0) & names.notna()).sum())
            hold_stats["n_trades"] = bought
            hold_stats["turnover"] = 0.0
            hold_stats["hit_rate_trades"] = float("nan")
            hold_stats["avg_trade"] = float("nan")
            hold_stats["invested_days"] = int(len(holdout_dates))
            hold_stats["hit_rate"] = float((item["net"].reindex(holdout_dates) > 0).mean())
        row = _record(item, hold_stats, wf_stats, verdict, reason, extra)
        row["net"] = item["net"]
        row["oos"] = item["oos"]
        row["oos_quarters"] = _quarters(item["oos"])
        row["weights"] = item["weights"]
        return row

    rows = [pack(item, True) for item in results]
    baseline_rows = [pack(item, False) for item in baselines]

    costs = []
    for item, row in zip(results, rows):
        sharpes = []
        for bps in COST_SWEEP:
            net = net_returns(item["weights"], fwd, bps).reindex(holdout_dates)
            sharpes.append(sharpe(net))
        costs.append({"id": row["id"], "name": row["name"], "verdict": row["verdict"], "sharpe": sharpes})
    for item, row in zip(baselines, baseline_rows):
        sharpes = []
        for bps in COST_SWEEP:
            if item["id"] == "equal_weight":
                net = equal_weight_returns(panel, bps).reindex(holdout_dates)
            else:
                net = net_returns(item["weights"], fwd, bps).reindex(holdout_dates)
            sharpes.append(sharpe(net))
        costs.append({"id": row["id"], "name": row["name"], "verdict": row["verdict"], "sharpe": sharpes})

    facts = _facts(panel)
    holdout_label = f"{holdout.date()} through {facts['end']}"
    explanation = _explain(rows, baseline_rows, facts, holdout_label, cloud)
    caveats = list(extra_caveats or []) + _caveats(facts, n_strategies, n_params, len(cloud))
    elapsed = time.perf_counter() - started
    markdown = _markdown(
        rows,
        baseline_rows,
        facts,
        holdout_label,
        explanation,
        caveats,
        elapsed,
        heading=heading,
        preamble=preamble,
    )
    bundle = {
        "rows": rows,
        "baselines": baseline_rows,
        "cloud": cloud,
        "costs": costs,
        "facts": facts,
        "holdout": holdout,
        "wf_dates": wf_dates,
        "explanation": explanation,
        "caveats": caveats,
        "markdown": markdown,
        "elapsed": elapsed,
    }
    write_outputs(Path(out), panel, bundle)
    log.info("backtest finished in %.1fs", elapsed)
    return bundle
