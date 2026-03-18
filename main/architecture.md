# Pipeline Architecture

## Flow

1. Data is ingested via AWS Lambda
2. Stored in S3 (raw layer)
3. Glue Crawler updates schema
4. Lambda triggers Databricks Job
5. Job1 creates Bronze table
6. Job2 creates Silver & Gold tables

---

## Key Design

* Event-driven pipeline
* Serverless architecture
* Delta Lake storage
* Modular jobs (Job1, Job2)

---

## Why this design?

* Scalable
* Cost-efficient
* Easy to maintain
* Industry-standard architecture
