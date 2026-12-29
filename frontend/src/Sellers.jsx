
import { useEffect, useMemo, useState } from "react";
import {
  getSellers,
} from "./api";
import {
  Users,
  Package,
  Truck,
  Clock,
  Star,
  MapPin,
  RefreshCw,
} from "lucide-react";
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  PieChart,
  Pie,
  Cell,
} from "recharts";

import "./Sellers.css";

const formatNumber = (value) =>
  Number(value || 0).toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  });

function Sellers({ period })  {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadSellers() {
      try {
        setLoading(true);
        setError("");
        const result = await getSellers(period);
        setData(result);
      } catch {
        setError("Unable to load seller performance data.");
      } finally {
        setLoading(false);
      }
    }

    loadSellers();
  }, [period]);

  const sellers = data?.sellers || [];

  const metrics = useMemo(() => {
    const totalOrders = sellers.reduce(
      (sum, seller) => sum + (seller.total_orders || 0),
      0
    );

    const deliveredOrders = sellers.reduce(
      (sum, seller) => sum + (seller.delivered_orders || 0),
      0
    );

    const lateOrders = sellers.reduce(
      (sum, seller) => sum + (seller.late_orders || 0),
      0
    );

    const sellersWithRatings = sellers.filter(
      (seller) => seller.average_review_score != null
    );

    const ratingWeight = sellersWithRatings.reduce(
      (sum, seller) => sum + seller.delivered_orders,
      0
    );

    const weightedRating = ratingWeight
      ? sellersWithRatings.reduce(
          (sum, seller) =>
            sum +
            seller.average_review_score * seller.delivered_orders,
          0
        ) / ratingWeight
      : 0;

    return {
      totalOrders,
      deliveredOrders,
      lateOrders,
      latePercentage: totalOrders
        ? (lateOrders / totalOrders) * 100
        : 0,
      weightedRating,
    };
  }, [sellers]);

  const topSellers = useMemo(
    () =>
      [...sellers]
        .sort((a, b) => b.delivered_orders - a.delivered_orders)
        .slice(0, 10)
        .map((seller) => ({
          name: seller.seller_city,
          orders: seller.delivered_orders,
          state: seller.seller_state,
        })),
    [sellers]
  );

  const lateDeliveryData = useMemo(
    () =>
      [...sellers]
        .sort(
          (a, b) =>
            b.late_delivery_percentage - a.late_delivery_percentage
        )
        .slice(0, 10)
        .map((seller) => ({
          name: seller.seller_city,
          lateRate: seller.late_delivery_percentage,
        })),
    [sellers]
  );

  const deliveryDistribution = [
    {
      name: "Delivered",
      value: metrics.deliveredOrders,
    },
    {
      name: "Not marked delivered",
      value: Math.max(
        metrics.totalOrders - metrics.deliveredOrders,
        0
      ),
    },
  ];

  const COLORS = ["#426B57", "#D58B57"];

  if (loading) {
    return (
      <div className="seller-state">
        <RefreshCw className="loading-spinner" size={28} />
        <h3>Loading seller performance...</h3>
      </div>
    );
  }

  if (error) {
    return (
      <div className="seller-state error-panel">
        <h3>Seller data unavailable</h3>
        <p>{error}</p>
      </div>
    );
  }

  return (
    <div className="seller-dashboard">
      <div className="seller-intro">
        <div>
          <span className="seller-eyebrow">SELLER INTELLIGENCE</span>
          <h2>Understand seller performance.</h2>
          <p>
            Evaluate order fulfillment, delivery reliability and
            customer experience across your seller network.
          </p>
        </div>

        <div className="seller-total">
          <Users size={21} />
          <div>
            <strong>{formatNumber(data?.total_sellers)}</strong>
            <span>Registered sellers</span>
          </div>
        </div>
      </div>

      <div className="seller-kpi-grid">
        <div className="seller-kpi-card">
          <div className="seller-kpi-icon green">
            <Package size={20} />
          </div>
          <span>Total Orders</span>
          <strong>{formatNumber(metrics.totalOrders)}</strong>
          <small>Seller order volume</small>
        </div>

        <div className="seller-kpi-card">
          <div className="seller-kpi-icon orange">
            <Truck size={20} />
          </div>
          <span>Delivered Orders</span>
          <strong>{formatNumber(metrics.deliveredOrders)}</strong>
          <small>Marked as delivered</small>
        </div>

        <div className="seller-kpi-card">
          <div className="seller-kpi-icon red">
            <Clock size={20} />
          </div>
          <span>Late Delivery Rate</span>
          <strong>{formatNumber(metrics.latePercentage)}%</strong>
          <small>{formatNumber(metrics.lateOrders)} late orders</small>
        </div>

        <div className="seller-kpi-card">
          <div className="seller-kpi-icon gold">
            <Star size={20} />
          </div>
          <span>Weighted Review Score</span>
          <strong>{formatNumber(metrics.weightedRating)} / 5</strong>
          <small>Weighted by delivered orders</small>
        </div>
      </div>

      <div className="seller-chart-grid">
        <section className="seller-panel">
          <div className="seller-panel-heading">
            <div>
              <h3>Top 10 Sellers</h3>
              <p>Ranked by delivered order volume</p>
            </div>
            <Package size={20} />
          </div>

          <div className="seller-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={topSellers}
                layout="vertical"
                margin={{ left: 12, right: 20 }}
              >
                <CartesianGrid strokeDasharray="3 3" horizontal={false} />
                <XAxis type="number" />
                <YAxis
                  dataKey="name"
                  type="category"
                  width={100}
                  tick={{ fontSize: 11 }}
                />
                <Tooltip />
                <Bar
                  dataKey="orders"
                  name="Delivered orders"
                  fill="#426B57"
                  radius={[0, 5, 5, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>

        <section className="seller-panel">
          <div className="seller-panel-heading">
            <div>
              <h3>Delivery Status</h3>
              <p>Order fulfillment snapshot</p>
            </div>
            <Truck size={20} />
          </div>

          <div className="seller-chart">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={deliveryDistribution}
                  dataKey="value"
                  nameKey="name"
                  innerRadius={65}
                  outerRadius={105}
                  paddingAngle={4}
                >
                  {deliveryDistribution.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={COLORS[index]}
                    />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="seller-legend">
            {deliveryDistribution.map((item, index) => (
              <div key={item.name}>
                <span
                  className="legend-dot"
                  style={{ background: COLORS[index] }}
                />
                <span>{item.name}</span>
                <strong>{formatNumber(item.value)}</strong>
              </div>
            ))}
          </div>
        </section>

        <section className="seller-panel seller-wide">
          <div className="seller-panel-heading">
            <div>
              <h3>Highest Late-Delivery Rates</h3>
              <p>Top 10 sellers by late-delivery percentage</p>
            </div>
            <Clock size={20} />
          </div>

          <div className="seller-chart seller-late-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={lateDeliveryData}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis
                  dataKey="name"
                  tick={{ fontSize: 10 }}
                  interval={0}
                  angle={-20}
                  textAnchor="end"
                  height={65}
                />
                <YAxis unit="%" />
                <Tooltip formatter={(value) => `${value}%`} />
                <Bar
                  dataKey="lateRate"
                  name="Late delivery rate"
                  fill="#C47750"
                  radius={[5, 5, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
      </div>

      <section className="seller-panel seller-table-panel">
        <div className="seller-panel-heading">
          <div>
            <h3>Seller Performance Directory</h3>
            <p>
              {formatNumber(sellers.length)} seller records returned by API
            </p>
          </div>
          <MapPin size={20} />
        </div>

        <div className="seller-table-wrap">
          <table className="seller-table">
            <thead>
              <tr>
                <th>Seller</th>
                <th>Location</th>
                <th>Total Orders</th>
                <th>Delivered</th>
                <th>Late Orders</th>
                <th>Late Rate</th>
                <th>Avg Delivery</th>
                <th>Review</th>
              </tr>
            </thead>

            <tbody>
              {sellers.map((seller) => (
                <tr key={seller.seller_id}>
                  <td>
                    <span className="seller-id">
                      {seller.seller_id.slice(0, 10)}...
                    </span>
                  </td>
                  <td>
                    {seller.seller_city}, {seller.seller_state}
                  </td>
                  <td>{formatNumber(seller.total_orders)}</td>
                  <td>{formatNumber(seller.delivered_orders)}</td>
                  <td>{formatNumber(seller.late_orders)}</td>
                  <td>
                    <span
                      className={
                        seller.late_delivery_percentage >= 15
                          ? "seller-rate high"
                          : "seller-rate"
                      }
                    >
                      {formatNumber(seller.late_delivery_percentage)}%
                    </span>
                  </td>
                  <td>
                    {formatNumber(seller.average_delivery_days)} days
                  </td>
                  <td>
                    <span className="seller-rating">
                      <Star size={13} fill="currentColor" />
                      {formatNumber(seller.average_review_score)}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <p className="seller-data-note">
          Late-delivery rates and review scores are seller-level
          aggregates. "Not marked delivered" does not necessarily mean
          an order failed or was cancelled.
        </p>
      </section>

      <p className="seller-generated">
        Data generated:{" "}
        {data?.sellers?.[0]?.generated_at
          ? new Date(data.sellers[0].generated_at).toLocaleString("en-IN")
          : "Unavailable"}
      </p>
    </div>
  );
}

export default Sellers;
