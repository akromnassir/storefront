# Django Storefront

Online store project built with Django

Simple e-commerce application with products, categories, cart and basic checkout.

## Current features

- Product listing & detail pages
- Categories
- Shopping cart (session-based)
- User registration & login
- Basic order form
- Admin interface for managing products/orders
- Email privacy settings fixed

## Planned features

- Payment integration
- Order history & status
- Search & filters
- Product reviews
- Responsive design improvements

## Tech stack

- Django 4.x / 5.x  
- Python 3.10+  
- SQLite (development)  
- Django templates + HTML/CSS

## Quick start

```bash
# 1. Clone
git clone https://github.com/akromnassir/storefront.git
cd storefront

# 2. Virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
# or if using Pipenv:
# pipenv install --dev

# 4. Migrations & superuser
python manage.py migrate
python manage.py createsuperuser

# 5. Run
python manage.py runserver

Project folders

store/          → main application
storefront/     → project settings
tags/           → tags / categories logic
playground/     → experiments

Before production

DEBUG = False
Secure SECRET_KEY → use .env
Set proper ALLOWED_HOSTS
Use PostgreSQL instead of SQLite
Configure static & media files correctly

License
MIT (or choose your own)
