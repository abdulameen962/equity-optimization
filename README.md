# Quantitative Equity Return Forecasting and Tail-Risk-Aware Portfolio Optimization on the Nigerian Exchange Group (NGX)

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/)
[![Managed with uv](https://img.shields.io/badge/managed_with-uv-purple.svg)](https://github.com/astral-sh/uv)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An empirical quantitative finance pipeline evaluating non-linear machine learning return forecasting (Random Forest and XGBoost) under expanding-window walk-forward validation alongside convex Mean-CVaR ($\alpha = 0.95$) portfolio optimization across 28 liquid equities on the Nigerian Exchange Group (NGX) from January 2010 to December 2025 (835 weekly observations per asset).

---

## Pipeline Entry Point

Run the end-to-end empirical and document compilation pipeline:

```bash
uv run python main.py
```

`main.py` executes six sequential stages:

1. **Data Preprocessing and Non-Normality Diagnostics** (`src/data_processing.py`) — Aligns 28 constituent equities onto a unified weekly calendar, computes logarithmic returns, runs Jarque-Bera, Shapiro-Wilk, and Augmented Dickey-Fuller tests, and generates the 28x28 correlation heatmap.
2. **Technical Feature Engineering** (`src/feature_engineering.py`) — Constructs 13 price/volume technical indicators (MACD, PPO, RSI, Stochastic %K, Lag 1–4 returns, SMA, ADX, Wilder's Parabolic SAR, ATR, and OBV) and drops the initial 30-week indicator warm-up period.
3. **Walk-Forward ML Forecasting** (`src/ml_models.py`) — Tunes Random Forest and XGBoost via 5-fold `TimeSeriesSplit` cross-validation on 2010–2020 data, then runs quarterly-refit expanding-window walk-forward forecasting across 2021–2025 with `MinMaxScaler` fit strictly inside each training window. Evaluates RMSE, MAE, R², Directional Accuracy, and Diebold-Mariano tests with Newey-West HAC variance.
4. **Mean-CVaR Optimization and Statistical Testing** (`src/portfolio_optimization.py`) — Solves the Rockafellar-Uryasev linear programming Mean-CVaR formulation and Markowitz Mean-Variance Optimization (MVO) across expanding historical return scenarios under three transaction fee tiers (0.00% gross, 0.75% institutional PFA, 1.50% retail), followed by Jobson-Korkie-Memmel, Ledoit-Wolf circular block bootstrap, Wilcoxon signed-rank, and Benjamini-Hochberg FDR tests.
5. **ReportLab Chapters 4 & 5 Generation** (`src/generate_chapters.py`) — Builds `output/pdf/Chapters_4_and_5.pdf` directly from the generated tables and figures.
6. **Complete Thesis Compilation** (`export_and_compile_thesis.py`) — Merges `Abdulameen Chapter 1 -3.docx` with generated Chapters 4–5 and references into `Abdulameen_Complete_Thesis_Chapters_1_5.docx`, exports to PDF via Word COM, and stamps front-matter Roman numerals (`ii`–`xiv`) and body Arabic page numbers into `Abdulameen_Complete_Thesis_Chapters_1_5.pdf`.

To recompile only the Word and PDF thesis documents from existing `output/tables/` and `output/figures/`:

```bash
uv run python export_and_compile_thesis.py
```

---

## Methodological Controls

- **Zero Look-Ahead Bias**: `MinMaxScaler` parameters and `TimeSeriesSplit` hyperparameter selection are fit strictly within the expanding in-sample training window. Historical CVaR scenario matrices and covariance estimates at step $t$ use only observations strictly prior to `test_date`.
- **Benchmark Drift Accounting**: Separates weekly rebalanced `1/N Equal Weight` (~0.38% weekly turnover) from passive `NGX Index Buy-Hold` ($w_{t,i} \propto w_{t-1,i}\exp(r_{i,t-1})$, 0.00% post-entry turnover).
- **Non-Parametric Tail Inference**: Uses Ledoit-Wolf (2008, 2011) circular block bootstrapping ($b = 5$ weeks, $B = 2,000$ resamples) alongside Jobson-Korkie-Memmel (1981; 2003) asymptotic Z-tests and Wilcoxon signed-rank tests.
- **Multiple-Testing Control**: Applies the Benjamini-Hochberg (1995) False Discovery Rate (FDR) procedure across all 18 pairwise portfolio comparisons ($\alpha = 0.05$).

---

## Out-of-Sample Empirical Results (2021–2025)

All summary tables below reflect outputs stored in `output/tables/`. Risk-free rate benchmark is 18.00% annualized ($\approx 0.319\%$ weekly CBN 91-day T-bill rate).

### 1.50% Retail Transaction Fees (`output/tables/portfolio_performance_summary.csv`)

| Strategy | Ann. Return (%) | Ann. Vol (%) | Sharpe | Sortino | CER (%) | VaR (95%) | CVaR (95%) | Max DD (%) | Avg Weekly Turnover (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Historical-CVaR** | **38.46%** | **16.42%** | **1.25** | **2.33** | **34.41%** | -2.47% | -3.45% | -24.28% | 1.23% |
| **1/N Equal Weight** | 37.27% | 18.27% | 1.05 | 1.81 | 32.26% | -2.82% | -4.44% | **-23.95%** | 0.38% |
| **RF-CVaR** | 34.15% | 16.48% | 0.98 | 1.78 | 30.08% | -2.50% | -3.47% | -24.93% | 7.44% |
| **NGX Index Buy-Hold** | 35.73% | 19.75% | 0.90 | 1.53 | 29.88% | -3.32% | -4.95% | -26.66% | **0.00%** |
| **XGB-CVaR** | 31.41% | 16.34% | 0.82 | 1.44 | 27.41% | -2.68% | -3.66% | -26.13% | 10.00% |
| **Mean-Variance (MVO)** | -15.28% | 54.88% | -0.61 | -0.88 | -60.46% | -11.63% | -17.40% | -85.29% | 96.54% |

### 0.75% Institutional PFA Fees (`output/tables/portfolio_performance_institutional.csv`)

| Strategy | Ann. Return (%) | Ann. Vol (%) | Sharpe | Sortino | CER (%) | VaR (95%) | CVaR (95%) | Max DD (%) | Avg Weekly Turnover (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Historical-CVaR** | **38.93%** | **16.41%** | **1.28** | **2.40** | **34.90%** | -2.47% | -3.44% | -24.06% | 1.23% |
| **RF-CVaR** | 37.06% | 16.43% | 1.16 | 2.16 | 33.01% | -2.47% | **-3.38%** | -24.01% | 7.44% |
| **XGB-CVaR** | 35.31% | 16.26% | 1.06 | 1.94 | 31.35% | -2.58% | -3.52% | -25.17% | 10.00% |
| **1/N Equal Weight** | 37.42% | 18.29% | 1.06 | 1.83 | 32.40% | -2.82% | -4.44% | **-23.95%** | 0.38% |
| **NGX Index Buy-Hold** | 35.88% | 19.77% | 0.90 | 1.54 | 30.02% | -3.32% | -4.95% | -26.66% | **0.00%** |
| **Mean-Variance (MVO)** | 22.37% | 54.85% | 0.08 | 0.13 | -22.76% | -10.14% | -16.48% | -70.05% | 96.54% |

### 0.00% Gross Performance (`output/tables/portfolio_performance_zero_cost.csv`)

| Strategy | Ann. Return (%) | Ann. Vol (%) | Sharpe | Sortino | CER (%) | VaR (95%) | CVaR (95%) | Max DD (%) | Avg Weekly Turnover (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **RF-CVaR** | 39.96% | 16.40% | **1.34** | **2.57** | **35.92%** | **-2.38%** | **-3.31%** | **-23.08%** | 7.44% |
| **XGB-CVaR** | 39.21% | **16.22%** | 1.31 | 2.47 | 35.27% | -2.56% | -3.39% | -24.18% | 10.00% |
| **Historical-CVaR** | 39.41% | 16.41% | 1.31 | 2.47 | 35.37% | -2.47% | -3.43% | -23.84% | 1.23% |
| **1/N Equal Weight** | 37.57% | 18.31% | 1.07 | 1.84 | 32.54% | -2.82% | -4.44% | -23.95% | 0.38% |
| **NGX Index Buy-Hold** | 36.03% | 19.79% | 0.91 | 1.55 | 30.16% | -3.32% | -4.95% | -26.66% | **0.00%** |
| **Mean-Variance (MVO)** | **60.02%** | 55.19% | 0.76 | 1.34 | 14.33% | -9.54% | -15.56% | -56.18% | 96.54% |

### Selected Pairwise Significance Tests (`output/tables/portfolio_significance_tests.csv`)

| Fee Regime | Strategy | Benchmark | Sharpe Diff | Jobson-Korkie p | LW Sharpe p | BH FDR q | Wilcoxon p |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Gross (0.00%) | RF-CVaR | NGX Index Buy-Hold | +0.43 | 0.343 | 0.093 | 0.335 | 0.744 |
| Gross (0.00%) | XGB-CVaR | NGX Index Buy-Hold | +0.40 | 0.371 | 0.123 | 0.368 | 0.878 |
| Gross (0.00%) | XGB-CVaR | Historical-CVaR | +0.00 | 0.968 | 0.947 | 0.947 | 0.580 |
| Institutional (0.75%) | XGB-CVaR | Historical-CVaR | -0.21 | 0.071 | **0.003** | **0.015** | **0.000** |
| Institutional (0.75%) | Mean-Variance (MVO) | 1/N Equal Weight | -0.98 | 0.064 | **0.041** | 0.182 | **0.013** |
| Retail (1.50%) | XGB-CVaR | Historical-CVaR | -0.42 | **0.011** | **0.000** | **0.000** | **0.000** |
| Retail (1.50%) | Mean-Variance (MVO) | 1/N Equal Weight | -1.66 | **0.006** | **0.003** | **0.015** | **0.000** |

*Note: Certainty Equivalent Return (CER) uses risk-aversion parameter $\gamma = 3.0$. Bold p-values and q-values indicate significance at $\alpha = 0.05$.*

---

## Key Empirical Findings

1. **Forecasting Parity on Point Errors**: Diebold-Mariano tests against an expanding historical mean show statistically indistinguishable MSE for 25 of 28 equities ($p > 0.05$). Average out-of-sample RMSE is 0.0602 (Baseline), 0.0608 (XGBoost), and 0.0627 (Random Forest).
2. **Risk Architecture vs. Forecast Complexity**: Without fees, `XGB-CVaR` and `Historical-CVaR` deliver virtually identical Sharpe ratios (1.31 vs. 1.31, difference $+0.0029$, FDR $q = 0.947$), indicating that portfolio improvements over the market index derive from the convex CVaR tail-risk structure rather than point return forecasts.
3. **Turnover-Induced Fee Erosion**: Active weekly rebalancing (7.44% for RF, 10.00% for XGB) erodes net Sharpe under transaction costs. Under 0.75% institutional fees and 1.50% retail fees, low-turnover `Historical-CVaR` (1.23% turnover) significantly outperforms `XGB-CVaR` (FDR $q = 0.015$ and $q = 0.000$).
4. **Breakdown of Gaussian MVO**: Unconstrained Markowitz MVO exhibits extreme weight instability (96.54% weekly turnover), leading to -85.29% maximum drawdown and -60.46% CER under 1.50% retail friction, significantly underperforming naive `1/N` equal weighting (FDR $q = 0.015$).

---

## Project Structure

```text
equity-optimization/
├── main.py                                     # End-to-end quantitative pipeline entry point
├── categorize_data.py                          # Partitions raw CSVs into valid_from_2010 and excluded_post_2010
├── generate_thesis_docx.py                     # Builds unified thesis DOCX (Chapters 1-5 + References)
├── generate_thesis_pdf.py                      # Fallback PDF merger and page numbering utility
├── export_and_compile_thesis.py                # Word COM exporter and full thesis PDF compiler
├── Abdulameen Chapter 1 -3.docx                # Word source document for Chapters 1-3
├── Abdulameen_Complete_Thesis_Chapters_1_5.docx# Unified Word manuscript (Chapters 1-5 + References)
├── Abdulameen_Complete_Thesis_Chapters_1_5.pdf # Final compiled thesis PDF
├── pyproject.toml                              # Project dependencies
├── uv.lock                                     # Locked dependency versions
├── README.md
├── data/
│   ├── valid_from_2010/                        # 28 equities with complete 2010-2025 history
│   └── excluded_post_2010/                     # 10 post-2010 listings excluded to avoid imputation
├── src/
│   ├── data_processing.py                      # Calendar alignment, log returns, JB/SW/ADF diagnostics
│   ├── feature_engineering.py                  # 13 technical indicators and warm-up filtering
│   ├── ml_models.py                            # TimeSeriesSplit CV tuning & walk-forward RF/XGBoost
│   ├── portfolio_optimization.py               # Mean-CVaR LP solver, MVO, fee sensitivity & inference tests
│   └── generate_chapters.py                    # Standalone ReportLab Chapters 4 & 5 PDF generator
└── output/
    ├── figures/                                # Correlation heatmap, feature importance, equity curves
    ├── processed_features/                     # Per-asset indicator matrices
    ├── tables/                                 # Empirical CSV tables
    └── pdf/                                    # Standalone Chapters_4_and_5.pdf
```
