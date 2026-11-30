# Renewable Plant Monitor

## Project Overview

Renewable Plant Monitor is a Django-based web application for managing renewable energy plants and monitoring their daily electricity generation.

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Raw SQL

## Features

- Add, view, update and delete plants.
- Manage daily generation readings.
- Calculate Capacity Utilization Factor (CUF).
- Validate duplicate reading dates.
- Validate maximum daily generation.
- Generate plant-wise generation reports.
- Generate plant-type summary reports.
- Generate low-generation reports using parameterized SQL.
- Live plant search by name and location.
- Filter plants by Wind and Solar.
- Responsive user interface.

## Installation and Setup

1. Clone or extract the project.
2. Open the project directory.
3. Create and activate a virtual environment.
4. Install dependencies:

   `pip install -r requirements.txt`

5. Apply migrations:

   `python manage.py migrate`

6. Create an administrator account:

   `python manage.py createsuperuser`

7. Start the development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/plants/` in your browser.

## Application URLs

- Plant List: `/plants/`
- Add Plant: `/plants/add/`
- Reports: `/plants/reports/`
- Django Admin: `/admin/`

## Database

The application uses SQLite with two main models:

- Plant
- Reading

## SQL Reports

Three reports are implemented using raw SQL queries. Their queries are documented in `queries.sql`.

## Developer

Renewable Plant Monitor – Django Assessment Project.