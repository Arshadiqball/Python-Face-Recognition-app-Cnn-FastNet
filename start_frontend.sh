#!/bin/bash
# Script to start the frontend server

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

cd frontend
streamlit run app.py

