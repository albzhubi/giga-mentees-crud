# GigaAcademy Mentees CRUD

This project is a Python command-line application that connects to a PostgreSQL database to manage mentees and their assessment scores.

## Level completed
Level 1 + Level 2

## Setup
Create a PostgreSQL database using pgAdmin named `giga_mentees`, then run the schema from `sql/schema.sql` (optionally run `sql/seed.sql` to insert sample data). Configure the `.env` file with your database credentials (DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD). Then install dependencies by creating a virtual environment and running:
python -m venv .venv  
.venv\Scripts\activate  
pip install -r requirements.txt  

## How to run
Use the CLI commands:
python app.py mentee list  
python app.py mentee add --name "Test User" --email test@test.com --cohort B5  
python app.py mentee update 1 --cohort B6  
python app.py mentee delete 1  
python app.py assessment record --title "Test" --max 100 --date 2026-04-24 --scores test@test.com:90  
python app.py report averages  
python app.py report below --threshold 80  
python app.py report assessments  

## What was hard
The most challenging part was understanding how to transition from a menu-based program to a command-line interface using argparse. Splitting the project into separate files while keeping everything working correctly was also confusing at first. Writing SQL joins and aggregation queries for the reports required more thinking and practice. Handling errors like UniqueViolation and structuring try/except blocks properly was another part that took time to understand.