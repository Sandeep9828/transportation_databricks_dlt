# Transportation Data Pipeline (Databricks Lakeflow / DLT)


This project implements an end-to-end transportation data pipeline using Databricks Lakeflow (DLT) to ingest, transform, and serve trip data for analytics and reporting.

The pipeline follows a Bronze → Silver → Gold architecture with streaming ingestion and CDC-based upserts.



## Architecture Overview
  <img width="2218" height="1506" alt="image" src="https://github.com/user-attachments/assets/eab16398-7de8-4137-accf-3eb82b1ed103" />

# Transportation Trips Data Pipeline (Databricks Lakeflow)

This project implements a streaming data pipeline in Databricks to ingest,
clean, and serve transportation trip data using a Medallion architecture.

The pipeline processes raw trip files using Auto Loader, applies data quality
rules, performs CDC upserts, and produces analytics-ready fact views.

---

## Pipeline Flow

Raw trip CSV files are ingested using Auto Loader.

Bronze → Raw ingestion  
Silver → Cleaned & validated data with CDC upsert  
Gold → Analytics-ready fact views

Data Flow:

Raw Files
   ↓
transportation.bronze.trips
   ↓
trips_silver_staging
   ↓
transportation.silver.trips
   ↓
fact_trips + city-level views

---

## Layers

### Bronze Layer
Streaming ingestion using Auto Loader.

Features:
- Schema evolution support
- Raw data preservation
- Streaming ingestion

Output table:
transportation.bronze.trips

---

### Silver Layer
Applies transformations and validations.

Features:
- Column standardization
- Passenger & driver rating validation
- CDC upsert logic
- Clean schema for analytics

Output:
transportation.silver.trips

---

### Gold Layer
Provides analytical views.

Includes:
- fact_trips
- city-specific trip views

Used by dashboards and BI tools.

---

## Technology Used

- Databricks Lakeflow / DLT
- PySpark
- Delta Lake
- Auto Loader
- Unity Catalog
- Streaming CDC

---

## How to Run

1. Configure source paths in pipeline configuration.
2. Deploy pipeline in Databricks workspace.
3. Run pipeline.
4. Query output tables.

Example:
SELECT * FROM transportation.silver.trips LIMIT 10;

---

## Purpose of Project

This project demonstrates:
- Streaming ingestion
- CDC upsert handling
- Medallion architecture implementation
- Data quality enforcement
- Analytics data modeling

---

Author: Sandeep Singh
