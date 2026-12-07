# Digital Laundry Tracker

A simple Python program that replaces the paper laundry slip with a digital record. Each laundry submission gets a unique Digital Laundry ID (L001, L002, ...) so students can track their clothes without a physical slip.

Made for Computational Thinking and Programming (2026CSAE100), Bennett University.

## Features
- **Give Laundry**: enter name, room number, clothes and quantity
- **Digital Laundry ID**: auto-generated unique ID for every submission
- **Track Laundry**: search by ID to see the expected return date and status (READY / DUE, or days remaining)
- **View All Records**: see all stored submissions
- **Remove Collected Laundry**: delete a record once the laundry is collected

## How It Works
- Expected return date is set to 3 days after submission
- Records are saved in a plain text file (`laundry_records.txt`), created automatically on the first save
- Input is validated (blank names and zero quantity are rejected)
- No SQL database or third-party libraries needed

## How to Run
1. Install Python 3
2. Download: `digital_laundry_tracker.py`
3. Run: `python digital_laundry_tracker.py`

## Python Concepts Used
Variables, conditions, loops, functions, lists, dictionaries, file handling, exception handling, and the `datetime` module.

## Future Improvements
- Tkinter graphical interface.
- Separate student and laundry-staff modes.
- Notifications when laundry is ready.
- Option to change the expected return date.
- Backup/export of records.

## Team
| Name | Role |
|---|---|
| Prashant Tiwari | Test Engineer (Leader) |
| Aaditya Kumar | Python Developer |
| Shaurya Antil | Researcher |
| Pratham Gupta | Data Analyst |
| Japjot Singh | Problem Analyst |
