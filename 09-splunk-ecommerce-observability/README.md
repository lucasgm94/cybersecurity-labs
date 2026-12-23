# 🔍 Splunk E-Commerce Observability Lab

A hands-on **Splunk Enterprise (Free License)** portfolio project analyzing web access logs and product sales from the official Buttercup Games sample dataset. This lab demonstrates log ingestion, CSV lookup enrichment, SPL query design, HTTP error tracking, and dashboard visualization.

## 📑 Table of Contents
- [Objectives](#-objectives)
- [Architecture & Data Sources](#-architecture--data-sources)
- [Important Note: Time Range (`All time`)](#-important-note-time-range-all-time)
- [Repository Structure](#-repository-structure)
- [Key SPL Use Cases](#-key-spl-use-cases)
- [Lookup Schema (`prices.csv`)](#-lookup-schema-pricescsv)
- [Screenshots](#-screenshots)
- [How to Reproduce](#-how-to-reproduce)

## 🎯 Objectives
- 📥 Ingest and index semi-structured web access logs (`access_combined_wcookie`) into a dedicated Splunk index (`buttercup-lab`).
- 💰 Enrich transactional purchase events using a CSV lookup table (`prices.csv`) to calculate regular and promotional revenue.
- 🚦 Track HTTP traffic health and isolate client (`4xx`) and server (`5xx`) error spikes over time.
- 🕵️ Identify client IPs generating abnormal HTTP error rates.
- 📊 Build and export a centralized operational dashboard in Splunk.

## 🏗️ Architecture & Data Sources
- 🖥️ **Platform:** Splunk Enterprise (Free License — 500 MB/day ingestion limit, no scheduled alerts or role-based access control).
- 🗂️ **Index:** `buttercup-lab`
- 🏷️ **Host:** `buttercup-lab` *(same identifier used for both index and host during ingestion)*
- 📄 **Sourcetype:** `access_combined_wcookie`
- 📦 **Dataset:** Official Splunk tutorial data (`tutorialdata.zip` and `Prices.csv.zip`).
  - *Note: Raw `.zip` archive files are excluded from this repository. You can download them directly from Splunk's official tutorial documentation.*

## ⏰ Important Note: Time Range (`All time`)
> ⚠️ **Use `All time` in the Splunk time range picker when running searches or viewing the dashboard.**
>
> Because `tutorialdata.zip` contains historical sample logs rather than live real-time traffic, default time windows such as *Last 24 hours* or *Last 15 minutes* will return **0 events**. Always switch the time picker (located to the right of the search bar) to **All time** to inspect the full dataset.

## 📁 Repository Structure
```text
splunk-ecommerce-observability-lab/
├── README.md
├── spl/
│   ├── 01_traffic_and_errors.spl
│   ├── 02_sales_and_lookup_enrichment.spl
│   └── 03_cart_failures_and_anomalies.spl
├── dashboards/
│   └── buttercup_games_overview.xml
├── lookups/
│   └── README.md
└── screenshots/
    ├── 01_dashboard_overview.png
    ├── 02_dashboard_overview.png
    └── 03_error_analysis.png
```

## 🧠 Key SPL Use Cases

### 1. 🚦 Traffic & HTTP Error Rate (`spl/01_traffic_and_errors.spl`)
Monitors overall web traffic health on an hourly basis using `timechart`, separating successful responses (2xx/3xx) from client errors (4xx) and server errors (5xx).

### 2. 🛒 Revenue & Top Selling Products (`spl/02_sales_and_lookup_enrichment.spl`)
Filters successful purchase events (`action="purchase"` and `status=200`) and enriches them with `prices.csv` via the `lookup` command to calculate:

- 📦 Total units sold (`total_sales`)
- 💵 Regular retail revenue (`total_revenue`)
- 🏷️ Discounted/sale revenue (`total_sale_revenue`)
- 📉 Total discount difference (`total_discount`)

### 3. 🚨 Error & Anomaly Detection (`spl/03_cart_failures_and_anomalies.spl`)
Aggregates failing HTTP requests (`status >= 400`) by `clientip`, listing affected URI paths and status codes to surface abnormal or abusive client behavior.

## 🔗 Lookup Schema (`prices.csv`)
The lookup table enriches web events using `productId` as the matching key (see [`lookups/README.md`](lookups/README.md) for full setup instructions):

| Field | Description |
|---|---|
| 🔑 `productId` | Unique product identifier (join key with Splunk events) |
| 📛 `product_name` | Display name of the product |
| 💲 `price` | Standard retail price |
| 🏷️ `sale_price` | Discounted / promotional price |
| 🔢 `Code` | Internal product code |

## 📸 Screenshots

### 📊 Dashboard Overview (Traffic, Errors & Top Products)
![Dashboard Overview](screenshots/01_dashboard_overview.png)

### 📈 Dashboard Overview (Additional Panels / Details)
![Dashboard Overview - Details](screenshots/02_dashboard_overview.png)

### 🚨 Error Analysis (Statistics Table)
![Error Analysis](screenshots/03_error_analysis.png)

## 🚀 How to Reproduce

1. 💻 **Install Splunk Enterprise** locally (switch to the Free license if your trial expires).

2. ⬇️ **Download the sample data:** Get `tutorialdata.zip` and `Prices.csv.zip` from Splunk's official tutorial page.

3. 📤 **Upload web logs:**
   - Go to **Settings > Add Data > Upload** and select `tutorialdata.zip`.
   - Leave Source Type as *Automatic*.
   - Set **Host** to `buttercup-lab` and **Index** to `buttercup-lab` (create it first if needed, or replace `buttercup-lab` with `main` in the SPL queries).

4. 🔗 **Configure the lookup table:**
   - Extract `prices.csv` from `Prices.csv.zip`.
   - Go to **Settings > Lookups > Lookup table files > Add new**.
   - Set destination app to `search`, upload `prices.csv`, and name it `prices.csv`.
   - *(Optional)* Create a **Lookup definition** named `prices_lookup` pointing to `prices.csv`.

5. ▶️ **Run the queries / import the dashboard:**
   - Open **Search & Reporting**, set the time range picker to **All time**, and run the queries inside `spl/`.
   - Alternatively, create a new dashboard in Splunk and paste the source from `dashboards/buttercup_games_overview.xml`.