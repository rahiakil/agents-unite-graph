# Sentiment swarm backtest

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2026-06-22 through 2026-12-22. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 0 are weak or unstable, and 14 show no edge.

The highest holdout Sharpe after costs is Market timing on SPY at -0.39. Buy and hold SPY over the same holdout days has Sharpe 0.05.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Always bullish has the highest holdout Sharpe at 0.51 (t-stat 0.37).

No sentiment strategy beat Always bullish on this holdout.

Walk-forward Sharpe is positive for 1 of 14 strategies: Bullish decile, long only at 0.01.

Attention after a quiet spell and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

rahiakil-grokbot wrote 99.96% of the reports used here. Strategies that need many independent contributors have little to work with.

99.97% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -6.73 and its best seed is -2.15. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.011. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2026-06-22 through 2026-12-22. Sample: 2021-06-17 to 2026-12-22, 1386 sessions, 1513 symbols, 632455 reports. Runtime 23.1 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | -2.10 | 0.01 | -27.5% | -1.97 | -17.1% | 44.8% | 1.122 | 4345 | 0.0006 | 14.3% | 33.3% | 0.0% | -1.50 | 0.047 | 1 | No edge |
| Bullish decile, long/short | -5.24 | -4.42 | -27.0% | -4.84 | -15.6% | 28.0% | 1.121 | 8120 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.75 | 1.000 | 45 | No edge |
| Contrarian extremes | -4.07 | -5.32 | -21.9% | -3.94 | -12.0% | 34.4% | 1.121 | 8120 | -0.0004 | 14.3% | 0.0% | 0.0% | -2.91 | 0.791 | 17 | No edge |
| Sentiment momentum | -2.21 | -3.31 | -12.5% | -2.15 | -8.0% | 41.8% | 0.441 | 2793 | 0.0002 | 28.6% | 33.3% | 0.0% | -1.58 | 0.093 | 2 | No edge |
| Sentiment z-score | -3.33 | -3.17 | -30.1% | -3.07 | -19.4% | 36.0% | 1.406 | 3570 | 0.0001 | 28.6% | 33.3% | 0.0% | -2.38 | 0.233 | 5 | No edge |
| Consensus and confidence | -5.26 | -4.42 | -27.1% | -4.86 | -15.6% | 28.0% | 1.121 | 8111 | 0.0004 | 0.0% | 0.0% | 0.0% | -3.77 | 1.000 | 46 | No edge |
| Attention after a quiet spell | -0.86 | n/a | -0.7% | -0.20 | -0.6% | 33.3% | 0.058 | 717 | 0.0013 | 0.0% | 0.0% | 0.0% | -0.62 | 0.047 | 1 | No edge |
| Sector rotation | -0.42 | -0.43 | -12.2% | -0.38 | -17.8% | 52.0% | 0.860 | 2014 | 0.0029 | 42.9% | 33.3% | 0.0% | -0.30 | 0.047 | 1 | No edge |
| Lead and lag | -4.45 | -8.73 | -24.0% | -4.32 | -13.3% | 32.6% | 1.028 | 5623 | -0.0007 | 28.6% | 33.3% | 0.0% | -3.18 | 0.837 | 18 | No edge |
| Cluster mean reversion | -0.70 | -2.33 | -5.2% | -0.71 | -8.1% | 46.5% | 0.788 | 4459 | 0.0002 | 28.6% | 33.3% | 0.0% | -0.50 | 0.047 | 1 | No edge |
| Market timing on SPY | -0.39 | -0.45 | -6.0% | -0.36 | -11.2% | 53.4% | 0.318 | 20 | 0.0019 | 57.1% | 66.7% | 0.0% | -0.28 | 0.047 | 1 | No edge |
| Logistic ensemble | -1.77 | -5.55 | -11.2% | -1.80 | -7.6% | 45.6% | 0.851 | 6648 | -0.0003 | 57.1% | 33.3% | 0.0% | -1.27 | 0.047 | 1 | No edge |
| Contributor track record | n/a | -1.10 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -3.58 | -0.71 | -42.7% | -3.46 | -25.9% | 33.6% | 1.494 | 1756 | -0.0002 | 14.3% | 0.0% | 0.0% | -2.56 | 0.372 | 8 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | 0.05 | 1.07 | -0.4% | 0.05 | -11.2% | 51.9% | 0.000 | 0 | n/a | 57.1% | 66.7% | 75.0% | 0.04 |
| Always bullish | 0.51 | 1.17 | 5.8% | 0.49 | -6.8% | 51.2% | 0.034 | 2517 | 0.0107 | 57.1% | 66.7% | 100.00% | 0.37 |
| Equal-weight buy and hold | -0.97 | 0.96 | -15.6% | -0.99 | -14.5% | 43.4% | 0.000 | 1422 | n/a | 14.3% | 33.3% | 0.0% | -0.69 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 500 names with enough history (cap 500).
- Sector labels cover 529 of 1513 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
- The price calendar starts on 2021-06-17, and the first report is on 2022-01-03. Strategies stay in cash until a score exists. The holdout is after both dates.
