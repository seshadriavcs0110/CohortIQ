# 🎓 CohortIQ – AI-Powered Student Lifecycle Analytics & Decision Intelligence Platform

## Overview

**CohortIQ** is an AI-powered analytics platform designed to help higher education institutions monitor, analyze, and improve the complete student lifecycle—from admissions to academics and placements.

The platform integrates multiple institutional datasets into a centralized analytics solution using an automated ETL pipeline, DuckDB data warehouse, interactive Streamlit dashboards, and an AI-powered assistant called **Ask CohortIQ**.

---

# Problem Statement

Educational institutions generate large volumes of student data across multiple departments such as:

* Admissions
* Academics
* Placements
* Student Support

These datasets often exist in isolated Excel sheets, making it difficult for management to answer strategic questions such as:

* Which branch requires immediate intervention?
* How do academic performance and placement outcomes correlate?
* Which departments have the highest admission quality?
* Which students are academically or placement-wise at risk?

CohortIQ addresses these challenges by transforming fragmented institutional data into actionable intelligence.

---

# Solution

CohortIQ provides:

* Automated ETL pipeline
* Data validation and cleansing
* Centralized DuckDB data warehouse
* Student Lifecycle Data Mart
* Interactive Executive Dashboards
* Cross-functional analytics
* AI-powered decision support

---

# Key Features

## Data Engineering

* Multi-source Excel ingestion
* Automated ETL Pipeline
* Data Cleaning & Standardization
* Duplicate Removal
* Missing Value Handling
* Data Validation Report
* DuckDB Data Warehouse

---

## Executive Analytics

* Institutional KPI Dashboard
* Branch Performance Analysis
* Student Lifecycle Monitoring
* Placement Analytics
* Academic Performance Analytics
* Cross-Funnel Analytics
* Management Recommendations

---

## AI Capabilities

* Ask CohortIQ (Natural Language Analytics)
* Executive Insights
* AI-generated Recommendations
* Conversational Data Exploration
* SQL-backed Response Generation

---

# Dashboard Modules

## Executive Dashboard

* Institutional KPIs
* Placement Summary
* Academic Overview
* Management Recommendations
* At-Risk Students

---

## Admissions Dashboard

* Admission Trends
* Branch-wise Intake
* Gender Distribution
* Community Analysis
* District & State Analysis
* Admission Type Distribution

---

## Academics Dashboard

* Average CGPA
* Attendance Analysis
* Backlog Analysis
* Top Performers
* Academic Risk Analysis

---

## Placements Dashboard

* Placement Percentage
* Package Analysis
* Top Recruiters
* Highest Offers
* Students Awaiting Placement

---

## Cross-Funnel Dashboard

* Academic vs Placement Analysis
* Attendance vs Placement
* Backlog vs Placement
* Branch Performance Scorecard
* Executive Insights

---

## Ask CohortIQ

AI-powered institutional assistant capable of answering questions such as:

* Which branch has the highest CGPA?
* How many students are placed?
* Which company hired the maximum students?
* Which branch requires intervention?
* Compare placement performance across departments.

---

# Technology Stack

| Layer            | Technology                     |
| ---------------- | ------------------------------ |
| Frontend         | Streamlit                      |
| Visualization    | Plotly                         |
| Data Processing  | Pandas                         |
| Data Warehouse   | DuckDB                         |
| Database Queries | SQL                            |
| ETL              | Python                         |
| AI Framework     | LlamaIndex                     |
| LLM              | OpenAI / Ollama (Configurable) |

---

# Project Architecture

```
                Excel Files

                      │

                      ▼

              ETL Pipeline

                      │

                      ▼

          Data Validation & Cleansing

                      │

                      ▼

            DuckDB Data Warehouse

                      │

                      ▼

          Student Lifecycle Data Mart

                      │

                      ▼

                SQL Views

                      │

      ┌───────────────┼────────────────┐

      ▼               ▼                ▼

 Executive      Analytics        AI Assistant

 Dashboard      Dashboards       Ask CohortIQ
```

---

# Project Structure

```
CohortIQ

│── app.py

│── config.py

│── pipeline.py

│── build_datamart.py

│── requirements.txt

│── README.md

│

├── dashboard/

│

├── ai/

│

├── etl/

│

├── sql/

│   ├── views/

│

├── utils/

│

├── validation/

│

├── mapping/

│

├── database/

│

└── data/
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate to the project

```bash
cd CohortIQ
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# Sample Workflow

```
Excel Files

↓

Data Validation

↓

Data Cleaning

↓

DuckDB Loading

↓

SQL Views

↓

Interactive Dashboards

↓

Ask CohortIQ
```

---

# Business Benefits

* Centralized institutional analytics
* Faster executive decision-making
* Early identification of at-risk students
* Improved placement monitoring
* Data-driven academic interventions
* Reduced manual reporting effort

---



# Team

**Project:** CohortIQ – AI-Powered Student Lifecycle Analytics

Mr B S Seshadri , Professor of Practice , CSE , AVIT
Dr Pushpavathi , Associate Professor, CSE , AVIT
Ms Gayathri D , Associate Professor , CSE , AVIT
Ms Gayathri S , Associate Professor , Maths , AVIT
---

# License

This project is developed for educational and hackathon purposes.
