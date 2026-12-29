
import { useEffect, useState } from "react";
import { getLogistics } from "./api";

import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";

import {
  Package,
  Truck,
  Clock,
  Star,
  TrendingUp,
  RefreshCw,
} from "lucide-react";

import "./Logistics.css";

const formatNumber = (value) =>
  Number(value || 0).toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  });

function Logistics({ period })  {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
  async function loadData() {
    try {
      setLoading(true);
      setError("");

      const result = await getLogistics(period);
      setData(result);
    } catch {
      setError("Unable to load logistics analytics.");
    } finally {
      setLoading(false);
    }
  }

  loadData();
}, [period]);

  if (loading) {
    return (
      <div className="loading-placeholder">
        <RefreshCw className="loading-spinner" size={28} />
        <h3>Loading logistics analytics...</h3>
        <p>Fetching delivery performance data.</p>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="error-panel">
        <h3>Data connection error</h3>
        <p>{error || "Logistics data is unavailable."}</p>
      </div>
    );
  }

  const notDelivered = data.total_orders - data.delivered_orders;

  const metrics = [
    {
      label: "Total Orders",
      value: formatNumber(data.total_orders),
      description: "Orders in the dataset",
      icon: Package,
      color: "green",
    },
    {
      label: "Delivered Orders",
      value: formatNumber(data.delivered_orders),
      description: `${formatNumber((data.delivered_orders / data.total_orders) * 100)}% of total orders`,
      icon: Truck,
      color: "orange",
    },
    {
      label: "Average Delivery",
      value: `${formatNumber(data.average_delivery_days)} days`,
      description: "Actual delivery duration",
      icon: Clock,
      color: "neutral",
    },
    {
      label: "Customer Review",
      value: `${formatNumber(data.average_review_score)} / 5`,
      description: "Average review score",
      icon: Star,
      color: "green",
    },
  ];

  const deliveryData = [
    { name: "Early delivery", value: data.early_delivery_percentage },
    { name: "Late delivery", value: data.late_delivery_percentage },
  ];

  const comparisonData = [
    {
      category: "Delivery duration",
      actual: data.average_delivery_days,
      estimated: data.average_estimated_days,
    },
  ];

  const deliveryColors = ["#55745B", "#D58B55"];

  return (
    <div className="logistics-page">

      <div className="log-intro">
        <div>
          <span className="log-eyebrow">LOGISTICS & DELIVERY INTELLIGENCE</span>
          <h2>Deliver better. Perform smarter.</h2>
          <p>
            Understand delivery performance, identify delays,
            and evaluate logistics efficiency.
          </p>
        </div>

        <div className="log-intro-stat">
          <span>ON-TIME / EARLY DELIVERY</span>
          <strong>{formatNumber(data.early_delivery_percentage)}%</strong>
        </div>
      </div>

      <div className="log-section-heading">
        <div>
          <h3>Logistics performance</h3>
          <p>Key indicators across the order delivery lifecycle</p>
        </div>
      </div>

      <div className="log-metrics-grid">
        {metrics.map((metric) => {
          const Icon = metric.icon;

          return (
            <article className="log-metric-card" key={metric.label}>
              <div className="log-metric-top">
                <span>{metric.label}</span>
                <div className={`log-metric-icon ${metric.color}`}>
                  <Icon size={19} />
                </div>
              </div>

              <strong className="log-metric-value">{metric.value}</strong>
              <p>{metric.description}</p>
            </article>
          );
        })}
      </div>

      <div className="log-charts-grid">

        <div className="log-chart-card">
          <div className="log-chart-heading">
            <div>
              <span>DELIVERY OUTCOMES</span>
              <h3>Early vs late deliveries</h3>
            </div>
          </div>

          <div className="log-chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={deliveryData}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  innerRadius={65}
                  outerRadius={95}
                  paddingAngle={3}
                >
                  {deliveryData.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={deliveryColors[index]}
                    />
                  ))}
                </Pie>

                <Tooltip
                  formatter={(value) => [
                    `${formatNumber(value)}%`,
                    "Orders",
                  ]}
                />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="log-chart-legend">
            <span>
              <i className="log-dot green-dot" />
              Early: {formatNumber(data.early_delivery_percentage)}%
            </span>
            <span>
              <i className="log-dot orange-dot" />
              Late: {formatNumber(data.late_delivery_percentage)}%
            </span>
          </div>
        </div>

        <div className="log-chart-card">
          <div className="log-chart-heading">
            <div>
              <span>DELIVERY EFFICIENCY</span>
              <h3>Actual vs estimated duration</h3>
              <p>Average delivery time in days</p>
            </div>
          </div>

          <div className="log-chart-container">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={comparisonData}
                margin={{ top: 15, right: 20, left: 0, bottom: 5 }}
              >
                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="#E8E4DB"
                />
                <XAxis dataKey="category" hide />
                <YAxis
                  tick={{ fill: "#77766F", fontSize: 11 }}
                  axisLine={false}
                  tickLine={false}
                />
                <Tooltip
                  formatter={(value) => [
                    `${formatNumber(value)} days`,
                  ]}
                />
                <Bar
                  dataKey="actual"
                  name="Actual delivery"
                  fill="#55745B"
                  radius={[6, 6, 0, 0]}
                  barSize={55}
                />
                <Bar
                  dataKey="estimated"
                  name="Estimated delivery"
                  fill="#D58B55"
                  radius={[6, 6, 0, 0]}
                  barSize={55}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

      </div>

      <div className="log-insight">
        <div className="log-insight-icon">
          <TrendingUp size={22} />
        </div>

        <div>
          <span>DELIVERY PERFORMANCE INSIGHT</span>
          <h3>
            Actual delivery is{" "}
            {formatNumber(data.average_estimated_days - data.average_delivery_days)} days
            faster than the estimated duration.
          </h3>
          <p>
            {formatNumber(data.early_delivery_percentage)}% of deliveries
            were completed before the estimated delivery date, while{" "}
            {formatNumber(data.late_delivery_percentage)}% were late.
          </p>
        </div>
      </div>

      <div className="log-delivery-summary">
        <div>
          <span>ORDER DELIVERY SUMMARY</span>
          <h3>Order fulfillment snapshot</h3>
        </div>

        <div className="log-summary-row">
          <span>Delivered orders</span>
          <strong>{formatNumber(data.delivered_orders)}</strong>
        </div>

        <div className="log-progress-track">
          <div
            className="log-progress-fill"
            style={{
              width: `${(data.delivered_orders / data.total_orders) * 100}%`,
            }}
          />
        </div>

        <div className="log-summary-row">
          <span>Orders not marked delivered in the dataset</span>
          <strong>{formatNumber(notDelivered)}</strong>
        </div>
      </div>

      <div className="log-data-note">
        <strong>Data interpretation:</strong> Delivery metrics are based
        on the available Olist logistics dataset. Orders not marked as
        delivered are not assumed to be failed or cancelled orders.
        Early and late percentages are based on estimated delivery dates.
      </div>

    </div>
  );
}

export default Logistics;
