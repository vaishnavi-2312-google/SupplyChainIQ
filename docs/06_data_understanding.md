# SupplyChainIQ – Data Understanding

## 1. Sales Data – sales_train_validation.csv

### Purpose
This dataset contains historical daily product sales
for multiple stores.

### Important Columns
- id: Unique product-store identifier.
- item_id: Product identifier.
- dept_id: Department identifier.
- cat_id: Product category.
- store_id: Store identifier.
- state_id: State identifier.
- d_1, d_2, d_3 ...: Daily sales quantities.

### Business Use
- Analyze product demand.
- Identify top-selling products.
- Understand sales trends.
- Study demand patterns across stores.

## 2. Calendar Data – calendar.csv

### Purpose
Provides date-related information for sales records.

### Important Columns
- date: Actual calendar date.
- wm_yr_wk: Week identifier.
- weekday: Day of the week.
- wday: Weekday number.
- month: Month number.
- year: Year.
- event_name_1: First event name.
- event_type_1: First event type.
- snap_CA, snap_TX, snap_WI: SNAP indicators.

### Business Use
- Analyze seasonal demand.
- Identify holiday effects.
- Understand weekday and monthly patterns.

## 3. Pricing Data – sell_prices.csv

### Purpose
Contains weekly product selling prices for different stores.

### Important Columns
- store_id: Store identifier.
- item_id: Product identifier.
- wm_yr_wk: Week identifier.
- sell_price: Selling price of the product.

### Business Use
- Analyze price variations.
- Study price and demand relationships.
- Understand pricing patterns.

## 4. Data Limitations

- Historical sales do not directly represent actual inventory.
- Actual stock levels are unavailable.
- Inventory performance will be simulated.
- The datasets must be joined using appropriate keys.

## 5. Initial Understanding

The M5 dataset provides sales, calendar and pricing
information required for retail demand forecasting.

It will be used as the primary dataset for SupplyChainIQ.

## 6. Sales Dataset Quality Assessment

### Dataset Dimensions
- Total Records: 30,490
- Total Columns: 1,919
- Daily Sales Columns: 1,913
- Metadata Columns: 6

### Quality Check Results
- Total Sales Observations: 58,327,370
- Missing Values: 0
- Negative Sales Values: 0
- Zero Sales Values: 39,777,094
- Zero Sales Percentage: Approximately 68.2%

### Initial Findings
The sales dataset contains no missing or negative
values in the daily sales columns.

A significant proportion of observations have zero
sales. These values will be retained because zero
sales are valid observations.

Zero sales do not necessarily indicate stockouts
or product unavailability.

### Data Quality Decision
No missing-value imputation is required for the
daily sales columns based on this initial check.

Further validation will be performed during
the data cleaning phase.


## 7. Calendar Dataset Quality Assessment

### Dataset Dimensions
- Total Records: 1,969
- Total Columns: 14
- Unique Dates: 1,969
- Duplicate Dates: 0

### Date Coverage
- Start Date: 2011-01-29
- End Date: 2016-06-19
- Total Calendar Days: 1,969

### Missing Value Analysis

| Column | Missing Values |
|---|---:|
| date | 0 |
| wm_yr_wk | 0 |
| weekday | 0 |
| wday | 0 |
| month | 0 |
| year | 0 |
| d | 0 |
| event_name_1 | 1,807 |
| event_type_1 | 1,807 |
| event_name_2 | 1,964 |
| event_type_2 | 1,964 |
| snap_CA | 0 |
| snap_TX | 0 |
| snap_WI | 0 |

### Initial Findings

1. The calendar dataset contains 1,969 unique dates.
2. No duplicate dates were identified.
3. The dataset covers the period from January 29, 2011, to June 19, 2016.
4. Core calendar attributes and SNAP indicators contain no missing values.
5. Event-related columns contain missing values because not every date has an associated event.

### Data Quality Decisions

- Retain all calendar records.
- Do not remove rows containing missing event information.
- Missing event values will be handled appropriately during data preprocessing.
- No date imputation is required based on the initial quality assessment.

### Conclusion

The calendar dataset provides consistent daily date information without duplicate dates or missing core calendar attributes.

It can be used to enrich the sales dataset with weekday, month, year, event, and SNAP-related information during the data preparation phase.



## 8. Sell Prices Dataset Quality Assessment

### Dataset Dimensions
- Total Records: 6,841,121
- Total Columns: 4
- Unique Products: 3,049
- Unique Weeks: 282

### Dataset Columns
- store_id: Store identifier
- item_id: Product identifier
- wm_yr_wk: Week identifier
- sell_price: Selling price of the product

### Missing Value Analysis
- store_id: 0
- item_id: 0
- wm_yr_wk: 0
- sell_price: 0

### Duplicate Analysis
- Duplicate Records: 0
- Duplicate Product-Store-Week Combinations: 0

### Price Statistics

| Metric | Value |
|---|---:|
| Count | 6,841,121 |
| Mean | $4.41 |
| Standard Deviation | $3.41 |
| Minimum | $0.01 |
| 25th Percentile | $2.18 |
| Median | $3.47 |
| 75th Percentile | $5.84 |
| Maximum | $107.32 |

### Initial Findings

1. The dataset contains more than 6.8 million price records.
2. No missing values were identified.
3. No duplicate records were found.
4. Every store-product-week combination is unique.
5. The average selling price is approximately $4.41.
6. The price distribution shows variation across products.

### Data Quality Decisions

- Retain all records during initial inspection.
- No missing-value imputation is required.
- No duplicate removal is required.
- Investigate extreme price values during further exploratory analysis.
- Preserve valid low-price observations.

### Conclusion

The sell prices dataset has consistent product-store-week records and complete price information.

It can be used to enrich sales data for pricing analysis, demand exploration, and business insights.



## 9. Sales and Calendar Date Mapping Validation

### Validation Summary

| Metric | Result |
|---|---:|
| Daily Sales Columns | 1,913 |
| Calendar Day Records | 1,969 |
| Missing Calendar Mappings | 0 |
| Extra Calendar Days | 56 |

### Sales Data Coverage
- Start Date: 2011-01-29
- End Date: 2016-04-24
- Total Daily Sales Observations: 1,913 days

### Additional Calendar Coverage
- First Extra Date: 2016-04-25
- Last Extra Date: 2016-06-19
- Additional Calendar Days: 56

### Initial Findings

1. All 1,913 daily sales identifiers have corresponding calendar records.
2. No missing calendar mappings were identified.
3. The calendar dataset contains 56 additional days beyond the sales validation period.
4. These additional days cover April 25, 2016, to June 19, 2016.
5. The additional dates provide calendar information that may support future forecasting feature preparation.

### Data Preparation Decisions

- Preserve all 1,969 calendar records.
- Retain the complete sales-to-calendar mapping.
- Do not create actual sales values for the 56 additional days.
- Treat these dates as calendar-only future dates when preparing forecasting data.

### Conclusion

The sales and calendar datasets have a complete mapping for all available daily sales observations.

The additional 56 calendar days are valid future calendar records and will be preserved for forecasting-related feature preparation.
