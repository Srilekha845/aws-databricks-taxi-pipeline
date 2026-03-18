# 🚀 Data Engineering Pipeline (AWS + Databricks)

## 📌 Overview

This project implements an **end-to-end data engineering pipeline** that ingests, processes, and transforms taxi trip data using AWS and Databricks.

The pipeline demonstrates **batch data processing, schema handling, and Delta Lake architecture (Bronze → Silver → Gold layers).**

---

## 🏗️ Architecture

```
Data Source (NYC Taxi Dataset)
        ↓
AWS Lambda (Ingestion Script)
        ↓
Amazon S3 (Raw Data Lake)
        ↓
AWS Glue Crawler (Schema Detection)
        ↓
AWS Lambda (Trigger Databricks Jobs)
        ↓
Databricks Job1 (Bronze Layer)
        ↓
Databricks Job2 (Silver + Gold Layers)
        ↓
Analytics-ready Data
```

---

## 🔄 Pipeline Flow

### 1️⃣ Data Ingestion

* Data is fetched from public dataset (NYC Taxi)
* AWS Lambda downloads and uploads data to S3
* Duplicate file handling implemented

---

### 2️⃣ Data Lake (S3)

* Raw data stored in structured folders
* Acts as the **source of truth**

---

### 3️⃣ Metadata Management (Glue)

* Glue Crawler scans S3 data
* Automatically creates schema in Data Catalog

---

### 4️⃣ Orchestration (Lambda)

* S3 event triggers Lambda
* Lambda calls Databricks Jobs API
* Fully automated pipeline

---

### 5️⃣ Data Processing (Databricks)

#### 🔹 Job 1 — Bronze Layer

* Reads raw data from S3
* Handles schema drift
* Cleans and standardizes columns
* Writes to Delta table (`bronze_taxi`)

#### 🔹 Job 2 — Silver Layer

* Reads Bronze table
* Performs aggregations
* Creates daily metrics

#### 🔹 Gold Layer

* Business-level aggregations
* Final analytics-ready dataset

---

## 🧱 Project Structure

```
data-engineering-pipeline/
│
├── ingestion/
│   └── ingest_to_s3.py
│
├── lambda/
│   └── trigger_databricks.py
│
├── databricks/
│   ├── job1_bronze.py
│   └── job2_silver_gold.py
│
├── glue/
│   └── crawler_config.md
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* **AWS S3** → Data Lake
* **AWS Lambda** → Automation & orchestration
* **AWS Glue** → Schema management
* **Databricks (PySpark)** → Data processing
* **Delta Lake** → Storage layer

---

## 🔥 Key Features

* ✔ End-to-end pipeline automation
* ✔ Schema evolution handling
* ✔ Dynamic column mapping
* ✔ Medallion architecture (Bronze / Silver / Gold)
* ✔ Event-driven processing (S3 → Lambda → Databricks)

---

## 📊 Output

* Cleaned and structured datasets
* Aggregated business metrics
* Ready for analytics / BI tools

---

## 🧠 Key Learnings

* Batch vs Streaming concepts
* Data lake architecture design
* Handling schema drift in pipelines
* Orchestrating workflows using AWS services
* Building production-style ETL pipelines

---

## 🚀 Future Improvements

* Add real-time streaming (Kafka / Auto Loader)
* Integrate with Athena / Redshift for querying
* Add monitoring and alerting
* Build dashboard using BI tools

---

## 🙌 Author

Built as a hands-on project to learn and implement real-world data engineering concepts.
