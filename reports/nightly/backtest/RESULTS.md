# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-24 through 2026-12-24. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.35. Buy and hold SPY over the same holdout days has Sharpe 0.10.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.17 (t-stat 0.12).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.97% of the reports used here. Strategies that need many independent contributors have little to work with.

99.98% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.59 and its best seed is -1.96. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.012. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-24 through 2026-12-24. Sample: 2021-06-17 to 2026-12-24, 1388 sessions, 1513 symbols, 632440 reports. Runtime 16.6 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.46 | 0.01 | -30.3% | -2.23 | -16.1% | 43.9% | 1.090 | 4220 | 0.0001 | 0.0% | 0.0% | 0.0% | -1.76 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.66 | -4.42 | -27.9% | -5.14 | -15.2% | 26.0% | 1.089 | 7890 | 0.0002 | 0.0% | 0.0% | 0.0% | -4.05 | 1.000 | 78 | No edge |
| Contrarian extremes | -3.81 | -5.32 | -19.9% | -3.66 | -11.4% | 35.0% | 1.089 | 7890 | -0.0002 | 28.6% | 33.3% | 0.0% | -2.73 | 0.512 | 11 | No edge |
| Sentiment momentum | -2.54 | -3.31 | -14.0% | -2.44 | -8.0% | 40.8% | 0.433 | 2744 | 0.0001 | 14.3% | 0.0% | 0.0% | -1.82 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.63 | -3.17 | -32.2% | -3.29 | -19.8% | 35.0% | 1.365 | 3493 | 0.0000 | 14.3% | 0.0% | 0.0% | -2.60 | 0.279 | 6 | No edge |
| Consensus and confidence | -5.69 | -4.42 | -28.0% | -5.16 | -15.3% | 26.0% | 1.089 | 7881 | 0.0002 | 0.0% | 0.0% | 0.0% | -4.07 | 1.000 | 78 | No edge |
| Attention after a quiet spell | -0.86 | n/a | -0.7% | -0.20 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.35 | -0.42 | -10.3% | -0.31 | -17.5% | 52.0% | 0.822 | 1916 | 0.0021 | 42.9% | 33.3% | 0.0% | -0.25 | 0.047 | 1 | No edge |
| Lead and lag | -4.93 | -8.99 | -24.4% | -4.78 | -13.6% | 33.3% | 1.036 | 5737 | -0.0006 | 14.3% | 33.3% | 0.0% | -3.53 | 1.000 | 40 | No edge |
| Cluster mean reversion | -0.69 | -2.31 | -5.1% | -0.70 | -8.1% | 46.5% | 0.788 | 4448 | 0.0003 | 28.6% | 33.3% | 0.0% | -0.49 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.60 | -0.45 | -8.5% | -0.52 | -11.2% | 52.3% | 0.302 | 19 | 0.0009 | 57.1% | 66.7% | 0.0% | -0.43 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.68 | -5.50 | -10.6% | -1.72 | -6.9% | 43.9% | 0.784 | 6143 | 0.0001 | 42.9% | 33.3% | 0.0% | -1.20 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -0.31 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.64 | -0.71 | -42.2% | -3.48 | -24.6% | 32.5% | 1.452 | 1686 | -0.0004 | 14.3% | 0.0% | 0.0% | -2.60 | 0.279 | 6 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | 0.10 | 1.07 | 0.3% | 0.09 | -11.2% | 51.2% | 0.000 | 0 | n/a | 71.4% | 66.7% | 75.0% | 0.07 |
| Always bullish | 0.17 | 1.17 | 1.3% | 0.16 | -6.8% | 50.4% | 0.026 | 2517 | 0.0063 | 57.1% | 33.3% | 100.00% | 0.12 |
| Equal-weight buy and hold | -1.13 | 0.96 | -17.6% | -1.14 | -14.5% | 43.4% | 0.000 | 1422 | n/a | 0.0% | 0.0% | 0.0% | -0.81 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
