
# ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer

## Student Information
- **Name:** Ardyn Fernandez
- **Semester:** Fall 2026
- **Instructor:** Markum Reed

## About This Repository

This repository contains Python exercises completed for Lab 13 of ISM2411 — Python for Business. This lab introduces pandas and demonstrates how DataFrames can be used to explore, filter, sort, and analyze retail sales data.

## Lab Exercises

- **Exercise 1:** Loading and exploring a DataFrame
- **Exercise 2:** Filtering sales by region
- **Exercise 3:** Identifying the five highest-revenue orders
- **Exercise 4:** Filtering data using multiple conditions
- **Exercise 5:** Creating a calculated per-unit price column
- **Exercise 6:** Identifying unique values and counting occurrences
- **Exercise 7:** Selecting specific DataFrame columns
- **Exercise 8:** Exporting the modified DataFrame to a CSV file

## Repository Files

- **explore.py** — Python script containing Exercises 1–8
- **data/retail_sales.csv** — Original dataset containing 5,000 retail orders
- **data/explored.csv** — Modified dataset containing the calculated per-unit price column

## Requirements

- Python 3
- pandas

Install pandas using:

```bash
python -m pip install pandas
```

## How to Run

Open the repository in your terminal and enter:

```bash
python explore.py
```

## Reflection

### 1. Boolean Filtering

A boolean filter allows me to select rows that meet a specific condition. For example, I can filter a sales dataset to show only transactions from the South region.

### 2. Series vs. DataFrame

Selecting a column with single brackets returns a Series, while selecting a column with double brackets returns a DataFrame. This distinction matters when performing operations that require a two-dimensional DataFrame.

### 3. Pandas vs. Excel

I would choose pandas because it allows me to automate repetitive data analysis tasks. Instead of manually filtering and calculating information in Excel, I can run the same script on updated datasets.
