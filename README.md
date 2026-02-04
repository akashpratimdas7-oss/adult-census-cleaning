# Adult Census Data Cleaning & Profiling (Python)

## Overview
This project demonstrates a real-world style data cleaning and profiling workflow using Python and Pandas.

The raw dataset contains:
- No column headers
- Extra spaces in text
- "?" used as missing value indicator
- Duplicate records

Goal:
Inspect, standardize, clean, and export an analysis-ready dataset.

---

## Dataset
Public Adult Census Income dataset  
(Source: UCI Machine Learning Repository)

---

## Workflow

### 1. Data Profiling (data_insight.py)
- Assign column names
- Trim whitespace
- Count "?" symbols
- Convert "?" → missing values
- Check null values
- Detect negative numeric values
- Detect duplicate rows
- Generate CSV summary report

### 2. Data Cleaning (clean_data.py)
- Strip whitespace
- Replace "?" with NA
- Convert numeric columns safely
- Drop rows missing critical columns
- Fill remaining missing values with "Unknown"
- Remove duplicates
- Export cleaned CSV

---

## Folder Structure

raw_data/      → original files  
clean_data/    → cleaned outputs  
reports/       → profiling & cleaning summaries  

---

## Tools Used
- Python 3
- Pandas
- pathlib

---

## Output
- Cleaned, structured dataset  
- Summary reports describing data quality before and after cleaning

---

## Notes
This project focuses on practical data preparation, not modeling or visualization.  
Cleaning decisions follow common industry practices and can be adjusted based on client requirements.

## Dataset
Adult Census Income dataset (public dataset)  
Source: UCI Machine Learning Repository  
https://archive.ics.uci.edu/ml/datasets/adult