# Vehicle Rental Management System

**DriveRent** is a Python Flask + SQLite web application for managing vehicles, customers, rental bookings, vehicle availability and reports.

## Application output screenshots

Run the app and capture each real browser page using **Windows + Shift + S**. Save images in `screenshots/` with these exact filenames:

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Vehicles
![Vehicles](screenshots/vehicles.png)

### Customers
![Customers](screenshots/customers.png)

### Rentals
![Rentals](screenshots/rentals.png)

### Reports
![Reports](screenshots/reports.png)

*The screenshot links are prepared; add your own captures of the running app to display them on GitHub.*

## Features
- Dashboard with vehicle, availability, active rental and completed revenue summaries
- Add and list vehicles and customers
- Create rental bookings with date validation and automatic price calculation
- Prevent booking a vehicle that is already rented
- Complete rentals and return vehicles to available status
- Rental and vehicle performance reports
- SQLite database with sample vehicles and customers
- Unit tests for main pages and rental workflow

## Technologies
Python, Flask, SQLite, HTML, CSS, Jinja2, unittest.

## Project structure
```text
vehicle_rental_management_system/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
├── static/
├── screenshots/
└── tests/test_app.py
```

## Setup and run (Windows PowerShell)
```powershell
cd C:\GIT\vehicle_rental_management_system
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:5000**. Keep the terminal open while using the website.

## Add screenshots to GitHub
Capture Dashboard, Vehicles, Customers, Rentals and Reports. Save them as `dashboard.png`, `vehicles.png`, `customers.png`, `rentals.png`, and `reports.png` in `screenshots/`. Then run from the project root:
```powershell
git add README.md screenshots/
git commit -m "Add README and application screenshots"
git push origin main
```
Use fictional customer information in screenshots.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Database
`vehicle_rental.db` is created automatically beside `database.py` and excluded from Git. Sample vehicles and customers are inserted on first run.

## Author
**Mayuresh Shinde**

## Disclaimer
Educational portfolio project only. It does not implement real payment processing, identity verification, insurance checks or legally binding rental agreements. Use fictional data only.
