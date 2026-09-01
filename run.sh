#!/bin/bash
echo "Cloning repository..."
git clone https://github.com/Eng-Muhammad-Affan/flyrank-assignment-1-crud-api.git

cd flyrank-assignment-1-crud-api

echo "Creating virtual environment..."
uv venv

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Installing dependencies..."
uv sync

echo "Starting server..."
uvicorn main:app --reload