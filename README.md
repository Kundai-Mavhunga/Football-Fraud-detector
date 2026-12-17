# Premier League Forward Fraud Detector — Website

An interactive Streamlit dashboard built from my Finishing Fraud Detector notebook. It compares 2025/26 Premier League forwards' goals with expected goals (xG) and shows my Linear Regression model.

It uses a **saved dataset** (from xg-edge.com). It is not live data.

## Run it locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. `pip install -r requirements.txt`
4. `streamlit run app.py`
5. Your browser opens at http://localhost:8501

## Pages
Dashboard · Player Analysis · Finishing Analysis · Model Insights · About the Project

## Folder structure
```
app.py                  entry point and navigation
views/                  one file per page
src/data_loader.py      loads data, filters, calculates G - xG etc.
src/model.py            the notebook's Linear Regression (same split and seed)
src/theme.py            colours and styling
data/forwards_2025_26.csv
notebooks/              original notebook with the ML
.streamlit/config.toml  dark theme
```

## Results (match the notebook)
92 players · 73 train / 19 test · MAE 1.737 · RMSE 2.153 · R² 0.8707

## Deploy free
Push to GitHub, then deploy at https://streamlit.io/cloud with `app.py` as the main file.

### AI Assistance & Contributions

This project was originally developed as a data analysis and machine learning notebook.

I independently completed the data collection, cleaning, preprocessing, feature engineering, exploratory analysis and Linear Regression modelling.

Claude AI was used to create a separate Streamlit dashboard to visualise and present the findings from my original notebook. The dashboard was not the primary focus of the project, and its implementation was AI-generated.

The core analytical work and model development are my own.
