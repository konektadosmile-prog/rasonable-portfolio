# Eldredge Prescie Lobaton Rasonable – Personal Portfolio

A modern, editorial, and fully responsive personal portfolio website built with **Python**, **Django 5.0.4**, **SQLite**, **HTML5**, **CSS3**, and **Vanilla JavaScript**.

## Features
- **Editorial Design System**: Playfair Display & Poppins typography paired with Royal Blue (`#2563EB`), Deep Charcoal (`#111827`), and Soft Golden Yellow (`#FACC15`).
- **Complete Portfolio Sections**: Hero introduction with portrait composition, About Me & student journey pillars, Beyond the Classroom hobbies grid, categorized Skills & Creative Toolkit (Design & Creativity / Web Development), Creative Work gallery with interactive preview modal, and Contact section.
- **Django Admin Content Management**: Easily update profile photos, biography, hobbies, skills, projects, social links, and view incoming contact form messages at `/admin/`.
- **Functional Contact Form**: Server-side Django form validation with smooth AJAX feedback and graceful standard POST fallback.
- **Responsive & Accessible**: Mobile-first layout, keyboard-accessible navigation and modal, semantic HTML, and `prefers-reduced-motion` support.

## Local Setup Instructions

```bash
cd Eldredge_Prescie_Portfolio

# 1. Create and activate a Python 3.10+ virtual environment
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations and seed initial portfolio content
python manage.py migrate
python manage.py seed_portfolio

# 4. Run the development server
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** for the portfolio and **http://127.0.0.1:8000/admin/** for the Django Admin dashboard.

- **Default Admin Credentials**: `admin` / `admin12345` *(change immediately in production)*

## Deployment Notes (Vercel & Django-Native Hosts)
This project includes `vercel.json`, `WhiteNoise`, and `app = application` in `portfolio/wsgi.py` so it can be deployed directly to **Vercel**:

```bash
vercel --prod
```

> **Important Note on SQLite & Media on Vercel**: Vercel runs Python apps in stateless serverless functions with a read-only filesystem outside `/tmp`. While this project copies `db.sqlite3` to `/tmp` on cold start so pages and contact form submissions work smoothly, any database writes (new contact messages or Django Admin edits) in `/tmp` are ephemeral across cold starts. For persistent production database writes and dynamic media uploads via Django Admin, pair Django with a managed PostgreSQL database (such as Neon or Supabase) + cloud media storage (Cloudinary/S3), or host on a Django-native platform such as **PythonAnywhere**, **Render**, or **Railway**.
