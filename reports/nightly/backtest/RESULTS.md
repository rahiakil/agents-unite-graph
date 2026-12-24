# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-24 through 2026-12-24. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Cluster mean reversion at -0.62. Buy and hold SPY over the same holdout days has Sharpe -0.05.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.11 (t-stat 0.08).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.97% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.67 and its best seed is -2.13. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.007. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-24 through 2026-12-24. Sample: 2021-06-17 to 2026-12-24, 1388 sessions, 1513 symbols, 633951 reports. Runtime 15.3 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.68 | 0.01 | -32.6% | -2.45 | -17.2% | 43.5% | 1.111 | 4399 | -0.0004 | 0.0% | 0.0% | 0.0% | -1.92 | 0.093 | 2 | No edge |
| Bullish decile, long/short | -5.91 | -4.42 | -29.3% | -5.36 | -16.1% | 25.8% | 1.111 | 8255 | -0.0001 | 0.0% | 0.0% | 0.0% | -4.23 | 1.000 | 85 | No edge |
| Contrarian extremes | -3.56 | -5.32 | -19.0% | -3.51 | -11.4% | 35.5% | 1.111 | 8255 | 0.0001 | 28.6% | 33.3% | 0.0% | -2.55 | 0.279 | 6 | No edge |
| Sentiment momentum | -2.54 | -3.31 | -14.0% | -2.44 | -8.0% | 40.8% | 0.433 | 2744 | 0.0001 | 14.3% | 0.0% | 0.0% | -1.82 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.63 | -3.17 | -32.2% | -3.33 | -19.8% | 34.7% | 1.392 | 3548 | 0.0000 | 14.3% | 0.0% | 0.0% | -2.60 | 0.279 | 6 | No edge |
| Consensus and confidence | -5.94 | -4.42 | -29.4% | -5.38 | -16.2% | 25.8% | 1.111 | 8246 | -0.0001 | 0.0% | 0.0% | 0.0% | -4.25 | 1.000 | 87 | No edge |
| Attention after a quiet spell | -0.86 | n/a | -0.7% | -0.20 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.69 | -0.42 | -17.4% | -0.61 | -20.2% | 51.6% | 0.845 | 1992 | 0.0009 | 42.9% | 33.3% | 0.0% | -0.49 | 0.047 | 1 | No edge |
| Lead and lag | -5.78 | -9.07 | -27.4% | -5.04 | -15.2% | 34.1% | 1.019 | 5678 | -0.0005 | 14.3% | 33.3% | 0.0% | -4.13 | 1.000 | 76 | No edge |
| Cluster mean reversion | -0.62 | -2.32 | -4.6% | -0.62 | -8.2% | 46.5% | 0.786 | 4441 | 0.0004 | 42.9% | 33.3% | 0.0% | -0.44 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.68 | -0.45 | -9.4% | -0.60 | -11.7% | 52.3% | 0.326 | 20 | 0.0007 | 57.1% | 66.7% | 0.0% | -0.48 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.30 | -5.82 | -8.5% | -1.36 | -6.7% | 46.0% | 0.799 | 6438 | 0.0006 | 42.9% | 33.3% | 0.0% | -0.93 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -1.10 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.71 | -0.71 | -42.9% | -3.56 | -25.2% | 33.1% | 1.475 | 1775 | -0.0007 | 14.3% | 0.0% | 0.0% | -2.65 | 0.279 | 6 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.05 | 1.07 | -1.8% | -0.04 | -11.2% | 50.4% | 0.000 | 0 | n/a | 57.1% | 66.7% | 25.0% | -0.03 |
| Always bullish | 0.11 | 1.17 | 0.6% | 0.10 | -6.9% | 50.8% | 0.034 | 2517 | 0.0024 | 57.1% | 33.3% | 100.00% | 0.08 |
| Equal-weight buy and hold | -1.20 | 0.96 | -18.5% | -1.21 | -14.5% | 43.4% | 0.000 | 1422 | n/a | 0.0% | 0.0% | 0.0% | -0.86 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 528 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
