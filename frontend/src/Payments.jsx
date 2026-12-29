
import { useEffect, useState } from "react";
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
  CreditCard,
  IndianRupee,
  Receipt,
  AlertTriangle,
  RefreshCw,
  Layers,
} from "lucide-react";

import { getPayments } from "./api";
import "./Payments.css";

const COLORS = ["#55745B", "#D58B55", "#8C9A83", "#C9B18A"];

function Payments({ period }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadPayments() {
    try {
      setLoading(true);
      setError("");
      const result = await getPayments(period);
      setData(result);
    } catch {
      setError("Unable to load payment analytics.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadPayments();
  }, [period]);

  if (loading) {
    return <div className="payments-state">Loading payment analytics...</div>;
  }

  if (error || !data) {
    return (
      <div className="payments-state">
        <p>{error || "No payment data available."}</p>
        <button onClick={loadPayments}>
          <RefreshCw size={16} /> Retry
        </button>
      </div>
    );
  }

  const paymentMethods = [
    { name: "Credit Card", value: data.credit_card_percentage },
    { name: "Boleto", value: data.boleto_percentage },
    { name: "Voucher", value: data.voucher_percentage },
    { name: "Debit Card", value: data.debit_card_percentage },
  ].filter((item) => Number(item.value) > 0);

  const accuracy = Number(data.exact_payment_match_percentage ?? 0);
  const mismatchCount = Number(data.payment_mismatch_orders ?? 0);
  const multiplePaymentCount = Number(data.multiple_payment_orders ?? 0);

  const mismatchData = [
    { name: "Exact Match", value: accuracy },
    { name: "Mismatch", value: Number((100 - accuracy).toFixed(2)) },
  ];

  return (
    <div className="payments-page">
      <div className="payments-heading">
        <div>
          <span className="payments-eyebrow">FINANCIAL OPERATIONS</span>
          <h1>Payments Analytics</h1>
          <p>Payment methods, transaction accuracy and reconciliation insights.</p>
        </div>

        <button className="payments-refresh" onClick={loadPayments}>
          <RefreshCw size={15} />
          Refresh
        </button>
      </div>

      <div className="payments-kpi-grid">
        <div className="payments-kpi-card">
          <div className="payments-kpi-icon green">
            <IndianRupee size={20} />
          </div>
          <span>Total Payment Value</span>
          <h2>
            ₹{Number(data.total_payment_value || 0).toLocaleString("en-IN", {
              maximumFractionDigits: 0,
            })}
          </h2>
        </div>

        <div className="payments-kpi-card">
          <div className="payments-kpi-icon orange">
            <Receipt size={20} />
          </div>
          <span>Payment Records</span>
          <h2>{Number(data.total_payment_records || 0).toLocaleString("en-IN")}</h2>
        </div>

        <div className="payments-kpi-card">
          <div className="payments-kpi-icon sage">
            <CreditCard size={20} />
          </div>
          <span>Unique Orders</span>
          <h2>{Number(data.unique_payment_orders || 0).toLocaleString("en-IN")}</h2>
        </div>

        <div className="payments-kpi-card">
          <div className="payments-kpi-icon rose">
            <AlertTriangle size={20} />
          </div>
          <span>Payment Mismatches</span>
          <h2>{mismatchCount.toLocaleString("en-IN")}</h2>
        </div>
      </div>

      <div className="payments-chart-grid">
        <section className="payments-panel">
          <div className="payments-panel-heading">
            <div>
              <h3>Payment Method Distribution</h3>
              <p>Share of payment records by payment method</p>
            </div>
          </div>

          <div className="payments-chart">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={paymentMethods}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  innerRadius={68}
                  outerRadius={105}
                  paddingAngle={3}
                >
                  {paymentMethods.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={COLORS[index % COLORS.length]}
                    />
                  ))}
                </Pie>
                <Tooltip formatter={(value) => `${value}%`} />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="payments-legend">
            {paymentMethods.map((item, index) => (
              <div key={item.name}>
                <span
                  className="payments-legend-dot"
                  style={{ backgroundColor: COLORS[index % COLORS.length] }}
                />
                <span>{item.name}</span>
                <strong>{Number(item.value).toFixed(2)}%</strong>
              </div>
            ))}
          </div>
        </section>

        <section className="payments-panel">
          <div className="payments-panel-heading">
            <div>
              <h3>Payment Reconciliation</h3>
              <p>Exact matches compared with mismatches</p>
            </div>
          </div>

          <div className="payments-chart">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={mismatchData} margin={{ top: 20, right: 12, left: 0, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} tickFormatter={(value) => `${value}%`} />
                <Tooltip formatter={(value) => `${value}%`} />
                <Bar dataKey="value" radius={[7, 7, 0, 0]} barSize={58}>
                  {mismatchData.map((entry, index) => (
                    <Cell
                      key={entry.name}
                      fill={index === 0 ? "#55745B" : "#D58B55"}
                    />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="payments-accuracy">
            <span>Payment Match Accuracy</span>
            <strong>{accuracy.toFixed(2)}%</strong>
          </div>
        </section>
      </div>

      <div className="payments-insight-grid">
        <section className="payments-insight-card">
          <div className="payments-insight-icon">
            <AlertTriangle size={19} />
          </div>
          <div>
            <span>Reconciliation Exceptions</span>
            <h3>{mismatchCount.toLocaleString("en-IN")} orders</h3>
            <p>Orders where recorded payment totals did not match the expected order value.</p>
          </div>
        </section>

        <section className="payments-insight-card">
          <div className="payments-insight-icon">
            <Layers size={19} />
          </div>
          <div>
            <span>Multiple Payment Orders</span>
            <h3>{multiplePaymentCount.toLocaleString("en-IN")} orders</h3>
            <p>Orders associated with more than one payment record.</p>
          </div>
        </section>
      </div>

      <div className="payments-note">
        <strong>Data interpretation</strong>
        <p>
          Payment records and unique orders are different measures. An order can
          have multiple payment records. Payment mismatch counts represent
          reconciliation exceptions and should be investigated separately.
        </p>
      </div>
    </div>
  );
}

export default Payments;
