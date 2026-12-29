# 13. Demand Forecasting

## 1. Overview

This phase focuses on developing and evaluating daily demand forecasting models for selected retail products using the M5 sales dataset.

The objective is to estimate product-level demand for the next 28 days and evaluate how these forecasts can support future inventory planning and replenishment decisions.

The forecasting process includes:
- Forecasting problem definition
- Representative product selection
- Product-store demand profiling
- Intermittent demand analysis
- Baseline forecasting models
- Croston's SBA forecasting
- Rolling time-series validation
- Pooled validation metrics
- Final 28-day forecast generation
- Forecast validation

## 2. Forecasting Problem Definition

**Business Question:**

How can a retailer forecast daily product demand for the next 28 days to support better inventory planning and replenishment decisions?

| Parameter | Definition |
|---|---|
| Dataset | M5 Retail Sales |
| Target variable | Daily sales units |
| Forecast granularity | Product × Store |
| Forecast frequency | Daily |
| Forecast horizon | 28 days |
| Evaluation metrics | MAE, RMSE, WAPE |
| Validation method | Time-based rolling validation |

The forecasting target represents daily sales units, not revenue or profit.

## 3. Representative Product Selection

Three representative products were selected from the previously established demand groups.

The groups were based on product-level cumulative sales across all stores using percentile thresholds.

| Demand Class | Selected Product | Total Sales Units |
|---|---|---:|
| High Demand | FOODS_3_087 | 38,413 |
| Medium Demand | HOUSEHOLD_1_230 | 9,526 |
| Low Demand | HOUSEHOLD_2_099 | 2,553 |

These totals represent sales across all stores, not only the selected forecasting store.

**Selected Store:** CA_1

The three product-store combinations were extracted at daily granularity.

- Records per product-store series: 1,913
- Total extracted records: 5,739
- Start date: 2011-01-29
- End date: 2016-04-24

These products are representative samples for model experimentation, not the complete forecasting population.

## 4. Demand Profile Analysis

The historical demand profiles revealed substantial differences in sales frequency and volume.

| Product | Total Sales | Average Daily Sales | Maximum Daily Sales | Zero-Sales Days | Zero-Sales % |
|---|---:|---:|---:|---:|---:|
| FOODS_3_087 | 5,741 | 3.00 | 18 | 922 | 48.20% |
| HOUSEHOLD_1_230 | 965 | 0.50 | 9 | 1,262 | 65.97% |
| HOUSEHOLD_2_099 | 321 | 0.17 | 3 | 1,630 | 85.21% |

### Key Observations

1. FOODS_3_087 has the highest demand volume and sales frequency.
2. HOUSEHOLD_1_230 has moderate demand with frequent zero-sales days.
3. HOUSEHOLD_2_099 has highly intermittent and low-volume demand.
4. A single forecasting method may not perform equally well for every product.

## 5. Intermittent Demand Analysis

Intermittent demand was examined using:

- Average Demand Interval (ADI)
- Average Positive Demand
- Standard Deviation of Positive Demand
- Squared Coefficient of Variation (CV²)

| Product | ADI | Average Positive Demand | CV² | Classification |
|---|---:|---:|---:|---|
| FOODS_3_087 | 1.930 | 5.793 | 0.277 | Intermittent |
| HOUSEHOLD_1_230 | 2.939 | 1.482 | 0.398 | Intermittent |
| HOUSEHOLD_2_099 | 6.760 | 1.134 | 0.107 | Intermittent |

Classification used the standard ADI threshold of 1.32 and CV² threshold of 0.49.

All three selected product-store series were classified as intermittent demand under these thresholds.

## 6. Baseline Forecasting Models

Two baseline models were implemented.

### 6.1 Naive Forecast

The Naive model repeats the last observed training-period sales value for every day in the forecast horizon.

### 6.2 Seasonal Naive Forecast

The Seasonal Naive model repeats the previous seven days of observed sales to generate forecasts for subsequent weeks.

These models provide benchmark performance for evaluating more specialized forecasting methods.

## 7. Croston's SBA Forecasting

Croston's method is designed for intermittent demand patterns.

It separately estimates:
- Average demand size during non-zero demand periods.
- Average interval between non-zero demand occurrences.

The Syntetos-Boylan Approximation (SBA) applies a bias correction to the original Croston method.

Implementation settings:

| Parameter | Value |
|---|---:|
| Method | Croston SBA |
| Alpha | 0.1 |
| Forecast Horizon | 28 days |
| Bias Correction | Applied |

The method produces a constant expected daily demand estimate over the forecast horizon.

## 8. Initial Holdout Evaluation

A 28-day holdout period was used for initial model evaluation.

- Training observations: 1,885 days
- Test observations: 28 days
- Test period: 2016-03-28 to 2016-04-24

Initial results demonstrated that model performance varied across products.

For FOODS_3_087, Croston SBA performed better than the Naive and Seasonal Naive benchmarks.

For the two lower-volume products, the Naive model initially performed better under MAE.

These initial results were treated as provisional and further evaluated using rolling validation.

## 9. Rolling Time-Series Validation

Four expanding-window validation folds were implemented.

Each validation fold used:
- A training period containing all observations before the test window.
- A 28-day test window.
- An expanding training history for subsequent folds.

| Window | Validation Start | Validation End |
|---|---|---|
| 1 | 2016-01-04 | 2016-01-31 |
| 2 | 2016-02-01 | 2016-02-28 |
| 3 | 2016-02-29 | 2016-03-27 |
| 4 | 2016-03-28 | 2016-04-24 |

The validation experiment generated 36 model evaluation records:

3 products × 3 models × 4 windows.

### Rolling Validation Summary

| Product | Model | Average MAE | Average RMSE | Average WAPE | Lowest-MAE Windows |
|---|---|---:|---:|---:|---:|
| FOODS_3_087 | Croston SBA | 2.129 | 2.781 | 46.267% | 3 |
| FOODS_3_087 | Seasonal Naive | 2.580 | 3.515 | 57.068% | 1 |
| FOODS_3_087 | Naive | 4.670 | 5.289 | 104.389% | 0 |
| HOUSEHOLD_1_230 | Naive | 0.330 | 0.621 | 118.182% | 3 |
| HOUSEHOLD_1_230 | Seasonal Naive | 0.402 | 0.697 | 194.444% | 1 |
| HOUSEHOLD_1_230 | Croston SBA | 0.431 | 0.544 | 202.303% | 0 |
| HOUSEHOLD_2_099 | Croston SBA | 0.329 | 0.498 | 188.297% | 2 |
| HOUSEHOLD_2_099 | Seasonal Naive | 0.429 | 0.742 | 292.857% | 0 |
| HOUSEHOLD_2_099 | Naive | 0.750 | 0.913 | 314.286% | 2 |

Note: Average WAPE is the arithmetic mean of individual window WAPE values. It is not the same as pooled WAPE.

## 10. Pooled Rolling Validation

Pooled metrics were calculated by combining absolute errors, squared errors and actual demand across all four validation windows.

This provides an aggregate evaluation across the complete validation period.

### Pooled Validation Results

| Product | Model | Pooled MAE | Pooled RMSE | Pooled WAPE | MAE Wins Including Ties |
|---|---|---:|---:|---:|---:|
| FOODS_3_087 | Naive | 4.670 | 5.793 | 100.384% | 0 |
| FOODS_3_087 | Seasonal Naive | 2.580 | 3.599 | 55.470% | 1 |
| FOODS_3_087 | Croston SBA | 2.129 | 2.782 | 45.776% | 3 |
| HOUSEHOLD_1_230 | Naive | 0.330 | 0.648 | 127.586% | 3 |
| HOUSEHOLD_1_230 | Seasonal Naive | 0.402 | 0.701 | 155.172% | 1 |
| HOUSEHOLD_1_230 | Croston SBA | 0.431 | 0.553 | 166.612% | 0 |
| HOUSEHOLD_2_099 | Naive | 0.750 | 1.086 | 350.000% | 2 |
| HOUSEHOLD_2_099 | Seasonal Naive | 0.429 | 0.756 | 200.000% | 1 |
| HOUSEHOLD_2_099 | Croston SBA | 0.329 | 0.513 | 153.713% | 2 |

### Selected Models

The selected model for each product was based primarily on the lowest pooled MAE.

| Product | Selected Model | Pooled MAE | Pooled RMSE | Pooled WAPE |
|---|---|---:|---:|---:|
| FOODS_3_087 | Croston SBA | 2.129 | 2.782 | 45.776% |
| HOUSEHOLD_1_230 | Naive | 0.330 | 0.648 | 127.586% |
| HOUSEHOLD_2_099 | Croston SBA | 0.329 | 0.513 | 153.713% |

The selected models are provisional and apply only to the three evaluated product-store series.

## 11. Final 28-Day Forecast

The selected models were refitted using the complete available historical series through 2016-04-24.

Forecast horizon: 28 days.

Forecast period: 2016-04-25 to 2016-05-22.

Store: CA_1.

### Forecast Summary

| Product | Selected Model | Forecast Days | Total Forecast Sales | Average Daily Forecast |
|---|---|---:|---:|---:|
| FOODS_3_087 | Croston SBA | 28 | 99.5988 | 3.5571 |
| HOUSEHOLD_1_230 | Naive | 28 | 0.0000 | 0.0000 |
| HOUSEHOLD_2_099 | Croston SBA | 28 | 5.9135 | 0.2112 |

### Business Interpretation

- FOODS_3_087 has the highest expected demand among the three selected products.
- HOUSEHOLD_1_230 receives a zero forecast because its final training observation was zero under the selected Naive method.
- HOUSEHOLD_2_099 has low expected daily demand, consistent with its intermittent historical sales pattern.
- Croston SBA produces constant daily expected demand estimates for these series.

Fractional forecasts represent expected demand rather than guaranteed physical unit sales. Inventory planning may require an appropriate rounding policy.

## 12. Forecast Validation

The generated forecast dataset passed the following checks.

| Validation Check | Result |
|---|---|
| Total forecast records | 84 |
| Number of products | 3 |
| Forecast records per product | 28 |
| First forecast date | 2016-04-25 |
| Last forecast date | 2016-05-22 |
| Duplicate product-store-date records | 0 |
| Negative forecast values | 0 |
| Missing forecast values | 0 |
| Forecast summary reconciliation | Passed |

The detailed forecast totals matched the forecast summary totals exactly.

| Product | Detailed Forecast Total | Summary Total | Difference |
|---|---:|---:|---:|
| FOODS_3_087 | 99.5988 | 99.5988 | 0.0000 |
| HOUSEHOLD_1_230 | 0.0000 | 0.0000 | 0.0000 |
| HOUSEHOLD_2_099 | 5.9135 | 5.9135 | 0.0000 |

All totals matched successfully.

## 13. Limitations

1. Forecast experiments currently cover three representative products at one store, CA_1.
2. Four rolling validation windows provide a limited robustness assessment and cover only January-April 2016.
3. The selected models should not be considered universally optimal for all products and stores.
4. WAPE can become very high for low-volume intermittent demand because the actual demand denominator is small.
5. The Naive model can generate zero forecasts when the last observed demand is zero.
6. Croston SBA generates a constant forecast rate and does not explicitly model day-of-week or event-related effects.
7. M5 sales data does not contain actual inventory levels, stockout events, replenishment quantities or holding costs.
8. Future inventory outcomes must therefore be evaluated through clearly labelled simulation assumptions, not presented as actual historical inventory performance.
9. The forecast period is a historical backtest period, not a live forecast for the current date.

## 14. Conclusion

The demand forecasting phase established a reproducible forecasting workflow using three representative product-store series.

Three forecasting approaches were evaluated:
- Naive
- Seasonal Naive
- Croston SBA

Rolling validation and pooled metrics were used to select a model for each representative product.

Croston SBA performed best for the selected high-demand and low-demand products, while Naive achieved the lowest pooled MAE for the selected medium-demand product.

The resulting 28-day forecasts passed structural and numerical validation.

These forecasts provide an experimental demand input for the next phase: inventory simulation, safety stock estimation and replenishment policy comparison.

---

**Phase Status:** Completed for representative product experiments.

**Next Phase:** Inventory Simulation and Replenishment Policy Analysis.

**Project:** SupplyChainIQ