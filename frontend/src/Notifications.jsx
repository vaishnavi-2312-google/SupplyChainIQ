
import { useEffect, useState } from "react";
import { getNotifications } from "./api";
import {
  Bell,
  AlertTriangle,
  AlertCircle,
  CreditCard,
  Truck,
  Users,
  Star,
  Check,
  CheckCheck,
  RefreshCw,
  X,
} from "lucide-react";

import "./Notifications.css";

function Notifications({ open, onClose, onUnreadCountChange }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [readIds, setReadIds] = useState([]);

  useEffect(() => {
    if (!open) return;

    async function loadNotifications() {
      try {
        setLoading(true);
        setError("");
        const result = await getNotifications();
        setData(result);
      } catch {
        setError("Unable to load notifications.");
      } finally {
        setLoading(false);
      }
    }

    loadNotifications();
  }, [open]);

  const notifications = data?.notifications || [];

  const unreadCount = notifications.filter(
    (item) => !readIds.includes(item.id)
  ).length;
  useEffect(() => {
  onUnreadCountChange?.(unreadCount);
}, [unreadCount, onUnreadCountChange]);

  const markAsRead = (id) => {
    setReadIds((previous) =>
      previous.includes(id) ? previous : [...previous, id]
    );
  };

  const markAllAsRead = () => {
    setReadIds(notifications.map((item) => item.id));
  };

  const getIcon = (category) => {
    switch (category) {
      case "Payments":
        return CreditCard;
      case "Logistics":
        return Truck;
      case "Seller Performance":
        return Users;
      case "Customer Experience":
        return Star;
      default:
        return Bell;
    }
  };

  const formatDate = (date) =>
    new Date(date).toLocaleString("en-IN", {
      day: "2-digit",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });

  if (!open) return null;

  return (
    <>
      <button
        className="notification-backdrop"
        onClick={onClose}
        aria-label="Close notifications"
      />

      <section className="notification-panel">
        <div className="notification-header">
          <div>
            <span className="notification-eyebrow">
              SUPPLYCHAINIQ ALERTS
            </span>
            <h2>Notifications</h2>
            <p>
              {unreadCount} unread of {notifications.length} alerts
            </p>
          </div>

          <button
            className="notification-close"
            onClick={onClose}
            aria-label="Close"
          >
            <X size={19} />
          </button>
        </div>

        <div className="notification-actions">
          <span>
            {data?.critical_count || 0} critical ·{" "}
            {data?.warning_count || 0} warnings
          </span>

          <button
            onClick={markAllAsRead}
            disabled={unreadCount === 0}
          >
            <CheckCheck size={14} />
            Mark all read
          </button>
        </div>

        <div className="notification-list">
          {loading && (
            <div className="notification-state">
              <RefreshCw className="loading-spinner" size={23} />
              <p>Loading alerts...</p>
            </div>
          )}

          {error && (
            <div className="notification-state error">
              <AlertTriangle size={22} />
              <p>{error}</p>
            </div>
          )}

          {!loading && !error && notifications.length === 0 && (
            <div className="notification-state">
              <Check size={25} />
              <h3>All clear!</h3>
              <p>No operational alerts found.</p>
            </div>
          )}

          {!loading &&
            !error &&
            notifications.map((item) => {
              const Icon = getIcon(item.category);
              const isRead = readIds.includes(item.id);

              return (
                <article
                  key={item.id}
                  className={`notification-item ${
                    isRead ? "is-read" : "is-unread"
                  } ${item.severity}`}
                >
                  <div className={`notification-icon ${item.severity}`}>
                    {item.severity === "critical" ? (
                      <AlertCircle size={19} />
                    ) : (
                      <Icon size={19} />
                    )}
                  </div>

                  <div className="notification-content">
                    <div className="notification-meta">
                      <span className="notification-category">
                        {item.category}
                      </span>

                      <span
                        className={`severity-label ${item.severity}`}
                      >
                        {item.severity}
                      </span>
                    </div>

                    <h3>{item.title}</h3>
                    <p>{item.message}</p>

                    <div className="notification-footer">
                      <span>{formatDate(item.generated_at)}</span>

                      {!isRead && (
                        <button onClick={() => markAsRead(item.id)}>
                          <Check size={13} />
                          Mark read
                        </button>
                      )}
                    </div>
                  </div>

                  {!isRead && (
                    <span className="unread-indicator" />
                  )}
                </article>
              );
            })}
        </div>

        <div className="notification-bottom">
          <span>Generated from your analytics database</span>
        </div>
      </section>
    </>
  );
}

export default Notifications;
