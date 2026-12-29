# 11. Price Analysis & Calendar Feature Impact

## 11.1 Objective

The objective of this phase was to understand weekly product-store selling prices, identify price changes, evaluate price stability, and examine calendar-related demand patterns.

The analysis uses the M5 `sell_prices.csv` and `calendar.csv` datasets along with the prepared daily sales data.

## 11.2 Price Dataset Overview

| Metric | Result |
|---|---:|
| Total records | 6,841,121 |
| Columns | 4 |
| Unique stores | 10 |
| Unique products | 3,049 |
| Unique weeks | 282 |
| Missing values | 0 |
| Duplicate rows | 0 |

Dataset columns:
- `store_id`
- `item_id`
- `wm_yr_wk`
- `sell_price`

Prices are recorded weekly for individual product-store combinations.

## 11.3 Price Distribution Analysis

| Metric | Price (USD) |
|---|---:|
| Minimum | 0.01 |
| Average | 4.41 |
| Median | 3.47 |
| 25th percentile | 2.18 |
| 75th percentile | 5.84 |
| 90th percentile | 8.64 |
| 95th percentile | 10.98 |
| 99th percentile | 17.92 |
| Maximum | 107.32 |

### Price Range Distribution

| Price Range | Records |
|---|---:|
| $0–1 | 634,504 |
| $1–5 | 4,235,738 |
| $5–10 | 1,573,084 |
| $10–20 | 372,879 |
| $20–50 | 24,899 |
| $50–110 | 17 |

### Findings

- Most weekly price observations fall between $1 and $5.
- The median price is lower than the mean price.
- Only 17 observations have prices above $50.
- The distribution shows a longer upper-price tail.

## 11.4 Price Change Analysis

Price observations were sorted by store, product and week. Each observation was compared with the previous available weekly observation for the same product-store combination.

| Price Behaviour | Records |
|---|---:|
| No change | 6,731,816 |
| Price increased | 45,212 |
| Price decreased | 33,603 |
| No previous price | 30,490 |

### Actual Price Changes

| Metric | Result |
|---|---:|
| Total price changes | 78,815 |
| Price increases | 45,212 |
| Price decreases | 33,603 |
| Average increase | $0.56 |
| Average decrease | -$0.68 |
| Maximum increase | $94.86 |
| Maximum decrease | -$94.86 |

The first weekly observation for each product-store combination has no previous price and is excluded from actual change counts.

## 11.5 Product-Store Price Stability

A total of 30,490 product-store combinations were evaluated.

| Price Status | Combinations | Share |
|---|---:|---:|
| Changed | 22,243 | 72.95% |
| Stable | 8,247 | 27.05% |

### Price Observation Statistics

| Metric | Mean | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Available weeks | 224.37 | 260 | 19 | 282 |
| Unique price levels | 2.77 | 2 | 1 | 21 |

The most variable combinations included products such as `FOODS_1_095` and `FOODS_1_129`, with up to 20 distinct price-level transitions estimated using unique price levels.

**Important distinction:** Unique price levels minus one is not the same as the actual number of sequential price changes. Actual changes were calculated separately by comparing consecutive observations.

## 11.6 Calendar Feature Impact Analysis

Calendar features were evaluated using aggregate daily sales.

### Day-of-Week Analysis

| Day | Average Daily Sales |
|---|---:|
| Monday | 32,852.97 |
| Tuesday | 30,368.78 |
| Wednesday | 30,010.02 |
| Thursday | 30,205.01 |
| Friday | 34,225.99 |
| Saturday | 41,546.89 |
| Sunday | 41,130.02 |

Saturday had the highest average daily sales, while Wednesday had the lowest.

Saturday's average was approximately 38.44% higher than Wednesday's.

### Monthly Analysis

| Month | Average Daily Sales |
|---|---:|
| January | 33,832.35 |
| February | 34,644.64 |
| March | 34,339.84 |
| April | 34,258.68 |
| May | 32,503.85 |
| June | 35,001.41 |
| July | 35,122.42 |
| August | 35,946.65 |
| September | 35,479.26 |
| October | 34,713.48 |
| November | 33,290.83 |
| December | 32,980.46 |

August recorded the highest average daily sales, while May recorded the lowest.

These figures represent combined month-of-year averages across the available dataset period.

### Year-wise Analysis

| Year | Average Daily Sales | Days |
|---|---:|---:|
| 2011 | 26,280.67 | 337 |
| 2012 | 32,955.84 | 366 |
| 2013 | 35,988.36 | 365 |
| 2014 | 35,862.40 | 365 |
| 2015 | 37,810.44 | 365 |
| 2016 | 41,309.97 | 115 |

2011 and 2016 are partial years. Among complete calendar years, 2015 recorded the highest average daily sales.

### Event vs Non-Event Analysis

| Metric | Non-Event Days | Event Days |
|---|---:|---:|
| Number of days | 1,759 | 154 |
| Total sales | 60,666,516 | 5,028,893 |
| Average daily sales | 34,489.21 | 32,655.15 |
| Median daily sales | 33,714 | 33,779.50 |
| Standard deviation | 7,133.70 | 9,300.91 |

Average daily sales on event days were approximately 5.32% lower than on non-event days.

This is a descriptive comparison and does not establish that events caused lower sales.

### Event-wise Observations

Selected event results:

| Event | Average Daily Sales | Event Days |
|---|---:|---:|
| Christmas | 15.60 | 5 |
| Thanksgiving | 21,130.00 | 5 |
| New Year | 25,768.40 | 5 |
| Halloween | 30,059.40 | 5 |
| Super Bowl | 40,924.00 | 6 |
| Labor Day | 42,154.60 | 5 |

Event-wise averages are based on only five or six observations per event across the available period. They should be interpreted cautiously.

## 11.7 Key Business Insights

1. Most weekly price observations remain unchanged, although 72.95% of product-store combinations experienced at least one price-level change.
2. Price increases were more frequent than decreases.
3. Retail prices vary considerably across products and stores.
4. Saturday and Sunday show substantially higher aggregate demand than weekdays.
5. August has the highest average daily sales among months.
6. Demand patterns vary across calendar events.
7. Calendar variables may be useful features for demand forecasting models.

## 11.8 Limitations

- The price dataset contains weekly prices, not daily prices.
- Price changes do not automatically imply changes in customer demand.
- Aggregate daily sales can hide product-store-level demand behaviour.
- Event comparisons are descriptive and do not establish causality.
- Partial years must not be compared directly with complete years.
- Sales units are not revenue or profit.
- The M5 dataset does not contain actual inventory or stockout records.

## 11.9 Conclusion

Price analysis identified weekly pricing patterns, price stability, and actual price changes across product-store combinations.

Calendar analysis revealed meaningful differences in demand across weekdays, months, years, and event periods.

These findings provide useful groundwork for future forecasting models that incorporate price and calendar features. Further product-store-level analysis will be needed before drawing conclusions about price sensitivity or inventory decisions.