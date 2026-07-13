# Birhan Energies — Brent Crude Change Point Analysis (Interim Submission)

An enterprise-grade analysis applying Bayesian inference and time series modeling to detect structural break points in historical Brent crude oil prices (1987-2022) and map them to global geopolitical and macroeconomic events.

## Repository Layout
Standard configuration matches project specification instructions:
- `data/`: Houses raw historical prices and external researched event data sets.
- `notebooks/`: Includes the core task 1 exploratory data analysis notebook (`task1_EDA.ipynb`).
- `reports/`: Markdown and document variations of the initial data plan and analytical workflow.
- `src/`, `scripts/`, `tests/`: Structural python assets prepared for downstream dashboard and model packaging tasks.

## Setup & Execution Instructions
1. Clone this repository locally.
2. Initialize and activate your python virtual environment (`venv`).
3. Execute package collection configuration:
   ```bash
   pip install -r requirements.txt