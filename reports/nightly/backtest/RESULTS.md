# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-29 through 2026-12-29. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Cluster mean reversion at -0.03. Buy and hold SPY over the same holdout days has Sharpe 0.07.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Buy and hold SPY has the highest holdout Sharpe at 0.07 (t-stat 0.05).

No sentiment strategy beat Buy and hold SPY on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.10.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.97% of the reports used here. Strategies that need many independent contributors have little to work with.

99.98% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.39 and its best seed is -2.05. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.022. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-29 through 2026-12-29. Sample: 2021-06-17 to 2026-12-29, 1390 sessions, 1513 symbols, 627948 reports. Runtime 17.6 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.31 | 0.10 | -28.5% | -2.07 | -15.9% | 44.4% | 1.054 | 3992 | -0.0001 | 0.0% | 0.0% | 0.0% | -1.64 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.35 | -4.01 | -26.3% | -4.82 | -14.0% | 26.5% | 1.052 | 7449 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.81 | 1.000 | 65 | No edge |
| Contrarian extremes | -3.94 | -5.24 | -20.3% | -3.70 | -11.4% | 35.0% | 1.052 | 7449 | -0.0003 | 28.6% | 33.3% | 0.0% | -2.81 | 0.698 | 15 | No edge |
| Sentiment momentum | -2.42 | -2.95 | -13.4% | -2.31 | -8.0% | 41.0% | 0.427 | 2683 | 0.0001 | 14.3% | 0.0% | 0.0% | -1.72 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.62 | -3.29 | -32.1% | -3.25 | -19.1% | 34.2% | 1.319 | 3395 | -0.0001 | 14.3% | 0.0% | 0.0% | -2.58 | 0.512 | 11 | No edge |
| Consensus and confidence | -5.37 | -4.01 | -26.5% | -4.84 | -14.1% | 26.5% | 1.053 | 7440 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.83 | 1.000 | 66 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.7% | -0.21 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.22 | -0.59 | -7.5% | -0.20 | -17.5% | 53.0% | 0.773 | 1798 | 0.0034 | 57.1% | 66.7% | 0.0% | -0.16 | 0.047 | 1 | No edge |
| Lead and lag | -4.97 | -8.91 | -24.6% | -4.87 | -13.7% | 32.0% | 1.070 | 5764 | -0.0006 | 14.3% | 33.3% | 0.0% | -3.54 | 1.000 | 47 | No edge |
| Cluster mean reversion | -0.03 | -2.30 | -0.4% | -0.03 | -8.1% | 48.4% | 0.791 | 4432 | 0.0005 | 28.6% | 33.3% | 100.00% | -0.02 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.84 | -0.28 | -11.3% | -0.73 | -11.2% | 52.4% | 0.289 | 18 | 0.0004 | 42.9% | 33.3% | 0.0% | -0.60 | 0.047 | 1 | No edge |
| Logistic ensemble | -2.00 | -5.25 | -12.5% | -2.00 | -7.0% | 43.6% | 0.744 | 5695 | -0.0002 | 28.6% | 0.0% | 0.0% | -1.43 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -1.07 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.35 | -0.76 | -39.6% | -3.17 | -23.2% | 33.3% | 1.402 | 1616 | -0.0003 | 14.3% | 0.0% | 0.0% | -2.39 | 0.233 | 5 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | 0.07 | 1.19 | -0.0% | 0.07 | -11.2% | 50.8% | 0.000 | 0 | n/a | 71.4% | 66.7% | 66.7% | 0.05 |
| Always bullish | 0.04 | 1.26 | -0.3% | 0.03 | -6.8% | 51.3% | 0.019 | 1020 | 0.0068 | 57.1% | 33.3% | 66.7% | 0.03 |
| Equal-weight buy and hold | -1.12 | 1.12 | -17.5% | -1.14 | -14.5% | 42.2% | 0.000 | 1422 | n/a | 14.3% | 33.3% | 0.0% | -0.80 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
