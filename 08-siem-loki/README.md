# 🛡️ Lightweight Home SIEM & Log Analysis Lab

A lightweight, containerized log aggregation and security telemetry lab
built to simulate event ingestion, log querying, and threat detection
workflows. This project leverages **Grafana**, **Loki**, **Promtail**,
and **OWASP Juice Shop** to parse, visualize, and analyze multi-source
security events without the heavy resource overhead of traditional
enterprise SIEM stacks.

------------------------------------------------------------------------

## 📂 Project Structure & Architecture

``` text
├── docker-compose.yml              # 🐳 Orchestrates Loki, Grafana, Promtail, Juice Shop, and Python generators
├── dashboard_siem_casero.json      # 📊 Pre-built Grafana dashboard (SSH, Windows 4625/4624, Nginx, Juice Shop)
├── scripts/
│   ├── gen_logs.py                 # 🐍 Simulates auth logs, Nginx web access, and Windows event JSONs
│   └── juice_traffic.py            # ⚡ Generates normal user behavior and attack traffic (SQLi, XSS, brute force)
├── queries/                        # 📝 Reference files for LogQL queries and filtering patterns
├── screenshots/                    # 📷 Visual documentation and dashboard previews
└── README.md                       # 📖 Project documentation
```

------------------------------------------------------------------------

## 🏗️ Core Components

-   **🔍 Loki:** Cost-effective log aggregation engine. Unlike
    traditional systems that index full-text content, Loki indexes
    metadata streams and labels, helping reduce storage requirements and
    compute overhead.
-   **📊 Grafana:** Visualization platform used to host security
    overview dashboards and explore live logs through LogQL.
-   **🕵️‍♂️ Promtail & Log Generators:** Ingestion components that ship
    simulated security telemetry (`auth`, `nginx`, and `windows`)
    directly into Loki.
-   **🎯 OWASP Juice Shop:** Vulnerable web application used as a
    controlled target to simulate web attacks and generate
    application-layer telemetry.

------------------------------------------------------------------------

## 📊 Pre-Built Dashboard Panels

The included Grafana dashboard (`dashboard_siem_casero.json`) provides
security visibility across multiple telemetry sources:

1.  **🚨 SSH Failed Logins (15m):** Tracks unauthorized SSH access
    attempts.
2.  **🪟 Windows Failed Logons --- Event ID 4625 (15m):** Monitors
    failed Windows authentication events through structured JSON logs.
3.  **🌐 Web Error Codes 401/403/404 (15m):** Helps identify suspicious
    HTTP error patterns and potential web scanning.
4.  **🛒 Juice Shop Unauthorized Access (401):** Tracks
    application-specific authentication failures.
5.  **📈 Time Series & Bar Gauges:** Visualizes historical failure
    rates, top offending attacker IPs (`topk`), and the most frequently
    scanned URI paths.
6.  **⚠️ Security Alert Panels:** Highlights potentially high-risk
    activity, including external successful SSH logins, external RDP
    logons (`LogonType 10`), and URL-based injection attempts such as
    SQLi, XSS, and Path Traversal.

------------------------------------------------------------------------

## 🚀 Setup and Step-by-Step Deployment Guide

### 📋 Prerequisites

-   🐳 **Docker** and **Docker Compose** installed on the host machine.

### 1️⃣ Clone or Prepare the Repository

Ensure that all project files are present and correctly structured in
the local project directory, including the `scripts/` folder with
`gen_logs.py` and `juice_traffic.py`.

### 2️⃣ Start the Environment with Docker Compose

Open a terminal in the project root directory and start the
containerized stack in detached mode:

``` bash
docker compose up -d
```

Verify that the services are running:

``` bash
docker compose ps
```

### 3️⃣ Access Grafana

1.  Open a browser and navigate to `http://localhost:3000`.
2.  Log in with the default credentials:
    -   **Username:** `admin`
    -   **Password:** `admin`

> 🔐 Change default credentials before exposing the environment beyond a
> local, isolated lab.

### 4️⃣ Import the SIEM Dashboard

To load the pre-built security panels from `dashboard_siem_casero.json`:

1.  In Grafana's left sidebar, open **Dashboards**.
2.  Select **New** (or the import option, depending on the Grafana
    version) and choose **Import**.
3.  Select **Upload JSON file** and choose `dashboard_siem_casero.json`
    from the project root.
4.  If prompted, select **Loki** as the data source, then click
    **Import**.

### 5️⃣ Explore Telemetry and Threat Simulations

Once the dashboard is loaded:

1.  Set the time range in the upper-right corner (for example, **Last 15
    minutes** or **Last 3 hours**).
2.  Click **Refresh**.
3.  Review the simulated brute-force attempts, web scans, and
    authentication failures as they appear in the dashboard.

------------------------------------------------------------------------

## 🛠️ Skills & Competencies Demonstrated

-   **🧩 SIEM & Log Engineering:** Centralized log collection, JSON
    parsing, and structured log handling.
-   **🔎 Telemetry & Detection:** Using LogQL queries to move from raw
    log visibility toward actionable detection logic.
-   **🎭 Threat Simulation:** Creating automated telemetry generators to
    test detection rules against brute-force attempts, SQL injection,
    and scanning patterns.
-   **🐳 Infrastructure as Code:** Deploying a reproducible,
    containerized security lab with Docker Compose.

------------------------------------------------------------------------

## 🎯 Project Scope

This project is a lightweight, educational home lab designed to practice
log ingestion, analysis, visualization, and basic threat-detection
workflows. The generated events and attack traffic are simulated in a
controlled environment; dashboard alerts should be treated as lab
detections for investigation and validation, not as proof of malicious
activity in a production environment.
