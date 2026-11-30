# 🌿 Renewable Plant Monitor

A web-based Renewable Energy Plant Monitoring System built using **Python, Django, SQLite, HTML, CSS and JavaScript**.

The application helps monitor and manage renewable energy plants, track daily electricity generation, calculate Capacity Utilization Factor (CUF), and generate plant-wise performance reports.

## 📸 Project Overview

Renewable Plant Monitor provides a centralized dashboard for managing Solar and Wind energy plants. It offers plant registration, generation tracking, performance monitoring and analytical reports through a responsive web interface.

## ✨ Features

### 1. Dashboard
- Total registered plants.
- Total installed capacity (MW).
- Total electricity generation (MWh).
- Average Capacity Utilization Factor (CUF).
- Solar and Wind plant distribution.
- Plant-wise performance overview.

### 2. Plant Management
- Register new renewable energy plants.
- Edit existing plant information.
- Delete plants.
- View individual plant details.
- Search plants by name or location.
- Filter plants by Solar or Wind type.

### 3. Generation Monitoring
- Record daily electricity generation.
- Prevent duplicate readings for the same plant and date.
- Validate generation against installed plant capacity.
- Prevent negative generation values.
- Calculate daily CUF automatically.
- Highlight readings with CUF below 20%.

### 4. Reports & Analytics
- Plant-wise generation report.
- Plant type summary for Solar and Wind plants.
- Low-generation report using a configurable generation threshold.
- SQL-based analytical reporting.

### 5. Responsive User Interface
- Modern renewable energy dashboard.
- Premium green-themed design.
- Sidebar navigation.
- Responsive layouts for desktop, tablet and mobile.
- Interactive search and filtering.
- Expandable generation reading form.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Django |
| Database | SQLite |
| Frontend | HTML5 |
| Styling | CSS3 |
| Interactivity | JavaScript |
| Database Queries | Django ORM and Raw SQL |
| Development Environment | Visual Studio Code |

## 📂 Project Structure

```text
plantmonitor/
│
├── app/
│   ├── migrations/
│   ├── static/
│   │   └── app/
│   │       ├── css/
│   │       │   └── style.css
│   │       └── js/
│   │           └── plant_list.js
│   │
│   ├── templates/
│   │   └── plants/
│   │       ├── base.html
│   │       ├── plant_list.html
│   │       ├── plant_directory.html
│   │       ├── plant_form.html
│   │       ├── plant_detail.html
│   │       └── reports.html
│   │
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── plantmonitor/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── db.sqlite3
├── manage.py
├── requirements.txt
├── queries.sql
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or above.
- pip.
- Git.
- Visual Studio Code (recommended).

### Step 1: Clone the repository

```bash
git clone https://github.com/vivek932234/Renewable-plant-monitor.git
```

### Step 2: Navigate to the project directory

```bash
cd Renewable-plant-monitor
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply database migrations

```bash
python manage.py migrate
```

### Step 7: Start the development server

```bash
python manage.py runserver
```

### Step 8: Open the application

Visit:

```text
http://127.0.0.1:8000/plants/
```

## 🗄️ Database Design

The application uses two primary models:

### Plant
- name
- plant_type
- location
- capacity_mw

### Reading
- plant
- date
- generation_mwh

**Relationships and constraints:**
- Each plant can have multiple generation readings.
- A plant can have only one reading per date.
- Generation values cannot be negative.
- Generation cannot exceed the plant's maximum daily generation capacity.

## 📊 Capacity Utilization Factor (CUF)

The application calculates CUF for each generation reading.

```text
CUF (%) = (Generation MWh / (Capacity MW × 24)) × 100
```

Readings with CUF below 20% are highlighted for easier performance monitoring.

## 📑 SQL Reports

The project includes `queries.sql`, containing the