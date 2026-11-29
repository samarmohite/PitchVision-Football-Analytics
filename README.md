# PitchVision – Football Performance & Analytics Dashboard

PitchVision is a beginner-friendly football analytics dashboard built with Python, Streamlit, Pandas and Plotly.

## Features
- Team filter
- Player performance KPIs
- Goals-by-player chart
- Appearances-by-position chart
- Player comparison
- Match results table
- Downloadable player CSV

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the dashboard:
   `streamlit run app.py`

## Data note
The included CSV files contain small sample data for development and demonstration. Replace them with a properly sourced dataset before presenting the project as real-world statistical analysis. Cite the dataset source in your final report.

## Project structure
- `app.py` – Streamlit dashboard
- `data/players.csv` – sample player statistics
- `data/matches.csv` – sample match results
- `requirements.txt` – Python dependencies
