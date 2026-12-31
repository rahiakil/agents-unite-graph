# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-30 through 2026-12-31. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Cluster mean reversion at -0.01. Buy and hold SPY over the same holdout days has Sharpe n/a.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at -0.29 (t-stat -0.20).

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.07.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.97% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -5.76 and its best seed is -2.21. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.023. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-30 through 2026-12-31. Sample: 2021-06-17 to 2026-12-31, 1392 sessions, 1513 symbols, 633952 reports. Runtime 20.7 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.43 | 0.07 | -24.8% | -2.24 | -13.9% | 42.5% | 1.075 | 3215 | -0.0004 | 14.3% | 33.3% | 0.0% | -1.74 | 0.140 | 3 | No edge |
| Bullish decile, long/short | -5.06 | -4.07 | -20.8% | -4.48 | -11.1% | 32.5% | 1.075 | 6079 | 0.0003 | 14.3% | 0.0% | 0.0% | -3.62 | 1.000 | 98 | No edge |
| Contrarian extremes | -3.85 | -4.77 | -16.3% | -3.68 | -9.4% | 34.2% | 1.075 | 6079 | -0.0003 | 28.6% | 33.3% | 0.0% | -2.75 | 1.000 | 32 | No edge |
| Sentiment momentum | -1.62 | -3.04 | -7.8% | -1.44 | -5.5% | 48.3% | 0.420 | 2026 | 0.0007 | 42.9% | 33.3% | 0.0% | -1.16 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.97 | -2.54 | -30.4% | -3.72 | -17.4% | 30.0% | 1.348 | 2537 | -0.0000 | 14.3% | 0.0% | 0.0% | -2.84 | 1.000 | 37 | No edge |
| Consensus and confidence | -5.08 | -4.07 | -20.8% | -4.49 | -11.2% | 32.5% | 1.076 | 6072 | 0.0003 | 14.3% | 0.0% | 0.0% | -3.63 | 1.000 | 99 | No edge |
| Attention after a quiet spell | -0.75 | n/a | -0.7% | -0.19 | -0.6% | 33.3% | 0.058 | 532 | 0.0019 | 0.0% | 0.0% | 0.0% | -0.54 | 0.047 | 1 | No edge |
| Sector rotation | -0.24 | -0.71 | -5.0% | -0.22 | -13.1% | 52.5% | 0.767 | 1306 | 0.0032 | 42.9% | 66.7% | 0.0% | -0.17 | 0.047 | 1 | No edge |
| Lead and lag | -4.02 | -9.85 | -21.2% | -4.11 | -12.1% | 34.1% | 1.086 | 6026 | -0.0002 | 42.9% | 33.3% | 0.0% | -2.88 | 1.000 | 40 | No edge |
| Cluster mean reversion | -0.01 | -2.23 | -0.3% | -0.01 | -6.4% | 48.1% | 0.794 | 4536 | 0.0012 | 28.6% | 33.3% | 100.00% | -0.01 | 0.047 | 1 | No edge |
| Market timing on SPY | n/a | n/a | 0.0% | n/a | 0.0% | 0.0% | 0.279 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Logistic ensemble | -3.21 | -4.51 | -14.5% | -3.22 | -7.9% | 36.7% | 0.871 | 5153 | -0.0002 | 14.3% | 33.3% | 0.0% | -2.29 | 0.651 | 14 | No edge |
| Contributor track record | n/a | -0.92 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.32 | -0.72 | -35.4% | -2.88 | -21.4% | 39.2% | 1.430 | 1365 | 0.0002 | 28.6% | 0.0% | 0.0% | -2.37 | 0.744 | 16 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | n/a | n/a | 0.0% | n/a | 0.0% | 0.0% | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a |
| Always bullish | -0.29 | 1.25 | -3.1% | -0.27 | -6.4% | 49.2% | 0.034 | 1796 | 0.0031 | 57.1% | 33.3% | 0.0% | -0.20 |
| Equal-weight buy and hold | -1.22 | 1.11 | -18.5% | -1.22 | -14.2% | 44.2% | 0.000 | 1030 | n/a | 14.3% | 33.3% | 0.0% | -0.87 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
