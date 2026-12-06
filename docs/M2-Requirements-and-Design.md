# IT-TESTQUA31 Final Project — Milestone 2
## Requirements and System Design

**Project:** Barangay Health Center Patient Queue and Records Management System  
**Organization:** Health Center Gun-Ob Branch  
**Student:** Randolph Randy B. Malingin  
**Repository:** https://github.com/Randy177/tqa-fp-barangay-health-center  
**Scenario:** Barangay health center patient queue and check-up records  
**Project setup:** Solo project

## Fixes from feedback

**Feedback not yet released.** No Milestone 1 feedback was available when this document was prepared. Any feedback released later will be addressed in the next milestone.

| Feedback item | What was changed | Where |
|---|---|---|
| Feedback not yet released | No feedback items could be verified at the time of preparation. Review M1 feedback when it becomes available and document each correction. | To be updated in the next milestone |

## 1. System overview and scope

The system is a small local web application for Health Center Gun-Ob Branch. It is intended to help authorized health center personnel register fictional patient records, organize a daily queue, record basic vital signs, search patient information, and schedule follow-up appointments.

The M2 deliverable is a design baseline and a runnable application skeleton. The current skeleton displays a dashboard and a health-check endpoint. Full authentication, database persistence, CRUD operations, queue generation, vital-sign entry, appointments, and the required JSON API endpoints will be implemented and tested in later milestones.

**User roles**
- **Administrator:** manages access and can perform patient, queue, vital-sign, and appointment operations.
- **Health Worker:** performs routine patient registration, patient lookup, queue handling, vital-sign recording, and follow-up scheduling.

**Out of scope:** diagnosis, prescribing medicine, billing, insurance processing, laboratory integration, SMS notifications, and use of real patient information.

## 2. Testable requirements

| ID | Type | Requirement |
|---|---|---|
| REQ-F01 | Functional | The system shall allow an administrator and a health worker to sign in using a username and password. The system shall reject invalid credentials and prevent access to protected pages when no valid session exists. |
| REQ-F02 | Functional | The system shall allow an authorized health worker or administrator to create a patient record with a unique patient reference number, full name, date of birth, sex, and contact number. |
| REQ-F03 | Functional | The system shall display a patient list containing each patient's reference number, full name, age, and contact number. |
| REQ-F04 | Functional | The system shall allow an authorized user to view, update, and delete a patient record. Before deletion, the system shall request confirmation. |
| REQ-F05 | Functional | When a patient is registered for a clinic visit, the system shall assign the next sequential queue number for the selected date, starting at 1 for each new date. |
| REQ-F06 | Functional | The system shall allow an authorized health worker or administrator to record a patient's temperature, systolic blood pressure, diastolic blood pressure, pulse rate, and measurement date. |
| REQ-F07 | Functional | The system shall allow users to search patient records by patient reference number or full name, returning only records that match the search term. |
| REQ-F08 | Functional | The system shall allow an authorized user to create a follow-up appointment by selecting a patient, appointment date, and reason for visit. |
| REQ-F09 | Functional | The system shall display the daily queue with queue number, patient name, registration time, and queue status (Waiting, In Progress, or Completed). |
| REQ-F10 | Functional | The system shall display a daily summary showing the total patients registered, the number waiting, the number in progress, and the number completed. |
| REQ-NF01 | Non-functional | On the target lab PC, the patient list page containing 50 seeded patient records shall finish loading within 3 seconds in at least 9 of 10 measured attempts on the local network or localhost. |
| REQ-NF02 | Non-functional | All required fields shall show a clear validation message when missing or invalid. The main registration and queue workflows shall be operable using a keyboard, with visible labels and focus indication. |

## 3. Use cases

### UC-01 — Register patient and issue queue number

**Primary actor:** Health Worker or Administrator  
**Preconditions:** The user is signed in. The patient does not already have a duplicate patient reference number.

**Main flow**
- 1. The user opens the Patient Registration page.
- 2. The user enters the patient's reference number, full name, date of birth, sex, and contact number.
- 3. The user submits the form.
- 4. The system validates required fields, formats, and uniqueness of the patient reference number.
- 5. The system saves the patient record.
- 6. The user selects Register for Today's Queue.
- 7. The system assigns the next available queue number for the current date and saves the queue entry.
- 8. The system displays the patient reference number and assigned queue number.

**Alternate / error flows**
- A1. If a required field is missing or invalid, the system displays a field-specific message and does not save the record.
- A2. If the patient reference number already exists, the system reports the duplicate and keeps the entered values for correction.
- A3. If the patient already has a queue entry for the current date, the system informs the user and does not create a second daily queue entry.

**Postconditions:** The patient record is saved. If queue registration was completed, exactly one queue entry exists for that patient and date.

### UC-02 — Record patient vital signs

**Primary actor:** Health Worker  
**Preconditions:** The health worker is signed in and the patient record exists.

**Main flow**
- 1. The health worker searches for the patient using the reference number or name.
- 2. The system displays matching patient records.
- 3. The health worker opens the correct patient record.
- 4. The health worker selects Add Vital Signs.
- 5. The health worker enters temperature, systolic pressure, diastolic pressure, pulse rate, and measurement date.
- 6. The health worker submits the form.
- 7. The system validates the values and saves the vital-sign record.
- 8. The system displays the saved measurements with the measurement date.

**Alternate / error flows**
- A1. If no patient matches the search, the system displays No matching patient found.
- A2. If a value is missing, non-numeric, or outside the configured accepted range, the system displays a validation message and does not save.
- A3. If the user session has expired, the system redirects the user to the login page.

**Postconditions:** A validated vital-sign record is linked to the selected patient and is visible in that patient's record history.

### UC-03 — Schedule a follow-up appointment

**Primary actor:** Health Worker or Administrator  
**Preconditions:** The user is signed in and the selected patient exists.

**Main flow**
- 1. The user opens the Follow-up Appointments page.
- 2. The user searches for and selects a patient.
- 3. The user enters an appointment date and reason for visit.
- 4. The user submits the appointment form.
- 5. The system validates that the date is not earlier than the current date and that the reason is not blank.
- 6. The system saves the appointment linked to the selected patient.
- 7. The system displays the appointment details and confirmation.

**Alternate / error flows**
- A1. If the appointment date is in the past, the system rejects the submission and asks the user to select a valid date.
- A2. If the reason is blank or exceeds the allowed length, the system displays a validation message.
- A3. If the selected patient no longer exists, the system asks the user to select an existing patient.

**Postconditions:** The follow-up appointment is saved and appears in the appointment list for the selected patient.

## 4. Use case diagram

See the use case diagram in the M2 PDF. The two actors are Administrator and Health Worker. The diagram includes login, patient CRUD, queue registration and viewing, vital-sign recording, patient search, follow-up scheduling, and daily summary viewing.

## 5. Data model and validation rules

The planned relational data model contains five entities: User, Patient, QueueEntry, VitalSign, and Appointment. Primary keys are generated by the database. Foreign keys link operational records to a patient. A queue number is unique per queue date.

### User

| Field | Data type | Validation rules |
|---|---|---|
| `user_id` | INTEGER | Primary key; generated automatically; required. |
| `username` | VARCHAR(30) | Required; 4–30 characters; unique; letters, numbers, underscore only. |
| `password_hash` | VARCHAR(255) | Required; store a password hash only; never store plaintext passwords. |
| `role` | VARCHAR(20) | Required; allowed values: Administrator, Health Worker. |
| `created_at` | DATETIME | Required; generated by the system. |

### Patient

| Field | Data type | Validation rules |
|---|---|---|
| `patient_id` | INTEGER | Primary key; generated automatically; required. |
| `patient_ref` | VARCHAR(12) | Required; unique; 4–12 uppercase letters/numbers/hyphens. |
| `full_name` | VARCHAR(80) | Required; 2–80 characters; letters, spaces, period, hyphen, apostrophe only. |
| `date_of_birth` | DATE | Required; valid date; must not be later than today. |
| `sex` | VARCHAR(10) | Required; allowed values: Female, Male, Other, Prefer not to say. |
| `contact_number` | VARCHAR(15) | Required; 7–15 digits; optional leading + allowed. |

### QueueEntry

| Field | Data type | Validation rules |
|---|---|---|
| `queue_id` | INTEGER | Primary key; generated automatically; required. |
| `patient_id` | INTEGER | Required; foreign key to Patient.patient_id. |
| `queue_date` | DATE | Required; valid date; defaults to current date. |
| `queue_number` | INTEGER | Required; integer >= 1; unique together with queue_date. |
| `status` | VARCHAR(20) | Required; allowed values: Waiting, In Progress, Completed. |
| `registered_at` | DATETIME | Required; generated by the system. |

### VitalSign

| Field | Data type | Validation rules |
|---|---|---|
| `vital_id` | INTEGER | Primary key; generated automatically; required. |
| `patient_id` | INTEGER | Required; foreign key to Patient.patient_id. |
| `temperature_c` | DECIMAL(4,1) | Required; numeric; accepted range 30.0–45.0 °C. |
| `systolic_mmhg` | INTEGER | Required; integer; accepted range 50–250 mmHg. |
| `diastolic_mmhg` | INTEGER | Required; integer; accepted range 30–150 mmHg. |
| `pulse_bpm` | INTEGER | Required; integer; accepted range 30–220 bpm. |
| `measured_on` | DATE | Required; valid date; cannot be later than today. |

### Appointment

| Field | Data type | Validation rules |
|---|---|---|
| `appointment_id` | INTEGER | Primary key; generated automatically; required. |
| `patient_id` | INTEGER | Required; foreign key to Patient.patient_id. |
| `appointment_date` | DATE | Required; valid date; today or a future date. |
| `reason` | VARCHAR(200) | Required; 3–200 characters. |
| `status` | VARCHAR(20) | Required; allowed values: Scheduled, Completed, Cancelled. |

### Relationships and integrity rules

- One Patient can have many QueueEntry records, VitalSign records, and Appointment records.
- Each QueueEntry, VitalSign, and Appointment must reference an existing Patient.
- User accounts have one role value: Administrator or Health Worker.
- `QueueEntry(queue_date, queue_number)` must be unique.
- Patient reference numbers and usernames must be unique.
- Deleting a patient with linked records should be blocked or handled through a deliberate, documented archive strategy; the application must not leave orphan records.

## 6. Screen mockups

The M2 PDF contains three labeled wireframes:
1. Dashboard and daily queue — REQ-F01, REQ-F05, REQ-F09, REQ-F10
2. Patient registration and records — REQ-F02, REQ-F03, REQ-F04, REQ-F07
3. Vital signs and follow-up appointment — REQ-F06, REQ-F08

These are design mockups, not screenshots of completed functionality.

## 7. Application skeleton and run instructions

The initial Flask app is in `app/`. It displays a dashboard at `/` and a JSON health-check response at `/health`.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app/app.py
```

Open `http://127.0.0.1:5000`.

**M2 skeleton status:** the home page and health-check route are implemented. All planned operational modules are clearly marked as planned and are not represented as completed features.

## 8. Privacy and assumptions

All test records must be fictional. Do not use actual patient names, birth dates, contact details, or medical information. Do not commit passwords, API keys, or database connection strings. The vital-sign ranges in this design are input-validation boundaries for a classroom test system only; they are not medical advice or clinical decision thresholds.
