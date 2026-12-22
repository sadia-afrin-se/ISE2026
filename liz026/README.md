# Hospital Management System

<div align="center">
  <img src="static/images/hospital-logo.png" width="180">
  <h1>Hospital Management System</h1>
  <p>Web-Based Hospital Management System using Flask, HTML, CSS and SQLite</p>
</div>A web application for managing a hospital's patients, doctors, appointments,
medical records, prescriptions and bills. Built with Python, Flask and SQLite.

## Features

- **Login:** staff sign in with a username and password. Passwords are stored as hashes.
- **Dashboard:** links to each module.
- **Patients:** add, edit and search patients, and create a login account for a patient.
- **Doctors:** add, edit and search doctors, each linked to a department.
- **Departments:** add and list departments.
- **Appointments:** book appointments between patients and doctors, with checks for clashing times.
- **Medical records:** record symptoms, diagnosis, treatment and notes.
- **Prescriptions:** record medicine, dosage, frequency and duration.
- **Billing:** create bills and update payments. Bills are marked Paid, Partial or Unpaid automatically.

## Technologies

- Python 3 and Flask
- Flask-Login for user sessions
- Flask-SQLAlchemy with a SQLite database
- HTML templates (Jinja2) and Bootstrap 5, loaded from a CDN

## How to run

1. Clone this branch and open the project folder:

   ```bash
   git clone -b liz026 https://github.com/sadia-afrin-se/ISE2026.git
   cd ISE2026/liz026
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS or Linux
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app, then open http://127.0.0.1:5000 in a browser:

   ```bash
   python app.py
   ```

5. Log in with an existing admin account. If you don't have one, create your own
   first:

   ```bash
   python create_admin.py
   ```

The included database, `instance/hospital.db`, contains the project's sample data.

## Project structure

```text
liz026/
├── app.py              Starts the app and registers the modules
├── extensions.py       Database and login setup
├── models.py           Database tables
├── routes/             One file per module (patients, doctors, billing, ...)
├── templates/          HTML pages
├── instance/           SQLite database and earlier versions of it
├── create_admin.py     Creates an admin account
├── reset_admin.py      Resets an admin password
├── check_login.py      Checks an admin username and password
└── requirements.txt    Python dependencies
```

## Known limitations

- Pages check that a user is logged in, but not their role. A patient account
  can currently open the same pages as an admin.
- The app runs in debug mode and is meant for local demonstration only. Set the
  `SECRET_KEY` environment variable and turn debug mode off before any real use.
