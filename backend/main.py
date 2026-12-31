
from fastapi import FastAPI
from backend.database import get_db_connection
from datetime import datetime, timedelta
from fastapi import Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SupplyChainIQ API",
    description="Supply Chain Analytics and Intelligence Platform",
    version="1.0.0"
)

origins = [
    "https://supply-chain-iq-ebon.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def get_date_range(cursor, period: str):
    """
    Calculate the selected date range using
    the latest order date in the Olist dataset.
    """

    periods = {
        "7d": 7,
        "30d": 30,
        "90d": 90,
        "all": None
    }

    if period not in periods:
        raise ValueError("Invalid date period")

    cursor.execute("""
        SELECT MAX(order_purchase_timestamp)
        FROM olist.orders;
    """)

    latest_date = cursor.fetchone()[0]

    if latest_date is None:
        return None, None

    days = periods[period]

    if days is None:
        return None, latest_date

    start_date = latest_date - timedelta(days=days)

    return start_date, latest_date

@app.get("/")
def home():
    return {
        "message": "Welcome to SupplyChainIQ API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "application": "SupplyChainIQ"
    }


@app.get("/db-status")
def database_status():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT current_database();")
        database_name = cursor.fetchone()[0]
        cursor.close()

        return {
            "status": "Connected",
            "database": database_name
        }
    finally:
        connection.close()


@app.get("/api/overview")
def get_overview():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                total_sales_units,
                total_products,
                total_stores,
                average_daily_sales,
                forecast_horizon_days,
                forecast_total_units,
                inventory_policy,
                total_inventory_cost,
                generated_at
            FROM analytics.demand_overview
            ORDER BY generated_at DESC
            LIMIT 1;
        """)

        result = cursor.fetchone()
        cursor.close()

        if result is None:
            return {"message": "No overview data available"}

        return {
            "total_sales_units": result[0],
            "total_products": result[1],
            "total_stores": result[2],
            "average_daily_sales": float(result[3]),
            "forecast_horizon_days": result[4],
            "forecast_total_units": float(result[5]),
            "inventory_policy": result[6],
            "total_inventory_cost": float(result[7]),
            "generated_at": result[8].isoformat()
        }

    finally:
        connection.close()


@app.get("/api/logistics")
def get_logistics(period: str = "all"):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        start_date, end_date = get_date_range(cursor, period)

        cursor.execute("""
            WITH filtered_orders AS (
                SELECT *
                FROM olist.orders
                WHERE (
                    %s IS NULL
                    OR order_purchase_timestamp >= %s
                )
                AND order_purchase_timestamp <= %s
            ),

            delivery_metrics AS (
                SELECT
                    COUNT(*) AS total_orders,

                    COUNT(*) FILTER (
                        WHERE order_status = 'delivered'
                    ) AS delivered_orders,

                    AVG(
                        EXTRACT(
                            EPOCH FROM (
                                order_delivered_customer_date
                                - order_purchase_timestamp
                            )
                        ) / 86400
                    ) FILTER (
                        WHERE order_status = 'delivered'
                          AND order_delivered_customer_date IS NOT NULL
                    ) AS average_delivery_days,

                    AVG(
                        EXTRACT(
                            EPOCH FROM (
                                order_estimated_delivery_date
                                - order_purchase_timestamp
                            )
                        ) / 86400
                    ) AS average_estimated_days,

                    COUNT(*) FILTER (
                        WHERE order_status = 'delivered'
                          AND order_delivered_customer_date >
                              order_estimated_delivery_date
                    ) AS late_orders,

                    COUNT(*) FILTER (
                        WHERE order_status = 'delivered'
                          AND order_delivered_customer_date <=
                              order_estimated_delivery_date
                    ) AS early_orders

                FROM filtered_orders
            ),

            payment_metrics AS (
                SELECT SUM(p.payment_value) AS total_payment_value
                FROM olist.payments p
                INNER JOIN filtered_orders o
                    ON p.order_id = o.order_id
            ),

            review_metrics AS (
                SELECT AVG(r.review_score) AS average_review_score
                FROM olist.reviews r
                INNER JOIN filtered_orders o
                    ON r.order_id = o.order_id
            )

            SELECT
                d.total_orders,
                d.delivered_orders,
                d.average_delivery_days,
                d.average_estimated_days,

                CASE
                    WHEN d.delivered_orders > 0
                    THEN d.late_orders * 100.0 / d.delivered_orders
                    ELSE 0
                END,

                CASE
                    WHEN d.delivered_orders > 0
                    THEN d.early_orders * 100.0 / d.delivered_orders
                    ELSE 0
                END,

                r.average_review_score,
                p.total_payment_value

            FROM delivery_metrics d
            CROSS JOIN payment_metrics p
            CROSS JOIN review_metrics r;
        """, (start_date, start_date, end_date))

        result = cursor.fetchone()
        cursor.close()

        return {
            "total_orders": result[0],
            "delivered_orders": result[1],
            "average_delivery_days": float(result[2] or 0),
            "average_estimated_days": float(result[3] or 0),
            "late_delivery_percentage": float(result[4] or 0),
            "early_delivery_percentage": float(result[5] or 0),
            "average_review_score": float(result[6] or 0),
            "total_payment_value": float(result[7] or 0),
            "period": period,
            "start_date": start_date.isoformat() if start_date else None,
            "end_date": end_date.isoformat()
        }

    finally:
        connection.close()


@app.get("/api/payments")
def get_payments(period: str = "all"):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()
        
        start_date, end_date = get_date_range(cursor, period)

        cursor.execute("""
    WITH filtered_orders AS (
        SELECT order_id
        FROM olist.orders
        WHERE (
            %s IS NULL
            OR order_purchase_timestamp >= %s
        )
        AND order_purchase_timestamp <= %s
    ),

    filtered_payments AS (
        SELECT p.*
        FROM olist.payments p
        INNER JOIN filtered_orders o
            ON p.order_id = o.order_id
    ),

    payment_summary AS (
        SELECT
            COUNT(*) AS total_payment_records,
            COUNT(DISTINCT order_id) AS unique_payment_orders,
            SUM(payment_value) AS total_payment_value,

            COUNT(*) FILTER (
                WHERE payment_type = 'credit_card'
            ) AS credit_card_count,

            COUNT(*) FILTER (
                WHERE payment_type = 'boleto'
            ) AS boleto_count,

            COUNT(*) FILTER (
                WHERE payment_type = 'voucher'
            ) AS voucher_count,

            COUNT(*) FILTER (
                WHERE payment_type = 'debit_card'
            ) AS debit_card_count

        FROM filtered_payments
    ),

    multiple_payments AS (
        SELECT COUNT(*) AS multiple_payment_orders
        FROM (
            SELECT order_id
            FROM filtered_payments
            GROUP BY order_id
            HAVING COUNT(*) > 1
        ) multiple_orders
    ),

    order_payment_totals AS (
        SELECT
            order_id,
            SUM(payment_value) AS payment_total
        FROM filtered_payments
        GROUP BY order_id
    ),

    order_item_totals AS (
        SELECT
            oi.order_id,
            SUM(oi.price + oi.freight_value) AS order_total
        FROM olist.order_items oi
        INNER JOIN filtered_orders o
            ON oi.order_id = o.order_id
        GROUP BY oi.order_id
    ),

    mismatch_summary AS (
        SELECT
            COUNT(*) FILTER (
                WHERE ABS(p.payment_total - i.order_total) > 0.01
            ) AS payment_mismatch_orders
        FROM order_payment_totals p
        INNER JOIN order_item_totals i
            ON p.order_id = i.order_id
    )

    SELECT
        ps.total_payment_records,
        ps.unique_payment_orders,
        COALESCE(ps.total_payment_value, 0),

        CASE
            WHEN ps.total_payment_records > 0
            THEN ps.credit_card_count * 100.0
                 / ps.total_payment_records
            ELSE 0
        END,

        CASE
            WHEN ps.total_payment_records > 0
            THEN ps.boleto_count * 100.0
                 / ps.total_payment_records
            ELSE 0
        END,

        CASE
            WHEN ps.total_payment_records > 0
            THEN ps.voucher_count * 100.0
                 / ps.total_payment_records
            ELSE 0
        END,

        CASE
            WHEN ps.total_payment_records > 0
            THEN ps.debit_card_count * 100.0
                 / ps.total_payment_records
            ELSE 0
        END,

        mp.multiple_payment_orders,
        ms.payment_mismatch_orders,

        CASE
            WHEN ps.unique_payment_orders > 0
            THEN (
                ps.unique_payment_orders
                - ms.payment_mismatch_orders
            ) * 100.0 / ps.unique_payment_orders
            ELSE 0
        END,

        CURRENT_TIMESTAMP

    FROM payment_summary ps
    CROSS JOIN multiple_payments mp
    CROSS JOIN mismatch_summary ms;

""", (start_date, start_date, end_date))
        result = cursor.fetchone()
        cursor.close()

        if result is None:
            return {"message": "No payment data available"}

        return {
            "total_payment_records": result[0],
            "unique_payment_orders": result[1],
            "total_payment_value": float(result[2]),
            "credit_card_percentage": float(result[3]),
            "boleto_percentage": float(result[4]),
            "voucher_percentage": float(result[5]),
            "debit_card_percentage": float(result[6]),
            "multiple_payment_orders": result[7],
            "payment_mismatch_orders": result[8],
            "exact_payment_match_percentage": float(result[9]),
            "generated_at": result[10].isoformat(),
"period": period,
"start_date": start_date.isoformat() if start_date else None,
"end_date": end_date.isoformat()
        }

    finally:
        connection.close()

@app.get("/api/routes")
def get_route_performance(period: str = "all"):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        # Get selected date range
        start_date, end_date = get_date_range(cursor, period)

        cursor.execute("""
            WITH filtered_orders AS (
                SELECT
                    order_id,
                    customer_id,
                    order_purchase_timestamp,
                    order_delivered_customer_date,
                    order_estimated_delivery_date
                FROM olist.orders
                WHERE order_status = 'delivered'
                  AND (%s IS NULL OR order_purchase_timestamp >= %s)
                  AND order_purchase_timestamp <= %s
            ),

            review_scores AS (
                SELECT
                    order_id,
                    AVG(review_score) AS average_review_score
                FROM olist.reviews
                GROUP BY order_id
            ),

            delivered_metrics AS (
                SELECT
                    fo.order_id,
                    fo.customer_id,

                    EXTRACT(
                        EPOCH FROM (
                            fo.order_delivered_customer_date
                            - fo.order_purchase_timestamp
                        )
                    ) / 86400.0 AS actual_delivery_days,

                    (
                        fo.order_delivered_customer_date::date
                        - fo.order_estimated_delivery_date::date
                    ) AS delivery_delay_days,

                    CASE
                        WHEN fo.order_delivered_customer_date IS NULL
                          OR fo.order_estimated_delivery_date IS NULL
                            THEN 'Unknown'
                        WHEN fo.order_delivered_customer_date::date
                             < fo.order_estimated_delivery_date::date
                            THEN 'Early'
                        WHEN fo.order_delivered_customer_date::date
                             = fo.order_estimated_delivery_date::date
                            THEN 'On Time'
                        ELSE 'Late'
                    END AS delivery_status,

                    rs.average_review_score

                FROM filtered_orders fo
                LEFT JOIN review_scores rs
                    ON fo.order_id = rs.order_id
            ),

            seller_order_metrics AS (
                SELECT
                    oi.order_id,
                    oi.seller_id,
                    SUM(oi.freight_value) AS seller_freight_value
                FROM olist.order_items oi
                INNER JOIN filtered_orders fo
                    ON oi.order_id = fo.order_id
                GROUP BY
                    oi.order_id,
                    oi.seller_id
            ),

            zip_coordinates AS (
                SELECT
                    geolocation_zip_code_prefix,
                    AVG(geolocation_lat) AS latitude,
                    AVG(geolocation_lng) AS longitude
                FROM olist.geolocation
                GROUP BY geolocation_zip_code_prefix
            ),

            route_base AS (
                SELECT
                    s.seller_state,
                    c.customer_state,

                    CASE
                        WHEN s.seller_state = c.customer_state
                            THEN 'Intra-State'
                        ELSE 'Inter-State'
                    END AS route_type,

                    dm.order_id,
                    dm.delivery_status,
                    dm.delivery_delay_days,
                    dm.actual_delivery_days,
                    dm.average_review_score,
                    som.seller_freight_value,

                    CASE
                        WHEN sz.latitude IS NULL
                          OR sz.longitude IS NULL
                          OR cz.latitude IS NULL
                          OR cz.longitude IS NULL
                        THEN NULL

                        ELSE
                            2 * 6371 * ASIN(
                                SQRT(
                                    LEAST(
                                        1.0,
                                        GREATEST(
                                            0.0,
                                            POWER(
                                                SIN(
                                                    RADIANS(
                                                        cz.latitude::double precision
                                                        - sz.latitude::double precision
                                                    ) / 2
                                                ), 2
                                            )
                                            +
                                            COS(RADIANS(
                                                sz.latitude::double precision
                                            ))
                                            *
                                            COS(RADIANS(
                                                cz.latitude::double precision
                                            ))
                                            *
                                            POWER(
                                                SIN(
                                                    RADIANS(
                                                        cz.longitude::double precision
                                                        - sz.longitude::double precision
                                                    ) / 2
                                                ), 2
                                            )
                                        )
                                    )
                                )
                            )
                    END AS estimated_distance_km

                FROM seller_order_metrics som

                INNER JOIN delivered_metrics dm
                    ON som.order_id = dm.order_id

                INNER JOIN olist.sellers s
                    ON som.seller_id = s.seller_id

                INNER JOIN olist.customers c
                    ON dm.customer_id = c.customer_id

                LEFT JOIN olist.sellers seller_location
                    ON som.seller_id = seller_location.seller_id

                LEFT JOIN zip_coordinates sz
                    ON seller_location.seller_zip_code_prefix =
                       sz.geolocation_zip_code_prefix

                LEFT JOIN zip_coordinates cz
                    ON c.customer_zip_code_prefix =
                       cz.geolocation_zip_code_prefix
            ),

            route_summary AS (
                SELECT
                    seller_state,
                    customer_state,
                    route_type,

                    COUNT(order_id) AS total_orders,

                    AVG(actual_delivery_days)
                        AS average_delivery_days,

                    AVG(delivery_delay_days) AS average_delay_days,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'Late'
                    ) * 100.0 / NULLIF(COUNT(*), 0)
                        AS late_delivery_percentage,

                    AVG(seller_freight_value)
                        AS average_freight,

                    AVG(average_review_score)
                        AS average_review_score,

                    AVG(estimated_distance_km)
                        AS estimated_distance_km

                FROM route_base

                GROUP BY
                    seller_state,
                    customer_state,
                    route_type
            )

            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY seller_state, customer_state
                ) AS route_id,
                seller_state,
                customer_state,
                route_type,
                total_orders,
                average_delivery_days,
                average_delay_days,
                late_delivery_percentage,
                average_freight,
                average_review_score,
                estimated_distance_km,
                CURRENT_TIMESTAMP AS generated_at

            FROM route_summary
            ORDER BY route_id;
        """, (start_date, start_date, end_date))

        results = cursor.fetchall()
        cursor.close()

        return {
            "total_routes": len(results),
            "period": period,
            "start_date": (
                start_date.isoformat() if start_date else None
            ),
            "end_date": (
                end_date.isoformat() if end_date else None
            ),
            "routes": [
                {
                    "route_id": row[0],
                    "seller_state": row[1],
                    "customer_state": row[2],
                    "route_type": row[3],
                    "total_orders": row[4],
                    "average_delivery_days": (
                        float(row[5]) if row[5] is not None else None
                    ),
                    "average_delay_days": (
                        float(row[6]) if row[6] is not None else None
                    ),
                    "late_delivery_percentage": (
                        float(row[7]) if row[7] is not None else None
                    ),
                    "average_freight": (
                        float(row[8]) if row[8] is not None else None
                    ),
                    "average_review_score": (
                        float(row[9]) if row[9] is not None else None
                    ),
                    "estimated_distance_km": (
                        float(row[10]) if row[10] is not None else None
                    ),
                    "generated_at": row[11].isoformat()
                }
                for row in results
            ]
        }

    finally:
        connection.close()


@app.get("/api/categories")
def get_category_performance(period: str = "all"):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        start_date, end_date = get_date_range(cursor, period)

        cursor.execute("""
            WITH filtered_orders AS (
                SELECT
                    order_id,
                    order_purchase_timestamp,
                    order_delivered_customer_date,
                    order_estimated_delivery_date
                FROM olist.orders
                WHERE order_status = 'delivered'
                  AND (%s IS NULL OR order_purchase_timestamp >= %s)
                  AND order_purchase_timestamp <= %s
            ),

            review_scores AS (
                SELECT
                    order_id,
                    AVG(review_score) AS average_review_score
                FROM olist.reviews
                GROUP BY order_id
            ),

            delivered_order_items AS (
                SELECT
                    oi.order_id,
                    oi.product_id,
                    oi.price,
                    oi.freight_value,
                    pt.product_category_name,
                    pct.product_category_name_english,

                    EXTRACT(
                        EPOCH FROM (
                            fo.order_delivered_customer_date
                            - fo.order_purchase_timestamp
                        )
                    ) / 86400.0 AS actual_delivery_days,

                    (
                        fo.order_delivered_customer_date::date
                        - fo.order_estimated_delivery_date::date
                    ) AS delivery_delay_days,

                    CASE
                        WHEN fo.order_delivered_customer_date IS NULL
                          OR fo.order_estimated_delivery_date IS NULL
                            THEN 'Unknown'
                        WHEN fo.order_delivered_customer_date::date
                             < fo.order_estimated_delivery_date::date
                            THEN 'Early'
                        WHEN fo.order_delivered_customer_date::date
                             = fo.order_estimated_delivery_date::date
                            THEN 'On Time'
                        ELSE 'Late'
                    END AS delivery_status,

                    rs.average_review_score

                FROM olist.order_items oi

                INNER JOIN filtered_orders fo
                    ON oi.order_id = fo.order_id

                INNER JOIN olist.products pt
                    ON oi.product_id = pt.product_id

                LEFT JOIN olist.category_translation pct
                    ON pt.product_category_name =
                       pct.product_category_name

                LEFT JOIN review_scores rs
                    ON oi.order_id = rs.order_id

                WHERE pct.product_category_name_english IS NOT NULL
            ),

            category_summary AS (
                SELECT
                    product_category_name,
                    product_category_name_english,

                    COUNT(order_id) AS total_order_items,

                    AVG(actual_delivery_days)
                        AS average_delivery_days,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'Late'
                    ) * 100.0
                    /
                    NULLIF(
                        COUNT(*) FILTER (
                            WHERE delivery_status IN (
                                'Late', 'Early', 'On Time'
                            )
                        ),
                        0
                    ) AS late_delivery_percentage,

                    AVG(freight_value) AS average_freight,

                    AVG(average_review_score)
                        AS average_review_score

                FROM delivered_order_items

                GROUP BY
                    product_category_name,
                    product_category_name_english
            )

            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY product_category_name_english
                ) AS category_id,
                product_category_name,
                product_category_name_english,
                total_order_items,
                average_delivery_days,
                late_delivery_percentage,
                average_freight,
                average_review_score,
                CURRENT_TIMESTAMP AS generated_at

            FROM category_summary
            ORDER BY category_id;
        """, (start_date, start_date, end_date))

        results = cursor.fetchall()
        cursor.close()

        return {
            "total_categories": len(results),
            "period": period,
            "start_date": (
                start_date.isoformat() if start_date else None
            ),
            "end_date": (
                end_date.isoformat() if end_date else None
            ),
            "categories": [
                {
                    "category_id": row[0],
                    "product_category_name": row[1],
                    "product_category_name_english": row[2],
                    "total_order_items": row[3],
                    "average_delivery_days": (
                        float(row[4]) if row[4] is not None else None
                    ),
                    "late_delivery_percentage": (
                        float(row[5]) if row[5] is not None else None
                    ),
                    "average_freight": (
                        float(row[6]) if row[6] is not None else None
                    ),
                    "average_review_score": (
                        float(row[7]) if row[7] is not None else None
                    ),
                    "generated_at": row[8].isoformat()
                }
                for row in results
            ]
        }

    finally:
        connection.close()

        

@app.get("/api/inventory")
def get_inventory():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        # Policy-wise inventory summary
        cursor.execute("""
            SELECT
                policy_name,
                COUNT(*) AS total_records,
                COUNT(DISTINCT item_id) AS total_products,
                COUNT(DISTINCT store_id) AS total_stores,
                SUM(demand_units) AS total_demand,
                SUM(fulfilled_units) AS total_fulfilled,
                SUM(unmet_demand) AS total_unmet_demand,
                ROUND(SUM(holding_cost), 2) AS holding_cost,
                ROUND(SUM(ordering_cost), 2) AS ordering_cost,
                ROUND(SUM(stockout_cost), 2) AS stockout_cost,
                ROUND(SUM(total_cost), 2) AS total_cost
            FROM m5.fact_inventory_simulation
            GROUP BY policy_name
            ORDER BY policy_name;
        """)

        summary_results = cursor.fetchall()

        policies = [
            {
                "policy_name": row[0],
                "total_records": row[1],
                "total_products": row[2],
                "total_stores": row[3],
                "total_demand": row[4],
                "total_fulfilled": row[5],
                "total_unmet_demand": row[6],
                "holding_cost": float(row[7]),
                "ordering_cost": float(row[8]),
                "stockout_cost": float(row[9]),
                "total_cost": float(row[10])
            }
            for row in summary_results
        ]

        # Daily comparison between inventory policies
        cursor.execute("""
            SELECT
                simulation_date,
                policy_name,
                SUM(demand_units),
                SUM(fulfilled_units),
                SUM(unmet_demand),
                ROUND(SUM(total_cost), 2),
                ROUND(AVG(ending_inventory), 2)
            FROM m5.fact_inventory_simulation
            GROUP BY simulation_date, policy_name
            ORDER BY simulation_date, policy_name;
        """)

        daily_results = cursor.fetchall()
        cursor.close()

        daily_comparison = [
            {
                "simulation_date": row[0].isoformat(),
                "policy_name": row[1],
                "demand_units": row[2],
                "fulfilled_units": row[3],
                "unmet_demand": row[4],
                "total_cost": float(row[5]),
                "average_ending_inventory": float(row[6])
            }
            for row in daily_results
        ]

        return {
            "total_policies": len(policies),
            "policies": policies,
            "daily_comparison": daily_comparison,
            "assumptions": {
                "lead_time_days": 7,
                "review_interval_days": 7,
                "service_level_percentage": 95
            }
        }

    finally:
        connection.close()
        
@app.get("/api/forecast")
def get_forecast():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        # Overall forecast summary
        cursor.execute("""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT item_id) AS total_products,
                COUNT(DISTINCT store_id) AS total_stores,
                MIN(forecast_date) AS start_date,
                MAX(forecast_date) AS end_date,
                SUM(predicted_sales) AS total_forecast_units,
                AVG(predicted_sales) AS average_daily_units
            FROM m5.fact_forecast;
        """)

        summary = cursor.fetchone()

        # Daily demand forecast
        cursor.execute("""
            SELECT
                forecast_date,
                SUM(predicted_sales) AS predicted_units
            FROM m5.fact_forecast
            GROUP BY forecast_date
            ORDER BY forecast_date;
        """)

        daily_results = cursor.fetchall()

        # Product-wise forecast
        cursor.execute("""
            SELECT
                item_id,
                SUM(predicted_sales) AS predicted_units,
                AVG(predicted_sales) AS average_daily_units
            FROM m5.fact_forecast
            GROUP BY item_id
            ORDER BY predicted_units DESC;
        """)

        product_results = cursor.fetchall()
        cursor.close()

        return {
            "summary": {
                "total_records": summary[0],
                "total_products": summary[1],
                "total_stores": summary[2],
                "start_date": summary[3].isoformat() if summary[3] else None,
                "end_date": summary[4].isoformat() if summary[4] else None,
                "total_forecast_units": float(summary[5] or 0),
                "average_daily_units": float(summary[6] or 0)
            },
            "daily_forecast": [
                {
                    "forecast_date": row[0].isoformat(),
                    "predicted_units": float(row[1])
                }
                for row in daily_results
            ],
            "product_forecast": [
                {
                    "item_id": row[0],
                    "predicted_units": float(row[1]),
                    "average_daily_units": float(row[2])
                }
                for row in product_results
            ]
        }

    finally:
        connection.close()

@app.get("/api/notifications")
def get_notifications():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()
        notifications = []

        # 1. Payment mismatch alert
        cursor.execute("""
            SELECT
                payment_mismatch_orders,
                exact_payment_match_percentage,
                generated_at
            FROM analytics.payment_overview
            ORDER BY generated_at DESC
            LIMIT 1;
        """)

        payment = cursor.fetchone()

        if payment and payment[0] and payment[0] > 0:
            notifications.append({
                "id": "payment-mismatch",
                "category": "Payments",
                "severity": "warning",
                "title": "Payment mismatches detected",
                "message": (
                    f"{payment[0]} payment orders have mismatched "
                    f"amounts. Payment match accuracy is "
                    f"{float(payment[1]):.2f}%."
                ),
                "value": payment[0],
                "generated_at": payment[2].isoformat()
            })

        # 2. High-risk route alerts
        cursor.execute("""
            SELECT
                route_id,
                seller_state,
                customer_state,
                total_orders,
                late_delivery_percentage,
                generated_at
            FROM analytics.route_performance
            WHERE late_delivery_percentage >= 15
              AND total_orders >= 10
            ORDER BY late_delivery_percentage DESC
            LIMIT 5;
        """)

        route_results = cursor.fetchall()

        for row in route_results:
            notifications.append({
                "id": f"route-{row[0]}",
                "category": "Logistics",
                "severity": "warning",
                "title": "High late-delivery route",
                "message": (
                    f"Route {row[1]} → {row[2]} has a "
                    f"{float(row[4]):.2f}% late-delivery rate "
                    f"across {row[3]} orders."
                ),
                "value": float(row[4]),
                "generated_at": row[5].isoformat()
            })

        # 3. Seller delivery performance alerts
        cursor.execute("""
            SELECT
                seller_id,
                seller_city,
                seller_state,
                total_orders,
                late_delivery_percentage,
                generated_at
            FROM analytics.seller_performance
            WHERE late_delivery_percentage >= 15
              AND total_orders >= 20
            ORDER BY late_delivery_percentage DESC
            LIMIT 5;
        """)

        seller_results = cursor.fetchall()

        for row in seller_results:
            notifications.append({
                "id": f"seller-delay-{row[0]}",
                "category": "Seller Performance",
                "severity": "warning",
                "title": "Seller delivery delays",
                "message": (
                    f"Seller in {row[1]}, {row[2]} has a "
                    f"{float(row[4]):.2f}% late-delivery rate "
                    f"across {row[3]} orders."
                ),
                "value": float(row[4]),
                "generated_at": row[5].isoformat()
            })

        # 4. Low seller review score alerts
        cursor.execute("""
            SELECT
                seller_id,
                seller_city,
                seller_state,
                delivered_orders,
                average_review_score,
                generated_at
            FROM analytics.seller_performance
            WHERE average_review_score <= 3.5
              AND delivered_orders >= 20
            ORDER BY average_review_score ASC
            LIMIT 5;
        """)

        low_rating_results = cursor.fetchall()

        for row in low_rating_results:
            notifications.append({
                "id": f"seller-rating-{row[0]}",
                "category": "Customer Experience",
                "severity": "critical",
                "title": "Low seller review score",
                "message": (
                    f"Seller in {row[1]}, {row[2]} has an "
                    f"average review score of "
                    f"{float(row[4]):.2f}/5 across "
                    f"{row[3]} delivered orders."
                ),
                "value": float(row[4]),
                "generated_at": row[5].isoformat()
            })

        cursor.close()

        return {
            "total_notifications": len(notifications),
            "warning_count": sum(
                1 for item in notifications
                if item["severity"] == "warning"
            ),
            "critical_count": sum(
                1 for item in notifications
                if item["severity"] == "critical"
            ),
            "notifications": notifications
        }

    finally:
        connection.close()

@app.get("/api/sellers")
def get_seller_performance(
    period: str = Query("all", pattern="^(7d|30d|90d|all)$")
):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        start_date, latest_date = get_date_range(cursor, period)

        if latest_date is None:
            return {
                "period": period,
                "total_sellers": 0,
                "sellers": []
            }

        cursor.execute("""
            WITH order_review_avg AS (
                SELECT
                    order_id,
                    AVG(review_score) AS average_review_score
                FROM olist.reviews
                GROUP BY order_id
            ),

            delivered_analysis AS (
                SELECT
                    order_id,
                    order_purchase_timestamp,
                    order_delivered_customer_date,
                    order_estimated_delivery_date,

                    EXTRACT(EPOCH FROM (
                        order_delivered_customer_date
                        - order_purchase_timestamp
                    )) / 86400.0 AS actual_delivery_days,

                    (
                        order_delivered_customer_date::date
                        - order_estimated_delivery_date::date
                    ) AS delivery_delay_days

                FROM olist.orders

                WHERE order_status = 'delivered'
                  AND order_delivered_customer_date IS NOT NULL
                  AND order_purchase_timestamp IS NOT NULL
                  AND (%s::timestamp IS NULL
                       OR order_purchase_timestamp >= %s)
                  AND order_purchase_timestamp <= %s
            ),

            seller_order_agg AS (
                SELECT
                    oi.order_id,
                    oi.seller_id,
                    COUNT(oi.order_item_id) AS seller_item_count,
                    SUM(oi.price) AS seller_product_value,
                    SUM(oi.freight_value) AS seller_freight_value

                FROM olist.order_items oi

                GROUP BY oi.order_id, oi.seller_id
            ),

            seller_order_metrics AS (
                SELECT
                    soa.seller_id,
                    soa.order_id,
                    soa.seller_item_count,
                    soa.seller_product_value,
                    soa.seller_freight_value,
                    da.actual_delivery_days,
                    da.delivery_delay_days,
                    ora.average_review_score,

                    CASE
                        WHEN da.delivery_delay_days > 0 THEN 'Late'
                        WHEN da.delivery_delay_days < 0 THEN 'Early'
                        WHEN da.delivery_delay_days = 0 THEN 'On Time'
                        ELSE 'Unknown'
                    END AS delivery_status

                FROM seller_order_agg soa

                INNER JOIN delivered_analysis da
                    ON soa.order_id = da.order_id

                LEFT JOIN order_review_avg ora
                    ON soa.order_id = ora.order_id
            ),

            seller_performance AS (
                SELECT
                    seller_id,

                    COUNT(DISTINCT order_id) AS total_orders,

                    SUM(seller_item_count) AS total_items,

                    SUM(seller_product_value) AS total_product_value,

                    SUM(seller_freight_value) AS total_freight_value,

                    AVG(seller_product_value) AS average_product_value,

                    AVG(seller_freight_value) AS average_freight,

                    AVG(actual_delivery_days) AS average_delivery_days,

                    AVG(delivery_delay_days) AS average_delay_days,

                    AVG(average_review_score) AS average_review_score,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'Late'
                    ) AS late_orders,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'Early'
                    ) AS early_orders,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'On Time'
                    ) AS on_time_orders,

                    COUNT(*) FILTER (
                        WHERE delivery_status = 'Unknown'
                    ) AS unknown_orders

                FROM seller_order_metrics

                GROUP BY seller_id
            )

            SELECT
                sp.seller_id,
                s.seller_city,
                s.seller_state,
                sp.total_orders,
                sp.total_orders AS delivered_orders,
                sp.late_orders,

                CASE
                    WHEN (sp.total_orders - sp.unknown_orders) > 0
                    THEN
                        sp.late_orders::numeric
                        / (sp.total_orders - sp.unknown_orders) * 100
                    ELSE NULL
                END AS late_delivery_percentage,

                sp.average_delivery_days,
                sp.average_review_score

            FROM seller_performance sp

            LEFT JOIN olist.sellers s
                ON sp.seller_id = s.seller_id

            ORDER BY sp.total_orders DESC;

        """, (start_date, start_date, latest_date))

        results = cursor.fetchall()

        return {
            "period": period,
            "start_date": start_date.isoformat() if start_date else None,
            "end_date": latest_date.isoformat(),
            "total_sellers": len(results),

            "sellers": [
                {
                    "seller_id": row[0],
                    "seller_city": row[1],
                    "seller_state": row[2],
                    "total_orders": row[3],
                    "delivered_orders": row[4],
                    "late_orders": row[5],

                    "late_delivery_percentage": (
                        float(row[6]) if row[6] is not None else None
                    ),

                    "average_delivery_days": (
                        float(row[7]) if row[7] is not None else None
                    ),

                    "average_review_score": (
                        float(row[8]) if row[8] is not None else None
                    )
                }
                for row in results
            ]
        }

    finally:
        connection.close()