# Django Portfolio — Interactive 3D Profile

A single-page developer portfolio built with **Django** + a **SQL database**
(SQLite by default, MySQL-ready). Every section — hero, skills, projects,
education, certifications, contact — is driven by database models you edit
through the Django admin, no template editing required for day-to-day updates.

The hero section features a hand-built, **draggable 3D skill-constellation**
(Three.js): each node is one of your skills, pulled live from the database.
Each **project card is clickable**, opening a full detail page with the
project's description, key highlights and a sample-output screenshot
gallery. **Certifications** have a "View Certificate" button that opens the
attached certificate file (PDF or image) in an in-page preview modal, with a
direct download link. Your **resume file** is attached to your profile and
linked from the navbar "Resume" button.

## What's inside

- **Models** (`core/models.py`): `Profile` (incl. `resume_file`),
  `SkillCategory`, `Skill`, `Project` (incl. `highlights`),
  `ProjectScreenshot`, `Education`, `Certification` (incl. `file`),
  `ContactMessage` — all manageable from `/admin/`.
- **Sections**: navbar · header badge · hero (with 3D canvas) · skills ·
  projects (click‑through detail pages) · education · certifications
  (click‑to‑view modal) · contact form · footer.
- **Project detail pages** at `/projects/<slug>/` — full description, bullet
  highlights, tech chips, GitHub/live links, and a sample-output screenshot
  gallery (add screenshots per project from the admin).
- **Certificate preview modal** — clicking "View Certificate" opens the
  attached file in a lightbox (PDF renders inline via `<iframe>`; images
  render directly), plus a "Download" button.
- **Contact form** posts via fetch/AJAX to `/contact/submit/` and saves
  straight into the `ContactMessage` table — check submissions in the admin.
- **Sample data command** (`seed_portfolio`) pre-fills the database with
  Bala Murugan K.'s real profile, project list, education, and his Login360
  "Python Full Stack Developer" certification — and attaches the actual
  certificate PDF and resume `.docx` bundled in `core/fixtures/`.

## Quick start

```bash
# 1. Create and activate a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations (creates db.sqlite3)
python manage.py migrate

# 4. Load sample content (your real projects, placeholder profile fields)
python manage.py seed_portfolio

# 5. Create an admin login
python manage.py createsuperuser

# 6. Run it
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** for the site and
**http://127.0.0.1:8000/admin/** to edit every section's content.

## Editing your content

Everything shown on the page comes from the database — open `/admin/` and update:

| Section  | Admin model       | Notes |
|----------|--------------------|-------|
| Hero/Header/Footer/Resume | **Profile** | Single row: name, role, tagline, bio, location, email, phone, links, resume file upload, "available for hire" toggle |
| Skills   | **Skill categories** → **Skills** | Group skills under categories (Languages, Frameworks...); `proficiency` (0–100) drives the bar width |
| Projects | **Projects** | Title, summary, full description, `highlights` (one bullet per line), comma-separated tech stack, GitHub/live links, `is_featured` flag. Open a project in the admin to add **Screenshots** inline — these populate its detail page's "Sample Output" gallery |
| Education| **Education** | Degree/course, institution, start/end (years or months), distinction/detail line |
| Certifications | **Certifications** | Title, issuer, certificate number, issue date, description, and the certificate **file** upload (PDF or image) shown in the click-to-view modal |
| Contact submissions | **Contact messages** | Read-only inbox of everything submitted through the form |

Update the placeholder values (`you@example.com`, `your-username`, college
name) with your real details — either in `/admin/` or by editing
`core/management/commands/seed_portfolio.py` and re-running it
(`update_or_create` means it's safe to run repeatedly).

## Switching to MySQL

SQLite is used by default for zero-setup local development. To match a
typical production stack, install `mysqlclient` and swap the `DATABASES`
block in `portfolio_site/settings.py` — the ready-to-uncomment config is
already there in a comment above it.

```bash
pip install mysqlclient
```

Then re-run `python manage.py migrate` and `seed_portfolio` against the new database.

## Project structure

```
portfolio_project/
├── manage.py
├── requirements.txt
├── portfolio_site/        # project settings, root urls
└── core/                  # the app — models, views, templates, static
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── admin.py
    ├── management/commands/seed_portfolio.py
    ├── templates/core/{base,home}.html
    └── static/core/{css/style.css, js/hero3d.js, js/main.js}
```

## Deploying

This is a normal Django app, so any standard Django host works (Railway,
Render, PythonAnywhere, a VPS with gunicorn + nginx, etc.). Before going
live:

1. Set `DEBUG = False` and add your domain to `ALLOWED_HOSTS` in `settings.py`.
2. Set a fresh `SECRET_KEY` (use an environment variable, don't hardcode it).
3. Run `python manage.py collectstatic` and serve `staticfiles/` with your
   web server or a tool like `whitenoise`.
4. Point `DATABASES` at your production SQL database (MySQL/Postgres) and
   migrate.

## Customizing the 3D hero

`core/static/core/js/hero3d.js` builds the node graph from whatever skill
names exist in the database (first 9, hub node = your top skill). Drag to
rotate, hover a node for its label. Tweak `radius`, node colors, or the
auto-spin speed (`velX` / `velY`) directly in that file if you want a
different feel.
