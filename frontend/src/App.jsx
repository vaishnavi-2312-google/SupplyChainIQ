
import { useEffect, useState, lazy, Suspense } from "react";
import {
  LayoutDashboard,
  Truck,
  CreditCard,
  Map,
  Users,
  Search,
  Bell,
  ChevronDown,
  Menu,
  X,
  Boxes,
  Store,
  TrendingUp,
  IndianRupee,
  RefreshCw,
  Package,
  
} from "lucide-react";

import { getOverview } from "./api";
const AnalyticsCharts = lazy(() => import("./AnalyticsCharts"));
import DemandInventory from "./DemandInventory";
import Logistics from "./Logistics";
import Payments from "./Payments";
import Routes from "./Routes";
import Sellers from "./Sellers";
import Notifications from "./Notifications";

import "./App.css";

const navigation = [
  { label: "Overview", icon: LayoutDashboard },
  { label: "Demand & Inventory", icon: Package },
  { label: "Logistics", icon: Truck },
  { label: "Payments", icon: CreditCard },
  { label: "Route Analysis", icon: Map },
  { label: "Seller Performance", icon: Users },
];

const formatNumber = (value) =>
  Number(value).toLocaleString("en-IN", {
    maximumFractionDigits: 2,
  });

function App() {
  const [selectedPeriod, setSelectedPeriod] = useState("30d");
  const [activePage, setActivePage] = useState("Overview");
  const [searchQuery, setSearchQuery] = useState("");
  const [notificationsOpen, setNotificationsOpen] = useState(false);
  const [unreadNotifications, setUnreadNotifications] = useState(0);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [overview, setOverview] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadOverview() {
      try {
        setLoading(true);
        setError("");
        const data = await getOverview();
        setOverview(data);
      } catch {
        setError("Unable to load analytics data. Please check the backend.");
      } finally {
        setLoading(false);
      }
    }

    loadOverview();
  }, []);
const searchItems = [
  {
    title: "Overview",
    keywords: "overview sales products stores forecast inventory",
  },
  {
    title: "Demand & Inventory",
    keywords: "demand inventory stock forecast products",
  },
  {
    title: "Logistics",
    keywords: "logistics delivery orders shipping late",
  },
  {
    title: "Payments",
    keywords: "payments transactions mismatch payment value",
  },
  {
    title: "Route Analysis",
    keywords: "routes route distance seller customer delivery",
  },
  {
    title: "Seller Performance",
    keywords: "seller performance ratings reviews orders",
  },
];

const filteredSearchItems = searchItems.filter((item) =>
  `${item.title} ${item.keywords}`
    .toLowerCase()
    .includes(searchQuery.trim().toLowerCase())
);
  const metrics = overview
    ? [
        {
          label: "Total Sales Units",
          value: formatNumber(overview.total_sales_units),
          icon: TrendingUp,
          description: "Historical retail sales",
          color: "green",
        },
        {
          label: "Total Products",
          value: formatNumber(overview.total_products),
          icon: Package,
          description: "Products in the dataset",
          color: "orange",
        },
        {
          label: "Total Stores",
          value: formatNumber(overview.total_stores),
          icon: Store,
          description: "Retail store locations",
          color: "neutral",
        },
        {
          label: "Forecast Demand",
          value: formatNumber(overview.forecast_total_units),
          icon: Boxes,
          description: `${overview.forecast_horizon_days}-day forecast`,
          color: "green",
        },
        {
          label: "Inventory Cost",
          value: `₹${formatNumber(overview.total_inventory_cost)}`,
          icon: IndianRupee,
          description: "Simulated inventory cost",
          color: "orange",
        },
        {
          label: "Average Daily Sales",
          value: formatNumber(overview.average_daily_sales),
          icon: RefreshCw,
          description: "Average daily sales metric",
          color: "neutral",
        },
      ]
    : [];

  return (
    <div className="app-shell">
      <aside className={`sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark">S</div>

          <div>
            <h2>
              SupplyChain<span>IQ</span>
            </h2>
            <p>INTELLIGENCE PLATFORM</p>
          </div>

          <button
            className="mobile-close"
            onClick={() => setSidebarOpen(false)}
            aria-label="Close navigation"
          >
            <X size={20} />
          </button>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="navigation">
          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.label}
                className={`nav-item ${
                  activePage === item.label ? "active" : ""
                }`}
                onClick={() => {
                  setActivePage(item.label);
                  setSidebarOpen(false);
                }}
              >
                <Icon size={19} strokeWidth={1.8} />
                <span>{item.label}</span>

                {activePage === item.label && (
                  <span className="active-indicator" />
                )}
              </button>
            );
          })}
        </nav>

        <div className="sidebar-bottom">
          <div className="system-status">
            <span className="status-dot" />

            <div>
              <strong>All systems operational</strong>
              <p>Data services connected</p>
            </div>
          </div>

          <div className="profile">
            <div className="profile-avatar">SC</div>

            <div className="profile-info">
              <strong>SupplyChainIQ</strong>
              <p>Administrator</p>
            </div>

            <ChevronDown size={17} />
          </div>
        </div>
      </aside>

      {sidebarOpen && (
        <button
          className="sidebar-overlay"
          onClick={() => setSidebarOpen(false)}
          aria-label="Close navigation overlay"
        />
      )}

      <main className="main-content">
        <header className="topbar">
          <div className="topbar-left">
            <button
              className="mobile-menu"
              onClick={() => setSidebarOpen(true)}
              aria-label="Open navigation"
            >
              <Menu size={21} />
            </button>

            <div className="breadcrumb">
              <span>Workspace</span>
              <span className="breadcrumb-separator">/</span>
              <strong>{activePage}</strong>
            </div>
                    </div>

          <div className="topbar-actions">
            <div className="search-box">
  <Search size={17} />

  <input
    type="text"
    placeholder="Search insights..."
    value={searchQuery}
    onChange={(e) => setSearchQuery(e.target.value)}
  />

  {searchQuery && (
    <button
      className="search-clear"
      onClick={() => setSearchQuery("")}
      aria-label="Clear search"
    >
      <X size={15} />
    </button>
  )}

  {!searchQuery && <kbd>⌘ K</kbd>}
</div>
            {searchQuery.trim() && (
              <div className="search-results">
                {filteredSearchItems.length > 0 ? (
                  filteredSearchItems.map((item) => (
                    <button
                      key={item.title}
                      className="search-result-item"
                      onClick={() => {
                        setActivePage(item.title);
                        setSearchQuery("");
                      }}
                    >
                      <Search size={15} />
                      <span>{item.title}</span>
                    </button>
                  ))
                ) : (
                  <p className="search-no-results">
                    No matching sections found.
                  </p>
                )}
              </div>
            )}

          <div className="notification-wrapper">
  <button
    className="notification-button"
    aria-label={`Notifications, ${unreadNotifications} unread`}
    onClick={() => setNotificationsOpen((prev) => !prev)}
  >
    <Bell size={19} />

    {unreadNotifications > 0 && (
      <span className="notification-badge">
        {unreadNotifications > 99 ? "99+" : unreadNotifications}
      </span>
    )}
  </button>

  <Notifications
    open={notificationsOpen}
    onClose={() => setNotificationsOpen(false)}
    onUnreadCountChange={setUnreadNotifications}
  />
</div>
            <div className="topbar-date">28 Dec 2026</div>
          </div>
        </header>

        <section className="page-content">
          <div className="page-heading">
            <div>
              <div className="eyebrow">
                <span className="eyebrow-line" />
                SUPPLY CHAIN INTELLIGENCE
              </div>

              <h1>{activePage}</h1>

              <p>
                Monitor performance, uncover insights, and make
                data-driven decisions.
              </p>
            </div>

            <select
  className="date-filter"
  value={selectedPeriod}
  onChange={(e) => setSelectedPeriod(e.target.value)}
>
  <option value="7d">Last 7 days</option>
  <option value="30d">Last 30 days</option>
  <option value="90d">Last 90 days</option>
  <option value="all">All time</option>
</select>
          </div>

          {activePage === "Overview" ? (
            <>
              <div className="welcome-panel">
                <div>
                  <span className="welcome-tag">
                    YOUR BUSINESS AT A GLANCE
                  </span>

                  <h2>Clarity across your entire supply chain.</h2>

                  <p>
                    One intelligent workspace for demand forecasting,
                    logistics performance, and operational insights.
                  </p>
                </div>

                <div className="welcome-decoration">
                  <div className="decoration-circle circle-one" />
                  <div className="decoration-circle circle-two" />

                  <div className="decoration-center">
                    <Package size={34} strokeWidth={1.3} />
                  </div>

                  <div className="decoration-label">
                    <span className="status-dot" />
                    Live workspace
                  </div>
                </div>
              </div>

              <div className="section-heading">
                <div>
                  <h2>Performance overview</h2>
                  <p>Your key operational metrics</p>
                </div>

                <span className="data-source-label">
                  <span className="status-dot" />
                  PostgreSQL connected
                </span>
              </div>

              {loading && (
                <div className="loading-placeholder">
                  <RefreshCw className="loading-spinner" size={28} />
                  <h3>Loading analytics...</h3>
                  <p>Fetching live data from your database.</p>
                </div>
              )}

              {error && (
                <div className="error-panel">
                  <h3>Data connection error</h3>
                  <p>{error}</p>
                </div>
              )}

              {!loading && !error && overview && (
                <>
                  <div className="metrics-grid">
                    {metrics.map((metric) => {
                      const Icon = metric.icon;

                      return (
                        <article className="metric-card" key={metric.label}>
                          <div className="metric-top">
                            <span>{metric.label}</span>

                            <div className={`metric-icon ${metric.color}`}>
                              <Icon size={19} />
                            </div>
                          </div>

                          <div className="metric-value">
                            {metric.value}
                          </div>

                          <p className="metric-description">
                            {metric.description}
                          </p>
                        </article>
                      );
                    })}
                  </div>

                  <div className="inventory-summary">
                    <div>
                      <span className="summary-label">
                        CURRENT INVENTORY POLICY
                      </span>

                      <h3>{overview.inventory_policy}</h3>

                      <p>
                        Forecast horizon: {overview.forecast_horizon_days} days
                      </p>
                    </div>

                    <div className="summary-cost">
                      <span>SIMULATED INVENTORY COST</span>

                      <strong>
                        ₹{formatNumber(overview.total_inventory_cost)}
                      </strong>
                    </div>
                  </div>

                  <Suspense
  fallback={
    <div className="loading-placeholder">
      <RefreshCw className="loading-spinner" size={28} />
      <h3>Loading charts...</h3>
    </div>
  }
>
  <AnalyticsCharts />
</Suspense>

                  <p className="generated-at">
                    Data generated:{" "}
                    {new Date(overview.generated_at).toLocaleString("en-IN")}
                  </p>
                </>
              )}
            </>
          ) : activePage === "Demand & Inventory" ? (
            <DemandInventory />
          ) : activePage === "Logistics" ? (
            <Logistics period={selectedPeriod} />
          ) : activePage === "Payments" ? (
  <Payments period={selectedPeriod} />
) : activePage === "Route Analysis" ? (
  <Routes period={selectedPeriod} />
) : activePage === "Seller Performance" ? (
  <Sellers period={selectedPeriod} />
) : (
            <div className="loading-placeholder">
              <LayoutDashboard size={28} />
              <h3>{activePage}</h3>

              <p>
                This analytics section will be developed with its
                corresponding live API data.
              </p>
            </div>
          )}

          <footer className="dashboard-footer">
            <span>© 2026 SupplyChainIQ</span>
            <span>Built for smarter supply chains.</span>
          </footer>
        </section>
      </main>
    </div>
  );
}

export default App;
