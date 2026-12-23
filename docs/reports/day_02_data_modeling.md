# Day 2 — Data Modeling and Dataset Design

## Overview

The second development phase of SQL Sentinel focused on designing the logical data model required for scalable SQL workload monitoring, performance analysis, governance and validation.

## Objectives

- Design relational business datasets.
- Define SQL telemetry and governance datasets.
- Establish primary and foreign key relationships.
- Define business rules and data quality requirements.
- Maintain reusable centralized schema configuration.

## Data Model Summary

| Category | Datasets | Planned Records |
|---|---:|---:|
| Master | 5 | 61,520 |
| Transaction and Operational | 5 | 2,750,000 |
| Telemetry and Governance | 11 | 5,000,000 lifecycle events, plus supporting records |
| Total Core Datasets | 21 | |

The logical data model contains 190 defined columns, 21 primary key constraints and 17 foreign key relationships.

## Data Quality Strategy

The proposed validation framework covers schema consistency, primary key uniqueness, referential integrity, missing values, categorical validity, financial reconciliation and telemetry validation.

Invalid records will be isolated through a quarantine mechanism during pipeline processing.

## Deliverables

- Master dataset schemas
- Transaction dataset schemas
- SQL telemetry and governance schemas
- Entity relationship designs
- Centralized configuration
- Business and financial validation rules
- Data quality framework

## Development Status

Logical data modeling is complete. Physical database implementation, data generation, distributed validation and pipeline integration are planned for subsequent development phases.

## Next Phase

Generate and validate synthetic master datasets using Python, Faker, NumPy and Pandas.