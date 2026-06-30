# CURD_Djangoproject

A simple CRUD (Create, Read, Update, Delete) web application built using **Python Django** to manage student records. This project demonstrates core Django concepts including class-based views, the Django ORM, template inheritance, and form handling.

## Features

- Add new student records (Name, Roll Number, City)
- View all student records in a structured table
- Edit existing student details
- Delete student records
- Responsive UI built with Bootstrap 5
- Django Admin panel integration

## Tech Stack

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, Bootstrap 5 |
| Database | SQLite (default Django DB) |

## Project Structure

| File/Folder | Description |
|---|---|
| `core/models.py` | Defines the Student model (database table) |
| `core/views.py` | Class-based views for Home, Add, Edit, Delete |
| `core/urls.py` | App-level URL routing |
| `core/admin.py` | Registers Student model in Django Admin |
| `core/templates/core/base.html` | Base template with common layout |
| `core/templates/core/home.html` | Displays all student records |
| `core/templates/core/add_student.html` | Form to add a new student |
| `core/templates/core/edit_student.html` | Form to edit student details |
| `curdproject1/settings.py` | Project settings |
| `curdproject1/urls.py` | Project-level URL routing |
| `manage.py` | Django command-line utility |

## Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/VGreeshma/CURD_Djangoproject.git
cd CURD_Djangoproject
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install django
```

**4. Apply migrations**
```bash
python manage.py migrate
```

**5. (Optional) Create a superuser for admin access**
```bash
python manage.py createsuperuser
```

**6. Run the development server**
```bash
python manage.py runserver
```

**7. Open in browser**

http://127.0.0.1:8000/

## Usage

- Visit the homepage to view all student records
- Click **ADD** to create a new student entry
- Click **Edit** on any row to update student details
- Click **Delete** to remove a student record
- Access Django Admin at `http://127.0.0.1:8000/admin/`

## Screenshots

<img width="1920" height="1080" alt="Screenshot 2026-06-30 195912" src="https://github.com/user-attachments/assets/809df419-694a-41e3-9a66-dfe7758185ae" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/e66cb14c-8c2a-4f8c-8f33-ec6922b72e38" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/f43a051b-0bb3-429b-affb-e3e54f02a0b2" />


## Author

**Greeshma**
GitHub: [VGreeshma](https://github.com/VGreeshma)

## License

This project is open source and available for educational purposes.
