# SupplyChainIQ
### Supply Chain Analytics and Intelligence Platform

**SupplyChainIQ** is an end-to-end analytics platform that transforms raw business and supply chain data into actionable insights. It combines demand forecasting, inventory analysis, logistics monitoring, payment investigation, seller performance analysis, and interactive business visualizations.

The platform uses two real-world datasets: the M5 Forecasting dataset for demand and inventory analysis, and the Brazilian E-Commerce (Olist) dataset for e-commerce and supply chain analytics.

The project demonstrates a complete analytics workflow, from data preparation and database integration to backend API development and an interactive frontend dashboard.

---

## 1. Project Objectives

- Analyze supply chain and logistics performance.
- Monitor order delivery and seller performance.
- Investigate payment-related mismatches.
- Analyze product category and route performance.
- Forecast product demand using historical sales data.
- Support inventory planning through demand forecasting and simulation.
- Build an interactive dashboard for exploring business metrics.
- Support data-driven operational decision-making.

## 2. Technology Stack

| Component | Technologies |
|---|---|
| Programming Languages | Python, JavaScript |
| Data Analysis | Pandas, NumPy |
| Database | PostgreSQL |
| Backend Framework | FastAPI |
| Frontend Framework | React.js |
| Data Visualization | Recharts |
| UI Icons | Lucide React |
| API Documentation | FastAPI Swagger UI |
| Development Tools | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 3. System Architecture

SupplyChainIQ follows a modular, three-layer architecture.

### 3.1 Data Layer

- Real-world M5 and Olist datasets.
- Raw data storage and preprocessing.
- PostgreSQL database.
- Analytical tables and processed forecasting outputs.

### 3.2 Backend Layer

- Python-based FastAPI application.
- PostgreSQL database connectivity.
- Business logic and analytical calculations.
- REST API endpoints.
- Date-period filtering for relevant Olist analytics.

### 3.3 Frontend Layer

- React.js dashboard.
- Interactive KPI cards and charts.
- Business analytics modules.
- Shared date-period filter for relevant Olist modules.
- Responsive dashboard interface.

### 3.4 Data Flow

1. Raw datasets are prepared and processed.
2. Data is stored in PostgreSQL and processed analytical files.
3. FastAPI retrieves data and provides analytical results through REST APIs.
4. React consumes the API responses.
5. The dashboard displays business metrics and visual insights.

## 4. Main Dashboard Modules

| Module | Purpose |
|---|---|
| Overview | Displays high-level business performance indicators |
| Demand & Inventory | Presents demand forecasting and inventory analysis |
| Logistics | Analyzes delivery performance and delays |
| Payments | Investigates payment records and mismatches |
| Routes | Presents geographic and route performance |
| Categories | Analyzes product category performance |
| Sellers | Evaluates seller-level performance |

## 5. Datasets

SupplyChainIQ uses two real-world datasets for different analytical objectives.

### 5.1 M5 Forecasting Dataset

**Purpose:** Demand forecasting and inventory planning.

The M5 dataset provides historical retail sales, calendar events, and product price information.

**Source files:**

- `calendar.csv` – Calendar dates, events, and related information.
- `sales_train_evaluation.csv` – Historical sales data for evaluation.
- `sales_train_validation.csv` – Historical sales data for validation.
- `sell_prices.csv` – Product selling prices.

**Processed outputs:**

- `sales_daily_long.csv.gz`
- `final_28_day_forecast.csv`
- `inventory_simulation.csv`
- Chunked sales data stored in `sales_long_chunks/`.

The processed sales data and forecasting outputs support demand analysis and inventory planning.

### 5.2 Brazilian E-Commerce (Olist) Dataset

**Purpose:** E-commerce, logistics, payment, seller, product, and customer review analysis.

The Olist dataset contains information about orders, customers, products, sellers, payments, reviews, and geographic locations.

**Source files:**

- `olist_customers_dataset.csv`
- `olist_geolocation_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_products_dataset.csv`
- `olist_sellers_dataset.csv`
- `product_category_name_translation.csv`

### 5.3 Data Organization

| Directory | Description |
|---|---|
| `data/raw/` | Original M5 source datasets |
| `data/raw/olist/` | Original Olist source datasets |
| `data/processed/` | Processed analytical outputs |
| `data/processed/sales_long_chunks/` | Chunked sales data files |

Chunked storage helps manage large sales datasets during data processing.

## 6. Project Structure

The project is organized into separate directories for data, backend services, frontend application, documentation, and supporting scripts.

```text
SupplyChainIQ/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   └── test_database.py
│
├── data/
│   ├── raw/
│   │   └── olist/
│   └── processed/
│       └── sales_long_chunks/
│
├── docs/
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   └── 02_data_preparation.ipynb
│
├── reports/
│
├── scripts/
│
├── .venv/
│
└── PROJECT_DOCUMENTATION.md
```

**Directory responsibilities:**

| Directory | Responsibility |
|---|---|
| `backend/` | FastAPI application, database connection, and database testing |
| `data/` | Raw and processed datasets |
| `docs/` | Research notes and project documentation |
| `frontend/` | React dashboard application |
| `notebooks/` | Data inspection and preparation notebooks |
| `reports/` | Analytical reports and project outputs |
| `scripts/` | Supporting data processing and automation scripts |
| `.venv/` | Local Python virtual environment |

*Note: `.venv/` is a local development environment and should not be committed to GitHub.*

## 7. Database Design

SupplyChainIQ uses PostgreSQL as its primary relational database. Separate database schemas organize source e-commerce data, forecasting outputs, and analytical results.

### 7.1 Database Technology

- Database: PostgreSQL
- Python database driver: psycopg2
- Configuration: Environment variables stored in `backend/.env`
- Connection management: Centralized `get_db_connection()` function in `backend/database.py`

### 7.2 Database Schemas and Tables

The backend references the following database schemas and tables.

**Olist Schema**

Stores source e-commerce data used for operational analytics.

- `olist.orders`
- `olist.payments`
- `olist.reviews`
- `olist.order_items`
- `olist.geolocation`
- `olist.sellers`
- `olist.customers`
- `olist.products`
- `olist.category_translation`

**M5 Schema**

Stores forecasting and inventory simulation data.

- `m5.fact_forecast`
- `m5.fact_inventory_simulation`

**Analytics Schema**

Stores analytical summaries and performance data.

- `analytics.demand_overview`
- `analytics.payment_overview`
- `analytics.route_performance`
- `analytics.seller_performance`

### 7.3 Database Connectivity

The backend connects to PostgreSQL through the centralized `get_db_connection()` function.

Database credentials are read from environment variables rather than being hardcoded into application source files.

## 8. Backend API Documentation

SupplyChainIQ uses FastAPI to expose REST APIs that connect PostgreSQL with the React frontend.

### 8.1 API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | API home |
| `/health` | GET | Application health check |
| `/db-status` | GET | Database connectivity status |
| `/api/overview` | GET | Business overview metrics |
| `/api/logistics` | GET | Logistics performance |
| `/api/payments` | GET | Payment analytics |
| `/api/routes` | GET | Route performance |
| `/api/categories` | GET | Product category analytics |
| `/api/sellers` | GET | Seller performance |
| `/api/forecast` | GET | Demand forecasting results |
| `/api/inventory` | GET | Inventory simulation results |
| `/api/notifications` | GET | Business notifications |

### 8.2 Date-Based Filtering

The Olist analytical endpoints support a shared date-period filter.

**Supported periods:**

| Period | Description |
|---|---|
| `7d` | Last 7 days of available dataset history |
| `30d` | Last 30 days of available dataset history |
| `90d` | Last 90 days of available dataset history |
| `all` | Entire available dataset history |

Example API request:

```text
/api/logistics?period=30d
```

The date ranges are calculated relative to the latest available order purchase date in the dataset, not the current calendar date.

The shared period filter is applied to the relevant Olist analytics modules. The M5 demand and inventory outputs use their own forecasting data.

### 8.3 Interactive API Documentation

FastAPI provides an interactive Swagger UI interface for inspecting and testing API endpoints.

Local development URL:

```text
http://127.0.0.1:8000/docs
```

## 9. Analytics & Business Methodology

SupplyChainIQ converts raw operational data into business insights through data preparation, forecasting, and performance analysis.

### 9.1 Demand Forecasting

- Analyze historical product sales.
- Prepare daily sales data for forecasting.
- Generate a 28-day demand forecast.
- Use forecast outputs to support inventory planning.

### 9.2 Inventory Simulation

- Analyze demand and inventory requirements.
- Use forecast outputs to simulate inventory scenarios.
- Evaluate inventory planning requirements.
- Support data-driven inventory decisions.

### 9.3 Logistics Performance Analysis

- Analyze order delivery performance.
- Measure delivery delays.
- Calculate average delivery time.
- Evaluate seller-level delivery performance.

### 9.4 Payment Analysis

- Analyze order payment records.
- Investigate multiple payment records.
- Identify potential mismatches between payment totals and order item totals.
- Generate payment performance summaries.

### 9.5 Route Performance Analysis

- Analyze seller and customer geographic information.
- Evaluate route-level performance.
- Study geographic patterns in delivery operations.

### 9.6 Product Category Analysis

- Analyze product category performance.
- Evaluate order item activity.
- Incorporate customer review information into category analysis.

### 9.7 Seller Performance Analysis

- Evaluate seller order activity.
- Analyze delivered and delayed orders.
- Calculate seller-level delivery performance.
- Examine seller ratings and geographic information where available.

## 10. Frontend Dashboard

The SupplyChainIQ frontend is developed using React.js and provides an interactive interface for exploring business and supply chain analytics.

### 10.1 Dashboard Features

- Centralized dashboard navigation.
- KPI cards for business performance indicators.
- Interactive charts and data visualizations.
- Shared date-period filter across relevant Olist modules.
- API-driven data loading.
- Responsive dashboard layout.

### 10.2 Dashboard Modules

| Module | Functionality |
|---|---|
| Overview | Displays high-level business metrics |
| Demand & Inventory | Presents demand forecasts and inventory simulation |
| Logistics | Displays delivery and delay analysis |
| Payments | Presents payment analytics and mismatch investigation |
| Routes | Visualizes route performance |
| Categories | Displays product category insights |
| Sellers | Presents seller-level performance |

### 10.3 Frontend Technologies

- **React.js:** Component-based user interface.
- **JavaScript:** Application logic.
- **Recharts:** Data visualization and charts.
- **Lucide React:** Interface icons.
- **CSS:** Dashboard styling and responsive layouts.

### 10.4 API Integration

The frontend communicates with the FastAPI backend through reusable API functions defined in:

```text
frontend/src/api.js
```

The relevant Olist modules receive the selected date period and request updated data when the shared filter changes.

### 10.5 Responsive Design

The dashboard was tested using browser responsive mode, including an iPhone 16 viewport.

## 11. Testing & Quality Assurance

SupplyChainIQ was tested across its backend, database, frontend, API integration, and responsive interface.

### 11.1 Backend Testing

- Verified FastAPI application startup.
- Checked API endpoint availability.
- Tested database connectivity.
- Verified analytical API responses.

### 11.2 Database Testing

- Verified PostgreSQL connectivity.
- Tested database-backed API queries.
- Checked analytical response structures.

### 11.3 API Integration Testing

- Verified frontend-to-backend API communication.
- Checked API request status codes.
- Confirmed successful API responses with HTTP 200 during final testing.

### 11.4 Frontend Testing

- Tested dashboard navigation and module rendering.
- Verified shared date-period filter behavior.
- Checked browser console for project-related errors.

### 11.5 Responsive Testing

- Tested the dashboard using browser responsive mode.
- Checked layout behavior at an iPhone 16 viewport.

## 12. Installation & Setup

Follow these steps to configure and run SupplyChainIQ locally.

### 12.1 Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Git
- Visual Studio Code (recommended)

### 12.2 Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd SupplyChainIQ
```

Replace the placeholder with the actual GitHub repository URL.

### 12.3 Backend Environment

Create a Python virtual environment if one does not already exist:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the backend dependencies required by the application. Keep the dependency list in a project requirements file so that another developer can reproduce the environment.

### 12.4 Database Configuration

Create or configure the PostgreSQL database and ensure the required schemas and tables are available.

Configure the following environment variables in `backend/.env`:

```env
DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=
```

Use your own local database credentials. Do not upload `.env` or actual passwords to a public repository.

### 12.5 Start the Backend

From the project root directory:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 12.6 Start the Frontend

Open a separate terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the local frontend URL displayed by Vite in the terminal.

## 13. Project Status

**Development and integration:** Completed.

**Final validation:** Backend, database connectivity, API responses, frontend integration, shared date filtering, and responsive layout were tested.

**Documentation:** Project documentation is being finalized for repository release.

---

## Future Enhancements

Potential future improvements include:

- Automated data refresh pipelines.
- Enhanced forecasting model evaluation.
- More advanced inventory optimization.
- Additional operational KPIs.
- Cloud deployment and production monitoring.

