# 07. Data Transformation and Validation

## 1. Objective

The objective of this phase was to transform the M5 sales dataset from wide format into long format while maintaining data integrity, accurate date mapping, and reliable processing.

## 2. Source Dataset

- Dataset: M5 Forecasting – Accuracy
- Source file: `sales_train_validation.csv`
- Original dimensions: 30,490 rows × 1,919 columns
- Product-store combinations: 30,490
- Daily sales columns: 1,913

## 3. Transformation Method

The original dataset stored daily sales in separate columns (`d_1` to `d_1913`).

The dataset was transformed into long format using Pandas `melt()` with chunk-based processing.

### Output Structure

The transformed dataset contains 10 columns:

1. id
2. item_id
3. dept_id
4. cat_id
5. store_id
6. state_id
7. d
8. sales
9. date
10. wm_yr_wk

## 4. Processing Strategy

- Chunk size: 100 source rows
- Total chunks: 305
- Output format: Compressed CSV (GZIP)
- Output file: `data/processed/sales_daily_long.csv.gz`
- Checkpoint-based recovery implemented.
- Temporary files and atomic file replacement used to protect completed chunks.

## 5. Transformation Results

| Metric | Result |
|---|---:|
| Expected records | 58,327,370 |
| Actual records | 58,327,370 |
| Total columns | 10 |
| Compressed output size | 234.73 MB |
| Missing values | 0 |
| Negative sales | 0 |
| Minimum sales | 0 |
| Maximum sales | 763 |

## 6. Date Coverage Validation

| Metric | Result |
|---|---|
| Unique day IDs | 1,913 |
| Unique dates | 1,913 |
| First date | 2011-01-29 |
| Last date | 2016-04-24 |
| Date mapping | Passed |

## 7. Sales Data Quality Observations

- Zero-sales records: 39,777,094
- Negative-sales records: 0
- Maximum daily sales: 763 units.
- No missing values were detected.

Zero sales are retained because they are valid observations. They do not independently establish that a stockout occurred.

## 8. Important Dataset Limitation

The calendar dataset extends beyond the sales dataset through 2016-06-19. However, actual sales observations end on 2016-04-24.

No sales values were invented for the additional calendar dates.

## 9. Final Status

**Status: COMPLETED – VALIDATION PASSED**

The M5 sales dataset has been successfully transformed into long format and passed row-count, schema, missing-value, sales-value, and date-coverage validation.

The processed dataset is ready for the next analytical preparation phase.