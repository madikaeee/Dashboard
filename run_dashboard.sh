#!/usr/bin/env bash
echo "Fetching latest weather data..."
curl -s "https://wttr.in?format=j1" -o weather.json

echo "Starting Streamlit dashboard..."
streamlit run app.py