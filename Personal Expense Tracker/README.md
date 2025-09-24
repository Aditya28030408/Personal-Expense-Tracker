# Personal Expense Tracker (with ML Budget Helper)

Django-based personal expense tracker with ML auto-categorization, CSV import, and monthly budget dashboards.

## Features
- CSV import (Date, Description, Amount, optional Type)
- Auto-categorization via scikit-learn + fallback keyword rules
- Custom categories and manual overrides
- Monthly dashboard: totals, category breakdown, budget vs. actual
- Budget rules per category with over-spend flags

## Quickstart
```bash
python -m venv .venv && . .venv/Scripts/activate  # mac/linux: source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser

# Optional: train ML model from existing labeled transactions
python manage.py train_model

python manage.py runserver
```

Visit http://127.0.0.1:8000/

## CSV Format
```
Date,Description,Amount,Type
2025-04-01,STARBUCKS FC ROAD,-180.00,DEBIT
2025-04-01,SALARY,82000.00,CREDIT
```
Negative = expense; positive = income (Type is optional).

## Tech
Django 5, SQLite (dev), scikit-learn, pandas

## License
MIT
