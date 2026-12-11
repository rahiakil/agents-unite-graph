"""Verdict rules. These thresholds were fixed before the full-sample run.

Do not loosen them after seeing results. A strategy is judged on the
untouched final six-month holdout, after 10 bps per side.
"""

from __future__ import annotations

CONSISTENT_SHARPE = 0.5
CONSISTENT_P = 0.05
CONSISTENT_QUARTER_SHARE = 0.60
CONSISTENT_MONTH_SHARE = 0.60
CONSISTENT_MAX_DRAWDOWN = -0.40
MIN_INVESTED_DAYS = 30
MIN_QUARTERS_WITHOUT_MONTH_RULE = 4

RULES_TEXT = (
    "Consistent edge requires every one of the following on the untouched "
    "holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted "
    "p-value against the random-signal null below 0.05; positive in at least "
    "60 percent of holdout quarters; if the holdout has fewer than 4 quarters, "
    "also positive in at least 60 percent of holdout months; max drawdown "
    "better than -40 percent; and a position on at least 30 holdout days. "
    "Weak or unstable means holdout Sharpe is positive and above the median "
    "random strategy, but at least one of those rules fails. "
    "No edge means holdout Sharpe is not positive, or it does not beat the "
    "median random strategy, or the strategy is invested on fewer than 30 days."
)


def classify(stats: dict, invested_days: int, p_bonferroni: float, beats_median: bool) -> tuple[str, str]:
    """Return (verdict, reason). Verdict is one of the three pre-declared labels."""
    sharpe = stats.get("sharpe")
    if invested_days < MIN_INVESTED_DAYS:
        return "No edge", f"Invested on {invested_days} holdout days, below {MIN_INVESTED_DAYS}."
    if sharpe is None or sharpe != sharpe or sharpe <= 0:
        return "No edge", "Holdout Sharpe after 10 bps is not positive."
    if not beats_median:
        return "No edge", "Holdout Sharpe does not beat the median random strategy."

    reasons: list[str] = []
    if sharpe <= CONSISTENT_SHARPE:
        reasons.append(f"Sharpe {sharpe:.2f} is not above {CONSISTENT_SHARPE:.1f}.")
    if p_bonferroni != p_bonferroni or p_bonferroni >= CONSISTENT_P:
        reasons.append("Bonferroni-adjusted random-null p is not below 0.05.")
    qshare = stats.get("positive_quarters")
    if qshare is None or qshare != qshare or qshare < CONSISTENT_QUARTER_SHARE:
        reasons.append("Fewer than 60 percent of holdout quarters are positive.")
    n_quarters = int(stats.get("n_quarters") or 0)
    if n_quarters < MIN_QUARTERS_WITHOUT_MONTH_RULE:
        mshare = stats.get("positive_months")
        if mshare is None or mshare != mshare or mshare < CONSISTENT_MONTH_SHARE:
            reasons.append(
                "The holdout has fewer than 4 quarters, and fewer than 60 percent of months are positive."
            )
    drawdown = stats.get("max_drawdown")
    if drawdown is None or drawdown != drawdown or drawdown <= CONSISTENT_MAX_DRAWDOWN:
        reasons.append("Max drawdown is not better than -40 percent.")
    if not reasons:
        return "Consistent edge", "Meets every pre-declared holdout rule."
    return "Weak or unstable", " ".join(reasons)
