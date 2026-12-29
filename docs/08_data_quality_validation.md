# 08. Data Quality and Uniqueness Validation

## 1. Objective

To validate the transformed M5 sales dataset for record completeness, sales consistency, date coverage, and record uniqueness.

## 2. Row Count Validation

| Metric | Result |
|---|---:|
| Expected records | 58,327,370 |
| Actual records | 58,327,370 |
| Validation | PASSED |

## 3. Missing Value Validation

No missing values were detected across the 10 columns.

| Column | Missing Values |
|---|---:|
| id | 0 |
| item_id | 0 |
| dept_id | 0 |
| cat_id | 0 |
| store_id | 0 |
| state_id | 0 |
| d | 0 |
| sales | 0 |
| date | 0 |
| wm_yr_wk | 0 |

## 4. Sales Value Validation

| Metric | Result |
|---|---:|
| Zero-sales records | 39,777,094 |
| Negative-sales records | 0 |
| Minimum sales | 0 |
| Maximum sales | 763 |

Zero-sales records were retained as valid observations. They do not independently prove inventory stockouts.

## 5. Date Coverage Validation

| Metric | Result |
|---|---|
| Unique day IDs | 1,913 |
| Unique dates | 1,913 |
| First date | 2011-01-29 |
| Last date | 2016-04-24 |
| Expected days | 1,913 |
| Validation | PASSED |

## 6. Record Uniqueness Validation

The combination of product-store ID and day identifier was checked for duplicates.

| Metric | Result |
|---|---:|
| Total records | 58,327,370 |
| Unique product-store IDs | 30,490 |
| Duplicate ID-Day records | 0 |
| Unique IDs correct | True |
| No duplicate records | True |

## 7. Final Assessment

The transformed dataset passed the following checks:

- Record count validation
- Schema validation
- Missing value validation
- Sales value validation
- Date coverage validation
- Product-store ID uniqueness
- Product-store-day record uniqueness

**Final Status: PASSED**

The dataset is structurally complete and ready for subsequent analytical preparation. Business assumptions and inventory-related limitations will be evaluated separately.

## Payment Installment Anomalies

During payment data quality validation, 2 records were identified
with `payment_installments = 0`.

Both records have:
- payment_type: credit_card
- payment_sequential: 2
- payment_value: ₹129.94 and ₹58.69

### Investigation

Both records were verified against the original Olist CSV file.
The same values were present in the source dataset.

### Decision

- Classified as source-data anomalies.
- No records were deleted or modified.
- Original values were preserved to maintain data integrity.
- These records should be considered when interpreting installment-related metrics.


## Order Timestamp Chronology Anomalies

Two chronological inconsistencies were identified during Olist order validation.

### 1. Carrier Date Before Approval Date

- Affected records: 1,359
- Condition: `order_delivered_carrier_date < order_approved_at`
- 10 sample records were verified against the original CSV.
- The source CSV contains the same timestamps.

### 2. Customer Delivery Before Carrier Handover

- Affected records: 23
- Condition: `order_delivered_customer_date < order_delivered_carrier_date`
- 10 sample records were verified against the original CSV.
- The source CSV contains the same timestamps.

### Data Handling Decision

- Both issues are classified as source-data chronological anomalies.
- No timestamps or original records were modified or deleted.
- Original source values were preserved.
- These records should be considered when interpreting delivery-time and logistics performance metrics.
- The two anomaly counts are independent and may overlap; they should not be added to calculate unique affected orders.

## Missing Timestamps in Delivered Orders

A total of 23 delivered orders were identified with missing timestamps.

| Missing Field | Affected Records |
|---|---:|
| order_approved_at | 14 |
| order_delivered_carrier_date | 2 |
| order_delivered_customer_date | 8 |

### Investigation

All 23 affected records were verified against the original Olist orders CSV file. The missing values were present in the source dataset.

One order contains two missing timestamp fields, so the sum of missing-field counts is 24 while the number of unique affected orders is 23.

### Data Handling Decision

- Classified as source-data missing-value issues.
- No timestamps were estimated or manually populated.
- Original NULL values were preserved.
- Delivery-time calculations must handle missing timestamps appropriately.
- These records should be considered when interpreting delivered-order metrics.

## Customer Record Validation

Customer records were checked for duplicate IDs and repeat-customer behaviour.

| Metric | Result |
|---|---:|
| Total customer records | 99,441 |
| Unique customer IDs | 99,441 |
| Duplicate customer IDs | 0 |
| Unique customer identities | 96,096 |
| Repeated customer groups | 2,997 |
| Records in repeated groups | 6,342 |
| Maximum orders by one customer | 17 |

### Investigation

- No duplicate `customer_id` values were found.
- Multiple customer records can share the same `customer_unique_id`.
- This represents repeat-customer activity across orders.

### Data Handling Decision

- No customer records were deleted.
- Both customer identifiers were preserved.
- `customer_unique_id` should be used for customer-level repeat-purchase analysis.

## Duplicate Review ID Investigation

During review data validation, repeated review IDs were identified.

| Metric | Result |
|---|---:|
| Total review records | 99,224 |
| Unique review IDs | 98,410 |
| Duplicate review ID groups | 789 |
| Records in duplicate groups | 1,603 |
| Excess records beyond unique IDs | 814 |
| Groups with identical review content | 789 |
| Groups with different review content | 0 |

### Investigation

- Duplicate review IDs were associated with different order IDs.
- All 789 duplicate groups contained identical review content.
- The original Olist CSV was checked.
- The CSV contained the same 1,603 duplicate records and 789 repeated review IDs.
- PostgreSQL results matched the original CSV.

### Data Handling Decision

- Classified as a source-data duplication issue.
- No review records were deleted or modified.
- All original records were preserved.
- Review-level analysis should account for repeated review IDs.
- Order-level review analysis should consider the relationship between review IDs and order IDs.

## Geolocation Duplicate Investigation

Repeated geolocation combinations were identified during data quality validation.

| Metric | Result |
|---|---:|
| Total geolocation records | 1,000,163 |
| Unique geolocation combinations | 738,327 |
| Duplicate groups | 128,178 |
| Records in duplicate groups | 390,014 |
| Excess duplicate records | 261,836 |
| Maximum repetitions | 314 |

### Investigation

- Duplicate combinations were identified using ZIP code, latitude, longitude, city, and state.
- The original Olist CSV was independently checked using Python.
- PostgreSQL and CSV results matched exactly.
- Some ZIP codes contain multiple distinct coordinate combinations.

### Data Handling Decision

- Classified as source-data repeated geolocation records.
- No records were deleted or modified.
- All original records were preserved.
- Geolocation analysis should account for repeated coordinate combinations.
- ZIP code should not be treated as a unique coordinate.

## Missing Product Information Investigation

A total of 611 products were identified with missing information.

| Missing Pattern | Products |
|---|---:|
| Category-related fields only | 609 |
| Dimension fields only | 1 |
| All 8 fields missing | 1 |
| Total affected products | 611 |

### Investigation

- Two products with missing physical dimensions were identified.
- Both records were verified against the original Olist products CSV.
- The PostgreSQL values matched the original CSV exactly.
- One product had category information but missing physical dimensions.
- The other product had all eight investigated fields missing.

### Data Handling Decision

- Classified as source-data missing-value issues.
- No records were deleted or modified.
- Original NULL values were preserved.
- Missing product dimensions and categories should be handled carefully in downstream analysis.

## Zero-Value Payment Investigation

A total of 9 payment records were identified with `payment_value = 0.00`.

| Metric | Result |
|---|---:|
| Zero-value payment records | 9 |
| Voucher records | 6 |
| not_defined payment records | 3 |
| Negative payment records | 0 |

### Investigation

- All 9 records were checked against the original Olist payment CSV.
- PostgreSQL and CSV results matched exactly.
- No ETL discrepancies were identified.

### Data Handling Decision

- Classified as source-data payment anomalies.
- No payment records were deleted or modified.
- Original payment values were preserved.
- Zero-value records should be considered separately when calculating payment revenue and average payment value.

## Zero-Freight Order Item Investigation

A total of 383 order items were identified with `freight_value = 0`.

### Seller-Level Analysis

| Seller ID | Total Items | Zero-Freight Items | Percentage |
|---|---:|---:|---:|
| 7d13fca15225358621be4086e1eb0964 | 578 | 158 | 27.34% |
| 955fee9216a65b617aa5c0531780ce60 | 1,499 | 99 | 6.60% |
| 4869f7a5dfa277a7dca6462dcf3b52b2 | 1,156 | 56 | 4.84% |
| 1f50f920176fa81dab994f9023523100 | 1,931 | 56 | 2.90% |

### Investigation

- Four sellers with the highest zero-freight counts were investigated.
- Their total items and zero-freight counts were compared.
- All four seller-level results were verified against the original Olist CSV.
- PostgreSQL and CSV results matched exactly.
- One seller showed a notably higher zero-freight proportion of 27.34%.

### Data Handling Decision

- Classified as a source-data freight pattern.
- No records were deleted or modified.
- Zero freight was preserved.
- The reason for zero freight was not established.
- Zero-freight records should be included carefully in logistics and freight-cost analysis.

## Order Timestamp Missing-Value Investigation

Missing timestamps were identified across the Olist orders table.

### Overall Missing Values

| Timestamp Field | Missing Records |
|---|---:|
| order_purchase_timestamp | 0 |
| order_approved_at | 160 |
| order_delivered_carrier_date | 1,783 |
| order_delivered_customer_date | 2,965 |
| order_estimated_delivery_date | 0 |

### Unique Missing Timestamp Patterns

| Missing Pattern | Orders |
|---|---:|
| No timestamps missing | 96,461 |
| Carrier and customer delivery missing | 1,636 |
| Only customer delivery missing | 1,183 |
| All three missing | 146 |
| Only approval missing | 14 |
| Only carrier missing | 1 |

### Investigation

- A total of 2,980 unique orders contain at least one missing timestamp.
- Missing timestamps were analyzed by order status.
- Most missing delivery timestamps occur in incomplete, canceled, or unavailable order lifecycles.
- Delivered orders contain 23 records with missing timestamps.
- The 23 affected delivered orders were verified against the original Olist CSV.
- Original CSV values matched PostgreSQL values.

### Data Handling Decision

- Classified missing values according to order lifecycle context.
- No timestamps were estimated or manually populated.
- Original NULL values were preserved.
- Missing timestamps must be excluded or handled appropriately in delivery-time calculations.
- Incomplete orders should not be treated as completed deliveries.

## Orders Without Order Items Investigation

A total of 775 orders were identified without corresponding order-item records.

### Status Distribution

| Order Status | Orders Without Items |
|---|---:|
| Unavailable | 603 |
| Canceled | 164 |
| Created | 5 |
| Invoiced | 2 |
| Shipped | 1 |
| Total | 775 |

### Investigation

- Most affected orders belong to unavailable and canceled statuses.
- Three unusual records (2 invoiced and 1 shipped) were investigated separately.
- All three order records were verified against the original Olist orders CSV.
- The original order-items CSV was checked for the same three orders.
- All three had zero item records in the source CSV.
- PostgreSQL and original CSV results matched exactly.

### Data Handling Decision

- Classified as source-data order-item absence patterns.
- No orders were deleted.
- No artificial order-item records were created.
- Incomplete orders should be considered carefully in order-level and sales analysis.
- Revenue and item-level metrics should use appropriate order-item records.

## Product Category Translation Mapping Investigation

During category mapping validation, 13 products were identified
with categories missing from the translation table.

### Affected Categories

| Category | Affected Products |
|---|---:|
| pc_gamer | 3 |
| portateis_cozinha_e_preparadores_de_alimentos | 10 |
| Total | 13 |

### Investigation

- Both unmatched categories were identified in the products table.
- The original category translation CSV was checked.
- Neither category was present in the translation source.
- All 13 affected product IDs and category values were verified
  against the original Olist products CSV.
- PostgreSQL and original CSV values matched exactly.
- No ETL discrepancies were identified.

### Data Handling Decision

- Classified as a source-data category translation gap.
- Original Portuguese category values were preserved.
- No artificial English translations were created.
- All original product records were retained.
- Downstream category analysis should account for unmapped categories.

## Unmatched Customer ZIP Code Investigation

During customer-to-geolocation validation, 157 unique customer ZIP
codes were not found in the geolocation dataset.

### Validation Results

| Metric | Result |
|---|---:|
| Unique customer ZIP codes | 14,994 |
| Unique geolocation ZIP codes | 19,015 |
| Matched ZIP codes | 14,837 |
| Unmatched ZIP codes | 157 |
| Affected customers | 278 |

### State-wise Impact

- DF: 67 ZIP codes, 171 customers
- SP: 14 ZIP codes, 15 customers
- RJ: 10 ZIP codes, 13 customers
- PR: 10 ZIP codes, 11 customers
- MG: 11 ZIP codes, 11 customers
- Other states: 45 ZIP codes, 57 customers

### Investigation

- Unmatched ZIP codes were identified using a left join.
- City, state, and affected customer counts were investigated.
- The original customer and geolocation CSV files were independently checked using Python.
- All 157 unmatched ZIP codes were confirmed in the original customer CSV.
- None of these ZIP codes were found in the original geolocation CSV.
- PostgreSQL and original CSV results matched exactly.

### Data Handling Decision

- Classified as a source-data geolocation coverage gap.
- No customer records were deleted or modified.
- No artificial coordinates were assigned.
- Original ZIP codes were preserved.
- Geographic analysis should account for customers without matching geolocation records.

## Unmatched Seller ZIP Code Investigation

During seller-to-geolocation validation, 7 unique seller ZIP codes
were not found in the geolocation dataset.

### Validation Results

| Metric | Result |
|---|---:|
| Unique seller ZIP codes | 2,246 |
| Matched ZIP codes | 2,239 |
| Unmatched ZIP codes | 7 |
| Affected sellers | 7 |

### State-wise Impact

| State | Unmatched ZIP Codes |
|---|---:|
| SP | 2 |
| MG | 1 |
| DF | 2 |
| PR | 1 |
| RS | 1 |
| Total | 7 |

### Investigation

- All 7 unmatched ZIP codes were identified using a left join.
- Seller city and state information was examined.
- The original seller and geolocation CSV files were independently checked using Python.
- All 7 unmatched ZIP codes were confirmed in the original seller CSV.
- None of these ZIP codes were found in the original geolocation CSV.
- PostgreSQL and original CSV results matched exactly.

### Data Handling Decision

- Classified as a source-data geolocation coverage gap.
- No seller records were deleted or modified.
- No artificial coordinates were assigned.
- Original ZIP codes were preserved.
- Geographic analysis should account for sellers without matching geolocation records.

## Conflicting City Labels at Identical Coordinates

During geolocation validation, 231 ZIP-state-coordinate groups
contained multiple normalized city labels.

### Sample Investigation

| ZIP Code | State | City Labels |
|---|---|---|
| 71901 | DF | brasilia, brasília, taguatinga |
| 71925 | DF | brasilia, taguatinga |
| 28950 | RJ | armacao de buzios, armacao dos buzios, armação dos búzios |

### Original CSV Verification

- Original CSV coordinates were rounded to 8 decimal places
  to match PostgreSQL precision.
- All three investigated coordinate groups were successfully matched.
- The original CSV contained the same conflicting city labels.
- PostgreSQL and original CSV findings matched.

### Findings

- Accent and spelling variations exist in city names.
- Some coordinate groups contain different locality labels.
- These inconsistencies originate in the source geolocation dataset.

### Data Handling Decision

- Original city labels were preserved.
- No city names were automatically replaced.
- No geographic coordinates were modified.
- ZIP, state, and coordinates remain available for geographic analysis.
- City-level analysis should account for inconsistent locality labels.


## Geolocation Geographic Boundary Investigation

An approximate geographic boundary check was performed to identify
potentially suspicious geolocation coordinates.

### Boundary Criteria

- Latitude: -34 to 6
- Longitude: -74 to -28

These are approximate screening boundaries, not precise
administrative boundaries of Brazil.

### Validation Results

| Metric | Result |
|---|---:|
| Total geolocation records | 1,000,163 |
| Records outside latitude range | 31 |
| Records outside longitude range | 26 |
| Records outside either range | 31 |
| Records outside both ranges | 26 |
| Unique suspicious combinations | 27 |

### Duplicate Investigation

- 31 suspicious records were grouped into 27 unique combinations.
- ZIP 68275 had one combination repeated 3 times.
- ZIP 83252 had one combination repeated 2 times.
- ZIP 98780 had one combination repeated 2 times.

### Original CSV Verification

- The original geolocation CSV was independently checked using Python.
- PostgreSQL and original CSV counts matched exactly.
- Both sources identified 31 records outside either boundary.
- Both sources identified 26 records outside both boundaries.
- 27 unique suspicious combinations were identified.

### Data Handling Decision

- Classified as potential source-data geographic anomalies.
- No coordinates were changed or deleted.
- No artificial coordinates were assigned.
- Original records were preserved.
- Geographic analysis should exclude or separately flag suspicious
  coordinates when appropriate.

  ## ZIP Codes Associated with Multiple States

### Investigation

Eight geolocation ZIP codes were identified with records
associated with two different state codes.

All eight ZIP codes were verified against the original
Olist geolocation CSV. PostgreSQL record counts matched
the original CSV exactly.

### Coordinate Distance Analysis

The anomalous record coordinates were compared against
the record-count-weighted geographic centroid of the
dominant state cluster for each ZIP code.

| ZIP Code | Dominant State | Anomalous State | Distance (km) |
|----------|----------------|-----------------|---------------|
| 02116 | SP | RN | 0.60 |
| 04011 | SP | AC | 0.20 |
| 21550 | RJ | AC | 0.60 |
| 23056 | RJ | AC | 0.17 |
| 72915 | GO | DF | 418.50 |
| 78557 | MT | RO | 0.28 |
| 79750 | MS | RS | 0.77 |
| 80630 | PR | SC | 155.33 |

### Findings

- Six anomalous records have coordinates close to their
  dominant geographic clusters, suggesting possible
  state or city-label inconsistencies.
- ZIP 72915 has a coordinate approximately 418.50 km
  from its dominant cluster.
- ZIP 80630 has a coordinate approximately 155.33 km
  from its dominant cluster.
- All eight anomalies are present in the original CSV.

### Data Handling Decision

These records are treated as source-data quality issues.
No state labels, ZIP codes, city names, or coordinates
were modified or deleted.

Any downstream geographic analysis should consider
these inconsistencies and apply appropriate validation
or exclusion rules where necessary.

## Overall Data Quality Validation Conclusion

The Olist dataset contains 1,550,922 records across
nine source tables. All source record counts were
reconciled with PostgreSQL after loading.

Key data quality investigations covered:

- Missing values and duplicate records
- Referential integrity
- Timestamp inconsistencies
- Product and category mapping gaps
- Customer and seller ZIP coverage
- Geolocation duplicates and geographic anomalies
- Payment and freight anomalies
- ZIP codes associated with multiple states

All identified issues were investigated against the
original source CSV files wherever applicable.

Source-data anomalies were documented and preserved
without silently modifying or deleting original records.

The validated dataset is ready for downstream analytical
work, with documented limitations considered during
analysis and interpretation.

## Final Olist Database Reconciliation Audit

### Row Count Reconciliation

All nine Olist PostgreSQL tables were reconciled
against their original source CSV record counts.

- Total records: 1,550,922
- Tables reconciled: 9/9
- Record count mismatches: 0

### Referential Integrity

All six relationship checks passed with zero orphan records:

- Orders to Customers
- Order Items to Orders
- Order Items to Products
- Order Items to Sellers
- Payments to Orders
- Reviews to Orders

### Required-Field Missing Value Audit

All nine tables were checked for missing values in
their required fields.

Previously investigated product missing values
were reconfirmed and matched the documented findings.

### Final Decision

The final database reconciliation confirmed that
all source record counts match PostgreSQL.

All six referential integrity checks returned
zero orphan records.

Previously identified missing values and source-data
anomalies remain documented and preserved.

The Olist dataset is considered reconciled and ready
for downstream analysis, subject to its documented
data quality limitations.