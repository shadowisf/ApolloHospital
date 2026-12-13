# 🏥 Apollo Hospital

A hospital management web app for the front desk, doctors and medical staff, built with Flask and MySQL.

Receptionists keep patient records, check which doctors work on a given day, book appointments and print bills. Doctors see their appointments and write medical records. Medical staff look up those records and print blood test and X-ray report forms. Each person logs in as one of these three user types and only sees the pages for that type.

![Apollo Hospital](https://github.com/shadowisf/ApolloHospital/assets/97739695/dc955834-1f30-47e6-bd72-a169a6c173f9)

- **Demo:** https://apollohospital.pythonanywhere.com

<br>

## What each user can do

Anyone can create an account of any type at `/sign-up`, then log in at `/login` by choosing their user type.

### Receptionist

- **Patient records:** add, edit, delete and search patients (name, gender, date of birth, email, phone, address).
- **Doctor availability:** list every doctor, or only those who work on a chosen day of the week (sorted by specialty).
- **Appointment records:** book an appointment (patient, doctor, room, date, time), search by patient name, or cancel one. Each date and time can only be booked once, across all doctors.
- **Generate bill:** pick a medical record, enter the total in AED, and download the bill as a PDF. The medical record is removed once its bill is printed.

### Doctor

- **Appointment records:** see all appointments, or only one doctor's.
- **Medical record form:** add a record with symptoms, prescription, and an X-ray, blood test or no test.

### Staff

- **Medical records:** search by patient name, and download a blood test or X-ray report form as a PDF, filled in with the patient, doctor and prescription.

<br>

## Tech stack

| Part     | What                                                       |
| -------- | ---------------------------------------------------------- |
| Backend  | Python, Flask, Flask-Compress                              |
| Database | MySQL (run locally with XAMPP), via `mysql-connector`      |
| PDFs     | ReportLab                                                  |
| Frontend | Jinja templates, Bootstrap 4 and jQuery from a CDN, custom CSS |

```
ApolloHospital/
├─ main.py                    # starts the app on http://localhost:5001
├─ requirements.txt
├─ DATABASE.txt               # SQL that creates the database and adds sample doctors
└─ website/
   ├─ __init__.py             # creates the Flask app
   ├─ auth.py                 # /login, /sign-up, /logout
   ├─ auth_utils.py           # database settings, login and sign-up, page access checks
   ├─ views.py                # every other page
   ├─ test_reports.py         # builds the bill, blood test and X-ray PDFs
   ├─ static/                 # CSS and SVG images
   └─ templates/
      ├─ general_webpages/        # home, login, sign-up
      ├─ for_reception_webpages/  # patients, doctors, appointments, billing
      ├─ for_doctor_webpages/     # appointments and medical record form
      └─ for_staff_webpages/      # medical records and test reports
```

### Data model

| Table                                              | Holds                                                                       |
| -------------------------------------------------- | --------------------------------------------------------------------------- |
| `receptionist_user`, `doctor_user`, `staff_user`   | Logins for each user type: username, email and password hash               |
| `patient`                                          | Patients. Name, phone and email must each be unique.                        |
| `doctors`                                          | Doctors, their specialty, room, working days (a JSON list) and hours       |
| `appointments`                                     | Links a patient and a doctor to a date, time and room                      |
| `medical_records`                                  | Symptoms, prescription and test, stored with the patient and doctor names  |

`DATABASE.txt` also adds 24 sample doctors across 11 specialties.

### Security

- **Passwords** are stored as salted hashes (Werkzeug). Accounts created before hashing was added still log in with their old plain-text password; sign up again to replace them.
- **Access:** login stores the user type in the session, and every page checks it. Anyone not logged in as the right type is sent to the login page. Logging out clears the session.
- **Sessions** are signed with the `SECRET_KEY` environment variable. If it isn't set, a random key is made at start-up and everyone is logged out when the app restarts.
- All database queries use parameters, and Jinja escapes everything shown on the pages.

Known limits, fine for a class project but worth fixing before real use:

- Anyone can sign up as a receptionist, doctor or staff member.
- There is no CSRF protection, and deleting a patient or cancelling an appointment are plain links (GET requests).
- `main.py` runs Flask with `debug=True`. Keep it on `localhost`.

<br>

## Running it locally

Requires **Python 3** (built with 3.11 and 3.12) and **XAMPP** for MySQL.

1. Clone the repository and open it in VS Code.
2. Optional: create a virtual environment.
   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```
3. Install the dependencies.
   ```bash
   pip install -r requirements.txt
   ```
4. Start **MySQL** in the XAMPP control panel.
5. Open http://localhost/phpmyadmin, go to the **SQL** tab, and run everything in `DATABASE.txt`. This creates the `apollo_hms` database.
6. Start the app.
   ```bash
   python main.py
   ```
7. Open http://localhost:5001, sign up, then log in.

The database connection is set in `db_config` at the top of `website/auth_utils.py`. It points at XAMPP's default local MySQL (`localhost`, user `root`, no password). Change it there if your MySQL is set up differently.

To keep people logged in across restarts, set a secret key before starting the app:

```bash
export SECRET_KEY="<a long random string>"
```

<br>

## Credits

- **Backend:** [James Baisus](https://www.instagram.com/jamesbaisus)
- **Frontend:** [Les Paul Ranalan](https://www.instagram.com/les.rx)
- **Illustrations:** [Restu Purwanto](https://www.vecteezy.com/members/stupercrips) on Vecteezy
- **Logo:** Gabriel Coruña
