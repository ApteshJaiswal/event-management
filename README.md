# University Event Management System (UEMS)

## Overview
A simple full-stack project built with **Flask (Python)** + **SQLAlchemy (MySQL / MariaDB via PyMySQL)**.
Features:
- Events listing and details
- Student registration for events
- Admin panel to add Departments, Venues, Events, Coordinators
- Sample SQL script to create database and insert sample data

## Prerequisites
- Python 3.8+
- MySQL / MariaDB server
- git (optional)

## Install (Linux / macOS / Windows with WSL)
1. Clone or unzip the project.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a MySQL database and user, then run the SQL script:
   - Edit `db_config_example.py` and set your DB credentials, then rename it to `db_config.py`
   - Or set environment variables `UEMS_DB_USER`, `UEMS_DB_PASS`, `UEMS_DB_HOST`, `UEMS_DB_NAME`

   Run:
   ```bash
   mysql -u root -p < database.sql
   ```
   (or use your preferred MySQL GUI to run `database.sql`)
5. Run the app:
   ```bash
   export FLASK_APP=app.py
   export FLASK_ENV=development
   flask run
   ```
   On Windows (Powershell):
   ```powershell
   set FLASK_APP=app.py
   set FLASK_ENV=development
   flask run
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Notes
- The admin interface in this sample is simple and **not authenticated** — for production protect it with authentication.
- The UI uses Bootstrap CDN for simplicity — ensure internet access or replace with local assets.

## Files included
- app.py : Flask application
- models.py : SQLAlchemy models
- db_config_example.py : example DB config (copy to db_config.py)
- database.sql : SQL script to create tables and sample data
- requirements.txt : Python deps
- templates/ : HTML templates
- static/ : CSS

Enjoy! ✨
