# 09. Sales Behaviour Profiling

## 1. Objective

The objective of sales behaviour profiling is to understand historical product demand patterns across categories, departments, stores, states and individual products.

This analysis helps identify:
- High- and low-demand product groups.
- Sales contribution across business segments.
- Demand concentration among products.
- Differences in sales performance across stores and states.
- Areas requiring deeper time-series analysis and forecasting.

## 2. Dataset Overview

| Metric | Value |
|---|---:|
| Total sales records | 58,327,370 |
| Total sales units | 65,695,409 |
| Unique products | 3,049 |
| Unique product-store combinations | 30,490 |
| Unique stores | 10 |
| Unique states | 3 |
| Categories | 3 |
| Departments | 7 |
| Observation start date | 2011-01-29 |
| Observation end date | 2016-04-24 |

**Important:** Total sales records represent product-store-day observations, whereas total sales units represent the cumulative quantity sold.

## 3. Overall Sales Behaviour

| Metric | Result |
|---|---:|
| Total sales units | 65,695,409 |
| Average sales per record | 1.13 |
| Zero-sales records | 39,777,094 |
| Non-zero sales records | 18,550,276 |
| Zero-sales percentage | 68.2% |
| Maximum daily sales | 763 |
| Negative sales records | 0 |

The dataset contains a high proportion of zero-sales observations. This indicates intermittent demand across many product-store-day combinations.

The median daily sales value is 0, consistent with more than half of the observations having zero sales.

## 4. Category-wise Sales Analysis

| Category | Sales Units | Contribution |
|---|---:|---:|
| FOODS | 45,089,939 | 68.63% |
| HOUSEHOLD | 14,480,670 | 22.04% |
| HOBBIES | 6,124,800 | 9.32% |
| **Total** | **65,695,409** | **100%** |

**Business observation:** FOODS contributes approximately 68.63% of total sales units, making it the largest category by cumulative unit demand.

## 5. Department-wise Sales Analysis

| Department | Sales Units | Contribution |
|---|---:|---:|
| FOODS_3 | 32,372,076 | 49.28% |
| HOUSEHOLD_1 | 11,500,526 | 17.51% |
| FOODS_2 | 7,629,822 | 11.61% |
| HOBBIES_1 | 5,596,460 | 8.52% |
| FOODS_1 | 5,088,041 | 7.74% |
| HOUSEHOLD_2 | 2,980,144 | 4.54% |
| HOBBIES_2 | 528,340 | 0.80% |
| **Total** | **65,695,409** | **100%** |

**Business observation:** FOODS_3 alone contributes approximately 49.28% of total sales units. This department deserves particular attention during demand forecasting.

## 6. Store-wise Sales Analysis

| Store | Sales Units | Contribution |
|---|---:|---:|
| CA_3 | 11,188,180 | 17.03% |
| CA_1 | 7,698,216 | 11.72% |
| TX_2 | 7,214,384 | 10.98% |
| WI_2 | 6,544,012 | 9.96% |
| WI_3 | 6,427,782 | 9.78% |
| TX_3 | 6,089,330 | 9.27% |
| CA_2 | 5,685,475 | 8.65% |
| TX_1 | 5,595,292 | 8.52% |
| WI_1 | 5,149,062 | 7.84% |
| CA_4 | 4,103,676 | 6.25% |
| **Total** | **65,695,409** | **100%** |

**Business observation:** CA_3 records the highest cumulative sales units, while CA_4 records the lowest. These are cumulative totals and do not establish differences in store efficiency or profitability.

## 7. State-wise Sales Analysis

| State | Sales Units | Contribution |
|---|---:|---:|
| CA | 28,675,547 | 43.65% |
| TX | 18,899,006 | 28.77% |
| WI | 18,120,856 | 27.58% |
| **Total** | **65,695,409** | **100%** |

**Business observation:** California contributes the largest share of total sales units. However, CA has four stores, while TX and WI each have three. Store count should be considered before interpreting state-level performance.

## 8. Product-level Sales Analysis

### Top 10 Products

| Product | Sales Units |
|---|---:|
| FOODS_3_090 | 1,002,529 |
| FOODS_3_586 | 920,242 |
| FOODS_3_252 | 565,299 |
| FOODS_3_555 | 491,287 |
| FOODS_3_714 | 396,172 |
| FOODS_3_587 | 396,119 |
| FOODS_3_694 | 390,001 |
| FOODS_3_226 | 363,082 |
| FOODS_3_202 | 295,689 |
| FOODS_3_723 | 284,333 |

All top 10 products belong to the FOODS_3 department.

### Bottom 10 Products

| Product | Sales Units |
|---|---:|
| HOBBIES_2_023 | 800 |
| HOUSEHOLD_2_307 | 796 |
| HOUSEHOLD_2_130 | 789 |
| HOUSEHOLD_2_245 | 780 |
| HOBBIES_2_111 | 770 |
| HOUSEHOLD_2_005 | 757 |
| HOBBIES_2_084 | 746 |
| HOUSEHOLD_2_175 | 718 |
| HOBBIES_2_119 | 660 |
| HOUSEHOLD_2_101 | 568 |

These rankings use cumulative historical sales units across all stores.

## 9. Product Demand Classification

Products were classified using the 25th and 75th percentiles of cumulative product sales.

| Classification | Products | Average Sales Units | Total Sales Units |
|---|---:|---:|---:|
| High Demand | 763 | 62,319.90 | 47,550,084 |
| Medium Demand | 1,523 | 10,633.93 | 16,195,472 |
| Low Demand | 763 | 2,555.51 | 1,949,853 |
| **Total** | **3,049** | — | **65,695,409** |

### Classification Thresholds

- Low Demand: cumulative sales at or below the 25th percentile (4,310 units).
- Medium Demand: between the 25th and 75th percentiles.
- High Demand: above the 75th percentile (21,406 units).

**Interpretation:** The high-demand group contributes approximately 72.38% of total sales units, whereas the low-demand group contributes approximately 2.97%.

This is a percentile-based demand grouping, not a conventional ABC analysis. Low sales volume also does not necessarily imply low profitability.

## 10. Demand Concentration Analysis

Products were sorted in descending order of cumulative sales units. Their cumulative contribution was then calculated.

| Cumulative Sales Target | Products Required | Share of Products |
|---|---:|---:|
| 50% | 290 | 9.51% |
| 70% | 693 | 22.73% |
| 80% | 1,034 | 33.91% |
| 90% | 1,582 | 51.89% |

**Business observation:** A relatively small portion of products contributes a large proportion of total sales units. The remaining products form a long tail of comparatively lower cumulative demand.

This concentration pattern can help prioritize forecasting and inventory-policy analysis.

## 11. Key Business Insights

1. FOODS is the dominant category, contributing 68.63% of total sales units.
2. FOODS_3 is the leading department, contributing 49.28%.
3. CA_3 has the highest cumulative store-level sales.
4. California contributes 43.65% of total sales units.
5. The dataset contains substantial intermittent demand, with approximately 68.2% zero-sales records.
6. The high-demand product group accounts for approximately 72.38% of total sales units.
7. Approximately 9.51% of products account for 50% of cumulative sales units.
8. All top 10 products belong to FOODS_3.

## 12. Limitations and Considerations

- Sales units represent quantities sold, not revenue or profit.
- Actual inventory levels, replenishment records and stockout events are unavailable in the M5 dataset.
- Zero sales cannot be treated as confirmed stockouts.
- Demand classification is based on cumulative product sales across stores and does not capture individual store-level demand differences.
- Cumulative totals do not reveal trends, seasonality or short-term demand variability.
- Future forecasting should use product-store-level time series and chronological train-validation-test splits.
- Inventory simulation results must be clearly identified as simulated outcomes based on stated assumptions.

## 13. Conclusion

The sales behaviour analysis establishes a baseline understanding of demand distribution across products, categories, departments, stores and states.

The findings reveal demand concentration, intermittent sales patterns and differences in cumulative sales contribution. These observations provide a foundation for deeper temporal analysis, demand forecasting and inventory policy simulation.

**Next analytical stage:** Demand Variability and Seasonality Analysis.