
import { useEffect, useState } from "react";
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";

import {
  getLogistics,
  getPayments,
  getRoutes,
  getCategories,
  getSellers,
} from "./api";

import "./AnalyticsCharts.css";

const COLORS = ["#55745B", "#D58B55", "#A7B69D", "#B7A38C"];
const formatMetric = (value) =>
  Number(value ?? 0).toFixed(2);

function AnalyticsCharts() {
  const [data, setData] = useState({
    logistics: null,
    payments: null,
    routes: [],
    categories: [],
    sellers: [],
  });

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadAnalytics() {
      try {
        const [logistics, payments, routes, categories, sellers] =
          await Promise.all([
            getLogistics(),
            getPayments(),
            getRoutes(),
            getCategories(),
            getSellers(),
          ]);

        setData({
          logistics,
          payments,
          routes: routes.routes || [],
          categories: categories.categories || [],
          sellers: sellers.sellers || [],
        });
      } catch {
        setError("Unable to load analytics. Please check your backend.");
      } finally {
        setLoading(false);
      }
    }

    loadAnalytics();
  }, []);

  if (loading) {
    return <div className="analytics-message">Loading analytics...</div>;
  }

  if (error) {
    return <div className="analytics-error">{error}</div>;
  }

  const paymentData = [
    { name: "Credit Card", value: data.payments.credit_card_percentage },
    { name: "Boleto", value: data.payments.boleto_percentage },
    { name: "Voucher", value: data.payments.voucher_percentage },
    { name: "Debit Card", value: data.payments.debit_card_percentage },
  ];

  const sellerData = [...data.sellers]
    .filter((seller) => seller.late_delivery_percentage !== null)
    .sort(
      (a, b) =>
        b.late_delivery_percentage - a.late_delivery_percentage
    )
    .slice(0, 8)
    .map((seller) => ({
      name: `${seller.seller_city}, ${seller.seller_state} · ${seller.seller_id.slice(0, 6)}`,
      sellerId: seller.seller_id,
      late: seller.late_delivery_percentage,
      orders: seller.total_orders,
    }));

  const categoryData = [...data.categories]
    .sort((a, b) => b.total_order_items - a.total_order_items)
    .slice(0, 8)
    .map((category) => ({
      name: category.product_category_name_english.replaceAll("_", " "),
      orders: category.total_order_items,
      review: category.average_review_score,
    }));

  const routeData = [...data.routes]
    .sort((a, b) => b.total_orders - a.total_orders)
    .slice(0, 8)
    .map((route) => ({
      name: `${route.seller_state} → ${route.customer_state}`,
      delivery: route.average_delivery_days,
      late: route.late_delivery_percentage,
      shipments: route.total_orders,
    }));

  const logistics = data.logistics;
  const paymentMatch = Number(
  data.payments.exact_payment_match_percentage ?? 0
);

  return (
    <section className="analytics-section">
      <div className="analytics-title">
        <div>
          <div className="analytics-eyebrow">
            OPERATIONAL INTELLIGENCE
          </div>
          <h2>Business Analytics</h2>
          <p>
            Explore payment, logistics, seller and category performance.
          </p>
        </div>
      </div>

      <div className="logistics-grid">
        <div className="logistics-card">
          <span>Total Orders</span>
          <strong>{logistics.total_orders.toLocaleString("en-IN")}</strong>
        </div>

        <div className="logistics-card">
          <span>Delivered Orders</span>
          <strong>{logistics.delivered_orders.toLocaleString("en-IN")}</strong>
        </div>

        <div className="logistics-card">
          <span>Average Delivery</span>
          <strong>
  {formatMetric(logistics.average_delivery_days)} days
</strong>
        </div>

        <div className="logistics-card">
          <span>Late Deliveries</span>
          <strong>
  {formatMetric(logistics.late_delivery_percentage)}%
</strong>
        </div>

        <div className="logistics-card">
          <span>Average Review</span>
          <strong>
  {formatMetric(logistics.average_review_score)} / 5
</strong>
        </div>
      </div>

      <div className="charts-grid">
        {/* PAYMENT DISTRIBUTION */}
        <article className="chart-card">
          <div className="chart-heading">
            <h3>Payment Distribution</h3>
            <p>Share by payment method</p>
          </div>

          <ResponsiveContainer width="100%" height={280}>
            <PieChart>
              <Pie
                data={paymentData}
                dataKey="value"
                nameKey="name"
                cx="50%"
                cy="45%"
                innerRadius={68}
                outerRadius={100}
                paddingAngle={3}
                stroke="none"
              >
                {paymentData.map((entry, index) => (
                  <Cell key={entry.name} fill={COLORS[index]} />
                ))}
              </Pie>

              <text
                x="50%"
                y="41%"
                textAnchor="middle"
                dominantBaseline="middle"
                fill="#252A27"
                fontSize={22}
                fontWeight={700}
              >
                {paymentMatch.toFixed(2)}%
              </text>

              <text
                x="50%"
                y="49%"
                textAnchor="middle"
                dominantBaseline="middle"
                fill="#8A8B83"
                fontSize={10}
              >
                Payment match
              </text>

              <Tooltip
                formatter={(value) => [`${value}%`, "Share"]}
                contentStyle={{
                  borderRadius: "10px",
                  border: "1px solid #E9E4DA",
                }}
              />

              <Legend verticalAlign="bottom" />
            </PieChart>
          </ResponsiveContainer>
        </article>

        {/* SELLER PERFORMANCE */}
        <article className="chart-card">
          <div className="chart-heading">
            <h3>Seller Delivery Performance</h3>
            <p>Top 8 sellers by late delivery percentage</p>
          </div>

          <ResponsiveContainer width="100%" height={300}>
            <BarChart
              data={sellerData}
              layout="vertical"
              margin={{ left: 12, right: 20 }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                horizontal={false}
              />

              <XAxis
                type="number"
                tick={{ fontSize: 10 }}
                unit="%"
              />

              <YAxis
                type="category"
                dataKey="name"
                width={175}
                tick={{ fontSize: 10 }}
              />

              <Tooltip
                formatter={(value, name) => [`${value}%`, name]}
                labelFormatter={(label, payload) => {
                  const seller = payload?.[0]?.payload;
                  return seller
                    ? `${label} | Seller: ${seller.sellerId}`
                    : label;
                }}
                contentStyle={{
                  borderRadius: "10px",
                  border: "1px solid #E9E4DA",
                }}
              />

              <Bar
                dataKey="late"
                name="Late Delivery"
                fill="#D58B55"
                radius={[0, 5, 5, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </article>

        {/* CATEGORY DEMAND */}
        <article className="chart-card">
          <div className="chart-heading">
            <h3>Category Demand</h3>
            <p>Top 8 categories by total order items</p>
          </div>

          <ResponsiveContainer width="100%" height={310}>
            <BarChart
              data={categoryData}
              layout="vertical"
              margin={{ left: 8, right: 20 }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                horizontal={false}
              />

              <XAxis
                type="number"
                tick={{ fontSize: 10 }}
              />

              <YAxis
                type="category"
                dataKey="name"
                width={135}
                tick={{ fontSize: 10 }}
              />

              <Tooltip
                formatter={(value) => [
                  value.toLocaleString("en-IN"),
                  "Order Items",
                ]}
                contentStyle={{
                  borderRadius: "10px",
                  border: "1px solid #E9E4DA",
                }}
              />

              <Bar
                dataKey="orders"
                name="Order Items"
                fill="#55745B"
                radius={[0, 5, 5, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </article>

        {/* ROUTE PERFORMANCE */}
        <article className="chart-card">
          <div className="chart-heading">
            <h3>Route Performance</h3>
            <p>
              Top 8 routes by shipment volume — delivery days vs late %
            </p>
          </div>

          <ResponsiveContainer width="100%" height={310}>
            <BarChart
              data={routeData}
              margin={{ top: 10, right: 12, left: 0, bottom: 5 }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                vertical={false}
              />

              <XAxis
                dataKey="name"
                tick={{ fontSize: 10 }}
              />

              <YAxis
                yAxisId="left"
                tick={{ fontSize: 10 }}
                label={{
                  value: "Delivery Days",
                  angle: -90,
                  position: "insideLeft",
                  style: { fontSize: 10 },
                }}
              />

              <YAxis
                yAxisId="right"
                orientation="right"
                tick={{ fontSize: 10 }}
                unit="%"
              />

              <Tooltip
                formatter={(value, name) => [
                  name === "Late Delivery %"
                    ? `${value}%`
                    : `${value} days`,
                  name,
                ]}
                labelFormatter={(label, payload) => {
                  const route = payload?.[0]?.payload;
                  return route
                    ? `${label} | Shipments: ${route.shipments}`
                    : label;
                }}
                contentStyle={{
                  borderRadius: "10px",
                  border: "1px solid #E9E4DA",
                }}
              />

              <Legend />

              <Bar
                yAxisId="left"
                dataKey="delivery"
                name="Delivery Days"
                fill="#55745B"
                radius={[4, 4, 0, 0]}
              />

              <Bar
                yAxisId="right"
                dataKey="late"
                name="Late Delivery %"
                fill="#D58B55"
                radius={[4, 4, 0, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </article>
      </div>

      {/* PAYMENT RECONCILIATION */}
      <div className="payment-alert">
        <div>
          <span>PAYMENT RECONCILIATION</span>

          <h3>
            {data.payments.payment_mismatch_orders} mismatch orders detected
          </h3>

          <p>
            Exact payment match rate: {paymentMatch.toFixed(2)}%
          </p>
        </div>

        <div className="payment-alert-value">
          {paymentMatch.toFixed(2)}%
        </div>
      </div>
    </section>
  );
}

export default AnalyticsCharts;
