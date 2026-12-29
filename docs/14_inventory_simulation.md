# 14. Inventory Simulation

## 1. Business Objective

The objective of this phase is to evaluate inventory replenishment strategies using historical product demand and forecast-generated demand scenarios.

The simulation compares two inventory management policies:

1. Continuous Review `(s, Q)` Policy
2. Periodic Review `(R, S)` Policy

The goal is to understand how replenishment decisions affect inventory levels, ordering frequency, service performance, and total simulated inventory cost.

**Important:** The M5 dataset does not contain actual inventory, replenishment, supplier lead-time, or inventory-cost records. Therefore, this phase uses simulated inventory assumptions rather than actual company inventory outcomes.

## 2. Simulation Scope

| Parameter | Value |
|---|---|
| Dataset | M5 Forecasting Dataset |
| Store | CA_1 |
| Products | 3 representative products |
| Forecast horizon | 28 days |
| Simulation period | 2016-04-25 to 2016-05-22 |
| Demand frequency | Daily |
| Inventory policies | Continuous and Periodic Review |
| Target service level | 95% |

### Selected Products

| Product | Demand Class |
|---|---|
| FOODS_3_087 | High Demand |
| HOUSEHOLD_1_230 | Medium Demand |
| HOUSEHOLD_2_099 | Low Demand |

The demand classes are based on the previously defined product-level sales segmentation. They are not formal profitability classifications.

## 3. Simulation Assumptions

The following parameters were used in the simulation:

| Parameter | Assumption |
|---|---:|
| Lead time | 7 days |
| Review period | 7 days |
| Target service level | 95% |
| Z-score | 1.645 |
| Holding cost | ₹2 per unit per day |
| Ordering cost | ₹50 per order |
| Stockout cost | ₹10 per unmet unit |

These values are hypothetical assumptions used to demonstrate inventory policy analysis. They are not actual M5 company costs.

## 4. Safety Stock and Reorder Point

Historical demand was used to estimate replenishment protection levels.

The empirical 95th percentile of rolling lead-time demand was used to estimate the reorder point.

Safety stock:

Safety Stock = Reorder Point − Average Daily Demand × Lead Time

Periodic review protection period:

Protection Period = Review Period + Lead Time

### Calculated Inventory Parameters

| Product | Average Daily Demand | Reorder Point | Safety Stock | Periodic Target Stock |
|---|---:|---:|---:|---:|
| FOODS_3_087 | 3.001 | 51 | 30 | 98 |
| HOUSEHOLD_1_230 | 0.504 | 9 | 6 | 18 |
| HOUSEHOLD_2_099 | 0.168 | 3 | 2 | 6 |

The periodic target stock is based on the empirical 95th percentile of rolling 14-day demand.

These estimates are historical empirical planning levels and do not guarantee a 95% realized service level.

## 5. Economic Order Quantity

Economic Order Quantity (EOQ) was calculated using:

EOQ = √(2DS / H)

Where:

- D = Estimated annual demand
- S = Ordering cost per order
- H = Annual holding cost per unit

Daily holding cost was converted into annual holding cost:

Annual Holding Cost = ₹2 × 365 = ₹730 per unit.

### EOQ Results

| Product | Annual Demand | Calculated EOQ | Final Order Quantity |
|---|---:|---:|---:|
| FOODS_3_087 | 1095.382 | 12.250 | 13 |
| HOUSEHOLD_1_230 | 184.122 | 5.022 | 6 |
| HOUSEHOLD_2_099 | 61.247 | 2.897 | 3 |

The final order quantities were rounded up to whole units.

EOQ is used as the baseline fixed order quantity for the Continuous Review policy. Real-world supplier minimum order quantities, packaging restrictions, and procurement constraints are not available in this dataset.

## 6. Forecast-Based Demand Generation

The final 28-day forecasts from the demand forecasting phase were exported to:

`data/processed/final_28_day_forecast.csv`

The file contains 84 records:

- 3 products
- 28 forecast days per product
- 1 store (CA_1)

Fractional forecasts were converted into integer simulated demand using cumulative rounding.

This approach preserves the rounded cumulative forecast total while distributing integer demand across the forecast horizon.

### Simulated Demand Results

| Product | Forecast Total | Simulated Demand Total | Positive-Demand Days | Zero-Demand Days |
|---|---:|---:|---:|---:|
| FOODS_3_087 | 99.599 | 100 | 28 | 0 |
| HOUSEHOLD_1_230 | 0 | 0 | 0 | 28 |
| HOUSEHOLD_2_099 | 5.914 | 6 | 6 | 22 |

**Forecast limitation:** HOUSEHOLD_1_230 received a zero forecast because the selected Naive model repeated its final observed training value, which was zero. This does not establish that actual future demand would be zero.

The resulting integer values represent a simulated demand scenario, not actual future customer demand.

## 7. Inventory Policies

### 7.1 Continuous Review (s, Q)

Under Continuous Review, inventory position is monitored daily.

Replenishment is triggered when:

Inventory Position ≤ Reorder Point

The order quantity is fixed at the calculated EOQ.

Inventory position includes:

- Current on-hand inventory
- Outstanding replenishment orders

The simulation processes each day in the following order:

1. Receive orders due on the current date.
2. Fulfil daily demand using available inventory.
3. Calculate unmet demand.
4. Calculate inventory position.
5. Place a replenishment order when the reorder condition is satisfied.
6. Calculate daily holding, ordering, and stockout costs.

### 7.2 Periodic Review (R, S)

Under Periodic Review, inventory is checked at fixed intervals of seven days.

At each review:

- Calculate inventory position.
- Compare it with the target stock level.
- Order enough units to raise inventory position to the target when it is below the target.

Order Quantity = Target Stock − Inventory Position

Orders are received after the assumed seven-day lead time.

The simulation uses the same daily demand fulfilment and cost calculation process as Continuous Review.

## 8. Inventory Cost Calculation

Total simulated inventory cost includes three components.

### Holding Cost

Holding Cost = Ending On-hand Inventory × Daily Holding Cost per Unit

### Ordering Cost

Ordering Cost = Number of Orders × Ordering Cost per Order

The ordering cost is charged on the date an order is placed.

### Stockout Cost

Stockout Cost = Unmet Demand × Stockout Cost per Unit

### Total Cost

Total Cost = Holding Cost + Ordering Cost + Stockout Cost

Average inventory is calculated using daily ending on-hand inventory. It does not include outstanding pipeline inventory.

## 9. Continuous Review Results

### Product-Level Results

| Product | Demand | Fulfilled | Unmet | Orders | Average Inventory | Holding Cost | Ordering Cost | Total Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FOODS_3_087 | 100 | 100 | 0 | 5 | 52.93 | ₹2,964 | ₹250 | ₹3,214 |
| HOUSEHOLD_1_230 | 0 | 0 | 0 | 0 | 18.00 | ₹1,008 | ₹0 | ₹1,008 |
| HOUSEHOLD_2_099 | 6 | 6 | 0 | 2 | 4.04 | ₹226 | ₹100 | ₹326 |

### Overall Results

| Metric | Result |
|---|---:|
| Total simulated demand | 106 units |
| Fulfilled demand | 106 units |
| Unmet demand | 0 units |
| Stockout days | 0 |
| Total orders | 7 |
| Total holding cost | ₹4,198 |
| Total ordering cost | ₹350 |
| Total stockout cost | ₹0 |
| **Total simulated cost** | **₹4,548** |

The fill rate for products with positive demand was 100%.

## 10. Periodic Review Results

### Product-Level Results

| Product | Demand | Fulfilled | Unmet | Orders | Average Inventory | Holding Cost | Ordering Cost | Total Cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FOODS_3_087 | 100 | 100 | 0 | 4 | 67.86 | ₹3,800 | ₹200 | ₹4,000 |
| HOUSEHOLD_1_230 | 0 | 0 | 0 | 0 | 18.00 | ₹1,008 | ₹0 | ₹1,008 |
| HOUSEHOLD_2_099 | 6 | 6 | 0 | 4 | 4.11 | ₹230 | ₹200 | ₹430 |

### Overall Results

| Metric | Result |
|---|---:|
| Total simulated demand | 106 units |
| Fulfilled demand | 106 units |
| Unmet demand | 0 units |
| Stockout days | 0 |
| Total orders | 8 |
| Total holding cost | ₹5,038 |
| Total ordering cost | ₹400 |
| Total stockout cost | ₹0 |
| **Total simulated cost** | **₹5,438** |

The fill rate for products with positive demand was 100%.

## 11. Policy Comparison

### Overall Comparison

| Metric | Continuous Review | Periodic Review |
|---|---:|---:|
| Total demand | 106 | 106 |
| Fulfilled demand | 106 | 106 |
| Unmet demand | 0 | 0 |
| Stockout days | 0 | 0 |
| Total orders | 7 | 8 |
| Holding cost | ₹4,198 | ₹5,038 |
| Ordering cost | ₹350 | ₹400 |
| Stockout cost | ₹0 | ₹0 |
| **Total cost** | **₹4,548** | **₹5,438** |
| Fill rate | 100% | 100% |

### Cost Savings

Cost Saving = Periodic Review Cost − Continuous Review Cost

Cost Saving = ₹5,438 − ₹4,548

**Cost Saving = ₹890**

Cost Saving Percentage:

(₹890 / ₹5,438) × 100 = **16.37%**

### Business Interpretation

1. Continuous Review resulted in a lower total simulated cost.
2. Continuous Review placed seven orders, compared with eight under Periodic Review.
3. Both policies fulfilled all 106 units of simulated demand.
4. Periodic Review resulted in higher holding and ordering costs in this scenario.
5. The zero-demand product generated holding costs because opening inventory was maintained.

Based on this particular 28-day scenario, Continuous Review had a cost advantage of ₹890, or 16.37%, over Periodic Review.

This is a scenario-specific finding, not a universal conclusion about the superiority of Continuous Review.

## 12. Final Simulation Validation

The following checks were performed:

| Validation Check | Continuous Review | Periodic Review |
|---|---:|---:|
| Daily records | 84 | 84 |
| Duplicate product-date records | 0 | 0 |
| Total demand | 106 | 106 |
| Fulfilled demand | 106 | 106 |
| Unmet demand | 0 | 0 |
| Negative inventory records | 0 | 0 |
| Negative unmet demand records | 0 | 0 |
| Negative order quantity records | 0 | 0 |
| Cost calculation match | True | True |

Both policies passed the implemented data and arithmetic validation checks.

## 13. Limitations

The following limitations must be considered when interpreting the results:

1. M5 does not contain actual inventory balances or replenishment transactions.
2. Lead time, opening inventory, holding cost, ordering cost, and stockout cost are simulated assumptions.
3. Only three representative products from one store were included.
4. The forecast horizon is limited to 28 days.
5. The selected demand forecasts have model-specific limitations, including a zero forecast for one product.
6. The simulation does not model supplier capacity, minimum order quantities, pack sizes, or purchase-order constraints.
7. Orders placed near the end of the simulation may arrive after the simulation horizon. Their ordering costs are counted, but their later receipts and holding costs are outside the measured period.
8. Ending inventory and average inventory measure on-hand inventory and exclude outstanding pipeline orders.
9. The initial inventory is set to the periodic target stock for each product. This provides a defined starting scenario but can influence the comparison.
10. Zero stockout in this scenario does not prove that either policy will achieve a 95% service level under other demand conditions.

## 14. Conclusion

The inventory simulation compared Continuous Review and Periodic Review policies using forecast-generated demand for three representative products at store CA_1.

Both policies fulfilled all simulated demand during the 28-day evaluation period. Continuous Review achieved a lower simulated total cost of ₹4,548 compared with ₹5,438 for Periodic Review.

The resulting cost difference was ₹890, equivalent to a 16.37% saving relative to Periodic Review.

This phase demonstrates how demand forecasting can be connected to inventory policy evaluation and cost-based business decision-making.

The results are simulated and should not be interpreted as actual retail inventory performance.