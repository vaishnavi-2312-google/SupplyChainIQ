# 10. Demand Variability and Seasonality Analysis

## 1. Objective

The objective of this analysis is to understand historical demand fluctuations, identify recurring weekly and monthly patterns, examine long-term sales trends, and evaluate the relationship between calendar events and daily sales.

## 2. Daily Sales Aggregation

| Metric | Result |
|---|---:|
| Total Days | 1,913 |
| Total Sales Units | 65,695,409 |
| Average Daily Sales | 34,341.56 |
| Minimum Daily Sales | 11 |
| Maximum Daily Sales | 57,218 |
| Observation Start | 2011-01-29 |
| Observation End | 2016-04-24 |

Daily sales were aggregated across all products and stores to create a time-series dataset containing one record per date.

## 3. Daily Demand Variability

| Metric | Result |
|---|---:|
| Mean | 34,341.56 |
| Median | 33,732 |
| Standard Deviation | 7,345.91 |
| Variance | 53,962,323.15 |
| Coefficient of Variation | 21.39% |
| Q1 | 29,654 |
| Q3 | 38,689 |
| IQR | 9,035 |

### Interpretation

- The mean and median are relatively close.
- Daily sales show variation around the overall average.
- The middle 50% of daily observations fall between 29,654 and 38,689 units.
- The coefficient of variation provides a descriptive measure of overall daily sales variability.

## 4. Day-of-Week Seasonality

| Day | Average Daily Sales |
|---|---:|
| Monday | 32,852.97 |
| Tuesday | 30,368.78 |
| Wednesday | 30,010.02 |
| Thursday | 30,205.01 |
| Friday | 34,225.99 |
| Saturday | 41,546.89 |
| Sunday | 41,130.02 |

### Business Insights

- Saturday records the highest average daily sales.
- Wednesday records the lowest average daily sales.
- Weekend sales are noticeably higher than weekday sales.
- Saturday's average daily sales are approximately 38.44% higher than Wednesday's.

This pattern can support further investigation of weekend replenishment and operational planning.

## 5. Monthly Seasonality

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

### Business Insights

- August records the highest average daily sales at 35,946.65 units.
- May records the lowest average daily sales at 32,503.85 units.
- July, August and September show relatively higher average daily sales.
- The difference between August and May average daily sales is approximately 10.59%.

These results represent combined month-of-year averages across the observation period.

## 6. Year-wise Sales Trend

| Year | Total Sales Units | Average Daily Sales | Days |
|---|---:|---:|---:|
| 2011 | 8,856,585 | 26,280.67 | 337 |
| 2012 | 12,061,837 | 32,955.84 | 366 |
| 2013 | 13,135,753 | 35,988.36 | 365 |
| 2014 | 13,089,776 | 35,862.40 | 365 |
| 2015 | 13,800,811 | 37,810.44 | 365 |
| 2016 | 4,750,647 | 41,309.97 | 115 |

### Business Insights

- Average daily sales increased from 2012 through 2015, with a small decline in 2014.
- 2015 recorded the highest average daily sales among the complete calendar years.
- 2011 and 2016 contain incomplete-year observations.
- The 2016 average should not be treated as a full-year performance result.

The historical data suggests an upward demand trend across the complete years, although trend and seasonal effects need to be separated for forecasting.

## 7. Moving Average Analysis

A 30-day rolling average was calculated to smooth short-term fluctuations.

| Metric | Result |
|---|---:|
| First Valid 30-Day Average | 26,443.27 |
| Average Moving Average | 34,331.47 |
| Minimum Moving Average | 22,981.53 |
| Maximum Moving Average | 42,888.20 |

### Interpretation

- The moving average smooths daily fluctuations.
- The overall graph shows an upward movement in the underlying sales level over the observation period.
- Several shorter-term increases and declines remain visible.
- The maximum moving average occurs toward the later observation period.

## 8. Calendar Event Validation

The lowest-sales dates were compared with the calendar dataset.

| Date | Event | Sales Units |
|---|---|---:|
| 2011-12-25 | Christmas | 13 |
| 2012-12-25 | Christmas | 11 |
| 2013-12-25 | Christmas | 20 |
| 2014-12-25 | Christmas | 20 |
| 2015-12-25 | Christmas | 14 |

All five Christmas dates had extremely low recorded sales.

The calendar event data confirmed Christmas as a National event on these dates.

## 9. Event vs Non-Event Sales Analysis

| Metric | Event Days | Non-Event Days |
|---|---:|---:|
| Number of Days | 154 | 1,759 |
| Total Sales Units | 5,028,893 | 60,666,516 |
| Average Daily Sales | 32,655.15 | 34,489.21 |
| Median Daily Sales | 33,779.50 | 33,714 |
| Standard Deviation | 9,300.91 | 7,133.70 |

### Key Findings

- Event-day average sales are approximately 5.32% lower than non-event-day average sales.
- Event days show higher standard deviation.
- The event-day median is slightly higher than the non-event-day median.
- Event days demonstrate greater variation in daily sales.

This is a descriptive comparison and does not establish a causal relationship between events and sales.

## 10. Event-wise Sales Analysis

| Event | Event Days | Average Daily Sales |
|---|---:|---:|
| Christmas | 5 | 15.60 |
| Thanksgiving | 5 | 21,130.00 |
| NewYear | 5 | 25,768.40 |
| Halloween | 5 | 30,059.40 |
| SuperBowl | 6 | 40,924.00 |
| LaborDay | 5 | 42,154.60 |

The event-wise analysis indicates that sales behaviour varies considerably across different calendar events.

Christmas has the lowest recorded average daily sales, while LaborDay has the highest average among the listed events.

## 11. Key Business Insights

1. Daily sales exhibit measurable variability, with a coefficient of variation of 21.39%.
2. Saturday and Sunday have higher average sales than weekdays.
3. Wednesday records the lowest average daily sales.
4. August has the highest average daily sales among calendar months.
5. May has the lowest average daily sales among calendar months.
6. Average daily sales generally increased across complete years from 2012 to 2015.
7. The 30-day moving average reveals an overall upward historical sales pattern.
8. Christmas consistently appears among the lowest-sales dates in the available observation period.
9. Event days have approximately 5.32% lower average sales than non-event days.
10. Different events exhibit different sales patterns and variability.

## 12. Limitations

- Sales represent units, not revenue or profit.
- Daily totals combine all products and stores, potentially hiding product-level and store-level patterns.
- Month-of-year averages combine multiple years and may hide year-specific differences.
- Incomplete years must be treated carefully.
- Calendar event associations do not prove causation.
- Event-wise averages are based on a small number of event observations.
- No actual inventory or stockout information is available.
- The moving average is a descriptive smoothing method, not a forecasting model.

## 13. Conclusion

Demand variability and seasonality analysis reveals meaningful weekly, monthly, yearly and event-related sales patterns.

The results indicate higher weekend sales, differences across calendar months, an upward historical sales trend and substantial variation in event-day demand.

These findings establish an analytical foundation for product-store-level forecasting and inventory simulation.

**Next Stage:** Price Analysis and Calendar Feature Impact Analysis.