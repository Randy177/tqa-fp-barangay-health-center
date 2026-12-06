# Barangay Health Center Patient Queue and Records Management System

**Course:** IT-TESTQUA31 Final Project  
**Milestone:** M1 – Project Proposal and Team Setup  
**Student:** Randolph Randy B. Malingin  
**Organization:** Health Center Gun-Ob Branch  
**Scenario:** 1 – Barangay Health Center

## Project overview

A mini-system for organizing patient registration, daily queues, basic check-up records, and follow-up appointments.

## Intended users

* **Administrator:** manages user access, patient records, and daily queue monitoring.
* **Health Worker:** registers patients, updates records, records vital signs, manages queues, and schedules follow-ups.

## Planned features

1. Login with at least two user roles.
2. Patient registration with input validation.
3. Patient record create, read, update, and delete.
4. Automatic daily queue number generation.
5. Vital signs recording and updating.
6. Patient search or filtering.
7. Follow-up appointment scheduling.
8. Daily patient and queue summary.

## Repository structure

```text
tqa-fp-barangay-health-center/
├── README.md
├── .gitignore
├── app/
├── docs/
├── tests/
│   ├── unit/
│   ├── robot/
│   └── postman/
└── evidence/
```

## Data privacy

Use fictional patient names and records only. Do not commit real personal information, passwords, API keys, or database connection strings.

## How to run

Instructions will be added when the mini-system implementation and its chosen technology are finalized.

## How to run tests

Test commands and instructions will be added with the test implementation.

## Milestone evidence

Store milestone screenshots and test reports in `evidence/`, organized by milestone. Label screenshots with a figure number, description, test case ID where applicable, and milestone tag or date.

**M2 – Development Setup**



Technology Stack



Python



Flask



SQLite (planned database)



How to Run the Application



Install Python 3.



Open a terminal in the project root folder.



Create a virtual environment:



python -m venv .venv



Activate the virtual environment (Windows):



.venv\\Scripts\\activate



Install the required dependencies:



pip install -r requirements.txt



Run the application:



python app/app.py



Open your browser and visit:



http://127.0.0.1:5000



Current Development Status



The M2 submission includes the initial Flask application skeleton and homepage. Additional system features will be implemented in subsequent milestones.

