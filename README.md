# SupplyChainIQ — Supply Chain Analytics & Intelligence Platform

An end-to-end analytics platform designed to transform supply chain data into actionable business insights through demand forecasting, inventory simulation, logistics analytics, and interactive dashboards.

## Overview

SupplyChainIQ combines data analytics, database engineering, backend development, and frontend visualization to help understand and evaluate supply chain performance.

The project uses two real-world datasets:
- **M5 Forecasting Dataset** — for sales analysis, demand forecasting, and inventory simulation.
- **Brazilian E-Commerce (Olist) Dataset** — for order, delivery, seller, and logistics analysis.

## Key Features

### 1. Demand & Inventory Analytics
- Historical sales analysis
- Demand variability and seasonality analysis
- Feature engineering and demand forecasting
- Inventory simulation
- Demand vs. fulfilled quantity analysis
- Inventory cost and stock-level comparisons

### 2. Logistics Analytics
- Order and delivery performance analysis
- Late delivery analysis
- Seller performance insights
- Logistics and route analytics
- Interactive logistics visualizations

### 3. Payments Analytics
- Payment analysis
- Payment mismatch investigation

### 4. Interactive Dashboard
- React-based dashboard
- FastAPI backend integration
- PostgreSQL data connectivity
- Shared date-period filters
- Interactive charts and visualizations
- Responsive dashboard layout

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Data Analysis | Pandas, NumPy |
| Database | PostgreSQL |
| Backend | FastAPI |
| Frontend | React, Vite |
| Visualization | Plotly, Recharts |
| Development Tools | VS Code, Jupyter Notebook, Git, GitHub |

## Project Architecture

```text
SupplyChainIQ/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   └── test_database.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── data/                 # Local datasets (not committed)
├── docs/                 # Project documentation
├── notebooks/            # Analysis notebooks
├── reports/              # Analytical reports and figures
├── scripts/              # Data loading and validation scripts
│
├── requirements.txt
├── PROJECT_DOCUMENTATION.md
└── .gitignore
```

## Getting Started

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/vaishnavi-2312-google/SupplyChainIQ.git
cd SupplyChainIQ
```

### 2. Set Up Python Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

- Install and start PostgreSQL.
- Create the required database and schemas.
- Configure your local database connection settings using the backend configuration.
- Keep credentials in `backend/.env`. Never commit credentials to GitHub.
- Download and prepare the required M5 and Olist datasets locally. The `data/` directory is excluded from Git.

Refer to the documentation and data-loading scripts for database preparation.

### 4. Start the Backend

From the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## Documentation

Detailed project documentation is available in:

- `PROJECT_DOCUMENTATION.md` — Complete project overview, architecture, setup, and API documentation.
- `docs/` — Business research, project planning, data understanding, validation, forecasting, inventory simulation, and logistics analysis.
- `notebooks/` — Step-by-step analytical workflows.
- `scripts/` — Data loading, inspection, and validation utilities.

## Project Goals

- Convert raw datasets into structured analytical insights.
- Identify demand patterns and inventory-related challenges.
- Evaluate delivery and seller performance.
- Build an integrated analytics dashboard.
- Demonstrate an end-to-end data analytics and software development workflow.

## Author

**Vaishnavi Shinde**

GitHub: [@vaishnavi-2312-google](https://github.com/vaishnavi-2312-google)

---

*SupplyChainIQ — Turning Supply Chain Data into Business Intelligence.*
