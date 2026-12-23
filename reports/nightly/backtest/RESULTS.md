# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-23 through 2026-12-23. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.35. Buy and hold SPY over the same holdout days has Sharpe 0.03.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.42 (t-stat 0.30).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.98% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.72 and its best seed is -1.99. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.012. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-23 through 2026-12-23. Sample: 2021-06-17 to 2026-12-23, 1386 sessions, 1513 symbols, 632455 reports. Runtime 35.4 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.21 | 0.01 | -28.6% | -2.07 | -17.1% | 44.4% | 1.121 | 4311 | 0.0005 | 0.0% | 0.0% | 0.0% | -1.57 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.39 | -4.42 | -27.7% | -4.97 | -15.8% | 27.4% | 1.119 | 8058 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.84 | 1.000 | 60 | No edge |
| Contrarian extremes | -3.88 | -5.32 | -21.0% | -3.79 | -11.8% | 34.7% | 1.119 | 8058 | -0.0003 | 14.3% | 0.0% | 0.0% | -2.77 | 0.512 | 11 | No edge |
| Sentiment momentum | -2.35 | -3.31 | -13.2% | -2.28 | -8.0% | 41.3% | 0.441 | 2770 | 0.0001 | 28.6% | 33.3% | 0.0% | -1.67 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.38 | -3.17 | -30.6% | -3.11 | -19.4% | 36.3% | 1.401 | 3550 | 0.0001 | 28.6% | 33.3% | 0.0% | -2.41 | 0.279 | 6 | No edge |
| Consensus and confidence | -5.42 | -4.42 | -27.8% | -4.99 | -15.8% | 27.4% | 1.119 | 8049 | 0.0003 | 0.0% | 0.0% | 0.0% | -3.86 | 1.000 | 60 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.7% | -0.21 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.35 | -0.42 | -11.1% | -0.32 | -17.5% | 51.6% | 0.867 | 2001 | 0.0009 | 42.9% | 33.3% | 0.0% | -0.25 | 0.047 | 1 | No edge |
| Lead and lag | -3.65 | -8.75 | -19.7% | -3.86 | -10.5% | 33.6% | 1.020 | 5594 | -0.0002 | 28.6% | 0.0% | 0.0% | -2.60 | 0.279 | 6 | No edge |
| Cluster mean reversion | -1.01 | -2.40 | -7.0% | -0.99 | -8.8% | 47.7% | 0.792 | 4448 | 0.0004 | 28.6% | 33.3% | 0.0% | -0.72 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.38 | -0.45 | -5.9% | -0.34 | -11.2% | 53.4% | 0.312 | 20 | 0.0019 | 57.1% | 66.7% | 0.0% | -0.27 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.86 | -5.46 | -11.7% | -1.91 | -8.0% | 43.5% | 0.844 | 6565 | -0.0004 | 42.9% | 33.3% | 0.0% | -1.33 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -1.10 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.87 | -0.71 | -44.9% | -3.70 | -25.0% | 33.1% | 1.491 | 1754 | -0.0005 | 14.3% | 0.0% | 0.0% | -2.76 | 0.465 | 10 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | 0.03 | 1.07 | -0.8% | 0.02 | -11.2% | 51.6% | 0.000 | 0 | n/a | 57.1% | 66.7% | 66.7% | 0.02 |
| Always bullish | 0.42 | 1.17 | 4.7% | 0.41 | -6.8% | 50.8% | 0.034 | 2517 | 0.0107 | 57.1% | 66.7% | 100.00% | 0.30 |
| Equal-weight buy and hold | -1.07 | 0.96 | -17.0% | -1.09 | -14.5% | 43.0% | 0.000 | 1422 | n/a | 14.3% | 33.3% | 0.0% | -0.76 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
