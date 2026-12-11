# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-10 through 2026-12-10. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Sector rotation at -0.09. Buy and hold SPY over the same holdout days has Sharpe -0.08.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.86 (t-stat 0.61).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.97% of the reports used here. Strategies that need many independent contributors have little to work with.

99.5% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.71 and its best seed is -2.33. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.020. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-10 through 2026-12-10. Sample: 2021-06-17 to 2026-12-10, 1378 sessions, 1513 symbols, 627890 reports. Runtime 24.3 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -1.67 | 0.01 | -23.1% | -1.64 | -17.5% | 44.1% | 1.141 | 4115 | 0.0003 | 14.3% | 33.3% | 0.0% | -1.19 | 0.047 | 1 | No edge |
| Bullish decile, long/short | -4.77 | -4.42 | -25.6% | -4.48 | -15.2% | 29.9% | 1.138 | 7613 | 0.0002 | 0.0% | 0.0% | 0.0% | -3.40 | 1.000 | 33 | No edge |
| Contrarian extremes | -4.40 | -5.32 | -24.1% | -4.27 | -12.9% | 33.1% | 1.138 | 7613 | -0.0002 | 14.3% | 0.0% | 0.0% | -3.14 | 0.977 | 21 | No edge |
| Sentiment momentum | -2.23 | -3.31 | -12.8% | -2.18 | -8.0% | 42.5% | 0.461 | 2881 | -0.0001 | 28.6% | 0.0% | 0.0% | -1.59 | 0.047 | 1 | No edge |
| Sentiment z-score | -3.22 | -3.17 | -29.4% | -2.99 | -18.7% | 36.2% | 1.426 | 3603 | 0.0002 | 28.6% | 33.3% | 0.0% | -2.30 | 0.140 | 3 | No edge |
| Consensus and confidence | -4.80 | -4.42 | -25.8% | -4.50 | -15.3% | 29.9% | 1.138 | 7607 | 0.0002 | 0.0% | 0.0% | 0.0% | -3.42 | 1.000 | 33 | No edge |
| Attention after a quiet spell | -0.87 | n/a | -0.8% | -0.21 | -0.6% | 33.3% | 0.058 | 718 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.09 | -0.43 | -4.5% | -0.08 | -11.2% | 51.2% | 0.852 | 2032 | 0.0022 | 42.9% | 33.3% | 0.0% | -0.06 | 0.047 | 1 | No edge |
| Lead and lag | -4.88 | -8.98 | -24.3% | -4.72 | -13.6% | 33.6% | 1.035 | 5605 | -0.0006 | 14.3% | 0.0% | 0.0% | -3.48 | 1.000 | 34 | No edge |
| Cluster mean reversion | -0.74 | -2.31 | -5.5% | -0.75 | -8.1% | 46.1% | 0.784 | 4383 | 0.0001 | 28.6% | 33.3% | 0.0% | -0.53 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.12 | -0.45 | -2.5% | -0.11 | -10.3% | 52.7% | 0.305 | 19 | 0.0009 | 57.1% | 66.7% | 0.0% | -0.09 | 0.047 | 1 | No edge |
| Logistic ensemble | -2.09 | -5.39 | -12.9% | -2.09 | -8.1% | 44.9% | 0.863 | 6208 | -0.0001 | 42.9% | 33.3% | 0.0% | -1.49 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -0.29 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -2.95 | -0.71 | -38.1% | -2.93 | -25.3% | 35.4% | 1.534 | 1576 | -0.0004 | 14.3% | 0.0% | 0.0% | -2.10 | 0.093 | 2 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | -0.08 | 1.07 | -2.1% | -0.07 | -9.7% | 51.6% | 0.000 | 0 | n/a | 57.1% | 66.7% | 0.0% | -0.05 |
| Always bullish | 0.86 | 1.17 | 10.4% | 0.87 | -6.0% | 50.4% | 0.019 | 1018 | 0.0069 | 57.1% | 66.7% | 100.00% | 0.61 |
| Equal-weight buy and hold | -0.72 | 0.96 | -12.0% | -0.75 | -14.3% | 43.8% | 0.000 | 1425 | n/a | 14.3% | 33.3% | 0.0% | -0.51 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 529 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
