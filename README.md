# Learn skfolio from scratch with NSE data

**Start with [Notebook 00 · Your first NSE portfolio](notebooks/00_start_here.ipynb).** [Open in Google Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/00_start_here.ipynb). You’ll turn adjusted INR prices into returns, fit equal-weight and minimum-variance portfolios, and compare them on later dates.

You’ll need basic Python and pandas. The first class introduces the portfolio concepts used in later labs. The course contains 50 executed notebooks, 175 saved figures, and a documented NSE snapshot. Work through Classes 1–5 before trying the advanced methods.

## Run the course

### Google Colab

1. Click the **Colab** link next to a notebook. Start with [Notebook 00 in Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/00_start_here.ipynb). Download the [course ZIP](skfolio_nse_classroom_github_colab.zip) for the setup cell.
2. If you’re working from the downloaded ZIP, extract a copy and open [Colab’s upload screen](https://colab.research.google.com/#upload). Upload the numbered `.ipynb` file you want to run.
3. Connect to a **CPU** runtime and run the first cell. When prompted, choose the full course ZIP. The setup cell extracts the data and installs Python dependencies. After the first install, choose **Runtime → Restart session**, rerun the setup cell, and then run the lab. Repeat setup when Colab gives you a fresh runtime.



### JupyterLab

Use Python 3.12. From the extracted course folder, run the following commands.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab
```

On Windows PowerShell, use `.\.venv\Scripts\Activate.ps1` to activate the environment. Open `notebooks/00_start_here.ipynb` and select **Restart Kernel and Run All Cells** to reproduce a notebook. The Colab setup cell leaves a local Jupyter session as it is.

### Saved results

Extract the full ZIP and open [index.html](index.html) locally. Keep the folders together so the tables and interactive figures render. Some advanced solvers and searches take several minutes. The [execution audit](execution_audit.csv) lists the time for each example.

## Class and lab sequence

Allow 45–60 minutes for the lecture and 60–90 minutes for the lab. Split Classes 5–7 into two sessions when students are new to validation and factor models. Have students run the original configuration first and change one input at a time.

| Class | Lecture | Start the lab | Lesson numbers |
| --- | --- | --- | --- |
| 1. Read prices and build returns | Adjusted closes, returns, and chronological splits. | [00 · Start here — your first NSE portfolio](notebooks/00_start_here.ipynb) | 00 |
| 2. Choose a risk objective | Sharpe ratio, variance, tail losses, and the efficient frontier. | [01 · Maximum Sharpe Ratio](notebooks/01_1_maximum_sharpe_ratio.ipynb) | 01–05 |
| 3. Build portfolios with rules and costs | Weight limits, fees, tracking error, cardinality, and solver fallback. | [06 · Weight Constraints](notebooks/06_5_weight_constraints.ipynb) | 06–12 |
| 4. Diversify by risk and clusters | Capital weights, risk contributions, clustering, and graph distance. | [13 · Maximum Diversification](notebooks/13_1_maximum_diversification.ipynb) | 13–20 |
| 5. Select assets and validate through time | Selection pipelines, walk-forward folds, and repeated test paths. | [21 · Drop Highly Correlated Assets](notebooks/21_1_drop_correlated.ipynb) | 21–29 |
| 6. Estimate returns and express views | Shrinkage, regularization, robustness, and Black–Litterman. | [30 · Empirical Prior](notebooks/30_11_empirical_prior.ipynb) | 30–36 |
| 7. Read factor exposures and attribution | Point-in-time inputs, factor constraints, attribution, and alpha. | [37 · Characteristics Factor Model](notebooks/37_characteristics_factor_model.ipynb) | 37–39 |
| 8. Simulate and stress-test portfolios | Copulas, conditioning, entropy pooling, and opinion pooling. | [40 · Bivariate Copulas](notebooks/40_1_bivariate_copulas.ipynb) | 40–44 |
| 9. Route metadata and learn online | Side inputs, online tuning, forecast evaluation, and a changing universe. | [45 · Using Implied Volatility with Metadata Routing](notebooks/45_1_implied_volatility.ipynb) | 45–49 |

## Lab instructions

### Class 1 · Read prices and build returns

**Lab task** Recompute one return by hand. Rerun with a 35% test split and compare the cutoff and model weights.

**Submit** One annotated return calculation and a two-row results table.

**Notebooks in order**

- [00 · Start here — your first NSE portfolio](notebooks/00_start_here.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/00_start_here.ipynb)

### Class 2 · Choose a risk objective

**Lab task** Compare 01–03 on the same split. Mark one frontier point. Use 04–05 to relate the choice to investment horizon and drawdowns.

**Submit** One marked frontier chart and a comparison of two objectives.

**Notebooks in order**

- [01 · Maximum Sharpe Ratio](notebooks/01_1_maximum_sharpe_ratio.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/01_1_maximum_sharpe_ratio.ipynb)
- [02 · Minimum CVaR](notebooks/02_2_minimum_cvar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/02_2_minimum_cvar.ipynb)
- [03 · Efficient Frontier](notebooks/03_3_efficient_frontier.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/03_3_efficient_frontier.ipynb)
- [04 · Investment Horizon](notebooks/04_1_investment_horizon.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/04_1_investment_horizon.ipynb)
- [05 · Mean-Variance-CDaR Surface](notebooks/05_4_mean_variance_cdar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/05_4_mean_variance_cdar.ipynb)

### Class 3 · Build portfolios with rules and costs

**Lab task** Add a weight cap in 06 and change the cost assumption in 07. Use 09 for benchmark tracking and 10–12 to inspect solver and fallback behavior.

**Submit** A constraint check, after-cost comparison, test tracking RMSE, and a fallback example.

**Notebooks in order**

- [06 · Weight Constraints](notebooks/06_5_weight_constraints.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/06_5_weight_constraints.ipynb)
- [07 · Transaction Costs](notebooks/07_6_transaction_costs.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/07_6_transaction_costs.ipynb)
- [08 · Management Fees](notebooks/08_7_management_fees.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/08_7_management_fees.ipynb)
- [09 · Tracking Error](notebooks/09_10_tracking_error.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/09_10_tracking_error.ipynb)
- [10 · Cardinality Constraints](notebooks/10_15_mip_cardinality_constraints.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/10_15_mip_cardinality_constraints.ipynb)
- [11 · Threshold Constraints](notebooks/11_16_mip_threshold_constraints.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/11_16_mip_threshold_constraints.ipynb)
- [12 · Failure and Fallbacks](notebooks/12_17_failure_and_fallbacks.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/12_17_failure_and_fallbacks.ipynb)

### Class 4 · Diversify by risk and clusters

**Lab task** Compare inverse-volatility and risk-budget weights in 14–15. Change linkage in 17 or 18. Use 19–20 to explain how clusters affect the optimizer.

**Submit** Weight and risk-contribution charts plus two observations.

**Notebooks in order**

- [13 · Maximum Diversification](notebooks/13_1_maximum_diversification.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/13_1_maximum_diversification.ipynb)
- [14 · Risk Parity - Variance](notebooks/14_1_risk_parity_variance.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/14_1_risk_parity_variance.ipynb)
- [15 · Risk Budgeting - CVaR](notebooks/15_2_risk_budgeting_cvar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/15_2_risk_budgeting_cvar.ipynb)
- [16 · Risk Parity - Covariance shrinkage](notebooks/16_3_risk_parity_ledoit_wolf.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/16_3_risk_parity_ledoit_wolf.ipynb)
- [17 · Hierarchical Risk Parity - CVaR](notebooks/17_1_hrp_cvar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/17_1_hrp_cvar.ipynb)
- [18 · Hierarchical Equal Risk Contribution - CDaR](notebooks/18_2_herc_cdar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/18_2_herc_cdar.ipynb)
- [19 · Nested Clusters Optimization](notebooks/19_4_nco.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/19_4_nco.ipynb)
- [20 · Hierarchical Equal Risk Contribution with Graph Distance](notebooks/20_graph_distance.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/20_graph_distance.ipynb)

### Class 5 · Select assets and validate through time

**Lab task** Trace where the filters in 21–24 learn their inputs. Draw one fold with dates. Use 25–29 to compare two models across test paths.

**Submit** A split diagram, path summary, and one example of leakage avoided.

**Notebooks in order**

- [21 · Drop Highly Correlated Assets](notebooks/21_1_drop_correlated.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/21_1_drop_correlated.ipynb)
- [22 · Select Best Performers](notebooks/22_2_select_best_performers.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/22_2_select_best_performers.ipynb)
- [23 · Custom Pre-selection Using Volumes](notebooks/23_3_custom_pre_selection_volumes.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/23_3_custom_pre_selection_volumes.ipynb)
- [24 · Handling Incomplete Datasets: Inception, Expiry, and Default](notebooks/24_4_incomplete_dataset.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/24_4_incomplete_dataset.ipynb)
- [25 · Multiple Randomized Cross-Validation](notebooks/25_1_multiple_randomized_cv.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/25_1_multiple_randomized_cv.ipynb)
- [26 · HRP vs HERC](notebooks/26_3_hrp_vs_herc.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/26_3_hrp_vs_herc.ipynb)
- [27 · NCO - Combinatorial Purged CV](notebooks/27_5_nco_grid_search.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/27_5_nco_grid_search.ipynb)
- [28 · Schur Complementary Allocation](notebooks/28_6_schur.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/28_6_schur.ipynb)
- [29 · Stacking Optimization](notebooks/29_1_stacking.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/29_1_stacking.ipynb)

### Class 6 · Estimate returns and express views

**Lab task** Change one view in 34 and record two changed weights. Compare a stock view with an index-factor view in 36. Identify where uncertainty enters the models in 30–33.

**Submit** A before-and-after weight table and one clearly stated assumption.

**Notebooks in order**

- [30 · Empirical Prior](notebooks/30_11_empirical_prior.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/30_11_empirical_prior.ipynb)
- [31 · L1 and L2 Regularization](notebooks/31_8_regularization.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/31_8_regularization.ipynb)
- [32 · Uncertainty Set](notebooks/32_9_uncertainty_set.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/32_9_uncertainty_set.ipynb)
- [33 · Distributionally Robust CVaR](notebooks/33_1_distributionally_robust_cvar.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/33_1_distributionally_robust_cvar.ipynb)
- [34 · Black & Litterman](notebooks/34_12_black_and_litterman.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/34_12_black_and_litterman.ipynb)
- [35 · Time-Series Factor Model](notebooks/35_13_factor_model.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/35_13_factor_model.ipynb)
- [36 · Black & Litterman Factor Model](notebooks/36_14_black_litterman_factor_model.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/36_14_black_litterman_factor_model.ipynb)

### Class 7 · Read factor exposures and attribution

**Lab task** Choose a factor in 37, find its exposure and risk contribution in 38, and compare forecast and realized alpha effects in 39.

**Submit** An exposure table and a note on the use of simulated data.

**Notebooks in order**

- [37 · Characteristics Factor Model](notebooks/37_characteristics_factor_model.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/37_characteristics_factor_model.ipynb)
- [38 · Factor-Constrained Portfolio and Attribution](notebooks/38_factor_constrained_portfolio.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/38_factor_constrained_portfolio.ipynb)
- [39 · Alpha Research and Factor-Neutral Portfolio](notebooks/39_alpha_factor_neutral_portfolio.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/39_alpha_factor_neutral_portfolio.ipynb)

### Class 8 · Simulate and stress-test portfolios

**Lab task** Change one stress level in 41 or 42. Compare unconditional and stressed outcomes. Explain how 43–44 reweight scenarios.

**Submit** Overlaid loss distributions and a comparison of CVaR or worst realization.

**Notebooks in order**

- [40 · Bivariate Copulas](notebooks/40_1_bivariate_copulas.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/40_1_bivariate_copulas.ipynb)
- [41 · Vine Copula & Stress Test](notebooks/41_2_vine_copula.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/41_2_vine_copula.ipynb)
- [42 · Minimize CVaR on Stressed Factors](notebooks/42_3_min_cvar_stressed_factors.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/42_3_min_cvar_stressed_factors.ipynb)
- [43 · Entropy Pooling](notebooks/43_1_entropy_pooling.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/43_1_entropy_pooling.ipynb)
- [44 · Opinion Pooling](notebooks/44_2_opinion_pooling.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/44_2_opinion_pooling.ipynb)

### Class 9 · Route metadata and learn online

**Lab task** Trace the volatility proxy in 45. Change a half-life or rebalance frequency in 46–48. Identify how a listing mask in 49 changes available weights.

**Submit** One evaluation chart and a note about the proxy and simulated masks.

**Notebooks in order**

- [45 · Using Implied Volatility with Metadata Routing](notebooks/45_1_implied_volatility.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/45_1_implied_volatility.ipynb)
- [46 · Online Covariance Forecast Evaluation](notebooks/46_1_online_covariance_forecast_evaluation.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/46_1_online_covariance_forecast_evaluation.ipynb)
- [47 · Online Covariance Hyperparameter Tuning](notebooks/47_2_online_hyperparameter_tuning.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/47_2_online_hyperparameter_tuning.ipynb)
- [48 · Online Evaluation of Portfolio Optimization](notebooks/48_3_online_portfolio_optimization_evaluation.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/48_3_online_portfolio_optimization_evaluation.ipynb)
- [49 · Online Schur Allocation with a Changing Universe](notebooks/49_online_schur_changing_universe.ipynb) · [Colab](https://colab.research.google.com/github/prashant10021999/Portfolio_management/blob/main/notebooks/49_online_schur_changing_universe.ipynb)

## Capstone lab

Use the wider NSE basket to compare equal weight with two skfolio strategies. Define a chronological holdout, one turnover assumption, and a rule for missing data. Evaluate all three over the same dates. Submit a weight chart, a cumulative-return chart, and a table of annualized volatility, Sharpe ratio, and either CVaR or drawdown. Explain one assumption that could change the ranking and one source of bias.

## Data and reproducibility

- The 2011–2025 snapshot includes 20-stock and 46-stock NSE baskets, INR turnover, the NIFTY 50 price index, Indian factor proxy indices, and India VIX. See [data coverage and sources](data/README.md).
- The fixed baskets introduce survivorship and selection bias. The price-index benchmark and adjusted closes use different dividend conventions. Fees, market events, and investor views are illustrative where labeled.
- Lessons 37–39 use simulated point-in-time fundamentals on observed NSE dates. Lesson 45 passes a lagged realized-volatility and India VIX proxy through the implied-volatility API.
- The [execution audit](execution_audit.csv) covers 568 original code cells, six Python examples from the lesson text, and the saved figure counts. The [supplied source archive](source/auto_examples_jupyter.zip) preserves the upstream notebooks.
- See the [skfolio API reference](https://skfolio.org/api.html) for model signatures and the [Colab FAQ](https://research.google.com/colaboratory/faq.html) for hosted-runtime behavior.
