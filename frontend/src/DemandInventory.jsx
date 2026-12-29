
import { useEffect, useState } from "react";
import {
  getForecast,
  getInventory,
} from "./api";

import {
  ResponsiveContainer,
  LineChart,
  Line,
  BarChart,
  Bar,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
} from "recharts";

import {
  Package,
  TrendingUp,
  IndianRupee,
  ShieldCheck,
  Boxes,
  RefreshCw,
} from "lucide-react";

import "./DemandInventory.css";

const formatNumber = (value) =>
  Number(value || 0).toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  });

const formatCurrency = (value) =>
  `₹${formatNumber(value)}`;

const formatDate = (date) =>
  new Date(`${date}T00:00:00`).toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
  });

function DemandInventory() {
  const [forecast, setForecast] = useState(null);
  const [inventory, setInventory] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadData() {
      try {
        const [forecastData, inventoryData] = await Promise.all([
          getForecast(),
          getInventory(),
        ]);

        setForecast(forecastData);
        setInventory(inventoryData);
      } catch {
        setError("Unable to load demand and inventory data.");
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  if (loading) {
    return (
      <div className="loading-placeholder">
        <RefreshCw className="loading-spinner" size={28} />
        <h3>Loading demand analytics...</h3>
        <p>Fetching forecast and inventory simulation data.</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-panel">
        <h3>Data connection error</h3>
        <p>{error}</p>
      </div>
    );
  }

  if (!forecast?.summary || !inventory?.policies?.length) {
    return (
      <div className="error-panel">
        <h3>Data unavailable</h3>
        <p>Forecast or inventory simulation data is missing.</p>
      </div>
    );
  }

  const summary = forecast.summary;

  const continuous = inventory.policies.find(
    (policy) => policy.policy_name === "Continuous Review"
  );

  const periodic = inventory.policies.find(
    (policy) => policy.policy_name === "Periodic Review"
  );

  const costSavings =
    continuous && periodic
      ? periodic.total_cost - continuous.total_cost
      : 0;

  const savingsPercentage =
    periodic?.total_cost > 0
      ? (costSavings / periodic.total_cost) * 100
      : 0;

  const totalDailyForecast = forecast.daily_forecast.reduce(
    (sum, day) => sum + day.predicted_units,
    0
  );

  const averageDailyForecast =
    forecast.daily_forecast.length > 0
      ? totalDailyForecast / forecast.daily_forecast.length
      : 0;

  const metrics = [
    {
      label: "Forecast Demand",
      value: formatNumber(summary.total_forecast_units),
      suffix: "units",
      description: `${forecast.daily_forecast.length}-day demand forecast`,
      icon: TrendingUp,
      color: "green",
    },
    {
      label: "Products Forecasted",
      value: formatNumber(summary.total_products),
      suffix: "products",
      description: `${summary.total_stores} store location`,
      icon: Package,
      color: "orange",
    },
    {
      label: "Continuous Review Cost",
      value: formatCurrency(continuous?.total_cost),
      suffix: "simulated",
      description: "Inventory simulation cost",
      icon: IndianRupee,
      color: "neutral",
    },
    {
      label: "Unmet Demand",
      value: formatNumber(continuous?.total_unmet_demand),
      suffix: "units",
      description: "Under Continuous Review",
      icon: ShieldCheck,
      color: "green",
    },
  ];

  const forecastChartData = forecast.daily_forecast.map((day) => ({
    date: formatDate(day.forecast_date),
    predicted: day.predicted_units,
  }));

  const productChartData = forecast.product_forecast.map((product) => ({
    product: product.item_id,
    forecast: product.predicted_units,
  }));

  const policyChartData = inventory.policies.map((policy) => ({
    policy: policy.policy_name,
    holding: policy.holding_cost,
    ordering: policy.ordering_cost,
    stockout: policy.stockout_cost,
    total: policy.total_cost,
  }));

  const dailySimulationData = inventory.daily_comparison.reduce(
    (result, day) => {
      let entry = result.find(
        (item) => item.date === day.simulation_date
      );

      if (!entry) {
        entry = {
          date: formatDate(day.simulation_date),
        };
        result.push(entry);
      }

      if (day.policy_name === "Continuous Review") {
        entry.continuousDemand = day.demand_units;
        entry.continuousFulfilled = day.fulfilled_units;
        entry.continuousInventory = day.average_ending_inventory;
      }

      if (day.policy_name === "Periodic Review") {
        entry.periodicDemand = day.demand_units;
        entry.periodicFulfilled = day.fulfilled_units;
        entry.periodicInventory = day.average_ending_inventory;
      }

      return result;
    },
    []
  );

  return (
    <div className="demand-inventory-page">

      {/* PAGE INTRODUCTION */}
      <div className="di-intro">
        <div>
          <span className="di-eyebrow">DEMAND PLANNING & INVENTORY CONTROL</span>
          <h2>Demand intelligence, smarter inventory.</h2>
          <p>
            Explore forecasted demand and compare inventory policies
            using historical simulation results.
          </p>
        </div>

        <div className="di-period">
          <span>FORECAST PERIOD</span>
          <strong>
            {summary.start_date} — {summary.end_date}
          </strong>
        </div>
      </div>

      {/* KPI CARDS */}
      <div className="di-section-heading">
        <div>
          <h3>Demand & inventory snapshot</h3>
          <p>Key metrics from forecasting and inventory simulation</p>
        </div>
      </div>

      <div className="di-metrics-grid">
        {metrics.map((metric) => {
          const Icon = metric.icon;

          return (
            <article className="di-metric-card" key={metric.label}>
              <div className="di-metric-top">
                <span>{metric.label}</span>
                <div className={`di-metric-icon ${metric.color}`}>
                  <Icon size={19} />
                </div>
              </div>

              <div className="di-metric-value">
                {metric.value}
                <small>{metric.suffix}</small>
              </div>

              <p>{metric.description}</p>
            </article>
          );
        })}
      </div>

      {/* DEMAND FORECAST */}
      <div className="di-chart-card">
        <div className="di-chart-heading">
          <div>
            <span className="di-chart-label">DEMAND FORECAST</span>
            <h3>28-day predicted demand</h3>
            <p>Daily aggregated forecast across all selected products</p>
          </div>

          <div className="di-chart-highlight">
            <strong>{formatNumber(averageDailyForecast)}</strong>
            <span>Average daily units</span>
          </div>
        </div>

        <div className="di-chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart
              data={forecastChartData}
              margin={{ top: 15, right: 15, left: 0, bottom: 5 }}
            >
              <CartesianGrid strokeDasharray="3 3" stroke="#E8E4DB" />
              <XAxis
                dataKey="date"
                tick={{ fill: "#77766F", fontSize: 11 }}
                interval={3}
                axisLine={false}
                tickLine={false}
              />
              <YAxis
                tick={{ fill: "#77766F", fontSize: 11 }}
                axisLine={false}
                tickLine={false}
              />
              <Tooltip
                contentStyle={{
                  borderRadius: "10px",
                  border: "1px solid #E8E4DB",
                }}
                formatter={(value) => [
                  `${formatNumber(value)} units`,
                  "Predicted demand",
                ]}
              />
              <Line
                type="monotone"
                dataKey="predicted"
                name="Predicted demand"
                stroke="#55745B"
                strokeWidth={3}
                dot={false}
                activeDot={{ r: 5 }}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* PRODUCT FORECAST */}
      <div className="di-chart-card">
        <div className="di-chart-heading">
          <div>
            <span className="di-chart-label">PRODUCT ANALYSIS</span>
            <h3>Product-wise forecast</h3>
            <p>Predicted units across the forecast horizon</p>
          </div>

          <div className="di-chart-highlight">
            <strong>{summary.total_products}</strong>
            <span>Products analyzed</span>
          </div>
        </div>

        <div className="di-chart-container di-product-chart">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart
              data={productChartData}
              layout="vertical"
              margin={{ top: 10, right: 25, left: 15, bottom: 5 }}
            >
              <CartesianGrid strokeDasharray="3 3" stroke="#E8E4DB" />
              <XAxis
                type="number"
                tick={{ fill: "#77766F", fontSize: 11 }}
                axisLine={false}
                tickLine={false}
              />
              <YAxis
                type="category"
                dataKey="product"
                width={145}
                tick={{ fill: "#55564F", fontSize: 10 }}
                axisLine={false}
                tickLine={false}
              />
              <Tooltip
                formatter={(value) => [
                  `${formatNumber(value)} units`,
                  "Forecast",
                ]}
              />
              <Bar
                dataKey="forecast"
                name="Forecast units"
                fill="#D58B55"
                radius={[0, 6, 6, 0]}
                barSize={24}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* INVENTORY POLICY COMPARISON */}
      <div className="di-section-heading">
        <div>
          <h3>Inventory policy comparison</h3>
          <p>Continuous Review versus Periodic Review</p>
        </div>
      </div>

      <div className="di-policy-insight">
        <div className="di-insight-icon">
          <TrendingUp size={22} />
        </div>

        <div>
          <span>LOWER SIMULATED INVENTORY COST</span>
          <h3>
            Continuous Review saves {formatCurrency(costSavings)}
          </h3>
          <p>
            {formatNumber(savingsPercentage)}% lower simulated cost
            compared with Periodic Review, with the same fulfilled demand.
          </p>
        </div>
      </div>

      <div className="di-policy-grid">
        {inventory.policies.map((policy) => (
          <article className="di-policy-card" key={policy.policy_name}>
            <div className="di-policy-header">
              <div>
                <span>INVENTORY POLICY</span>
                <h3>{policy.policy_name}</h3>
              </div>

              <Boxes size={22} />
            </div>

            <strong className="di-policy-cost">
              {formatCurrency(policy.total_cost)}
            </strong>

            <span className="di-policy-caption">Total simulated cost</span>

            <div className="di-cost-breakdown">
              <div>
                <span>Holding cost</span>
                <strong>{formatCurrency(policy.holding_cost)}</strong>
              </div>
              <div>
                <span>Ordering cost</span>
                <strong>{formatCurrency(policy.ordering_cost)}</strong>
              </div>
              <div>
                <span>Stockout cost</span>
                <strong>{formatCurrency(policy.stockout_cost)}</strong>
              </div>
            </div>

            <div className="di-policy-stats">
              <div>
                <span>Demand fulfilled</span>
                <strong>
                  {formatNumber(policy.total_fulfilled)} /{" "}
                  {formatNumber(policy.total_demand)}
                </strong>
              </div>
              <div>
                <span>Unmet demand</span>
                <strong>{formatNumber(policy.total_unmet_demand)}</strong>
              </div>
            </div>
          </article>
        ))}
      </div>

      {/* COST COMPARISON CHART */}
      <div className="di-chart-card">
        <div className="di-chart-heading">
          <div>
            <span className="di-chart-label">COST ANALYSIS</span>
            <h3>Where does inventory cost come from?</h3>
            <p>Cost component comparison by inventory policy</p>
          </div>
        </div>

        <div className="di-chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart
              data={policyChartData}
              margin={{ top: 15, right: 15, left: 5, bottom: 5 }}
            >
              <CartesianGrid strokeDasharray="3 3" stroke="#E8E4DB" />
              <XAxis
                dataKey="policy"
                tick={{ fill: "#55564F", fontSize: 11 }}
                axisLine={false}
                tickLine={false}
              />
              <YAxis
                tick={{ fill: "#77766F", fontSize: 11 }}
                axisLine={false}
                tickLine={false}
              />
              <Tooltip
                formatter={(value) => [formatCurrency(value)]}
              />
              <Legend />
              <Bar
                dataKey="holding"
                name="Holding cost"
                stackId="cost"
                fill="#55745B"
              />
              <Bar
                dataKey="ordering"
                name="Ordering cost"
                stackId="cost"
                fill="#D58B55"
              />
              <Bar
                dataKey="stockout"
                name="Stockout cost"
                stackId="cost"
                fill="#B9A58D"
                radius={[5, 5, 0, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* DAILY SIMULATION */}
      <div className="di-chart-card">
        <div className="di-chart-heading">
          <div>
            <span className="di-chart-label">INVENTORY SIMULATION</span>
            <h3>Daily ending inventory</h3>
            <p>Average ending inventory across the two policies</p>
          </div>
        </div>

        <div className="di-chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart
              data={dailySimulationData}
              margin={{ top: 15, right: 15, left: 0, bottom: 5 }}
            >
              <CartesianGrid strokeDasharray="3 3" stroke="#E8E4DB" />
              <XAxis
                dataKey="date"
                tick={{ fill: "#77766F", fontSize: 11 }}
                interval={3}
                axisLine={false}
                tickLine={false}
              />
              <YAxis
                tick={{ fill: "#77766F", fontSize: 11 }}
                axisLine={false}
                tickLine={false}
              />
              <Tooltip />
              <Legend />
              <Area
                type="monotone"
                dataKey="continuousInventory"
                name="Continuous Review"
                stroke="#55745B"
                fill="#55745B"
                fillOpacity={0.13}
                strokeWidth={2}
              />
              <Area
                type="monotone"
                dataKey="periodicInventory"
                name="Periodic Review"
                stroke="#D58B55"
                fill="#D58B55"
                fillOpacity={0.13}
                strokeWidth={2}
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* SIMULATION ASSUMPTIONS */}
      <div className="di-assumptions">
        <div>
          <span className="di-chart-label">MODEL CONFIGURATION</span>
          <h3>Simulation assumptions</h3>
          <p>Parameters used for the inventory policy comparison.</p>
        </div>

        <div className="di-assumption-grid">
          <div>
            <span>Lead time</span>
            <strong>{inventory.assumptions.lead_time_days} days</strong>
          </div>
          <div>
            <span>Review interval</span>
            <strong>{inventory.assumptions.review_interval_days} days</strong>
          </div>
          <div>
            <span>Service level target</span>
            <strong>
              {inventory.assumptions.service_level_percentage}%
            </strong>
          </div>
          <div>
            <span>Simulation period</span>
            <strong>28 days</strong>
          </div>
        </div>
      </div>

      <div className="di-data-note">
        <strong>Data interpretation:</strong> Demand forecasts are model
        predictions. Inventory costs and ending inventory are simulation
        outputs based on the configured assumptions, not actual company
        expenses or live stock balances.
      </div>

      <p className="di-generated-at">
        Forecast period: {summary.start_date} to {summary.end_date}
        <span> · </span>
        {summary.total_records} forecast records
      </p>
    </div>
  );
}

export default DemandInventory;
