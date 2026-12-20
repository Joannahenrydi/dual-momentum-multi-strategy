# Cross-Asset Dual Momentum v1

**[Validation audit · Dual momentum v1](validation/README.md)** — Reused validation Sharpe 0.820 (95% block interval 0.013 to 1.759). No independent OOS observation is claimed.

## Executive Summary

A frozen dual-momentum allocation sleeve complements the separately documented 50/50 multi-strategy portfolio.

## Key Findings

- Dual Momentum returned **10.26% net CAGR** and **0.820 net Sharpe** at 5 bps one-way costs on reused 2017–2020 development data.
- The [companion 50/50 portfolio](https://github.com/Joannahenrydi/multi-strategy-portfolio-v1) recorded **0.945 net Sharpe** in the same window at 5 bps one way before impact, plus a 1% annual short-borrow proxy. Prospective validation is pending.

## Research Question

Can relative and absolute ETF momentum support a practical long-only allocation rule?

## Mathematical Framework

The score equal-weights 63-, 126- and 252-session excess returns versus BIL. Up to three positive-ranked ETFs get one-third each.

## Data & Assumptions

Historical ETF total returns and 5, 10 and 20 bps one-way cost scenarios.

## Model Architecture

Signals produce monthly ETF allocations, with residual exposure in BIL and execution at the next session close.

## Experimental Design

Evaluate the frozen allocation rule and cost stresses. The [companion study](https://github.com/Joannahenrydi/multi-strategy-portfolio-v1) consolidates TSMOM and Dual Momentum holdings.

## Results

At 5 bps one way, reused 2017–2020 development produced 10.26% net CAGR and 0.820 net Sharpe.

## Validation

Historical comparisons include 60/40, equal-weight buy-and-hold and cost stresses.

## Failure Analysis

The dual-momentum candidate did not dominate both benchmarks on development CAGR or Sharpe. Development factor-regression alpha was −2.58%.

## Reproducibility

See [Reproduce](#reproduce) for the original workflow.

## Limitations

Reused development data and modeled costs limit inference about prospective returns.

## Research Status

**Historical development.** Frozen candidate pending prospective evidence.

## Detailed Research Notes

A frozen, long-only asset-allocation study using relative and absolute momentum. The strategy uses
SPY, QQQ, EFA, EEM, GLD, DBC, IEF, TLT and VNQ as risk assets, with BIL as the defensive asset.

### Frozen rule

- Equal-weight 63/126/252-session total-return momentum relative to BIL.
- Select at most the three highest strictly positive scores.
- Allocate one third of NAV to each selected ETF and the remainder to BIL.
- Monthly decisions, next-session-close execution, no leverage and no short selling.
- Explicit portfolio drift and 5/10/20 bp one-way transaction-cost runs.
- No parameter optimization after results were observed.

### Historical evidence

| Period | One-way cost | CAGR | Sharpe | Max drawdown |
|---|---:|---:|---:|---:|
| 2008–2016 | 5 bps | 7.47% | 0.594 | -21.33% |
| 2017–2020 reused development | 5 bps | 10.26% | 0.820 | -17.28% |
| 2017–2020 reused development | 20 bps | 9.31% | 0.752 | -19.35% |

The frozen historical gate passed, but the candidate did not dominate 60/40 or equal-weight
buy-and-hold on development CAGR or Sharpe. Its descriptive development factor-regression alpha
was -2.58%. The correct status is `HISTORICAL_CANDIDATE_PENDING_PROSPECTIVE`, not “proven alpha.”

All displayed periods were already available during research. They are development evidence, not
an independent OOS claim. `orders_allowed=false` until a future prospective record exists.

### Repository contents

- `backtest/dual_momentum.py` — causal signal, selection, execution and drift accounting.
- `scripts/evaluate_dual_momentum_v1.py` — frozen evaluation and benchmark comparison.
- `docs/DUAL_MOMENTUM_V1_PROTOCOL.md` — protocol committed before evaluation.
- `reports/dual_momentum_v1/` — complete results and machine-readable decision.
- `tests/` — causality, execution timing, BIL fallback and exposure constraints.

### Reproduce

The evaluator expects the long-form frozen ETF file with columns including `date`, `symbol` and
`adj_close`, plus the committed frozen TSMOM v33 T1 daily benchmark.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
python -m scripts.evaluate_dual_momentum_v1 \
  --source /path/to/etf_daily.csv \
  --tsmom-benchmark /path/to/T1_independent_horizons_daily.csv
```

Historical backtests are research evidence, not a guarantee of future performance.
