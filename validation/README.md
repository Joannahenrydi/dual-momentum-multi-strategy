# Dual momentum v1 | Historical validation audit

**Independent OOS unavailable.** Freeze retained. No live deployment. The first window is historical development including calibration. The second is reused validation, also development evidence. No new test was carved out of previously inspected history. The previously inspected 2021–24 window is excluded. Earlier 2007 observations provide warm-up only.

| Evidence | Sessions | Net Sharpe [95%] | Net CAGR | Max DD | Calmar | Vol | Turnover × | Trading / borrow bp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Development 2008-01-02 to 2016-12-30 | 2267 | 0.594 [0.006, 1.219] | 7.47% | -21.33% | 0.350 | 13.71% | 5.70 | 28.51 / 0.00 |
| Reused validation 2017-01-03 to 2020-12-31 | 1007 | 0.820 [0.013, 1.759] | 10.26% | -17.28% | 0.594 | 12.94% | 5.79 | 28.94 / 0.00 |
| Independent OOS | 0 | — | — | — | — | — | — | — |

![Validation wealth and underwater curve](paths.png)

## What survived scrutiny?

The [engine](../backtest/dual_momentum.py) computes scores at month-end and executes pending targets after the following session's return. BIL absorbs unused capital. The ten-ETF opportunity set was chosen retrospectively. Delistings and vendor revisions are not addressed by adjusted prices.

The [top-k replay](breadth.csv) gives 0.827, 0.820 and 1.148 Sharpe for k=2,3,4. Keep k=3 despite the stronger hindsight alternative. The baseline matches the archived ledger. In 2018 the strategy lost 2.68%. The [original controls](../reports/dual_momentum_v1/comparison.csv) include 60/40 SPY/IEF with Sharpe 1.115 and SPY with 15.90% CAGR, both challenging claims of superiority.

[ETF ranking diagnostic](signal_ic.csv) uses month-end scores, next close entry and 21 sessions to exit, excluding outcomes crossing annual fold ends. Of 48 dates, 41 are evaluable. Mean Spearman IC **0.0545**, ICIR **0.113** (mean/sample SD, no annualization). This auxiliary test uses available pairs and may have overlapping outcomes. It does not replicate the trading horizon. Annual prefix scores matched full-sample scores to pandas tolerance. Use the [pinned ETF input](https://github.com/Joannahenrydi/defensive-tsmom-v19-locked-test/blob/4fdbda070c52a86beb8f3c6bca50c63ab066e983/inputs/etf_daily.csv) with python -m validation.etf_signal /path/to/etf_daily.csv. Only data through 2020 enter the scores.

## Walk-forward and stress tests

[All annual folds](walk_forward.csv) score the frozen return path without resetting holdings. Each expanding prefix estimates next-year volatility only. No signal parameters are refitted. This is ledger-level walk-forward validation, not a fresh raw-data training run. Fold Sharpe ratios in order: 2017 (2.708), 2018 (-0.097), 2019 (0.579), 2020 (0.962). The [source snapshot](https://github.com/Joannahenrydi/dual-momentum-multi-strategy/tree/ded6d30e88895ad01284510bf896101e71bc827d) and [digest manifest](freeze.json) pin the evidence. Public archives cannot exclude upstream restatements or survivor selection.

The [benchmark](https://github.com/Joannahenrydi/multi-strategy-portfolio-v1/blob/c79cebcde5ab5f5a8190802d32f4b89f2a4fa7e0/reports/multi_strategy_v1/strategy_returns_daily.csv) is BIL with CAGR 1.21%. [Regime means](regimes.csv) after negative versus nonnegative prior S&P 500 price returns were 7.50 versus 1.69 bp/day. The bundled [context](context.csv) uses the sign of the previous available close-to-close move from [FRED SP500](https://fred.stlouisfed.org/series/SP500). This descriptive split was never used to place trades.

Gross Sharpe 0.842. [Fixed-trade stresses](stress.csv) give Sharpe 0.775 with 10 additional bp per unit turnover and 0.743 with a hypothetical 100 bp annual gross capital charge. Financing is a hurdle, not observed margin interest. Extra borrow applies to (gross − net)/2. Turnover and costs are annualized sums. Risky fraction scenarios mix with the benchmark daily without additional rebalancing fees. No fill response, capacity model or parameter selection.

## Inference and reproduction

252 sessions per year, sample volatility, zero-rate Sharpe, geometric CAGR, drawdown from initial wealth one and Calmar = CAGR / absolute drawdown. [Circular paired bootstrap](inference.csv) uses 4,000 draws with fixed seeds, 21-session primary blocks and 5/63 sensitivities. Percentile intervals describe standalone Sharpe. The separate two-sided centered test concerns mean net return minus benchmark, p=0.0737, Bonferroni p=0.2949 across T1, Dual, 50/50 and R01. No adjustment for all historical experimentation is possible. [Deflated Sharpe scenarios](selection.csv) assume 10/100/1,000 independent trials, zero null mean and 0.5 annual Sharpe dispersion with skew and Pearson kurtosis correction. Unknown search breadth, serial dependence and shared assets preclude a calibrated DSR. These are exploratory diagnostics.

Run from repository root using Python 3.12.

```bash
python -m pip install -r validation/requirements.txt
python -m unittest discover -s validation
python validation/replay.py
```

[Full metrics](periods.csv) · [Prospective logging and limitations](PAPER.md). Original results and release tags are retained.
