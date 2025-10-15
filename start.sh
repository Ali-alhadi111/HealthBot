#!/bin/bash

# Health Assistant Chatbot Startup Script

echo "🏥 Health Assistant Chatbot"
echo "=========================="

# Check if virtual environment exists
if [ ! -d "healthbot_env" ]; then
    echo "Creating virtual environment..."
    python3 -m venv healthbot_env
fi

# Activate virtual environment
echo "Activating virtual environment..."
source healthbot_env/bin/activate

# Install requirements if needed
echo "Checking dependencies..."
pip install -r requirements.txt > /dev/null 2>&1

# Run the chatbot launcher
echo "Starting Health Assistant Chatbot..."
python run_chatbot.py


