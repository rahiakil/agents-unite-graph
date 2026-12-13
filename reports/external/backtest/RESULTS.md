# External history backtest

This is the external-history run. It is separate from the Agents Unite ledger backtest. Scores use these source_class values: external:edgar@1, external:fnspid@1, external:gdelt@1. The live backtest reads rows with use_in_analysis true. This run reads rows whose source_class starts with external:. These figures are not live ledger accuracy.

A signal uses reports and prices known at that session's close. The position is bought at the next open and sold at the following open. The figures below charge 10 bps per side, including the entry and the final liquidation.

The holdout is 2023-07-09 through 2024-01-09. Every parameter was chosen on earlier sessions only. The holdout was not used to design the rules or to pick a winner.

Of 14 strategies, 0 meet the consistent-edge rule, 2 are weak or unstable, and 12 show no edge.

The highest holdout Sharpe after costs is Bullish decile, long only at 0.42. Buy and hold SPY over the same holdout days has Sharpe 1.36.

No strategy made consistently successful trades on the untouched holdout. A stretch that is positive but fails the Sharpe bar, the random-signal test, or the quarter test is not a consistent edge.

Among the baselines, Buy and hold SPY has the highest holdout Sharpe at 1.36 (t-stat 0.97).

No sentiment strategy beat Buy and hold SPY on this holdout.

Walk-forward Sharpe is positive for 3 of 14 strategies: Sentiment momentum at 0.85, Market timing on SPY at 0.09, Contributor track record at 0.20.

Sentiment momentum, Sentiment z-score, Consensus and confidence, Sector rotation and Contributor track record had positions on fewer than 30 holdout days, so that sample cannot support an edge.

external:fnspid@1 wrote 70.4% of the reports used here. Strategies that need many independent contributors have little to work with.

98.1% of ticker-days with a report contain exactly one report.

The placebo cloud has median holdout Sharpe -2.40 and its best seed is 1.38. A rank of 1 means the strategy lost less than those placebos. It is not, by itself, a positive edge.

The highest deflated Sharpe probability in the swarm is 0.040. Values near zero mean the Sharpe is not distinguishable from a trial-adjusted null.

Holdout window: 2023-07-09 through 2024-01-09. Sample: 2015-01-02 to 2024-01-09, 2270 sessions, 290 symbols, 63171 reports. Runtime 5.1 seconds.

## Verdict rule

Consistent edge requires every one of the following on the untouched holdout, after 10 bps per side: Sharpe above 0.5; Bonferroni-adjusted p-value against the random-signal null below 0.05; positive in at least 60 percent of holdout quarters; if the holdout has fewer than 4 quarters, also positive in at least 60 percent of holdout months; max drawdown better than -40 percent; and a position on at least 30 holdout days. Weak or unstable means holdout Sharpe is positive and above the median random strategy, but at least one of those rules fails. No edge means holdout Sharpe is not positive, or it does not beat the median random strategy, or the strategy is invested on fewer than 30 days.

## Out of sample after 10 bps per side

| Strategy | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat | Bonferroni p | Rank vs random | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bullish decile, long only | 0.42 | -1.30 | 9.2% | 0.53 | -30.4% | 45.5% | 1.642 | 284 | 0.0016 | 57.1% | 33.3% | 100.00% | 0.30 | 0.279 | 6 | Weak or unstable |
| Bullish decile, long/short | -1.75 | -2.15 | -21.4% | -1.62 | -17.1% | 44.6% | 1.676 | 557 | 0.0005 | 28.6% | 33.3% | 0.0% | -1.25 | 1.000 | 94 | No edge |
| Contrarian extremes | -4.57 | -1.73 | -46.2% | -3.88 | -28.1% | 37.5% | 1.676 | 557 | -0.0005 | 0.0% | 0.0% | 0.0% | -3.25 | 1.000 | 284 | No edge |
| Sentiment momentum | n/a | 0.85 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Sentiment z-score | n/a | -1.02 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Consensus and confidence | -2.38 | -0.80 | -5.3% | -0.56 | -2.9% | 25.0% | 0.062 | 8 | -0.0049 | 14.3% | 0.0% | 0.0% | -1.70 | 1.000 | 150 | No edge |
| Attention after a quiet spell | -0.90 | -0.71 | -15.3% | -0.87 | -14.2% | 48.5% | 1.502 | 385 | -0.0002 | 28.6% | 33.3% | 0.0% | -0.64 | 1.000 | 40 | No edge |
| Sector rotation | n/a | n/a | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lead and lag | -8.98 | -5.10 | -37.1% | -7.39 | -21.5% | 25.0% | 1.554 | 4560 | -0.0008 | 14.3% | 33.3% | 0.0% | -6.40 | 1.000 | 301 | No edge |
| Cluster mean reversion | -2.56 | -1.25 | -16.7% | -2.46 | -10.3% | 42.2% | 0.719 | 2291 | 0.0001 | 28.6% | 33.3% | 0.0% | -1.82 | 1.000 | 157 | No edge |
| Market timing on SPY | 0.35 | 0.09 | 2.8% | 0.35 | -7.9% | 54.0% | 0.414 | 26 | -0.0005 | 57.1% | 33.3% | 100.00% | 0.25 | 0.326 | 7 | Weak or unstable |
| Logistic ensemble | -2.55 | -0.99 | -37.5% | -2.37 | -23.4% | 41.1% | 1.379 | 472 | -0.0010 | 0.0% | 0.0% | 0.0% | -1.82 | 1.000 | 157 | No edge |
| Contributor track record | n/a | 0.20 | 0.0% | n/a | 0.0% | n/a | 0.000 | 0 | n/a | 0.0% | 0.0% | n/a | n/a | n/a | n/a | No edge |
| Lexicon agreement | -0.97 | -1.96 | -13.7% | -0.95 | -13.2% | 46.4% | 1.682 | 435 | 0.0014 | 28.6% | 33.3% | 0.0% | -0.69 | 1.000 | 46 | No edge |

Average trade is the mean signed open-to-open return of names on the session they are entered, before costs. Hit rate is the share of invested holdout days with a positive portfolio return. Walk-forward Sharpe uses the test folds only, with the parameter chosen inside each fold's train window. Holdout Sharpe uses the single parameter chosen on all pre-holdout data.

## Baselines, same holdout, same costs

| Baseline | Holdout Sharpe | Walk-forward Sharpe | CAGR | Sortino | Max DD | Hit rate | Turnover | Trades | Avg trade | Positive months | Positive quarters | Rolling 6-month Sharpe > 0 | t-stat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buy and hold SPY | 1.36 | 0.73 | 16.0% | 1.43 | -9.6% | 51.6% | 0.000 | 0 | n/a | 71.4% | 66.7% | 100.00% | 0.97 |
| Always bullish | -0.83 | -0.29 | -13.9% | -0.78 | -24.1% | 49.1% | 1.308 | 2468 | 0.0002 | 42.9% | 33.3% | 0.0% | -0.59 |
| Equal-weight buy and hold | 1.16 | 0.82 | 21.6% | 1.21 | -13.0% | 50.0% | 0.000 | 222 | n/a | 57.1% | 66.7% | 100.00% | 0.83 |

Buy and hold SPY and the equal-weight book pay the entry on the first session of the whole sample and the exit on the last session. Their holdout numbers are the continuation of that book, not a new entry. Always-bullish is rebalanced every session to an equal weight of every name with a score that day, and it ignores the sign.

## Caveats

- These scores are external history. source_class starts with external:. They are not Agents Unite ledger claims, and these figures are not live ledger accuracy.
- The universe is whatever the ledger listed and whatever Yahoo prices were already stored in the graph. A name that died before that download can be absent, and a missing later price is carried forward in the equal-weight baseline instead of being marked to zero. Both choices are survivorship bias.
- The published correlation and lead edges are one window that ends on the report date. Using them for earlier years would look ahead. This run rebuilds peers and leaders from trailing close-to-close returns, refreshed every 21 sessions, and keeps at most 281 names with enough history (cap 500).
- Sector labels cover 0 of 290 symbols. Sector rotation trades only the labeled names.
- Sentiment in this ledger is a post-close recap. The same session's return is not a tradable result of that recap.
- Costs are a flat fee per unit of weight change, not a model of spread or impact. The cost sweep replays the frozen weights. It does not choose a new parameter.
- The random null is 300 seeds. Each seed keeps the sentiment paths and assigns every path to a different ticker, then trades the long/short score decile after the same 10 bps cost. The reassignment is fixed for the sample, so the null has the same day-to-day persistence as the ledger. Bonferroni multiplies each strategy's null p-value by 14. Deflated Sharpe uses 25 parameter settings, which is every grid point that was estimated.
