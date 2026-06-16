#!/bin/bash
# Wrapper to start the environment and run the simulator

echo "Building and starting all Docker containers in detached mode..."
docker-compose up -d --build

echo "Waiting for services to spin up (30 seconds)..."
sleep 30

echo "Checking if ingestion API is up..."
curl -v http://localhost:8080/api/v1/transactions || echo "API might still be starting, but we will proceed..."

echo "Starting data simulator. Press Ctrl+C to stop."
cd simulator
# Ensure requirements are installed locally if not already
pip install -r requirements.txt
python generate_data.py
