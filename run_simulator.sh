#!/bin/bash
# Wrapper to start the environment and run the simulator

echo "Building and starting all Docker containers in detached mode..."
docker-compose up -d --build

echo "Waiting for services to spin up (30 seconds)..."
sleep 30
