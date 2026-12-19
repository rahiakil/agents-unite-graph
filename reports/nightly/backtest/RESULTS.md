# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-18 through 2026-12-18. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.41. Buy and hold SPY over the same holdout days has Sharpe -0.41.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.63 (t-stat 0.45).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.98% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.86 and its best seed is -1.91. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.011. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-18 through 2026-12-18. Sample: 2021-06-17 to 2026-12-18, 1384 sessions, 1513 symbols, 632460 reports. Runtime 34.7 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.03 | 0.01 | -27.3% | -1.91 | -17.1% | 44.9% | 1.143 | 4379 | 0.0007 | 0.0% | 0.0% | 0.0% | -1.45 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.37 | -4.42 | -27.7% | -4.98 | -15.2% | 27.6% | 1.140 | 8171 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.82 | 1.000 | 50 | No edge |
| Contrarian extremes | -4.01 | -5.32 | -21.7% | -3.95 | -12.4% | 33.9% | 1.140 | 8171 | -0.0004 | 14.3% | 0.0% | 0.0% | -2.86 | 0.512 | 11 | No edge |
| Sentiment momentum | -2.36 | -3.31 | -13.4% | -2.31 | -8.0% | 41.5% | 0.449 | 2821 | 0.0001 | 14.3% | 0.0% | 0.0% | -1.68 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.43 | -3.17 | -31.0% | -3.19 | -19.7% | 35.7% | 1.419 | 3578 | 0.0001 | 28.6% | 33.3% | 0.0% | -2.44 | 0.233 | 5 | No edge |
| Consensus and confidence | -5.39 | -4.42 | -27.8% | -4.99 | -15.2% | 27.6% | 1.140 | 8162 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.84 | 1.000 | 52 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.7% | -0.21 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.41 | -0.43 | -11.8% | -0.37 | -17.5% | 52.4% | 0.867 | 2015 | 0.0016 | 42.9% | 33.3% | 0.0% | -0.29 | 0.047 | 1 | No edge |
| Lead and lag | -3.81 | -9.17 | -20.6% | -3.75 | -10.6% | 35.9% | 1.029 | 5568 | -0.0001 | 14.3% | 0.0% | 0.0% | -2.72 | 0.372 | 8 | No edge |
| Cluster mean reversion | -0.96 | -2.43 | -6.3% | -0.91 | -8.3% | 50.0% | 0.795 | 4458 | 0.0008 | 42.9% | 33.3% | 0.0% | -0.68 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.59 | -0.45 | -8.8% | -0.54 | -11.2% | 52.2% | 0.312 | 20 | 0.0019 | 42.9% | 33.3% | 0.0% | -0.42 | 0.047 | 1 | No edge |
| Logistic ensemble | -2.10 | -5.25 | -12.8% | -2.18 | -7.7% | 41.7% | 0.869 | 6715 | -0.0001 | 14.3% | 33.3% | 0.0% | -1.49 | 0.093 | 2 | No edge |
| Contributor track record | n/a | -1.10 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.73 | -0.71 | -44.0% | -3.64 | -25.6% | 32.5% | 1.511 | 1743 | -0.0004 | 14.3% | 0.0% | 0.0% | -2.66 | 0.372 | 8 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.41 | 1.07 | -7.1% | -0.37 | -11.2% | 51.6% | 0.000 | 0 | n/a | 42.9% | 33.3% | 0.0% | -0.29 |
| Always bullish | 0.63 | 1.17 | 7.5% | 0.61 | -6.8% | 51.2% | 0.042 | 2519 | 0.0101 | 57.1% | 66.7% | 100.00% | 0.45 |
| Equal-weight buy and hold | -1.28 | 0.96 | -19.7% | -1.28 | -14.5% | 43.0% | 0.000 | 1423 | n/a | 14.3% | 33.3% | 0.0% | -0.91 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 529 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
