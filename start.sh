#!/bin/bash

# Script untuk menjalankan SLR Bot di server

echo "Starting SLR Bot..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Download NLTK data
echo "Downloading NLTK data..."
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Create necessary directories
mkdir -p uploads results

# Set environment variables
export FLASK_ENV=production
export FLASK_APP=app.py

# Run the application
echo "Starting SLR Bot server..."
python run_server.py
