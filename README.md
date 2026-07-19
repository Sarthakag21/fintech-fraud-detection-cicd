# 🚀 Real-Time FinTech Fraud Detection Pipeline on Azure

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Azure](https://img.shields.io/badge/Azure-Cloud-blue)
![Databricks](https://img.shields.io/badge/Databricks-Structured%20Streaming-red)
![Delta Lake](https://img.shields.io/badge/Delta-Lake-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

An end-to-end **Real-Time Fraud Detection Data Engineering Project** built using the Azure ecosystem. The project ingests live transaction data from a web application, processes it using Azure Databricks Structured Streaming with the Medallion Architecture, and visualizes insights through both **Streamlit** and **Power BI** dashboards.

---

# 📌 Project Overview

This project demonstrates a complete enterprise-grade streaming data pipeline.

The pipeline captures real-time financial transactions, performs fraud detection using business rules, stores data in Delta Lake using Bronze-Silver-Gold architecture, and delivers insights through two visualization platforms.

- 📊 Power BI Executive Dashboard (DirectQuery)
- 🌐 Streamlit Real-Time Dashboard

---

# 🏗️ Architecture

<p align="center">

<img width="1536" height="556" alt="architecture-diagram" src="https://github.com/user-attachments/assets/57555da5-cbfe-4573-912d-795ae8883877" />

</p>

---

# 🥇 Medallion Architecture

<p align="center">

<img width="749" height="389" alt="medallion-architecture" src="https://github.com/user-attachments/assets/3286880b-fab9-4b4a-a518-f93c5b00e296" />

</p>

---

# ☁️ Azure Services Used

<p align="center">

<img width="784" height="462" alt="azure-services" src="https://github.com/user-attachments/assets/ba94cb16-15cc-4620-a442-903286b13ce5" />

</p>

| Service | Purpose |
|----------|----------|
| Azure Event Hub | Real-time transaction ingestion |
| Azure Databricks | Streaming ETL processing |
| Delta Lake | ACID-compliant storage |
| Azure Data Lake Storage Gen2 | Data Lake |
| Azure Data Factory | Gold data export |
| Flask API | Dashboard REST API |
| Streamlit | Interactive dashboard |

---

# ⚙️ Tech Stack

## Programming

- Python
- PySpark
- SQL

## Azure

- Azure Databricks
- Azure Event Hub
- Azure Data Factory
- ADLS Gen2
- Unity Catalog

## Data Engineering

- Structured Streaming
- Delta Lake
- Medallion Architecture
- Delta Tables

## Visualization

- Streamlit
- Power BI
- DAX
- Power Query

---

# 🔄 End-to-End Data Flow

```
Web Application
        │
        ▼
Azure Event Hub
        │
        ▼
Azure Data Factory
        │
        ▼
ADLS Gen2
        │
        ▼
Bronze Layer
        │
        ▼
Silver Layer
        │
        ▼
Gold Layer
(Unity Catalog Managed Table)
        │
        ├────────────► Streamlit Dashboard
        │
        └────────────► Power BI (DirectQuery)
```

---

# 🔄 Data Pipeline

## 1️⃣ Data Generation

A custom Python web application continuously generates financial transactions.

Features

- Customer Details
- Merchant Details
- Payment Mode
- Transaction Amount
- Location
- Timestamp

---

## 2️⃣ Azure Event Hub

Receives real-time transaction events from the application.

---

## 3️⃣ Azure Data Factory

Copies streaming events into Azure Data Lake Storage.

---

## 4️⃣ Bronze Layer

Stores raw streaming transaction data.

Tasks

- Raw ingestion
- Schema preservation
- Append only

---

## 5️⃣ Silver Layer

Data Cleaning

- Remove duplicates
- Handle null values
- Standardize schema
- Business validation

---

## 6️⃣ Gold Layer

Fraud Detection Logic

- Fraud Score Calculation
- Fraud Status
- Fraud Reason
- Risk Classification

Gold data is stored as a **Unity Catalog Managed Delta Table**.

---

# 🚨 Fraud Detection Logic

Fraud score is calculated using business rules.

| Rule | Score |
|------|-------|
| Amount > 3 × Average Spend | +40 |
| Customer Risk Score > 80 | +30 |
| High Risk Customer | +20 |
| Transaction From Different City | +10 |

### Fraud Categories

| Score | Status |
|-------|---------|
| 0–29 | LOW RISK |
| 30–60 | MEDIUM RISK |
| >60 | HIGH RISK |

---

# 📊 Streamlit Dashboard

The Streamlit dashboard provides real-time operational monitoring.

### Features

- Live Transactions
- Fraud Alerts
- KPI Cards
- Fraud Score
- Merchant Analysis
- Payment Distribution
- City Analysis

### Screenshot

<img width="1917" height="907" alt="01-dashboard-home" src="https://github.com/user-attachments/assets/d6aebeb2-6ce1-4abf-93bf-3a0397f0cd5a" />

---

# 📈 Power BI Executive Dashboard

Power BI is connected directly to Azure Databricks using **DirectQuery** against the Unity Catalog Gold table.

---

## 📄 Page 1 – Executive Overview

### KPIs

- Total Transactions
- Total Amount
- High Risk Transactions
- Average Fraud Score
- Highest Risk City
- Top Merchant
- Top Payment Mode
- Average Transaction Amount

### Visualizations

- Transaction Trend
- Fraud Trend
- Fraud Status Distribution
- Payment Mode Distribution

<img width="1300" height="727" alt="Page1" src="https://github.com/user-attachments/assets/b0a92a24-0b63-4bff-bc58-172e24f185fe" />

---

## 📄 Page 2 – Business Insights

### Visualizations

- Top Cities by Amount
- Top Fraud Merchants
- Merchant Category Analysis
- Fraud Reasons
- Payment Mode Analysis

### Interactive Filters

- Date
- Merchant
- Payment Mode
- Fraud Status

<img width="1301" height="727" alt="Page2" src="https://github.com/user-attachments/assets/59238849-fb8d-4861-9218-c5f6a6ace013" />

---

## 📄 Page 3 – Fraud Investigation Center

### Features

- Fraud Investigation Table
- Fraud Score
- Fraud Reason
- Customer Details
- Merchant Details
- Search & Filtering
- Drill-down Analysis

<img width="1301" height="727" alt="Page3" src="https://github.com/user-attachments/assets/cc62ae8a-7279-47d8-a1c9-5085af769661" />

---

# 📊 Power BI Features

- DirectQuery Integration
- Azure Databricks Connector
- Unity Catalog
- DAX Measures
- Power Query
- Interactive Filters
- Executive Dashboard
- Investigation Dashboard

---

# 💡 Key Features

- Real-Time Data Streaming
- Event-Driven Architecture
- Structured Streaming
- Medallion Architecture
- Delta Lake
- Unity Catalog
- Fraud Detection
- Streamlit Dashboard
- Power BI Dashboard
- DirectQuery
- Interactive Reporting

---

# 📷 Dashboard Preview

## Fraud Incident Center

<img width="1530" height="832" alt="02-fraud-incident-center" src="https://github.com/user-attachments/assets/756c2d5e-a259-4878-8c42-bf1a7d7c51d7" />

---

## Active High Risk Transactions

<img width="1492" height="392" alt="03-active-high-risk-transactions" src="https://github.com/user-attachments/assets/cc9d1fe0-9d1b-45e1-a7a9-501c116d877d" />

---

## Analytics Dashboard

<img width="1652" height="862" alt="04-live-dashboard-charts" src="https://github.com/user-attachments/assets/89012458-ee46-456e-ab6f-f81329b7ef08" />

---

## Live Transactions

<img width="1510" height="807" alt="05-live-transactions" src="https://github.com/user-attachments/assets/00a9c400-a43a-4d78-ad2b-aaaa1791a59e" />

---

# 📁 Project Structure

```
fintech-fraud-detection/
│
├── architecture/
├── dashboard/
├── flask-api/
├── notebooks/
├── powerbi dashboard/
├── screenshots/
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/yourusername/fintech-fraud-detection.git
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Flask API

```bash
cd flask-api

python app.py
```

---

## Run Dashboard

```bash
cd dashboard

streamlit run app.py
```

---

# 📌 Key Highlights

✔ Real-Time Streaming Pipeline

✔ Medallion Architecture

✔ Structured Streaming

✔ Delta Lake

✔ Fraud Detection Engine

✔ Azure Cloud Integration

✔ Executive Dashboard

✔ Interactive Analytics

✔ REST API

✔ Production-style Project Structure

---

# 🔮 Future Enhancements

- Machine Learning-based Fraud Detection
- Microsoft Fabric Integration
- Email Alerts
- SMS Notifications
- Azure Monitor Integration
- Role-Based Authentication

---

# 👨‍💻 Author

**Sarthak Agarwal**

**Data Engineer**

---

# ⭐ If you found this project useful, don't forget to Star the repository!
