# DevOps for Modern Web Applications

**Building, deploying and scaling a Django app with Neon and Vercel**
IET On Campus Chapter, Strathmore University · Fri 27 Nov and Fri 4 Dec 2026, 2:00–4:00 PM

By the end of this two-week workshop you will have a **live task manager** on a public `*.vercel.app` URL:

- users can sign up, log in and log out (Django authentication)
- each user's tasks are stored in a **Neon** serverless Postgres database
- every `git push` builds and deploys on **Vercel**, with a preview URL for every branch

Everything runs on free tiers.

## Tutorial overview

| # | Session | You will… | Tutorial |
|---|---------|-----------|----------|
| 0 | Before the workshop | Create GitHub and Vercel accounts, install Python 3.12+, Git and VS Code | [Part 0](docs/TUTORIAL.md#part-0--before-the-workshop) |
| 1 | Introduction to DevOps | Learn the CI/CD loop: code → push → build → deploy → monitor | [Part 1](docs/TUTORIAL.md#part-1--devops-in-one-picture) |
| 2 | GitHub workflow | Run the app locally, push it to GitHub, use branches and pull requests | [Part 2](docs/TUTORIAL.md#part-2--run-it-locally-and-put-it-on-github) |
| 3 | Introduction to Neon | Create a Neon database **from the Vercel dashboard**, connect Django, run migrations | [Part 3](docs/TUTORIAL.md#part-3--a-neon-database-from-the-vercel-dashboard) |
| 4 | Auth and environment variables | Sign-up, login, logout, protected views, secrets kept out of Git | [Part 4](docs/TUTORIAL.md#part-4--authentication-and-environment-variables) |
| — | Take-home | Task manager working against Neon, pushed to GitHub | [Take-home](docs/TUTORIAL.md#week-1-take-home-task) |
| 5 | Deploying with Vercel | Import the repo, set env vars, read build logs, fix, redeploy, previews | [Part 5](docs/TUTORIAL.md#part-5--deploy-on-vercel-week-2) |
| 6 | Lab challenge | Deploy your task manager and add one feature | [Part 6](docs/TUTORIAL.md#part-6--lab-challenge) |

Troubleshooting for every step is in [docs/TUTORIAL.md › Troubleshooting](docs/TUTORIAL.md#troubleshooting).

## Quick start (local)

```bash
git clone https://github.com/<your-username>/django-test-iet.git
cd django-test-iet
python -m venv venv
# Windows:  venv\Scripts\activate      macOS/Linux:  source venv/bin/activate
cd mysite
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000>. Without a `DATABASE_URL` the app uses a local SQLite file; add one to `mysite/.env` (see [`mysite/.env.example`](mysite/.env.example)) to use Neon.

Run the tests with `python manage.py test`.

## Project layout

```
django-test-iet/
├── README.md               ← you are here
├── docs/
│   ├── TUTORIAL.md          ← step-by-step guide for participants
│   └── DEMO_VIDEO_SCRIPT.md ← shot list and narration for the recorded demo
└── mysite/                  ← Vercel "Root Directory" (manage.py lives here)
    ├── manage.py
    ├── requirements.txt     ← what Vercel installs
    ├── .python-version      ← asks for Python 3.12
    ├── .env.example         ← copy to .env for local secrets
    ├── mysite/settings.py   ← reads everything sensitive from environment variables
    ├── accounts/            ← landing page, sign-up (login/logout use Django's built-in views)
    ├── tasks/               ← Task model + list / add / toggle / delete views
    └── templates/
```

## Environment variables

| Variable | Local | Vercel | Notes |
|----------|-------|--------|-------|
| `DJANGO_SECRET_KEY` | optional (dev fallback) | **required** | Generate a new one per environment |
| `DATABASE_URL` | optional (SQLite fallback) | **required** | Added automatically when you connect Neon in Vercel → Storage |
| `DJANGO_DEBUG` | `True` by default | `False` by default | Don't leave it on in production |
| `DJANGO_ALLOWED_HOSTS` | — | only for custom domains | Comma-separated; `.vercel.app` is already allowed |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | — | only for custom domains | e.g. `https://tasks.example.com` |
