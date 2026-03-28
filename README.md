# 🚔 SecureCheck: A Python-SQL Digital Ledger for Police Post Logs

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualizations-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=for-the-badge&logo=pandas&logoColor=white)

> A centralized digital ledger system for police check post operations — enabling real-time vehicle logging, automated suspect flagging, and analytics-driven decision-making through an interactive Streamlit dashboard backed by MySQL.

---

## 📋 Table of Contents

- [Problem Statement](#-problem-statement)
- [Business Use Cases](#-business-use-cases)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Dataset](#-dataset)
- [Setup & Installation](#-setup--installation)
- [How to Run](#-how-to-run)
- [Data Preprocessing](#-data-preprocessing)
- [Database Design](#-database-design)
- [SQL Queries](#-sql-queries)
- [Streamlit Dashboard](#-streamlit-dashboard)
- [Automated Report Generation](#-automated-report-generation)
- [Results](#-results)

---

## 🚨 Problem Statement

Police check posts require a centralized system for logging, tracking, and analyzing vehicle movements. Currently, **manual logging and inefficient databases** slow down security processes. This project builds a MySQL-based check post database with a Python-powered Streamlit dashboard for real-time insights and alerts.

---

## 💼 Business Use Cases

- 🚗 Real-time logging of vehicles and personnel at check posts
- 🔍 Automated suspect vehicle identification using SQL queries
- 📊 Check post efficiency monitoring through data analytics
- 🧩 Crime pattern analysis with Python scripts
- 🗄️ Centralized database for multi-location check post management

---

## 📁 Project Structure

```
SecureCheck/
│
├── traffic_stops.csv              # Raw dataset
│
├── main.py                        # Data processing + MySQL pipeline
│   ├── Step 0 — Load & explore dataset
│   ├── Step 1 — Drop redundant columns
│   ├── Step 2 — Handle NaN values
│   ├── Step 3 — Format dates for MySQL
│   ├── Step 4 — Create MySQL database & tables
│   ├── Step 5 — Insert data (drivers, vehicles, violations, traffic_stops)
│   └── Step 6 — Indexes, flagged_vehicles, roles, system_logs
│
├── streamlit_app.py               # Streamlit dashboard (main UI)
│
├── queries/                       # SQL query files (.sql)
│   ├── top_drug_vehicles.sql
│   ├── frequent_vehicle.sql
│   ├── driver_age_arrest_rate.sql
│   ├── gender_distribution.sql
│   ├── race_and_gender_highest_search_rate.sql
│   ├── most_daytime_delay.sql
│   ├── avg_violation_stop_duration.sql
│   ├── night_stops_leading_toarrest.sql
│   ├── most_violations_searches_arrest.sql
│   ├── young_violating_drivers.sql
│   ├── least_violations_searches_arrest.sql
│   ├── country_high_drug_rate.sql
│   ├── arrestrate_country_violation.sql
│   ├── country_with_most_stops.sql
│   ├── yearly_breakdown_stops_arrest.sql
│   ├── driver_violation_basedon_race_age.sql
│   ├── time_period_analysis.sql
│   ├── violation_high_search_arrest_rate.sql
│   ├── driver_demogrphy_country.sql
│   └── violations_high_arrest_rate.sql
│
├── reports/                       # Auto-generated CSV reports (created at runtime)
│
├── README.md
```

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.x |
| Database | MySQL 8.0 (`secure_check` database) |
| Dashboard | Streamlit |
| Charts | Plotly Express |
| Data Processing | Pandas, NumPy |
| DB Connector | mysql-connector-python |
| Visualization | Matplotlib |

---

## 📂 Dataset

**File:** `traffic_stops.csv`

| Column | Description |
|--------|-------------|
| `stop_date` | Date of the traffic stop |
| `stop_time` | Time of the traffic stop |
| `country_name` | Region/country of the stop |
| `driver_gender` | Gender of the driver |
| `driver_age` | Age of the driver |
| `driver_age_raw` | Raw age value *(dropped during preprocessing)* |
| `driver_race` | Race/ethnicity of the driver |
| `violation_raw` | Raw violation string *(dropped during preprocessing)* |
| `violation` | Cleaned violation category |
| `search_conducted` | Whether a search was conducted (Boolean) |
| `search_type` | Type of search performed |
| `stop_outcome` | Result: Warning / Citation / Arrest |
| `is_arrested` | Whether the driver was arrested (Boolean) |
| `stop_duration` | Duration category: 0-15 Min / 16-30 Min / 30+ Min |
| `drugs_related_stop` | Whether the stop was drug-related (Boolean) |
| `vehicle_number` | Vehicle registration plate number |

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/securecheck.git
cd securecheck
```

### 2. Install Python dependencies

```bash
pip install pandas numpy streamlit plotly mysql-connector-python matplotlib emoji
```

### 3. Configure MySQL

Make sure MySQL is running locally. Update the credentials in `main.py` and `streamlit_app.py` if needed:

```python
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password"
)
```

---

## ▶️ How to Run

### Step 1 — Run the data pipeline

This creates the database, tables, cleans the data, and inserts all records.

```bash
python main.py
```

### Step 2 — Launch the Streamlit dashboard

```bash
streamlit run streamlit_app.py
```

Dashboard opens at: **http://localhost:8501**

### Step 3 — Generate automated reports *(optional)*

```bash
python report_runner.py
```

CSV reports are saved to the `reports/` folder and logged to `system_logs` in MySQL.

---

## 🧹 Data Preprocessing

| Step | Action | Detail |
|------|--------|--------|
| 1 | Load dataset | `pd.read_csv('traffic_stops.csv')` |
| 2 | Drop redundant columns | Removed `driver_age_raw` and `violation_raw` |
| 3 | Fill NaN values | `search_type` → `fillna('Unknown')` |
| 4 | Format dates | Converted `DD-MM-YYYY` → `YYYY-MM-DD` for MySQL compatibility |

---

## 🗄️ Database Design

**Database name:** `secure_check`

Six tables are created with proper foreign key relationships:

```
drivers ──────────────┐
vehicles ─────────────┼──► traffic_stops (Fact Table)
violations ───────────┘

flagged_vehicles  (auto-populated via upsert)
system_logs       (report run audit trail)
```

### Table Summary

| Table | Primary Key | Purpose |
|-------|-------------|---------|
| `drivers` | `driver_id` (AUTO_INCREMENT) | Driver demographics |
| `vehicles` | `vehicle_number` | Unique vehicle registrations |
| `violations` | `violation_id` (AUTO_INCREMENT) | Violation type categories |
| `traffic_stops` | `stop_id` (AUTO_INCREMENT) | Main fact table — all stop events |
| `flagged_vehicles` | `vehicle_number` | Vehicles with 5+ drug-related stops |
| `system_logs` | `log_id` (AUTO_INCREMENT) | Report generation audit log |

### Indexes Created

```sql
CREATE INDEX idx_driver_id      ON traffic_stops(driver_id);
CREATE INDEX idx_violation_id   ON traffic_stops(violation_id);
CREATE INDEX idx_vehicle_number ON traffic_stops(vehicle_number);
CREATE INDEX idx_country_name   ON traffic_stops(country_name);
```

### MySQL Roles

| Role | Privilege |
|------|-----------|
| `officer` | `SELECT` on `traffic_stops` only |
| `admin` | Full privileges on `secure_check.*` |

---

## 🔎 SQL Queries

### Basic Insights (14 Queries)

| # | Query | Chart Type |
|---|-------|-----------|
| 1 | Top 10 vehicles in drug-related stops | Bar |
| 2 | Most frequently searched vehicles | Bar |
| 3 | Driver age group with highest arrest rate | Bar |
| 4 | Gender distribution of drivers by country | Grouped Bar |
| 5 | Race & gender with highest search rate | Grouped Bar |
| 6 | Time of day with most traffic stops | Pie |
| 7 | Average stop duration by violation type | Bar |
| 8 | Night stops leading to arrest | Line |
| 9 | Most violations with searches and arrests | Bar |
| 10 | Common violations by young drivers (under 25) | Bar |
| 11 | Least violations with searches and arrests | Bar |
| 12 | Country with highest drug stop rate | Bar |
| 13 | Arrest rate by country and violation | Grouped Bar |
| 14 | Country with most stops | Bar |

### Advanced Insights (6 Queries)

| # | Query | Technique |
|---|-------|-----------|
| 1 | Yearly breakdown of stops and arrests | Subquery + GROUP BY |
| 2 | Yearly breakdown (cumulative) | Window — `SUM OVER PARTITION BY` |
| 3 | Driver violation trends by age and race | Double subquery JOIN |
| 4 | Time period analysis (monthly %) | JOIN on year |
| 5 | Violations with high search and arrest rate | `COUNT OVER PARTITION BY` |
| 6 | Driver demographics by country | Multi-dimension GROUP BY |
| 7 | Top 5 violations with highest arrest rate | LIMIT + ORDER BY |

---

## 📊 Streamlit Dashboard

### Section 1 — Police Logs Overview
- Displays the full `traffic_stops` table fetched live from MySQL
- Country filter dropdown
- Arrests highlighted in green, custom styled headers

### Section 2 — Key Metrics (KPI Cards)
Four color-coded HTML metric cards:

| Metric | Color |
|--------|-------|
| Total Stops | Teal |
| Total Arrests | Blue |
| Total Searches | Purple |
| Drug-Related Stops | Red |

### Section 3 — Insights (14 SQL Queries)
- Dropdown to select any of the 14 queries
- **Run Query** button executes and shows results
- Auto-renders the appropriate Plotly chart per query

### Section 4 — Advanced Insights (6 Queries)
- Separate dropdown for advanced window/subquery results
- **Generate Report** button
- Facet bar charts for multi-dimension comparisons

### Section 5 — Add New Police Log & Predict Outcome
- Form inputs: stop date, time, country, driver gender/age/race, search details, vehicle number
- On submit: filters existing data for matching records
- Predicts `stop_outcome` and `violation` using `mode()` of matched rows
- Falls back to `"warning"` / `"speeding"` if no match found
- Displays a natural-language stop summary

---

## 📝 Automated Report Generation

All `.sql` files in `queries/` are auto-discovered and executed. Results are saved as timestamped CSVs and logged to MySQL.

```
queries/top_drug_vehicles.sql  →  reports/top_drug_vehicles_20240101_120000.csv
queries/frequent_vehicle.sql   →  reports/frequent_vehicle_20240101_120001.csv
...
```

Each run is recorded in `system_logs`:

| Column | Description |
|--------|-------------|
| `report_name` | SQL file name |
| `generated_at` | Timestamp of execution |
| `status` | `Success` or `Failed` |
| `notes` | Error message if failed |

---

## ✅ Results

| Outcome | Detail |
|---------|--------|
| ⚡ Faster queries | Indexed columns on driver, vehicle, country |
| 🚨 Auto suspect flagging | Vehicles with 5+ drug stops flagged via `ON DUPLICATE KEY UPDATE` |
| 📊 20+ SQL queries | Basic + advanced analytics powering the dashboard |
| 🔐 Role-based access | `officer` (read-only) and `admin` (full) MySQL roles |
| 📈 Live dashboard | Streamlit reads directly from MySQL — no CSV caching |
| 🎯 Outcome prediction | Predicts stop result and violation type from form inputs |

---

## 📌 Technical Tags

`Python` · `Pandas` · `NumPy` · `MySQL` · `Streamlit` · `Plotly` · `mysql-connector-python` · `SQL` · `Data Preprocessing` · `Window Functions` · `Subqueries` · `Law Enforcement`

---

## 📄 License

This project is built for educational and demonstration purposes under the domain of **Law Enforcement & Public Safety**.