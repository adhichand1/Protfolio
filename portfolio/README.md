# Adhichand A P — Developer Portfolio

Personal portfolio website for **Adhichand A P**, a Python & Odoo Developer (4 years of experience across Odoo v12–v20 Community & Enterprise, POS/Payroll integrations, GCC VAT & ZATCA localization, and Django backend engineering).

Built with **Django 6.0.6**, **HTML**, **CSS**, and **vanilla JavaScript**.

## Tech Stack

- **Backend:** Python (>= 3.12), Django 6.0.6, SQLite
- **Media / Imaging:** Pillow 12.3.0
- **Frontend:** Django Templates, custom CSS (`Sora`, `IBM Plex Sans`, `IBM Plex Mono`), Bootstrap Icons, vanilla JS (`main.js`)

## Project Structure

```text
portfolio/
├── manage.py
├── requirements.txt
├── portfolio/              # Django project configuration (settings, urls, wsgi/asgi)
└── website/                # Portfolio app
    ├── views.py            # Portfolio context data (profile, projects, skills, experience, education)
    ├── urls.py             # App routes
    ├── models.py           # Profile model
    ├── templates/
    │   ├── base.html
    │   ├── partials/navbar.html
    │   ├── partials/footer.html
    │   └── pages/home.html
    └── static/
        ├── css/style.css
        ├── js/main.js
        ├── images/
        └── downloads/Adhichand_AP_CV_2026.pdf
```

## Portfolio Sections

- **Home (`#hero`)** — Introduction, career quick-snapshot cards, CV download, and social links
- **Work Highlights (`#highlights`)** — Core Odoo customizations (Advance Payment, Employee POS Discount & Salary EMI, Custom Accounting & VAT Reports, ZATCA E-Invoicing, Material Issue)
- **Engineering Mindset (`#mindset`)** — Reverse-flow workflow design (Forward → Return → Re-Request) and rapid codebase onboarding
- **Projects (`#projects`)** — Filterable case studies across POS & HR, Accounting & ZATCA, Supply Chain & ERP, and AI & Web
- **Skills (`#skills`)** — Odoo functional/technical stack, GCC localization, PostgreSQL/Django, and Agentic AI roadmap
- **Experience & Education (`#experience`, `#education`)** — 4-year work timeline, B.E. Electronics & Communication highlights, and early training
- **Goals & AI (`#goals`)** — Odoo 20 certification and Agentic AI integration roadmap
- **Contact (`#contact`)** — Direct email, phone, LinkedIn, GitHub, and WhatsApp links

## Running Locally

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. Start the development server
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.
