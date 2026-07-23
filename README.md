# Snowflake Supply Chain Analytics Platform

An end-to-end **Supply Chain Analytics Platform** built on
**Snowflake**, demonstrating modern data warehousing, secure data
ingestion from AWS S3, enterprise security, and executive reporting
through Snowflake Streamlit.

------------------------------------------------------------------------

## Features

-   Multi-layer Data Warehouse (RAW → CURATED → REPORTING)
-   Secure data ingestion from Amazon S3
-   Storage Integrations & External Stages
-   SQL-based ETL Pipelines
-   Reporting Views
-   Role-Based Access Control (RBAC)
-   Dynamic Data Masking
-   Secure Views
-   Zero-Copy Cloning
-   Time Travel
-   Executive Dashboard using Snowflake Streamlit

------------------------------------------------------------------------

## Tech Stack

  Category         Technologies
  ---------------- -------------------------------------
  Data Warehouse   Snowflake
  Language         SQL
  Dashboard        Snowflake Streamlit
  Cloud Storage    AWS S3
  Security         AWS IAM, RBAC, Dynamic Data Masking
  ETL              SQL

------------------------------------------------------------------------

## Architecture

``` text
                Amazon S3
                    │
                    ▼
          External Stage
                    │
                    ▼
               RAW Layer
                    │
                    ▼
             CURATED Layer
                    │
                    ▼
            REPORTING Layer
                    │
                    ▼
      Snowflake Streamlit Dashboard
```

------------------------------------------------------------------------

## Project Workflow

1.  Upload source data to an Amazon S3 bucket.
2.  Configure an IAM Role with S3 read permissions.
3.  Create a Snowflake Storage Integration.
4.  Establish trust between Snowflake and AWS using the generated
    External ID.
5.  Create an External Stage pointing to the S3 bucket.
6.  Load data into the RAW layer using `COPY INTO`.
7.  Transform data into the CURATED layer.
8.  Create reporting views in the REPORTING layer.
9.  Apply RBAC, Dynamic Data Masking, Secure Views, Zero-Copy Cloning,
    and Time Travel.
10. Build an executive dashboard using Snowflake Streamlit.

------------------------------------------------------------------------

## Repository Structure

``` text
Snowflake-Supply-Chain-Analytics-Platform/
│
├── README.md
├── sql/
├── streamlit/
├── datasets/
├── screenshots/
└── architecture/
```

------------------------------------------------------------------------

## Setup Guide

### 1. Clone the Repository

``` bash
git clone <repository-url>
cd Snowflake-Supply-Chain-Analytics-Platform
```

### 2. Create an Amazon S3 Bucket

Upload your dataset to an S3 bucket.

Example:

``` text
s3://your-bucket-name/
```

### 3. Create an IAM Role

Grant the following permissions:

-   s3:GetObject
-   s3:ListBucket

### 4. Create a Storage Integration

Replace the placeholders with your own values before executing the SQL.

``` sql
STORAGE_AWS_ROLE_ARN='arn:aws:iam::<AWS_ACCOUNT_ID>:role/<IAM_ROLE_NAME>'
```

### 5. Configure Trust Relationship

Retrieve the Snowflake IAM User ARN and External ID.

``` sql
DESC INTEGRATION <STORAGE_INTEGRATION_NAME>;
```

Update the IAM Role trust policy in AWS using the generated values.

### 6. Create an External Stage

Create an External Stage that points to your S3 bucket.

### 7. Load Data

Use `COPY INTO` to ingest the data into the RAW layer.

### 8. Execute SQL Scripts

Run the SQL scripts in the following order:

1.  Database & Schema Creation
2.  RAW Layer
3.  CURATED Layer
4.  REPORTING Layer
5.  Security (RBAC & Masking)
6.  Zero-Copy Cloning
7.  Reporting Views

------------------------------------------------------------------------

## Dashboard

The Streamlit dashboard provides:

-   Executive KPIs
-   Shipment Trends
-   Units Shipped
-   Shipping Cost
-   Transit Performance
-   On-Time Delivery Percentage

------------------------------------------------------------------------

## Security Features

-   Role-Based Access Control (RBAC)
-   Dynamic Data Masking
-   Secure Views
-   Zero-Copy Cloning
-   Time Travel

------------------------------------------------------------------------

## Notes

For security reasons, this repository uses placeholders instead of
actual cloud resources.

Replace the following before deployment:

-   `<AWS_ACCOUNT_ID>`
-   `<IAM_ROLE_NAME>`
-   `<STORAGE_INTEGRATION_NAME>`
-   `<S3_BUCKET_NAME>`

Do **not** commit:

-   AWS Account IDs
-   IAM Role ARNs
-   AWS Access Keys
-   AWS Secret Keys
-   Snowflake account-specific URLs or credentials

------------------------------------------------------------------------

## Future Enhancements

-   Snowpipe for automated ingestion
-   Streams & Tasks
-   dbt integration
-   CI/CD using GitHub Actions

------------------------------------------------------------------------

## Author

**Harsh Gupta**

-   LinkedIn: https://linkedin.com/in/harsh-gupta-31a932250
-   GitHub: https://github.com/harshgupta89795
