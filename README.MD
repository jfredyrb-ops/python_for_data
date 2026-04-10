
# Weather ETL — Data Engineering Exercise

## Overview
A small ETL (Extract, Transform, Load) project that demonstrates core data-engineering concepts using weather data from a free API. The pipeline extracts raw weather data, applies transformations and cleaning, and loads the result into a CSV for analysis.

## Goals
- Practice ETL fundamentals: extraction from an API, transformation/cleaning, and loading to storage
- Produce clean, analysis-ready datasets
- Make the pipeline repeatable and easy to run

## Tech & Data
- Language: Python
- Input: Free weather API (example: free-tier weather APIs)
- Output: CSV (weather_data.csv in the repo)
- Scripts: practice.py (ETL pipeline entry point)

## Project structure
- practice.py — main ETL script (extract → transform → load)
- requirements.txt
- README.md — this file

## How it works 
1. Extract: Call the free weather API and fetch JSON responses for configured locations or time range.
2. Transform: Parse JSON, normalize fields, handle missing values, convert units (if needed), and compute derived fields (e.g., temperature in Celsius/Fahrenheit, timestamps).
3. Load: Save the cleaned/normalized table to CSV for downstream use.

## Requirements
- Python 3.8+
- Optional: virtualenv

Suggested setup:
- python -m venv env
- source env/bin/activate
- pip install -r requirements.txt  

## Run
- Update any API keys / config in practice.py or a config file
- Run: python practice.py
- Output: weather_data.csv (or other target specified in the script)

## Notes & Next steps
- Add retries/rate-limit handling for API calls
- Move configuration (API keys, locations) into a .env or config file
- Add logging, unit tests, and schema validation
- Replace CSV with a database or data warehouse for larger-scale tests

## License
MIT 
---
