# Inventory & Stock Management System

A backend REST API project developed using Python, Django REST Framework, and PostgreSQL to manage products, categories, suppliers, and inventory stock movements.

## Project Overview

The Inventory & Stock Management System is designed to simplify inventory operations through REST APIs. It will help manage product information, monitor stock levels, and maintain stock movement records.

## Technology Stack

- **Language:** Python
- **Backend Framework:** Django
- **REST API Framework:** Django REST Framework
- **Database:** PostgreSQL
- **API Testing:** Postman
- **Version Control:** Git and GitHub

## Project Structure

```text
Inventory & Stock Management System/
│
├── backend/
│   ├── config/
│   ├── products/
│   ├── categories/
│   ├── suppliers/
│   ├── stock/
│   ├── manage.py
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

## Current Setup

- Django project initialized.
- Django REST Framework configured.
- PostgreSQL adapter installed.
- Applications created for products, categories, suppliers, and stock.
- Basic health-check API implemented.
- Git repository configured and connected to GitHub.

## Planned Features

- Product Management
- Category Management
- Supplier Management
- Stock-In and Stock-Out Management
- Stock Movement History
- Low-Stock Reporting
- Search, Filtering, and Pagination
- API Validation and Exception Handling
- API Documentation using Swagger

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the backend folder

```bash
cd Inventory_Stock_Management_System/backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure PostgreSQL

Configure your PostgreSQL database connection in `config/settings.py` using your local database credentials.

### 7. Run the development server

```bash
python manage.py runserver
```

## Health-Check API

**Endpoint:**

```http
GET /api/health/
```

**Local URL:**

```text
http://127.0.0.1:8000/api/health/
```

**Expected Response:**

```json
{
  "status": "ok",
  "message": "Inventory & Stock Management API is running"
}
```

## Version Control

This project uses Git and GitHub for version control.

```bash
git add .
git commit -m "Meaningful project update"
git push
```

## Project Status

Currently under development.

## Author

Developed as a Python Full Stack Development project.
