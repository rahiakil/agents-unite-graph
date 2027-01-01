# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-30 through 2026-12-31. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Cluster mean reversion at -0.00. Buy and hold SPY over the same holdout days has Sharpe -0.16.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Buy and hold SPY has the highest holdout Sharpe at -0.16 (t-stat -0.11).

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.10.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.97% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.53 and its best seed is -2.43. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.023. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-30 through 2026-12-31. Sample: 2021-06-17 to 2026-12-31, 1392 sessions, 1513 symbols, 633453 reports. Runtime 31.8 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.43 | 0.10 | -29.7% | -2.20 | -17.2% | 43.3% | 1.064 | 4153 | -0.0003 | 14.3% | 33.3% | 0.0% | -1.74 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.13 | -4.01 | -25.2% | -4.67 | -13.8% | 26.7% | 1.064 | 7770 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.67 | 1.000 | 49 | No edge |
| Contrarian extremes | -4.26 | -5.24 | -21.7% | -4.02 | -12.1% | 33.3% | 1.064 | 7770 | -0.0004 | 28.6% | 33.3% | 0.0% | -3.05 | 0.884 | 19 | No edge |
| Sentiment momentum | -2.38 | -2.95 | -13.2% | -2.24 | -8.0% | 41.4% | 0.420 | 2657 | 0.0001 | 28.6% | 33.3% | 0.0% | -1.70 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.65 | -3.29 | -32.2% | -3.31 | -19.4% | 33.3% | 1.338 | 3394 | -0.0001 | 14.3% | 0.0% | 0.0% | -2.61 | 0.419 | 9 | No edge |
| Consensus and confidence | -5.16 | -4.01 | -25.3% | -4.69 | -13.9% | 26.7% | 1.064 | 7761 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.69 | 1.000 | 49 | No edge |
| Attention after a quiet spell | -0.86 | n/a | -0.7% | -0.20 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.05 | -0.59 | -3.7% | -0.04 | -17.5% | 53.3% | 0.763 | 1787 | 0.0036 | 57.1% | 66.7% | 25.0% | -0.04 | 0.047 | 1 | No edge |
| Lead and lag | -5.02 | -8.91 | -24.7% | -4.91 | -13.8% | 31.8% | 1.063 | 5841 | -0.0006 | 14.3% | 33.3% | 0.0% | -3.59 | 1.000 | 45 | No edge |
| Cluster mean reversion | -0.00 | -2.30 | -0.3% | -0.00 | -8.1% | 48.8% | 0.795 | 4484 | 0.0006 | 28.6% | 33.3% | 75.0% | -0.00 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.82 | -0.28 | -11.1% | -0.71 | -11.2% | 52.4% | 0.279 | 18 | 0.0004 | 42.9% | 33.3% | 0.0% | -0.59 | 0.047 | 1 | No edge |
| Logistic ensemble | -2.14 | -5.01 | -13.3% | -2.13 | -7.1% | 44.2% | 0.759 | 6031 | -0.0002 | 28.6% | 33.3% | 0.0% | -1.53 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -0.30 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.13 | -0.76 | -37.3% | -2.98 | -23.2% | 34.2% | 1.417 | 1658 | -0.0002 | 14.3% | 0.0% | 0.0% | -2.24 | 0.093 | 2 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.16 | 1.19 | -3.4% | -0.15 | -11.2% | 49.6% | 0.000 | 0 | n/a | 57.1% | 66.7% | 0.0% | -0.11 |
| Always bullish | -0.30 | 1.26 | -4.3% | -0.27 | -8.7% | 49.2% | 0.031 | 2517 | -0.0012 | 57.1% | 33.3% | 0.0% | -0.21 |
| Equal-weight buy and hold | -1.30 | 1.12 | -19.9% | -1.33 | -14.5% | 41.1% | 0.000 | 1422 | n/a | 0.0% | 0.0% | 0.0% | -0.93 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
