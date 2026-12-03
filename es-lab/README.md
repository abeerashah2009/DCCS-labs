# Analysing a Public Dataset with Elasticsearch Aggregations and Kibana APIs in Docker

## 1. Project Overview

This project builds a repeatable data analytics platform using Elasticsearch and Kibana inside Docker containers.

The project uses the public NYC taxi trips dataset (`taxis.csv`) from the `seaborn-data` repository. The dataset contains 6,433 taxi trip records from March 2019.

The purpose is to ingest, clean, index, query, analyse, and visualise taxi trip data using Elasticsearch, Elasticsearch SQL, ES|QL, Python, pandas, and Kibana APIs.

The project also demonstrates Elasticsearch security, role-based access control, Kibana saved objects, runtime fields, and batch transforms.

### Business Scenario

A city transport consultancy wants to analyse NYC taxi trips and answer questions such as:

- Which pickup boroughs generate the most revenue?
- Which pickup locations have the highest trip volume?
- At what hours do passengers give higher tips?
- Which airport receives more taxi pickups?
- What is the average cost per mile?
- Which pickup zones generate the highest revenue?

The analytics platform provides repeatable queries and reports to answer these questions.

---

## 2. Project Objectives

The main objectives are:

1. Deploy Elasticsearch and Kibana using Docker Compose.
2. Download and inspect a public taxi dataset.
3. Clean and prepare the dataset using Python and pandas.
4. Create an Elasticsearch index template and strict mapping.
5. Build an ingest pipeline to enrich taxi records.
6. Bulk ingest data using NDJSON.
7. Verify document counts and troubleshoot rejected documents.
8. Perform Elasticsearch Query DSL aggregations.
9. Execute Elasticsearch SQL and ES|QL queries.
10. Cross-check Elasticsearch results using Python and pandas.
11. Create Kibana data views, runtime fields, and saved searches.
12. Export, delete, and import Kibana saved objects.
13. Configure Elasticsearch and Kibana role-based access.
14. Build a batch transform for pickup-zone statistics.
15. Validate the final project.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu 24.04 | Linux environment |
| Docker | Container runtime |
| Docker Compose | Service orchestration |
| Elasticsearch 8.15.3 | Search and analytics engine |
| Kibana 8.15.3 | Data exploration and saved objects |
| Python 3.12 | Data processing and automation |
| pandas 2.2.3 | Dataset cleaning and analysis |
| elasticsearch-py 8.15.1 | Python Elasticsearch client |
| jq | JSON processing |
| curl | REST API requests |
| NDJSON | Bulk data ingestion format |
| Elasticsearch SQL | SQL-based analytics |
| ES|QL | Elasticsearch query language |

---

## 4. System Architecture

The project follows this data processing workflow:

1. Download the public taxi dataset.
2. Inspect and clean the dataset using pandas.
3. Convert cleaned records into NDJSON.
4. Divide the data into smaller bulk-ingestion chunks.
5. Create the Elasticsearch index template and ingest pipeline.
6. Bulk ingest records into Elasticsearch.
7. Query the indexed records using Query DSL, SQL, and ES|QL.
8. Cross-check analytics using Python and pandas.
9. Connect Kibana data views and saved searches.
10. Apply security roles and user permissions.
11. Generate pickup-zone statistics using an Elasticsearch transform.

### Data Flow

```text
Public taxis.csv Dataset
          |
          v
Python and pandas
          |
          v
Data Cleaning and Profiling
          |
          v
NDJSON Conversion
          |
          v
Elasticsearch Bulk API
          |
          v
Elasticsearch Index
          |
          +----------------------+
          |                      |
          v                      v
    Query DSL              SQL / ES|QL
          |                      |
          +----------+-----------+
                     |
                     v
              Analytics Reports
                     |
                     v
               Python/pandas
                     |
                     v
                  Kibana
                     |
                     v
             Data Views and Search
                     |
                     v
              Batch Transform
                     |
                     v
             Pickup Zone Statistics
```

---

## 5. Dataset Information

**Dataset:** NYC Taxi Trips (`taxis.csv`)

**Source:** seaborn-data public repository

**Dataset period:** March 2019

**Total records:** 6,433

**Original columns:** 14

The dataset contains:

- pickup
- dropoff
- passengers
- distance
- fare
- tip
- tolls
- total
- color
- payment
- pickup_zone
- dropoff_zone
- pickup_borough
- dropoff_borough

### Data Cleaning

The dataset was inspected and missing values were identified.

Missing values included:

- payment: 44
- pickup_zone: 26
- dropoff_zone: 45
- pickup_borough: 26
- dropoff_borough: 45

The cleaned dataset was prepared for Elasticsearch ingestion.

The final cleaned dataset contained 6,433 records.

The NDJSON output contained 12,866 lines, representing the Elasticsearch bulk action and document lines for the records.

The bulk data was divided into four chunks.

---

## 6. Elasticsearch Deployment

Elasticsearch and Kibana were deployed using Docker Compose.

### Services

- Elasticsearch
- Kibana

### Deployment Verification

The deployment was checked through:

- Docker container status
- Elasticsearch cluster health
- Elasticsearch root API
- Kibana status API

The services were accessible locally through:

| Service | URL |
|---|---|
| Elasticsearch | http://localhost:9200 |
| Kibana | http://localhost:5601 |

Elasticsearch and Kibana were both running version 8.15.3.

The Elasticsearch cluster reached a green health status during deployment verification.

---

## 7. Index Template, Mapping and Ingest Pipeline

An Elasticsearch index template was created for the taxi dataset.

### Index Information

**Index:** `taxi-trips-2019.03`

**Alias:** `taxi-trips`

**Template:** `taxi-trips-template`

A strict mapping was configured to control the structure and data types of indexed documents.

### Ingest Pipeline

The `taxi-enrich` ingest pipeline was created to enrich taxi records during ingestion.

The pipeline generates additional fields:

| Field | Description |
|---|---|
| ingested_at | Ingestion timestamp |
| duration_min | Trip duration in minutes |
| pickup_hour | Pickup hour |
| day_of_week | Day of the week |
| tip_pct | Tip percentage |
| payment | Normalised lowercase payment method |

The pipeline makes the indexed records more useful for analytics.

---

## 8. Bulk Data Ingestion

The cleaned dataset was converted into Elasticsearch bulk-compatible NDJSON.

The bulk ingestion process used four chunks.

Each chunk was submitted using the Elasticsearch Bulk API.

### Ingestion Verification

The following checks were performed:

- Bulk API responses
- Ingestion errors
- Document counts
- Rejected document troubleshooting
- Duplicate or unwanted test document checks

Three test documents were used for troubleshooting invalid data and were subsequently fixed and removed.

### Final Result

**Indexed documents:** 6,433

**Ingestion errors:** None in the final ingestion result.

The final index was verified using Elasticsearch count APIs.

---

## 9. Task 5 – Elasticsearch Query DSL and Aggregations

Elasticsearch Query DSL was used to analyse the taxi dataset.

The queries included:

- Airport pickup searches
- Borough-based aggregations
- Daily trip trends
- Hourly trip analysis
- Average tip percentage

### Airport Pickup Analysis

The airport pickup query returned:

| Airport | Trips |
|---|---:|
| JFK Airport | 151 |
| LaGuardia Airport | 146 |
| **Total** | **297** |

### Trips by Pickup Borough

| Pickup Borough | Trips |
|---|---:|
| Manhattan | 5,268 |
| Queens | 657 |
| Brooklyn | 383 |
| Bronx | 99 |
| UNKNOWN | 26 |

### Time-Based Analysis

The daily aggregation returned 31 date buckets.

The hourly aggregation returned 24 hour buckets.

The highest average tip percentage was observed at pickup hour 2.

**Best tipping hour:** 02:00

**Average tip percentage:** 26.27%

---

## 10. Task 6 – Elasticsearch SQL and ES|QL

Elasticsearch SQL and ES|QL were used to perform analytics using different query approaches.

### Elasticsearch SQL

SQL queries were created for:

- Trips by borough
- Daily trip trends
- Best tipping hour

The SQL queries were saved under:

`queries/`

The SQL translation API was also tested.

A borough report was exported to:

`reports/sql_borough.csv`

### ES|QL

ES|QL queries were created for:

- Borough statistics
- Daily trip trends
- Airport routes
- Best tipping hour

### Cross-Query Verification

The SQL, ES|QL, and Query DSL results agreed on the best tipping hour.

| Metric | Result |
|---|---:|
| Best tipping hour | 2 |
| Average tip percentage | 26.27% |

This demonstrated consistency between the different Elasticsearch query interfaces.

---

## 11. Task 7 – Python Analytics and pandas Cross-Checks

Python was used to independently analyse Elasticsearch data and compare the results with pandas.

The main script is:

`analytics.py`

The script uses:

- elasticsearch-py
- pandas
- Elasticsearch aggregations
- Elasticsearch scan helpers

### Borough Analytics

The script calculates:

- Trip counts
- Average fare
- Average distance

The Elasticsearch results were compared against pandas groupby calculations.

### Cross-Check Results

| Check | Result |
|---|---|
| Borough comparisons | 4 boroughs |
| Maximum average fare difference | 0.0000 |
| Maximum average distance difference | 0.0000 |
| Airport pickup records | 297 |
| Airport count comparison | PASS |

### Generated Reports

The Python script generated:

- `reports/borough_report.csv`
- `reports/airport_trips.csv`

The results confirmed that Elasticsearch aggregation results matched the independent pandas calculations.

---

## 12. Task 8 – Kibana Data Views and Runtime Fields

Kibana APIs were used to create and manage data views.

### Main Data View

**ID:** `taxi-trips-dv`

**Name:** `NYC Taxi Trips (March 2019)`

**Index pattern:** `taxi-trips`

**Time field:** `pickup`

### Runtime Field

A runtime field named `cost_per_mile` was added.

**Data type:** double

The field calculates:

`total / distance`

The calculation only runs when the required fields exist and distance is greater than 0.5.

### Average Cost Per Mile by Borough

| Borough | Average Cost Per Mile |
|---|---:|
| Manhattan | 9.28 |
| Queens | 5.56 |
| Brooklyn | 6.01 |
| Bronx | 4.90 |

These values were calculated using an Elasticsearch runtime mapping query.

---

## 13. Kibana Saved Search and Saved Object Management

A Kibana saved search was created.

### Saved Search

**ID:** `airport-trips`

**Title:** `Airport pickups`

**Description:** All trips picked up at JFK or LaGuardia.

The saved search contains these columns:

- pickup_zone
- dropoff_borough
- fare
- tip_pct
- duration_min

The results are sorted by pickup time in descending order.

The saved search uses the KQL query:

`pickup_zone.text : airport`

### Saved Object Export and Import

The saved search was exported with its referenced data view.

The following operations were verified:

1. Export the saved search and referenced data view.
2. Inspect the exported NDJSON file.
3. Delete the saved search.
4. Confirm the deleted search returns HTTP 404.
5. Import the saved objects.
6. Verify that the saved search is available again.

The import completed successfully.

**Imported objects:** 2

---

## 14. Elasticsearch and Kibana Security

Role-based access control was configured for an analyst user.

### Role

**Role name:** `taxi_analyst`

The role has:

- Elasticsearch index privileges: `read`
- Elasticsearch index privileges: `view_index_metadata`
- Index pattern: `taxi-trips*`
- Kibana base privilege: `read`
- Kibana space: all spaces

### User

**Username:** `analyst1`

The user was assigned the `taxi_analyst` role.

The password is configured locally through the environment and is not stored in this README.

### Permission Verification

| Operation | Expected / Observed Result |
|---|---|
| Read taxi document count | 6,433 |
| Delete an indexed document | HTTP 403 |
| Read Kibana data view | HTTP 200 |
| Create a Kibana data view | Denied due to insufficient access |

The Kibana create attempt returned HTTP 400 with the message:

`Operation failed due to insufficient access`

This confirms the operation was blocked by insufficient privileges, even though Kibana returned HTTP 400 rather than HTTP 403.

The analyst can read the data but cannot delete documents or create Kibana data views.

---

## 15. Challenge Extension – Elasticsearch Batch Transform

An Elasticsearch batch transform was created to calculate statistics for each pickup zone.

### Transform Information

**Transform ID:** `taxi-zone-stats`

**Source index:** `taxi-trips`

**Destination index:** `taxi-zone-stats`

**Grouping field:** `pickup_zone`

### Aggregations

| Aggregation | Calculation |
|---|---|
| trips | Value count of trip_id |
| avg_fare | Average fare |
| avg_tip_pct | Average tip percentage |
| revenue | Sum of total |
| p90_duration | 90th percentile of duration |

The transform was previewed before creation.

It was then created and started using Elasticsearch Transform APIs.

### Transform Verification

| Check | Result |
|---|---:|
| Transform state | stopped |
| Documents indexed | 194 |
| Destination index count | 194 |
| Distinct pickup zones | 194 |

All three document counts matched.

The transform completed successfully.

### Top 10 Pickup Zones by Revenue

The ES|QL query filtered zones with at least 20 trips, rounded average tip percentage to two decimal places, sorted by revenue, and returned the top 10 zones.

| Pickup Zone | Trips | Average Tip % | Revenue |
|---|---:|---:|---:|
| JFK Airport | 151 | 11.72 | 8,355.88 |
| LaGuardia Airport | 146 | 18.52 | 6,268.36 |
| Midtown Center | 230 | 19.50 | 4,240.38 |
| Penn Station/Madison Sq West | 210 | 19.58 | 3,652.63 |
| Times Sq/Theatre District | 184 | 17.74 | 3,428.10 |
| Midtown East | 198 | 21.37 | 3,400.49 |
| Clinton East | 208 | 17.93 | 3,304.37 |
| Union Sq | 180 | 21.34 | 3,068.70 |
| Lincoln Square East | 177 | 20.27 | 3,044.48 |
| Upper East Side South | 211 | 20.43 | 2,963.19 |

---

## 16. Second Kibana Data View and Full Export

A second Kibana data view was created for the transform destination.

**ID:** `taxi-zone-stats-dv`

**Name:** `Taxi Zone Statistics`

**Index pattern:** `taxi-zone-stats`

No time field was configured.

### Full Saved Object Export

The full export contains:

1. `taxi-trips-dv`
2. `airport-trips`
3. `taxi-zone-stats-dv`

The export includes the referenced data view.

### Export Verification

| Field | Result |
|---|---:|
| Exported objects | 3 |
| Missing references | 0 |
| Excluded objects | 0 |

The exported file is:

`kibana/full-export.ndjson`

---

## 17. Project Directory Structure

The main project files are organised as follows:

```text
es-lab/
|
|-- docker-compose.yml
|-- .env
|-- lab.env
|-- .gitignore
|-- README.md
|
|-- analytics.py
|-- transform-zone-stats.json
|
|-- data/
|   |-- taxis.csv
|   |-- taxis_clean.csv
|   |
|   |-- chunks/
|       |-- part-*.ndjson
|
|-- queries/
|   |-- sql_*.sql
|   |-- esql_*.esql
|   |-- q6_runtime_cost_per_mile.json
|   |-- esql_zone_stats.esql
|
|-- kibana/
|   |-- dataview.json
|   |-- runtime-field.json
|   |-- airport-search.json
|   |-- role-taxi-analyst.json
|   |-- zone-dataview.json
|   |-- export.ndjson
|   |-- full-export.ndjson
|
|-- reports/
|   |-- sql_borough.csv
|   |-- borough_report.csv
|   |-- airport_trips.csv
|
|-- evidence/
|   |-- task-01-deployment.txt
|   |-- task-02-dataset.txt
|   |-- task-03-schema-pipeline.txt
|   |-- task-04-bulk-ingestion.txt
|   |-- task-05-query-aggregations.txt
|   |-- task-06-sql-esql.txt
|   |-- task-07-python-analytics.txt
|   |-- task-08-kibana-security-transform.txt
|
|-- .venv/
```

Local environment files, passwords, and the Python virtual environment are excluded from Git.

---

## 18. Useful Verification Commands

Run the following commands from the project directory.

### Check Docker Containers

```bash
sudo docker compose ps
```

### Check Elasticsearch Health

```bash
source ./lab.env

esc "$ES_URL/_cluster/health?pretty"
```

### Check Taxi Document Count

```bash
esc "$ES_URL/taxi-trips/_count?pretty"
```

### Check Transform Status

```bash
esc "$ES_URL/_transform/taxi-zone-stats/_stats?pretty"
```

### Check Transform Destination Count

```bash
esc "$ES_URL/taxi-zone-stats/_count?pretty"
```

### Check Kibana Status

```bash
curl -s "$KB_URL/api/status" | jq .
```

### Run Python Analytics

```bash
source .venv/bin/activate
python analytics.py
```

### Run ES|QL Zone Statistics

```bash
esql queries/esql_zone_stats.esql
```

---

## 19. Security and Configuration Notes

- Elasticsearch and Kibana credentials are stored in local environment files.
- Passwords must never be committed to Git.
- The `.env` and `lab.env` files are excluded through `.gitignore`.
- The Python virtual environment is excluded from Git.
- The analyst account uses least-privilege access.
- The analyst can read the taxi data but cannot delete indexed documents.
- Kibana saved objects are exported as NDJSON for backup and reuse.
- The transform destination is a separate index from the original taxi data.

Do not publish credentials, access tokens, or private environment files.

---

## 20. Final Project Outcomes

This project demonstrates a complete Elasticsearch analytics workflow, from dataset preparation to ingestion, analysis, security, and batch transformation.

Key outcomes:

- Deployed Elasticsearch and Kibana using Docker Compose.
- Cleaned and prepared 6,433 NYC taxi records.
- Created a strict index mapping and enrichment pipeline.
- Successfully indexed 6,433 taxi records.
- Analysed taxi data using Query DSL, SQL, and ES|QL.
- Cross-checked Elasticsearch analytics with pandas.
- Created Kibana data views, runtime fields, and saved searches.
- Exported and imported Kibana saved objects.
- Implemented analyst role-based access control.
- Created a batch transform with 194 pickup-zone documents.
- Verified that transform output matched the distinct pickup-zone count.
- Exported three Kibana saved objects with zero missing references.

The project provides practical experience with Elasticsearch administration, data engineering, analytics, Python automation, Kibana APIs, and security configuration.
