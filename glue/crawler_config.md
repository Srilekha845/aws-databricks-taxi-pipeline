# AWS Glue Crawler Configuration

## Purpose

AWS Glue Crawler is used to automatically detect schema from S3 data and register it in the Glue Data Catalog.

---

## Configuration

* **Data Source:**
  s3://deproject1datalake/raw/

* **Crawler Name:**
  taxi-crawler

* **IAM Role:**
  AWSGlueServiceRole

* **Database Name:**
  taxi_db

* **Table Prefix:**
  taxi_

---

## Behavior

* Detects schema automatically
* Handles new partitions/files
* Updates schema when new data arrives

---

## Why Glue?

* Avoid manual schema creation
* Enables Athena querying
* Works well with S3 data lake
