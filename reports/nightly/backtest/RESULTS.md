# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-14 through 2026-12-14. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.71. Buy and hold SPY over the same holdout days has Sharpe -0.75.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.23 (t-stat 0.16).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.5% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -7.05 and its best seed is -2.47. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.006. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-14 through 2026-12-14. Sample: 2021-06-17 to 2026-12-14, 1380 sessions, 1514 symbols, 630964 reports. Runtime 16.0 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.53 | 0.01 | -31.9% | -2.35 | -17.0% | 43.3% | 1.151 | 4188 | -0.0001 | 0.0% | 0.0% | 0.0% | -1.80 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.25 | -4.42 | -27.5% | -4.90 | -15.5% | 27.6% | 1.148 | 7766 | 0.0002 | 0.0% | 0.0% | 0.0% | -3.72 | 1.000 | 45 | No edge |
| Contrarian extremes | -4.06 | -5.32 | -22.3% | -3.97 | -11.9% | 33.9% | 1.148 | 7766 | -0.0002 | 14.3% | 0.0% | 0.0% | -2.88 | 0.605 | 13 | No edge |
| Sentiment momentum | -2.31 | -3.31 | -13.3% | -2.29 | -8.0% | 40.9% | 0.471 | 2868 | -0.0001 | 28.6% | 33.3% | 0.0% | -1.64 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.33 | -3.17 | -30.3% | -3.10 | -19.1% | 35.4% | 1.440 | 3579 | 0.0000 | 28.6% | 33.3% | 0.0% | -2.36 | 0.233 | 5 | No edge |
| Consensus and confidence | -5.28 | -4.42 | -27.6% | -4.93 | -15.6% | 27.6% | 1.148 | 7757 | 0.0002 | 0.0% | 0.0% | 0.0% | -3.75 | 1.000 | 48 | No edge |
| Attention after a quiet spell | -0.88 | n/a | -0.8% | -0.21 | -0.6% | 33.3% | 0.059 | 718 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.71 | -0.43 | -17.9% | -0.65 | -17.6% | 50.4% | 0.866 | 1985 | 0.0016 | 42.9% | 33.3% | 0.0% | -0.50 | 0.047 | 1 | No edge |
| Lead and lag | -5.09 | -8.93 | -25.2% | -4.92 | -13.5% | 32.3% | 1.024 | 5516 | -0.0005 | 14.3% | 0.0% | 0.0% | -3.61 | 1.000 | 39 | No edge |
| Cluster mean reversion | -1.53 | -2.33 | -10.7% | -1.52 | -8.0% | 44.1% | 0.786 | 4355 | 0.0000 | 28.6% | 33.3% | 0.0% | -1.09 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.84 | -0.45 | -11.7% | -0.76 | -10.9% | 51.1% | 0.307 | 19 | 0.0009 | 42.9% | 33.3% | 0.0% | -0.60 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.95 | -5.47 | -12.2% | -2.04 | -7.4% | 41.7% | 0.869 | 6303 | -0.0001 | 42.9% | 33.3% | 0.0% | -1.38 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -1.10 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.45 | -0.71 | -42.1% | -3.36 | -25.7% | 34.1% | 1.531 | 1634 | -0.0005 | 14.3% | 0.0% | 0.0% | -2.45 | 0.233 | 5 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.75 | 1.07 | -11.3% | -0.68 | -9.8% | 50.4% | 0.000 | 0 | n/a | 42.9% | 33.3% | 0.0% | -0.53 |
| Always bullish | 0.23 | 1.17 | 2.1% | 0.22 | -6.0% | 49.6% | 0.026 | 1021 | 0.0068 | 57.1% | 66.7% | 100.00% | 0.16 |
| Equal-weight buy and hold | -1.42 | 0.96 | -21.1% | -1.41 | -14.3% | 43.3% | 0.000 | 1424 | n/a | 14.3% | 33.3% | 0.0% | -1.01 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 530 of 1514 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
