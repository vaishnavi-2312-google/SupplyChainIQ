
const API_BASE_URL = import.meta.env.VITE_API_URL || "";

async function fetchData(endpoint, period = null) {
  const query = period
    ? `?${new URLSearchParams({ period })}`
    : "";

  const response = await fetch(
    `${API_BASE_URL}${endpoint}${query}`
  );

  if (!response.ok) {
    throw new Error(`API request failed: ${endpoint}`);
  }

  return response.json();
}

// Olist APIs — support shared period filter
export const getLogistics = (period = "all") =>
  fetchData("/api/logistics", period);

export const getPayments = (period = "all") =>
  fetchData("/api/payments", period);

export const getRoutes = (period = "all") =>
  fetchData("/api/routes", period);

export const getCategories = (period = "all") =>
  fetchData("/api/categories", period);

export const getSellers = (period = "all") =>
  fetchData("/api/sellers", period);

// Other APIs — no Olist period filter
export const getOverview = () => fetchData("/api/overview");

export const getForecast = () => fetchData("/api/forecast");

export const getInventory = () => fetchData("/api/inventory");

export const getNotifications = () =>
  fetchData("/api/notifications");
