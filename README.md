# Smart Hostel Management System (Django)

A full-stack web application built with Django to digitize hostel operations—replacing paper admission forms, manual rent logs, and handwritten receipt slips with a unified admin and resident workflow.

## Key Features
- **Live Operations Dashboard (`/`)**: Real-time KPIs for bed occupancy, rent collected, pending dues, expenses, and net profit, plus a resident status table (Paid / Pending / Overdue).
- **Digital Admission & Membership Form (`/admission/`)**: Collects personal, guardian, and room details along with **JPG/PNG/PDF identity proof uploads** and mandatory acceptance of 12 hostel terms & conditions.
- **Printable Money Receipts (`/receipt/<id>/`)**: Auto-formatted, print-ready fee receipts linked directly to each resident.
- **Django Admin Panel (`/admin/`)**: Full CRUD management for Rooms, Residents, Money Receipts, and Expenses with search and filters.

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML5, CSS3 (Django Templates)

## How to Run Locally
```bash
python -m venv venv
# Windows: venv\Scripts\activate  |  Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
