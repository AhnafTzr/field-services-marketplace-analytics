# PEX Marketplace Analytics Platform

## Overview

An end-to-end analytics engineering project built around a fictional B2B field-services marketplace.

The platform demonstrates how operational marketplace data can be transformed into reliable analytical models, business metrics, and interactive dashboards.

All datasets are synthetically generated for demonstration purposes.

## Business Objectives

The platform focuses on three business areas:

### 1. Marketplace Liquidity
- Work Order Fill Rate
- Time-to-Assign
- Bid-to-Order Ratio

### 2. Service Delivery and SLA Performance
- On-Time Arrival Rate
- First-Time Fix Rate
- Cancellation Rate and Reasons

### 3. Marketplace Unit Economics
- Gross Merchandise Value (GMV)
- Platform Take Rate
- Technician Payout Velocity

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Synthetic data generation |
| DuckDB | Local analytical database |
| dbt Core | Data transformation and testing |
| dbt-duckdb | dbt database adapter |
| Apache Superset | Business intelligence dashboards |
| Git and GitHub | Version control |
| GitHub Actions | Automated CI workflows |

## Architecture

```text
Synthetic Data Generation
          |
          v
   Raw DuckDB Tables
          |
          v
   dbt Staging Models
          |
          v
  Intermediate Models
          |
          v
 Fact and Dimension Models
          |
          v
    Reporting Marts
          |
          v
 Apache Superset Dashboards
```

## Project Structure

```text
field-services-marketplace-analytics/
│
├── data/
│   ├── raw/
│   └── warehouse/
│
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   ├── intermediate/
│   │   └── marts/
│   ├── tests/
│   ├── macros/
│   └── seeds/
│
├── docs/
│   ├── architecture/
│   ├── business_requirements/
│   └── dashboard_screenshots/
│
├── scripts/
├── superset/
├── .github/
│   └── workflows/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Documentation

Explore the project's documentation:

- [Explore PEX Marketplace dbt Documentation](https://ahnaftzr.github.io/field-services-marketplace-analytics/#!/overview)
- [View the Data Dictionary](docs/data_dictionary.md)
- [Business Requirements Document](docs/business_requirements/PEX_Business_Requirements_Document.pdf)

## Data Disclaimer

This project represents a fictional marketplace scenario and uses synthetic data exclusively. It does not contain real company data or represent the internal systems