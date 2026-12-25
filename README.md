# 🛍️ Dicoding Collection: Sales Analysis & Interactive Dashboard

This repository features an end-to-end data analysis workflow on the **Dicoding Collection (2021) Dataset** accompanied by a responsive and interactive business dashboard developed using **Streamlit** and **Altair**.

---

## 📊 Project Scope & Business Questions

The primary objective of this project is to perform Exploratory Data Analysis (EDA) on transactional datasets to extract insights and answer critical retail metrics:
1. **Sales & Revenue Dynamics**: What are the overall monthly transaction volume and revenue trends?
2. **Product Success**: Which product categories and specific items lead as best sellers, and which ones underperform?
3. **Demographics Profiling**: What are the geographical, gender-based, and age-group distributions among purchasing customers?
4. **High-Value Customers (RFM)**: Who are the top buyers segmented by Recency, Frequency, and Monetary parameters?

---

## 🖥️ Streamlit Dashboard Key Features

- **Real-time Filtering**: Drill down into data by specific **Order Date** ranges, **Geographical States**, and **Product Types** via sidebar controls.
- **Dynamic KPIs**: Key performance indicators instantly calculating total revenue, unique order count, unit volume, customer reach, and average delivery times.
- **Trend & Projections**: Visualization of monthly order count and revenue trajectories.
- **Comparative Product Metrics**: Side-by-side comparison charts evaluating the top 5 best and worst-selling clothing items sharing uniform limits for direct visual parity.
- **Demographics Breakdowns**: Instant horizontal breakdowns showing customer distribution by Gender, Age Group, and Region.
- **RFM Leaderboard**: Live-generated tables displaying top customers according to Recency, Frequency, and Monetary scores.

---

## ⚙️ Getting Started & Installation

To view the notebook or host the Streamlit dashboard on your local system, follow these steps:

### 1. Clone this Repository
```bash
git clone https://github.com/your-username/dicoding-collection-dashboard.git
cd dicoding-collection-dashboard
```

### 2. Environment Setup
It is recommended to run the project within a virtual environment to manage dependencies safely:
```bash
# Initialize virtual environment
python -m venv venv

# Activate the environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Required Libraries
Install all necessary packages via pip:
```bash
pip install -r requirements.txt
```
*Note: Your `requirements.txt` should contain at least:*
```text
streamlit
pandas
altair
```

### 4. Run the Streamlit Dashboard
Ensure your cleaned dataset (`all_data.csv`) is placed in the same folder as your dashboard script (`app.py`), then launch the server:
```bash
streamlit run dashboard.py
```
Your browser should automatically navigate to the dashboard at `http://localhost:8501`.

---

## 📈 Summary of Insights

- **Seasonality & Peaks**: Sales surged dramatically in **March 2021** reaching a record $131,364 in revenue, while **May 2021** saw the lowest volume with only 84 transactions.
- **Product Trends**: **Trousers** and **Jackets** lead overall volume over Shirts. Specifically, **Joggers** stood out as the top-performing item (334 units sold).
- **Demographics Core**: **Adults (ages 25-64)** account for **68%** of active transactions. Geographically, **South Australia** yields the highest customer concentration.
- **RFM Focus**: Customer ID **282** proved to be the highest spending buyer overall ($7,632), while customer ID **571** shopped most frequently with 6 unique orders.
