"""
Master Entry Point for Quantitative Equity Return Forecasting & 
Tail-Risk-Aware Portfolio Optimization on the Nigerian Exchange Group (NGX).

Executes the end-to-end quantitative research pipeline:
1. Data Preprocessing & Non-Normality Diagnostics
2. Technical Feature Engineering (with Wilder's Parabolic SAR)
3. ML Forecasting (TimeSeriesSplit CV tuning & train-only scaling walk-forward)
4. Mean-CVaR Portfolio Optimization & Sensitivity Backtesting
"""

import time

import matplotlib
matplotlib.use('Agg')

def run_pipeline():
    start_time = time.time()
    print("==================================================================")
    print("      QUANTITATIVE EQUITY OPTIMIZATION PIPELINE (NGX 2010-2025)    ")
    print("==================================================================\n")
    
    # 1. Data Preprocessing
    print("--- [STEP 1/4] Running Data Preprocessing & Diagnostics ---")
    from src.data_processing import process_all_data
    process_all_data()
    print("[OK] Step 1 Complete: Data cleaned, JB/SW/ADF tests & correlation computed.\n")
    
    # 2. Feature Engineering
    print("--- [STEP 2/4] Running Feature Engineering (Wilder's Parabolic SAR) ---")
    from src.feature_engineering import generate_all_features
    generate_all_features()
    print("[OK] Step 2 Complete: 13 technical indicators built & 30-week warm-up dropped.\n")
    
    # 3. Machine Learning Forecasting
    print("--- [STEP 3/4] Running ML Forecasting (TimeSeriesSplit CV & Walk-Forward) ---")
    from src.ml_models import train_and_evaluate_ml_models_walk_forward
    train_and_evaluate_ml_models_walk_forward()
    print("[OK] Step 3 Complete: RF & XGBoost models trained with zero test leakage.\n")
    
    # 4. Portfolio Optimization & Backtesting
    print("--- [STEP 4/4] Running Mean-CVaR Portfolio Backtesting (Retail, Institutional, Gross & Significance) ---")
    from src.portfolio_optimization import run_all_fee_regimes_and_significance
    run_all_fee_regimes_and_significance()
    print("[OK] Step 4 Complete: Portfolio optimization backtests and statistical significance tests executed.\n")
    
    elapsed = time.time() - start_time
    print("==================================================================")
    print(f" SUCCESS: Quantitative Pipeline Finished in {elapsed/60:.2f} minutes!")
    print(" Empirical Tables  : output/tables/")
    print(" Diagnostic Figures: output/figures/")
    print("==================================================================")

if __name__ == '__main__':
    run_pipeline()
