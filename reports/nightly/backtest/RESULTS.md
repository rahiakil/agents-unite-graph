# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-16 through 2026-12-16. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.64. Buy and hold SPY over the same holdout days has Sharpe -0.98.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at -0.19 (t-stat -0.13).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is at or below zero for every strategy.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.7% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.78 and its best seed is -2.17. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.007. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-16 through 2026-12-16. Sample: 2021-06-14 to 2026-12-16, 1385 sessions, 1513 symbols, 632953 reports. Runtime 27.2 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.69 | -0.01 | -33.7% | -2.49 | -18.8% | 43.3% | 1.142 | 4315 | -0.0005 | 0.0% | 0.0% | 0.0% | -1.92 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -4.84 | -4.38 | -25.9% | -4.55 | -15.3% | 29.1% | 1.140 | 8039 | 0.0005 | 0.0% | 0.0% | 0.0% | -3.45 | 1.000 | 32 | No edge |
| Contrarian extremes | -4.35 | -5.34 | -23.9% | -4.20 | -12.6% | 33.9% | 1.140 | 8039 | -0.0005 | 14.3% | 0.0% | 0.0% | -3.10 | 0.837 | 18 | No edge |
| Sentiment momentum | -2.16 | -3.26 | -12.6% | -2.17 | -8.0% | 40.9% | 0.464 | 2891 | 0.0000 | 28.6% | 0.0% | 0.0% | -1.54 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.18 | -3.26 | -29.2% | -2.96 | -19.0% | 36.2% | 1.430 | 3599 | 0.0001 | 28.6% | 33.3% | 0.0% | -2.27 | 0.140 | 3 | No edge |
| Consensus and confidence | -4.86 | -4.38 | -26.0% | -4.56 | -15.4% | 29.1% | 1.140 | 8028 | 0.0005 | 0.0% | 0.0% | 0.0% | -3.46 | 1.000 | 32 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.8% | -0.21 | -0.6% | 33.3% | 0.058 | 718 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.64 | -0.49 | -16.5% | -0.58 | -18.1% | 51.2% | 0.867 | 1985 | 0.0016 | 42.9% | 33.3% | 0.0% | -0.45 | 0.047 | 1 | No edge |
| Lead and lag | -4.28 | -8.43 | -24.8% | -4.02 | -13.6% | 39.1% | 1.058 | 5745 | -0.0008 | 14.3% | 0.0% | 0.0% | -3.05 | 0.791 | 17 | No edge |
| Cluster mean reversion | -2.56 | -2.83 | -16.2% | -2.47 | -10.3% | 42.2% | 0.766 | 4365 | -0.0003 | 28.6% | 0.0% | 0.0% | -1.82 | 0.093 | 2 | No edge |
| Market timing on SPY | -0.91 | -0.51 | -12.4% | -0.81 | -11.2% | 51.7% | 0.305 | 19 | 0.0009 | 42.9% | 33.3% | 0.0% | -0.65 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.69 | -5.53 | -11.3% | -1.78 | -7.2% | 43.7% | 0.840 | 6369 | -0.0002 | 28.6% | 33.3% | 0.0% | -1.20 | 0.047 | 1 | No edge |
| Contributor track record | n/a | n/a | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.30 | -0.75 | -40.8% | -3.22 | -25.6% | 34.6% | 1.526 | 1691 | -0.0001 | 14.3% | 0.0% | 0.0% | -2.35 | 0.140 | 3 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.98 | 1.04 | -14.3% | -0.88 | -11.2% | 50.0% | 0.000 | 0 | n/a | 42.9% | 33.3% | 0.0% | -0.70 |
| Always bullish | -0.19 | 1.12 | -3.2% | -0.18 | -8.5% | 49.6% | 0.019 | 1023 | 0.0068 | 57.1% | 33.3% | 0.0% | -0.13 |
| Equal-weight buy and hold | -1.57 | 0.90 | -23.0% | -1.54 | -14.4% | 43.8% | 0.000 | 1424 | n/a | 14.3% | 33.3% | 0.0% | -1.12 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 529 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-14, and the first report is on 2021-12-31. Strategies stay in cash until a score exists. The holdout is after both dates.
