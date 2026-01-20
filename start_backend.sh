#!/bin/bash
# Script to start the backend server

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

cd backend
python main.py

