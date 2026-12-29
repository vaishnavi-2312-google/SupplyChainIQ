
import { useEffect, useMemo, useState } from "react";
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
  Legend,
} from "recharts";

import {
  Map,
  Truck,
  Clock,
  IndianRupee,
  Star,
  RefreshCw,
  TrendingUp,
} from "lucide-react";

import { getRoutes } from "./api";
import "./Routes.css";

const COLORS = ["#55745B", "#D58B55"];

const formatNumber = (value, digits = 2) =>
  Number(value || 0).toLocaleString("en-IN", {
    maximumFractionDigits: digits,
  });

function Routes({ period })  {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadRoutes() {
    try {
      setLoading(true);
      setError("");
      const result = await getRoutes(period);
      setData(result);
    } catch {
      setError("Unable to load route analytics.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadRoutes();
  }, [period]);

  const routes = data?.routes || [];

  const summary = useMemo(() => {
    if (!routes.length) return null;

    const totalShipments = routes.reduce(
      (sum, route) => sum + Number(route.total_orders || 0),
      0
    );

    const weightedAverage = (field) => {
      const validRoutes = routes.filter(
        (route) => route[field] !== null && route[field] !== undefined
      );

      const weight = validRoutes.reduce(
        (sum, route) => sum + Number(route.total_orders || 0),
        0
      );

      if (!weight) return 0;

      return validRoutes.reduce(
        (sum, route) =>
          sum +
          Number(route[field]) * Number(route.total_orders || 0),
        0
      ) / weight;
    };

    return {
      totalShipments,
      averageDelivery: weightedAverage("average_delivery_days"),
      latePercentage: weightedAverage("late_delivery_percentage"),
      averageFreight: weightedAverage("average_freight"),
      averageReview: weightedAverage("average_review_score"),
    };
  }, [routes]);

  const routeTypes = useMemo(() => {
    const counts = routes.reduce((result, route) => {
      result[route.route_type] =
        (result[route.route_type] || 0) + 1;
      return result;
    }, {});

    return Object.entries(counts).map(([name, value]) => ({
      name,
      value,
    }));
  }, [routes]);

  const topRoutes = useMemo(
    () =>
      [...routes]
        .sort(
          (a, b) =>
            Number(b.total_orders || 0) -
            Number(a.total_orders || 0)
        )
        .slice(0, 10),
    [routes]
  );

  const deliveryRoutes = useMemo(
    () =>
      [...routes]
        .filter(
          (route) =>
            route.average_delay_days !== null &&
            route.average_delay_days !== undefined
        )
        .sort(
          (a, b) =>
            Number(b.late_delivery_percentage || 0) -
            Number(a.late_delivery_percentage || 0)
        )
        .slice(0, 10),
    [routes]
  );

  if (loading) {
    return (
      <div className="routes-state">
        <RefreshCw className="routes-spinner" size={25} />
        Loading route analytics...
      </div>
    );
  }

  if (error || !summary) {
    return (
      <div className="routes-state">
        <p>{error || "No route data available."}</p>
        <button onClick={loadRoutes}>
          <RefreshCw size={16} /> Retry
        </button>
      </div>
    );
  }

  return (
    <div className="routes-page">
      <div className="routes-heading">
        <div>
          <span className="routes-eyebrow">
            NETWORK PERFORMANCE
          </span>
          <h2>Route Analysis</h2>
          <p>
            Understand transportation efficiency across seller and
            customer locations.
          </p>
        </div>

        <button className="routes-refresh" onClick={loadRoutes}>
          <RefreshCw size={15} />
          Refresh
        </button>
      </div>

      <div className="routes-kpi-grid">
        <article className="routes-kpi-card">
          <div className="routes-kpi-icon green">
            <Map size={20} />
          </div>
          <span>Total Routes</span>
          <h3>{formatNumber(data.total_routes, 0)}</h3>
        </article>

        <article className="routes-kpi-card">
          <div className="routes-kpi-icon orange">
            <Truck size={20} />
          </div>
          <span>Total Shipments</span>
          <h3>{formatNumber(summary.totalShipments, 0)}</h3>
        </article>

        <article className="routes-kpi-card">
          <div className="routes-kpi-icon sage">
            <Clock size={20} />
          </div>
          <span>Average Delivery</span>
          <h3>{formatNumber(summary.averageDelivery)} days</h3>
        </article>

        <article className="routes-kpi-card">
          <div className="routes-kpi-icon rose">
            <TrendingUp size={20} />
          </div>
          <span>Late Delivery Rate</span>
          <h3>{formatNumber(summary.latePercentage)}%</h3>
        </article>
      </div>

      <div className="routes-chart-grid">
        <section className="routes-panel">
          <div className="routes-panel-heading">
            <div>
              <h3>Route Type Distribution</h3>
              <p>Number of intra-state and inter-state routes</p>
            </div>
          </div>

          <div className="routes-chart">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={routeTypes}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  innerRadius={65}
                  outerRadius={100}
                  paddingAngle={4}
                >
                  {routeTypes.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={COLORS[index % COLORS.length]}
                    />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="routes-legend">
            {routeTypes.map((item, index) => (
              <div key={item.name}>
                <span
                  className="routes-legend-dot"
                  style={{
                    background: COLORS[index % COLORS.length],
                  }}
                />
                <span>{item.name}</span>
                <strong>{formatNumber(item.value, 0)}</strong>
              </div>
            ))}
          </div>
        </section>

        <section className="routes-panel">
          <div className="routes-panel-heading">
            <div>
              <h3>Top 10 Routes by Volume</h3>
              <p>Seller-to-customer state combinations</p>
            </div>
          </div>

          <div className="routes-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={topRoutes}
                layout="vertical"
                margin={{ top: 5, right: 15, left: 5, bottom: 5 }}
              >
                <CartesianGrid
                  strokeDasharray="3 3"
                  horizontal={false}
                />
                <XAxis type="number" />
                <YAxis
                  type="category"
                  dataKey="route_id"
                  tickFormatter={(value) => `Route ${value}`}
                  width={75}
                  tick={{ fontSize: 10 }}
                />
                <Tooltip
                  formatter={(value) => [
                    value,
                    "Shipments",
                  ]}
                  labelFormatter={(value) => `Route ${value}`}
                />
                <Bar
                  dataKey="total_orders"
                  fill="#55745B"
                  radius={[0, 5, 5, 0]}
                  barSize={13}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
      </div>

      <div className="routes-chart-grid">
        <section className="routes-panel">
          <div className="routes-panel-heading">
            <div>
              <h3>Highest Late Delivery Rates</h3>
              <p>Routes with available delay measurements</p>
            </div>
          </div>

          <div className="routes-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={deliveryRoutes}
                margin={{ top: 15, right: 15, left: 0, bottom: 35 }}
              >
                <CartesianGrid
                  strokeDasharray="3 3"
                  vertical={false}
                />
                <XAxis
                  dataKey="route_id"
                  tickFormatter={(value) => `R${value}`}
                  angle={-35}
                  textAnchor="end"
                  interval={0}
                  tick={{ fontSize: 10 }}
                />
                <YAxis
                  tickFormatter={(value) => `${value}%`}
                />
                <Tooltip
                  formatter={(value) => [
                    `${formatNumber(value)}%`,
                    "Late deliveries",
                  ]}
                />
                <Bar
                  dataKey="late_delivery_percentage"
                  fill="#D58B55"
                  radius={[5, 5, 0, 0]}
                  barSize={27}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>

        <section className="routes-panel routes-cost-panel">
          <div className="routes-panel-heading">
            <div>
              <h3>Network Cost & Experience</h3>
              <p>Shipment-weighted route averages</p>
            </div>
          </div>

          <div className="routes-stat-row">
            <div className="routes-stat-icon">
              <IndianRupee size={19} />
            </div>
            <div>
              <span>Average Freight per Shipment</span>
              <strong>₹{formatNumber(summary.averageFreight)}</strong>
            </div>
          </div>

          <div className="routes-stat-row">
            <div className="routes-stat-icon">
              <Star size={19} />
            </div>
            <div>
              <span>Average Review Score</span>
              <strong>{formatNumber(summary.averageReview)} / 5</strong>
            </div>
          </div>

          <div className="routes-stat-row">
            <div className="routes-stat-icon">
              <Clock size={19} />
            </div>
            <div>
              <span>Average Delivery Time</span>
              <strong>{formatNumber(summary.averageDelivery)} days</strong>
            </div>
          </div>
        </section>
      </div>

      <section className="routes-panel routes-table-panel">
        <div className="routes-panel-heading">
          <div>
            <h3>Route Performance Details</h3>
            <p>Top 10 routes ranked by shipment volume</p>
          </div>
        </div>

        <div className="routes-table-wrapper">
          <table className="routes-table">
            <thead>
              <tr>
                <th>Route</th>
                <th>Type</th>
                <th>Shipments</th>
                <th>Delivery Days</th>
                <th>Late %</th>
                <th>Freight</th>
                <th>Review</th>
              </tr>
            </thead>

            <tbody>
              {topRoutes.map((route) => (
                <tr key={route.route_id}>
                  <td>
                    <strong>
                      {route.seller_state} → {route.customer_state}
                    </strong>
                    <span>Route {route.route_id}</span>
                  </td>
                  <td>{route.route_type}</td>
                  <td>{formatNumber(route.total_orders, 0)}</td>
                  <td>{formatNumber(route.average_delivery_days)}</td>
                  <td>{formatNumber(route.late_delivery_percentage)}%</td>
                  <td>₹{formatNumber(route.average_freight)}</td>
                  <td>{formatNumber(route.average_review_score)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <div className="routes-note">
        <strong>Data interpretation</strong>
        <p>
          Route shipment counts represent seller-order shipments.
          Delivery and freight metrics are weighted by shipment volume.
          Missing average delay values are excluded from delay analysis.
          Estimated distances are approximate ZIP-code centroid
          straight-line distances, not actual road distances.
        </p>
      </div>
    </div>
  );
}

export default Routes;
