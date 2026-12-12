# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-11 through 2026-12-11. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Market timing on SPY at -0.66. Buy and hold SPY over the same holdout days has Sharpe -0.58.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.30 (t-stat 0.21).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.97% of the reports used here. Strategies that need many independent contributors have little to work with.

99.5% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.74 and its best seed is -2.38. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.006. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-11 through 2026-12-11. Sample: 2021-06-17 to 2026-12-11, 1379 sessions, 1513 symbols, 630946 reports. Runtime 19.4 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.23 | 0.01 | -29.3% | -2.12 | -17.9% | 43.0% | 1.140 | 4166 | -0.0000 | 0.0% | 0.0% | 0.0% | -1.59 | 0.047 | 1 | No edge |
| Bullish decile, long/short | -4.93 | -4.42 | -26.3% | -4.63 | -15.4% | 28.9% | 1.138 | 7717 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.51 | 1.000 | 37 | No edge |
| Contrarian extremes | -4.27 | -5.32 | -23.5% | -4.13 | -12.2% | 33.6% | 1.138 | 7717 | -0.0003 | 14.3% | 0.0% | 0.0% | -3.04 | 0.791 | 17 | No edge |
| Sentiment momentum | -2.34 | -3.31 | -13.4% | -2.31 | -8.0% | 41.4% | 0.458 | 2881 | -0.0001 | 14.3% | 0.0% | 0.0% | -1.67 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.30 | -3.17 | -30.0% | -3.06 | -19.1% | 35.9% | 1.429 | 3611 | 0.0000 | 28.6% | 33.3% | 0.0% | -2.35 | 0.140 | 3 | No edge |
| Consensus and confidence | -4.95 | -4.42 | -26.4% | -4.65 | -15.5% | 28.9% | 1.139 | 7709 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.53 | 1.000 | 37 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.8% | -0.21 | -0.6% | 33.3% | 0.058 | 718 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.67 | -0.43 | -16.9% | -0.61 | -15.3% | 50.0% | 0.875 | 2053 | 0.0017 | 42.9% | 33.3% | 0.0% | -0.48 | 0.047 | 1 | No edge |
| Lead and lag | -5.04 | -8.99 | -25.0% | -4.83 | -13.5% | 33.6% | 1.021 | 5604 | -0.0006 | 0.0% | 0.0% | 0.0% | -3.59 | 1.000 | 38 | No edge |
| Cluster mean reversion | -0.84 | -2.31 | -6.3% | -0.86 | -8.1% | 45.3% | 0.785 | 4384 | 0.0002 | 28.6% | 33.3% | 0.0% | -0.60 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.66 | -0.45 | -9.5% | -0.60 | -11.0% | 51.1% | 0.297 | 19 | 0.0009 | 57.1% | 66.7% | 0.0% | -0.47 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.95 | -5.48 | -11.9% | -2.03 | -7.4% | 41.4% | 0.864 | 6313 | -0.0002 | 42.9% | 33.3% | 0.0% | -1.39 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -0.31 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.00 | -0.71 | -38.6% | -3.00 | -25.4% | 34.4% | 1.532 | 1617 | -0.0003 | 14.3% | 0.0% | 0.0% | -2.14 | 0.140 | 3 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.58 | 1.07 | -9.1% | -0.53 | -9.8% | 50.8% | 0.000 | 0 | n/a | 57.1% | 66.7% | 0.0% | -0.41 |
| Always bullish | 0.30 | 1.17 | 3.0% | 0.29 | -6.0% | 49.2% | 0.011 | 1020 | 0.0069 | 57.1% | 66.7% | 100.00% | 0.21 |
| Equal-weight buy and hold | -1.29 | 0.96 | -19.6% | -1.29 | -14.3% | 43.0% | 0.000 | 1424 | n/a | 14.3% | 33.3% | 0.0% | -0.92 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 529 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
