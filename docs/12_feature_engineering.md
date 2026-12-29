# 12. Feature Engineering for Demand Forecasting

## 1. Objective

The objective of feature engineering is to transform historical sales, calendar, event, and pricing information into meaningful predictive variables that can support retail demand forecasting.

Feature engineering was initially implemented and validated on one selected product-store time series before designing a scalable pipeline for the complete dataset.

## 2. Selected Product-Store Series

| Attribute | Value |
|---|---|
| Product ID | HOBBIES_1_001 |
| Store ID | CA_1 |
| Total records | 1,913 |
| Start date | 2011-01-29 |
| End date | 2016-04-24 |
| Total sales | 600 units |

The selected series contains 1,913 consecutive daily observations.

## 3. Date Features

The following date-based features were prepared:

- `year`
- `month`
- `day`
- `day_of_week`
- `week_of_year`
- `is_weekend`

These variables represent calendar patterns that may influence customer demand.

## 4. Lag Features

Lag features capture historical sales observations.

| Feature | Description |
|---|---|
| lag_7 | Sales from 7 days earlier |
| lag_14 | Sales from 14 days earlier |
| lag_28 | Sales from 28 days earlier |

Lag features were calculated using pandas `shift()`.

## 5. Rolling Features

Rolling averages capture recent demand trends.

| Feature | Description |
|---|---|
| rolling_mean_7 | Average sales over the previous 7 days |
| rolling_mean_28 | Average sales over the previous 28 days |

The rolling calculations use `shift(1)` before applying the rolling window to prevent current-day sales from entering the feature calculation.

This helps prevent target leakage.

## 6. Calendar Feature Integration

Calendar information was merged with the selected daily sales series.

The following features were included:

- `wm_yr_wk`
- `weekday`
- `event_name_1`
- `event_type_1`
- `event_name_2`
- `event_type_2`
- `snap_CA`
- `snap_TX`
- `snap_WI`
- `is_event`

The calendar merge produced 1,913 records with zero missing calendar dates.

All six validated calendar fields (`weekday`, `wm_yr_wk`, `snap_CA`, `snap_TX`, `snap_WI`, and `is_event`) had zero missing values.

## 7. Price Feature Integration

Weekly selling prices were extracted from `sell_prices.csv` using chunk-based processing.

Selected product: `HOBBIES_1_001`

Selected store: `CA_1`

The weekly price records were merged with daily sales using `wm_yr_wk`.

### Price Merge Results

| Metric | Result |
|---|---:|
| Daily sales records | 1,913 |
| Available price records | 1,017 |
| Missing price records | 896 |
| Price availability | 53.16% |
| Missing percentage | 46.84% |
| Average price | $8.28 |
| Median price | $8.26 |
| Minimum price | $8.26 |
| Maximum price | $9.58 |

### Missing Price Investigation

- First available price date: 2013-07-13
- Last available price date: 2016-04-24
- Total sales during the missing-price period: 0 units

The missing prices were not replaced with zero or artificially estimated values.

The findings indicate that price records are unavailable for this product-store combination before 2013-07-13. The absence of price records does not independently establish the product's launch date.

## 8. Final Feature Dataset

The final sample feature dataset contains:

- 1,913 rows
- 21 columns

Feature groups include:

1. Product and store identifiers
2. Daily sales target
3. Date information
4. Lag features
5. Rolling statistical features
6. Calendar and event features
7. SNAP indicators
8. Weekly selling price

## 9. Final Validation Results

| Validation | Result |
|---|---:|
| Total records | 1,913 |
| Total columns | 21 |
| Duplicate dates | 0 |
| Chronological sorting | True |
| Negative sales | 0 |
| Total sales | 600 |
| Missing lag_7 | 7 |
| Missing lag_14 | 14 |
| Missing lag_28 | 28 |
| Missing rolling_mean_7 | 7 |
| Missing rolling_mean_28 | 28 |
| Missing calendar dates | 0 |
| Missing validated calendar features | 0 |
| Missing prices | 896 |

The missing lag and rolling values are expected because historical observations are unavailable at the beginning of the series.

Missing price values are also retained because the corresponding historical price records are unavailable.

## 10. Important Technical Considerations

- Lag and rolling features were validated on one product-store series.
- Rolling calculations use only previous observations.
- Price information is aligned through the weekly key `wm_yr_wk`.
- Calendar features are aligned through the daily date.
- Missing prices must not be interpreted as zero prices.
- The sample series is not representative of all products.
- A scalable pipeline is still required for all 30,490 product-store combinations.
- Forecasting validation must use chronological splits rather than random train-test splitting.

## 11. Limitations

This phase validates the feature engineering logic on a single product-store time series.

It does not yet establish that the same pipeline has been executed successfully across all 30,490 series.

The complete forecasting pipeline must handle:

- Large-scale feature generation
- Missing price observations
- Initial lag and rolling windows
- Product-store level time series
- Time-based validation
- Forecast horizon alignment

## 12. Conclusion

Feature engineering was successfully implemented and validated on the selected M5 product-store series.

Historical sales, lag values, rolling averages, calendar information, event indicators, SNAP variables, and weekly selling prices were integrated into a structured dataset.

The next phase will focus on demand forecasting, baseline model development, time-based model evaluation, and machine learning approaches.

**Status: Sample Feature Engineering Completed. Full-Dataset Feature Pipeline Pending.**