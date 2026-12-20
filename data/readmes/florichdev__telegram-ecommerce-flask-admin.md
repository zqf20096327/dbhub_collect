# Telegram E-Commerce Store with Flask Admin Panel

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=flat-square)](https://www.python.org/)
[![Aiogram](https://img.shields.io/badge/aiogram-3.x-green.svg?style=flat-square)](https://aiogram.dev/)
[![Flask](https://img.shields.io/badge/Flask-3.x-black.svg?style=flat-square)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-red.svg?style=flat-square)](https://www.sqlalchemy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-18181B?style=flat-square)](https://opensource.org/licenses/MIT)

A complete e-commerce solution integrating a customer-facing Telegram store bot with an administrative Flask web dashboard for inventory, order processing, and sales analytics.

## System Features

### Customer Telegram Bot
- **Interactive Product Catalog:** Visual product browsing by nested categories with high-resolution imagery and descriptions.
- **Cart & Checkout Management:** Instant item addition, quantity modification, and item removal.
- **Order Placement & Status Tracking:** Customer shipping address entry, order tracking, and history timeline.
- **Payment Processing:** Integrated QR-code payment confirmation engine with auto-timeout cancellation.

### Web Administration Console
- **Product Inventory Management:** Full CRUD operations for catalog items with image upload capabilities.
- **Order Pipeline Tracking:** Real-time state transitions (Pending → Processing → Dispatched → Completed).
- **Sales Analytics Dashboard:** Historical revenue breakdowns, top-selling items, and user activity metrics.
- **Customer CRM:** Centralized customer contact database and purchase records.

## Tech Stack

- **Bot Runtime:** Python 3.10+, `aiogram 3.x` (Asyncio)
- **Web Dashboard:** `Flask 3.x`, `Flask-Login`
- **ORM & Database:** `SQLAlchemy 2.x`, SQLite / PostgreSQL compatible
- **UI Framework:** HTML5, CSS3, Jinja2 templates, FontAwesome icons

## Project Structure

```
telegram-ecommerce-flask-admin/
├── run.py                  # Concurrent runner (bot + web dashboard)
├── config.example.py       # Configuration specification blueprint
├── bot/                    # Telegram Bot Service
│   ├── main.py             # Bot initialization and dispatching
│   ├── database.py         # SQLAlchemy data access layer
│   ├── payments.py         # Invoice generation & payment verification
│   ├── handlers/           # Message and callback route controllers
│   ├── keyboards/          # Inline and reply keyboard builders
│   └── utils/              # Media caching and utility functions
├── admin_panel/            # Flask Web Management Dashboard
│   ├── app.py              # Flask server instance and route mappings
│   ├── models.py           # Database models and associations
│   ├── templates/          # Jinja2 dashboard templates
│   └── static/             # Client-side CSS, JS, and product media
├── requirements.txt        # Package dependencies
├── .env.example            # Environment configuration template
└── .gitignore              # Git exclusion rules
```

## Quick Start

### 1. Clone repository
```bash
git clone https://github.com/florichdev/telegram-ecommerce-flask-admin.git
cd telegram-ecommerce-flask-admin
```

### 2. Configure environment
```bash
cp config.example.py config.py
# Fill in BOT_TOKEN, ADMIN_IDS, and FLASK_SECRET_KEY
```

### 3. Install dependencies & launch
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The web dashboard will be available at `http://localhost:5000` and the Telegram bot will start polling immediately.

## License

This project is licensed under the MIT License.
