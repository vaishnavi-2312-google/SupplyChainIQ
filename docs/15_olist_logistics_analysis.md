# 15. Olist Logistics & Delivery Performance Analysis

## 1. Project Overview

### Objective

Analyze the Brazilian Olist E-Commerce dataset to understand logistics performance, delivery reliability, seller behaviour, customer satisfaction, freight costs, geographic delivery patterns, product-category performance, and payment behaviour.

The analysis aims to identify operational bottlenecks and provide data-driven business recommendations.

### Dataset

- Source: Olist Brazilian E-Commerce Public Dataset
- Geography: Brazil
- Analysis period: September 2016 – October 2018
- Primary tools: Python, Pandas, NumPy, Matplotlib, Plotly
- Notebook: `notebooks/04_olist_logistics_analysis.ipynb`

**Important:** Olist and M5 are independent datasets used for separate analytical objectives. They are not combined or represented as data from the same company.

---

## 2. Dataset Overview and Data Quality

The analysis used nine Olist CSV files:

| Dataset | Records |
|---|---:|
| Customers | 99,441 |
| Geolocation | 1,000,163 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Reviews | 99,224 |
| Orders | 99,441 |
| Products | 32,951 |
| Sellers | 3,095 |
| Category Translation | 71 |

### Data Quality Findings

- Orders contained 4,908 missing cells, primarily in approval and delivery timestamps.
- Reviews contained 145,903 missing cells, mainly optional review titles and messages.
- Products contained 2,448 missing cells, mainly category and descriptive attributes.
- No missing values were found in the original customer, seller, payment, order-item, geolocation, and category translation datasets.
- Duplicate and relationship checks were performed before analytical joins.

### Order Status Distribution

| Order Status | Orders |
|---|---:|
| Delivered | 96,478 |
| Shipped | 1,107 |
| Canceled | 625 |
| Unavailable | 609 |
| Invoiced | 314 |
| Processing | 301 |
| Created | 5 |
| Approved | 2 |

Delivered orders were used for actual delivery performance analysis.

---

## 3. Delivery Performance Analysis

### Delivery Duration

Valid actual delivery records: 96,470.

| Metric | Result |
|---|---:|
| Average delivery duration | 12.56 days |
| Median delivery duration | 10.22 days |
| Standard deviation | 9.55 days |
| Minimum | 0.53 days |
| Maximum | 209.63 days |

**Data Coverage Note:** Out of 96,478 delivered orders,
96,470 have valid purchase and actual delivery timestamps.
The remaining 8 delivered orders are excluded from actual
delivery duration calculations due to missing timestamps.

### Estimated vs Actual Delivery

- Average estimated delivery duration: 23.74 days.
- Average actual delivery duration: 12.56 days.
- Average delivery delay: -11.88 days.

A negative delay indicates delivery before the estimated delivery date.

| Delivery Status | Orders | Percentage |
|---|---:|---:|
| Early | 88,644 | 91.88% |
| Late | 7,826 | 8.11% |
| Unknown | 8 | 0.01% |
| Total | 96,478 | 100.00% |

### Late Delivery Breakdown

| Delay Category | Orders |
|---|---:|
| Up to 1 day | 1,292 |
| 1–3 days | 1,370 |
| 3–7 days | 1,819 |
| Above 7 days | 3,345 |
| Total Late Orders | 7,826 |

Average delay among late orders: 9.55 days.
### Monthly Delivery Trends

Monthly delivery analysis showed changes in delivery reliability over time.

Important observations:

- March 2018 recorded a late delivery rate of 18.96% across 7,003 orders.
- February 2018 recorded 14.13% across 6,555 orders.
- November 2017 recorded 12.40% across 7,289 orders.
- June 2018 recorded a comparatively low late delivery rate of 1.16% across 6,099 orders.

Months with at least 500 orders were used for more reliable comparisons.

These results indicate variation in delivery performance. They do not establish the causes of delays.

---

## 4. Customer Review Analysis

### Review Score Distribution

| Review Score | Records |
|---|---:|
| 1 Star | 11,424 |
| 2 Stars | 3,151 |
| 3 Stars | 8,179 |
| 4 Stars | 19,142 |
| 5 Stars | 57,328 |

### Review Data Quality

- Total review records: 99,224.
- Unique reviewed orders: 98,673.
- Duplicate review IDs: 814 duplicate rows.
- Duplicate order IDs: 551 duplicate rows.
- Exact duplicate rows across all columns: 0.
- Some review IDs were associated with multiple orders.
- Some orders had multiple reviews with different scores.

Reviews were aggregated at order level for delivery-performance analysis. Orders without reviews were retained with missing review values.
### Review Scores by Delivery Status

Review scores are aggregated at the order level to ensure
each order receives equal weight.

| Delivery Status | Total Orders | Reviewed Orders | Orders Without Reviews | Average Review Score |
|---|---:|---:|---:|---:|
| Early | 88,644 | 88,163 | 481 | 4.29 |
| Late | 7,826 | 7,661 | 165 | 2.57 |
| Unknown | 8 | 8 | 0 | N/A |

- Early deliveries received an average review score of 4.29.
- Late deliveries received an average review score of 2.57.
- Review score difference: 1.72 points.
- Total reviewed orders: 95,832.
- Orders without reviews: 646.

Late deliveries were associated with lower customer review scores.
This is an observational association and does not establish causation.

### Delivery Delay and Customer Satisfaction

Spearman correlation between delivery delay and average review score:

**-0.1762**

This indicates a weak negative association between delivery delay and customer satisfaction.

Longer delays tend to be associated with lower review scores.

This is an observational relationship and does not establish causation.

---

## 5. Freight Cost Analysis

Order-item data was aggregated at order level before joining with delivery and review information.

### Order-Level Freight Summary

| Metric | Average | Median |
|---|---:|---:|
| Total Product Value | R$137.75 | R$86.90 |
| Total Freight Value | R$22.82 | R$17.17 |
| Average Freight per Item | R$20.19 | R$16.36 |

Average freight cost by delivery status:

| Delivery Status | Order-item Records | Average Freight |
|---|---:|---:|
| Early | 101,475 | R$19.76 |
| Late | 8,714 | R$22.11 |
| Unknown | 8 | R$16.22 |
### Correlation Findings

Spearman correlation results:

| Variable Relationship | Correlation |
|---|---:|
| Freight Value vs Actual Delivery Days | +0.382 |
| Freight Value vs Delivery Delay | -0.156 |
| Product Value vs Actual Delivery Days | +0.101 |
| Freight Value vs Average Review Score | -0.089 |
| Actual Delivery Days vs Average Review Score | -0.235 |

Higher freight values showed a moderate positive association with actual delivery duration.

These relationships are descriptive, not causal.

---

## 6. Seller Performance Analysis

### Seller Dataset

- Total registered sellers: 3,095.
- Sellers with delivered seller-order records: 2,970.
- Sellers without delivered seller-order records: 125.
- Seller coverage: 95.96%.

The absence of delivered records does not necessarily mean that a seller was inactive.

### High-Risk Seller Analysis

Sellers with at least 50 delivered seller-order records were included.

- Sellers meeting the threshold: 425.
- Average seller late delivery rate: 6.52%.
- Median late delivery rate: 5.69%.
- Maximum late delivery rate: 30.14%.

Highest observed late delivery rates included:

| Seller City | State | Orders | Late Rate |
|---|---|---:|---:|
| Foz do Iguacu | PR | 73 | 30.14% |
| Guarulhos | SP | 64 | 23.44% |
| Sao Paulo | SP | 96 | 21.88% |

These are risk indicators based on the selected minimum-volume threshold.

### Best Performing Sellers

The 15 best-performing sellers under the selected threshold all recorded a 0% late delivery rate.

Their average review score was 4.34.

This is a selected top-performing group, not the average score of all sellers.

### State-Wise Seller Performance

State represents the seller's registered location.

Among states with at least 500 seller-order records:

| State | Seller-Order Records | Late Rate |
|---|---:|---:|
| SP | 69,401 | 7.24% |
| RJ | 4,229 | 7.12% |
| DF | 808 | 5.32% |
| PR | 7,556 | 5.32% |
| BA | 550 | 4.91% |
| SC | 3,608 | 4.85% |
| MG | 7,747 | 4.79% |
| RS | 1,964 | 3.11% |

SP had the highest late rate among these states, while RS had the lowest.

---

## 7. Geographic and Route Analysis

Seller and customer state information was combined to classify delivery relationships.

### Route Classification

| Route Type | Seller-Order Records | Late Rate |
|---|---:|---:|
| Inter-State | 62,633 | 7.95% |
| Intra-State | 35,186 | 4.45% |

Inter-state seller-order records showed longer average delivery durations:

- Inter-State average: 15.09 days.
- Intra-State average: 7.92 days.

The classification is based on seller state versus customer state. It does not represent the actual courier path.

### State-to-State Routes

There were 412 observed seller-state to customer-state combinations.

A minimum of 100 seller-order records was used to identify more reliable routes.

Examples of routes with comparatively high late delivery rates:

| Route | Records | Late Rate |
|---|---:|---:|
| SP → AL | 257 | 23.74% |
| MA → SP | 124 | 20.16% |
| SP → MA | 497 | 18.91% |
| SP → PI | 331 | 16.31% |
| SP → SE | 210 | 16.19% |
| SP → RJ | 8,274 | 13.98% |

The SP → SP route recorded the highest volume with 31,185 seller-order records and a late rate of 4.59%.

High-volume and high-risk routes should be monitored separately.

---

## 8. Geographic Distance Analysis

Geolocation data contained 1,000,163 records.

ZIP-code-level coordinates were calculated using median latitude and longitude.

A small number of geographically invalid coordinate records were excluded from coordinate aggregation without modifying the original source data.

### Distance Calculation

The Haversine formula was used to estimate the straight-line distance between seller and customer ZIP-code coordinates.

- Valid estimated distances: 97,332.
- Average estimated distance: 599.89 km.
- Median estimated distance: 433.81 km.
- Maximum estimated distance: 3,398.49 km.

### Distance vs Delivery Duration

Spearman correlation:

| Relationship | Correlation |
|---|---:|
| Distance vs Actual Delivery Days | +0.5416 |
| Distance vs Delivery Delay | -0.1792 |

Distance showed a moderate positive association with actual delivery duration.

### Distance Band Analysis

| Distance Band | Records | Average Delivery Days | Late Rate |
|---|---:|---:|---:|
| 0–100 km | 18,094 | 6.49 | 4.40% |
| 100–300 km | 13,559 | 9.95 | 5.12% |
| 300–600 km | 31,970 | 12.57 | 6.68% |
| 600–1,000 km | 18,182 | 14.65 | 7.02% |
| 1,000+ km | 15,519 | 19.07 | 10.32% |

Longer distance bands generally showed longer actual delivery durations and higher late delivery rates.

The estimated distance is a straight-line ZIP-code approximation, not the actual road or courier route.

---

## 9. Product Category Logistics Analysis

### Category Translation

- Products dataset: 32,951 records.
- Original product categories: 73.
- Translation records: 71.
- Translated product records: 32,328.
- Untranslated product records: 623.
- Products with genuinely missing original category values: 610.

Two categories were not present in the translation lookup:

- `pc_gamer`
- `portateis_cozinha_e_preparadores_de_alimentos`

Untranslated categories were preserved in their original Portuguese form. Missing categories were not guessed or imputed.

### Category-Level Analysis

The category analysis used 108,660 mapped order-item records.

A minimum of 100 item records was applied when comparing category-level late delivery rates. This produced 53 reliable categories.

Selected findings:

| Category | Order Items | Average Delivery Days | Late Rate | Average Review |
|---|---:|---:|---:|---:|
| bed_bath_table | 10,953 | 12.81 | 7.03% | 3.92 |
| health_beauty | 9,465 | 11.98 | 7.56% | 4.19 |
| sports_leisure | 8,431 | 12.15 | 6.31% | 4.17 |
| furniture_decor | 8,160 | 12.88 | 7.03% | 3.95 |
| computers_accessories | 7,644 | 13.23 | 6.49% | 3.99 |

### Categories with Higher Late Delivery Rates

| Category | Order Items | Late Rate |
|---|---:|---:|
| audio | 362 | 11.60% |
| christmas_supplies | 150 | 10.00% |
| fashion_underwear_beach | 127 | 9.45% |
| home_confort | 429 | 9.32% |
| books_technical | 263 | 7.98% |
| office_furniture | 1,668 | 7.97% |

### Delivery Duration and Customer Reviews

Office furniture showed:

- Average delivery duration: 20.84 days.
- Late delivery rate: 7.97%.
- Average review score: 3.51.
- Average freight: R$40.20.

Category-level Spearman correlations across the 53 reliable categories:

| Relationship | Correlation |
|---|---:|
| Delivery Duration vs Late Rate | +0.378 |
| Delivery Duration vs Review Score | -0.436 |
| Late Rate vs Review Score | -0.211 |
| Freight vs Review Score | -0.041 |
| Freight vs Delivery Duration | +0.120 |

### Analytical Grain Limitation

The primary category performance analysis uses order-item grain. Delivery status and review score are repeated across items belonging to the same order.

A separate order-category aggregation was also performed to reduce this repeated-order weighting effect.

The average absolute difference between item-level and order-category-level late rates across categories was approximately 0.31 percentage points.

Both views were retained because they answer slightly different questions:

- Item-level analysis measures item-weighted logistics performance.
- Order-category analysis measures performance at the order-category level.

---

## 10. Payment Behaviour Analysis

### Payment Dataset

- Total payment records: 103,886.
- Unique payment orders: 99,440.
- Missing values: 0.
- Exact duplicate records: 0.
- Total recorded payment value: R$16,008,872.12.

### Payment Method Distribution

| Payment Method | Records | Unique Orders | Payment Value |
|---|---:|---:|---:|
| Credit Card | 76,795 | 76,505 | R$12,542,084.19 |
| Boleto | 19,784 | 19,784 | R$2,869,361.27 |
| Voucher | 5,775 | 3,866 | R$379,436.87 |
| Debit Card | 1,529 | 1,528 | R$217,989.79 |
| Not Defined | 3 | 3 | R$0.00 |

Credit cards accounted for approximately 78.34% of total recorded payment value.

Percentages are calculated at payment-record or payment-value grain, not unique-order grain.

### Installment Analysis

| Metric | Records |
|---|---:|
| One-installment payment records | 52,546 |
| Multiple-installment payment records | 51,338 |
| Zero-installment payment records | 2 |

One-installment records represented 50.58% of payment records.

Multiple-installment records represented 49.42%.

The maximum installment count observed was 24.

Higher installment groups often had higher average payment values, although the relationship was not uniform across every group.

Installment analysis is at payment-record level. One order may have multiple payment records.

### Multiple Payment Records

- Orders with multiple payment records: 2,961.
- Orders with multiple payment methods: 2,246.
- Maximum payment records associated with one order: 29.

Multiple payment records should not automatically be interpreted as payment errors. They may represent multiple payment sequences or voucher-related records.

### Unusual Payment Records

| Validation | Result |
|---|---:|
| Zero payment value records | 9 |
| Negative payment values | 0 |
| Zero installment records | 2 |
| Negative installment counts | 0 |
| Maximum installment count | 24 |

The nine zero-value records belonged to eight unique orders:

- Six records used voucher.
- Three records used not_defined.
- Two zero-value voucher records belonged to the same order.

Unusual records were retained and not automatically removed.

---

## 11. Payment vs Order Item Reconciliation

Payment totals were compared with order-level product and freight totals.

Formula:

`Item Total Value = Total Product Value + Total Freight Value`

`Payment Difference = Total Paid - Item Total Value`

### Reconciliation Results

| Metric | Result |
|---|---:|
| Unique payment orders | 99,440 |
| Orders matched with order items | 98,665 |
| Orders without order-item records | 775 |
| Exact payment matches | 98,276 |
| Payment exceeds item total | 297 |
| Payment below item total | 92 |
| Total mismatch orders | 389 |

Among the 98,665 matched orders, approximately 99.61% had an absolute payment difference below R$0.01.

### Mismatch Investigation

Payment difference direction:

| Direction | Orders |
|---|---:|
| Payment Exceeds | 297 |
| Payment Below | 92 |

Payment methods among mismatch orders:

| Payment Method | Orders |
|---|---:|
| Credit Card | 341 |
| Boleto | 28 |
| Credit Card + Voucher | 10 |
| Debit Card | 9 |
| Voucher | 1 |

### Detailed Investigation

Five orders with the largest absolute differences were inspected.

All five were delivered orders with one credit-card payment record.

The differences ranged from R$61.69 to R$182.81 in the selected examples.

These observations show that the mismatches are not explained simply by multiple payment records.

The available dataset fields do not establish the exact cause. Possible factors such as discounts, adjustments, or other order-level details require further evidence.

No mismatch records were deleted, modified, or automatically corrected.

---

## 12. Business Insights and Recommendations

### 1. Improve Long-Distance Logistics

Long-distance deliveries showed longer delivery durations and higher late rates.

Recommendations:
- Monitor routes above 1,000 km.
- Review carrier performance on high-risk routes.
- Evaluate regional fulfillment and distribution strategies.

### 2. Monitor High-Risk Sellers

Some sellers recorded substantially higher late delivery rates than the overall seller population.

Recommendations:
- Track seller late delivery rate and average delivery duration.
- Review sellers with sufficient order volume and consistently high late rates.
- Identify operational practices used by reliable sellers.

### 3. Investigate High-Risk Routes

Some state-to-state routes showed higher late rates.

Recommendations:
- Build a route-level monitoring dashboard.
- Prioritize high-volume routes with elevated late delivery rates.
- Compare delivery reliability over time.

### 4. Improve Category-Level Logistics

Categories such as office furniture and audio showed comparatively weak delivery or review outcomes.

Recommendations:
- Examine bulky-product handling and packaging.
- Monitor freight costs and delivery duration by category.
- Investigate categories with high late rates and low review scores.

### 5. Protect Customer Satisfaction

Late delivery groups had substantially lower average review scores.

Recommendations:
- Improve delivery estimates.
- Provide timely customer communication for delayed orders.
- Monitor late-delivery orders as a customer experience risk.

### 6. Strengthen Payment Reconciliation

Although most matched orders reconciled exactly, 389 orders had differences.

Recommendations:
- Maintain automated payment reconciliation.
- Flag unmatched payment and order-item records.
- Investigate large positive and negative differences.
- Preserve source data and record investigation outcomes.

---

## 13. Limitations and Assumptions

1. Olist and M5 are independent datasets and are not joined into one company dataset.
2. Olist records cover a historical period, not current operations.
3. Missing timestamps were excluded from calculations requiring those timestamps, not deleted from the original dataset.
4. Review IDs and order IDs can repeat in the review dataset.
5. Seller performance uses seller-order records, not unique orders.
6. A single order with multiple sellers can appear more than once in seller-order analysis.
7. Route classification uses seller and customer states, not actual courier routes.
8. Geographic distances are estimated using ZIP-code median coordinates and the Haversine formula.
9. Category item-level metrics repeat order delivery information for each item.
10. Category analysis also includes a separate order-category aggregation.
11. Payment amounts are recorded payment values, not verified net revenue or profit.
12. Payment reconciliation differences are not automatically classified as errors.
13. Correlations describe associations and do not establish causality.
14. Seller and category minimum-record thresholds are analytical choices, not official industry standards.
15. No unobserved inventory, carrier, discount, or operational data was invented.

---

## 14. Final Conclusion

The Olist logistics analysis identified important differences in delivery reliability across time periods, seller locations, geographic routes, distance bands, and product categories.

The results also showed a relationship between delayed deliveries and lower customer review scores.

Payment analysis found that credit cards dominate recorded payment value and that most matched orders reconcile exactly against product and freight totals.

The investigation provides a foundation for an interactive logistics analytics dashboard with seller monitoring, route analysis, delivery performance, customer satisfaction, category insights, and payment reconciliation.

**Phase 6 – Olist Logistics & Delivery Performance Analysis: Completed.**