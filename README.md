
# E-Commerce Application

A full-featured e-commerce application built with Django and styled with Tailwind CSS.

## Features

- User authentication (Login, Signup, Logout)
- Product CRUD operations (Admin only)
- Product browsing and details for all users
- Responsive design with Tailwind CSS
- MySQL database integration
- Image upload support for products

## Installation

1. Activate virtual environment:
```bash
source venv/Scripts/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start MySQL server and create database:
```sql
CREATE DATABASE myshopdb;
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create superuser for admin access:
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

## Usage

1. Access the application at http://127.0.0.1:8000/
2. Sign up as a regular user to browse products
3. Login with superuser credentials to access admin panel
4. Admin users can manage products at /admin/products/

## Project Structure

- `products/` - Product app with models, views, and forms
- `accounts/` - User authentication app
- `templates/` - HTML templates with Tailwind CSS
- `media/` - Uploaded product images
- `static/` - Static files

## Technologies

- Django 5.2.8
- Tailwind CSS (via CDN)
- MySQL
- Pillow (for image handling)
