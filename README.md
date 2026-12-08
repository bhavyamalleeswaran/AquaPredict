# AquaPredict: AI-Based Urban Water Leakage Prediction

## Problem
City water networks lose treated water through leaks that are often found late.

## Goal
Predict the likelihood of a leak from pipe sensor readings (pressure, flow, etc.)
and show high-risk zones on a dashboard.

## Tech stack
Python, pandas, scikit-learn, Streamlit

## Folder structure
- `data/` datasets
- `notebooks/` exploration
- `src/` data and model code
- `models/` trained models
- `app/` dashboard

## Setup
    python -m venv venv
    venv\Scripts\activate        # Windows
    source venv/bin/activate     # macOS/Linux
    pip install -r requirements.txt

## Status
- [x] Step 1: Project setup

## Dataset
Simulated hourly readings for 20 pipes over 90 days (not real sensor data).

| Column | Meaning |
|---|---|
| timestamp | Date and hour of the reading |
| pipe_id | Pipe number |
| zone | City zone |
| material | Pipe material |
| pipe_age | Age in years |
| pressure_bar | Water pressure in bar (some values missing) |
| flow_lps | Flow in litres per second |
| leak | 1 = leak, 0 = normal |