@echo off
echo Cloning repository...
git clone https://github.com/Eng-Muhammad-Affan/flyrank-assignment-2-crud-api-db.git

cd flyrank-assignment-2-crud-api-db

echo Creating virtual environment...
uv venv

echo Activating virtual environment...
.venv\Scripts\activate

echo Installing dependencies...
uv sync

echo Starting server...
uvicorn src.main:app --reload