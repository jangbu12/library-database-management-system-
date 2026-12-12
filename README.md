# LaGuardia Library Database Management System

**Student:** Jangbu Sherpa  
**Course:** MAC 250 – Final Project

## Project Overview
This sample library management system uses a relational database and a local web application to manage students, authors, books, loans and fines.

## Objectives
- Organize library records and reduce unnecessary duplication.
- Track borrowing, returns and unpaid fines.
- Provide a simple interface for searching and managing records.

## Technologies Used
- Python and Flask
- SQLite and DB Browser for SQLite
- DBML and dbdiagram.io
- PyCharm and GitHub

## Database Tables
| Table | Purpose |
|---|---|
| Students | Student information |
| Authors | Author information |
| Books | Book information and copy counts |
| Loans | Borrowing and return records |
| Fines | Fine amounts and payment dates |

## SQL Queries
1. Student borrowing history.
2. Book borrowing activity by author and title.
3. Unpaid fines by student.

## Database Testing
The project screenshots show a successful SQLite integrity check, no reported foreign key violations, and foreign key enforcement enabled in the tested connection.

## How to Run
Download or clone the repository. Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
python appy.py
```

If requirements.txt is not available, install Flask with `python -m pip install flask`. Additional dependencies may be needed depending on the application code. Keep library.db in the application folder and open http://127.0.0.1:5000 in your browser.

## Advantages
- Centralized library records.
- Searchable information and useful SQL reports.
- Lightweight local database.

## Limitations and Future Development
The demonstrated application runs locally. Future improvements could include secure user authentication, individual copy tracking, reservations, barcode scanning and automated backups.

## Disclaimer
This is an academic sample project, not an official LaGuardia Community College library service. Use fictional data in the public repository.
