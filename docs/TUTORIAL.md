# Tutorial: Django + Neon + Vercel, step by step

This guide follows the workshop programme. Each part ends with a **✅ Checkpoint** so you know you can move on. If you get stuck, jump to [Troubleshooting](#troubleshooting).

We do almost all the cloud setup in the **Vercel dashboard** in your browser: the Neon database is created and connected from Vercel's **Storage** tab, so you never need a separate Neon setup.

**Contents**

- [Part 0 — Before the workshop](#part-0--before-the-workshop)
- [Part 1 — DevOps in one picture](#part-1--devops-in-one-picture)
- [Part 2 — Run it locally and put it on GitHub](#part-2--run-it-locally-and-put-it-on-github)
- [Part 3 — A Neon database from the Vercel dashboard](#part-3--a-neon-database-from-the-vercel-dashboard)
- [Part 4 — Authentication and environment variables](#part-4--authentication-and-environment-variables)
- [Week 1 take-home task](#week-1-take-home-task)
- [Part 5 — Deploy on Vercel (Week 2)](#part-5--deploy-on-vercel-week-2)
- [Part 6 — Lab challenge](#part-6--lab-challenge)
- [Troubleshooting](#troubleshooting)
- [Appendix A — Building this project from scratch](#appendix-a--building-this-project-from-scratch)
- [Appendix B — Using the Vercel CLI instead](#appendix-b--using-the-vercel-cli-instead)

---

## Part 0 — Before the workshop

Do this **before Friday 27 November** so lab time is spent building.

### Accounts (all free)

1. **GitHub**: <https://github.com/signup>
2. **Vercel**: <https://vercel.com/signup>. Choose the **Hobby** plan and **Continue with GitHub**. This links the two accounts, which makes importing your repository a one-click step later.
3. **Neon**: nothing to do. We create the database from inside Vercel, which creates the Neon account for you.

### Tools on your laptop

| Tool | Get it | Check it works |
|------|--------|----------------|
| Python **3.12 or newer** | <https://www.python.org/downloads/>. On Windows, tick **"Add python.exe to PATH"** in the installer | `python --version` |
| Git | <https://git-scm.com/downloads> | `git --version` |
| VS Code | <https://code.visualstudio.com/> plus the Python extension | — |

> ⚠️ **Use the official python.org installer.** Django 6 needs Python 3.12+. Pythons bundled inside other apps (Inkscape, MSYS2, some IDEs) can run Django, but `pip` cannot install the Postgres driver (`psycopg[binary]`) on them, so Part 3 fails. If `python -c "import sysconfig; print(sysconfig.get_platform())"` prints anything with `mingw` in it, install Python from python.org.

Tell Git who you are (once per computer):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"   # the email on your GitHub account
```

✅ **Checkpoint:** `python --version` shows 3.12 or newer, `git --version` works, and you can log in to github.com and vercel.com.

---

## Part 1 — DevOps in one picture

```
  Code ──► Push to GitHub ──► Vercel builds ──► Deploy (preview / production) ──► Monitor (logs)
   ▲                                                                                  │
   └──────────────────────────────── fix & improve ◄─────────────────────────────────┘
```

- **Continuous Integration (CI):** everyone merges small changes into `main` often, through pull requests.
- **Continuous Delivery/Deployment (CD):** every change that lands on a branch is built and deployed automatically. Branches get **preview** URLs; `main` goes to **production**.
- **Infrastructure as configuration:** nothing is set up by hand on a server. The code says what to run, and **environment variables** supply the secrets.

| Tool | Job |
|------|-----|
| Django | The web app: pages, accounts, tasks |
| GitHub | Source of truth. Pushes trigger deployments |
| Neon | Serverless Postgres. Gives the app one secret: `DATABASE_URL` |
| Vercel | Builds, hosts, stores env vars, shows logs. Detects Django automatically |

---

## Part 2 — Run it locally and put it on GitHub

### 2.1 Get the code

Fork or clone the starter repository (your facilitator will share the link), then:

```bash
git clone https://github.com/<your-username>/django-test-iet.git
cd django-test-iet
```

### 2.2 Create a virtual environment

A virtual environment keeps this project's packages separate from everything else on your computer.

```bash
python -m venv venv
```

Activate it. You must do this **every time you open a new terminal**:

| OS / shell | Command |
|------------|---------|
| Windows PowerShell | `venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `venv\Scripts\activate.bat` |
| macOS / Linux / Git Bash | `source venv/bin/activate` |

Your prompt now starts with `(venv)`.

> PowerShell says *"running scripts is disabled on this system"*? Run this once, then try again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### 2.3 Install and run

```bash
cd mysite                       # manage.py lives here
pip install -r requirements.txt
python manage.py migrate        # creates a local SQLite database
python manage.py runserver
```

Open <http://127.0.0.1:8000>. Click **Create account**, sign up, and add a task.

✅ **Checkpoint:** you can sign up and add a task on your local app. Stop the server with `Ctrl+C`.

### 2.4 Check `.gitignore` before your first commit

The repository root contains a `.gitignore` that keeps these files **out** of Git:

| Ignored | Why |
|---------|-----|
| `venv/` | Hundreds of MB, specific to your machine. Others recreate it from `requirements.txt` |
| `.env` | Your secrets |
| `*.sqlite3` | Your local test data |
| `__pycache__/`, `staticfiles/` | Generated files |

Run `git status`. If you see `venv/` or `.env` listed, **stop** and fix `.gitignore` before committing.

### 2.5 Put it on GitHub

If you cloned the starter repo into your own account, you are already connected: skip to 2.6.

If you are starting from your own folder:

1. On github.com click **New repository**, name it (e.g. `django-tasks`), leave **"Add a README" unticked**, and click **Create repository**.
2. In your project folder (the one that contains `mysite/` and `.gitignore`):

```bash
git init
git add .
git status                      # double-check: no venv/, no .env
git commit -m "Django task manager starter"
git branch -M main
git remote add origin https://github.com/<your-username>/django-tasks.git
git push -u origin main
```

### 2.6 The branch → pull request workflow

Never work directly on `main`. For every change:

```bash
git checkout -b feature/my-change     # 1. new branch
# ...edit code...
git add .
git commit -m "Describe the change"   # 2. commit
git push -u origin feature/my-change  # 3. push the branch
```

4. On GitHub, click **Compare & pull request** → **Create pull request**.
5. Review the changes (from Week 2, Vercel adds a **preview URL** to the PR), then **Merge pull request**.
6. Back on your laptop: `git checkout main && git pull`.

✅ **Checkpoint:** your code is visible on github.com, and `venv/` and `.env` are **not** in the repository.

---

## Part 3 — A Neon database from the Vercel dashboard

### Why not keep SQLite?

On Vercel your app runs as **serverless functions**: each request may run on a fresh, short-lived machine. A SQLite file there would not be shared between requests and would vanish. Neon is a real Postgres server that lives outside the app, so every deployment sees the same data. It **scales to zero** when idle, so the first request after a pause can take a second or two while it wakes.

### 3.1 Create the database (Vercel dashboard)

1. Go to <https://vercel.com/dashboard> and open the **Storage** tab.
2. Click **Create Database** and choose **Neon** (Serverless Postgres), then **Continue**.
3. Accept the terms. Vercel creates a Neon account linked to yours.
4. **Region:** choose **Washington, D.C., USA (iad1)**. That is Vercel's default region for running your app, and keeping the database next to the app makes every query faster.
5. **Plan:** Free. **Name:** e.g. `taskdb`. Click **Create**.
6. If Vercel asks which project to connect, skip it for now (or close the dialog). We connect it to a project in Week 2.

### 3.2 Copy the connection string

On the database's page in **Storage**, find the connection details (the **.env.local** / Quickstart section), reveal the secret, and copy the values. You will see several. The two that matter:

| Variable | What it is | Use it for |
|----------|-----------|------------|
| `DATABASE_URL` | **Pooled** connection (host contains `-pooler`) | The running app |
| `DATABASE_URL_UNPOOLED` | **Direct** connection | Running migrations from your laptop |

> 🔐 These strings contain a password. Never paste them into code, a commit, a chat or a screenshot. If one leaks, reset the password: **Open in Neon** → **Roles** → reset password. Vercel's env vars update automatically.

### 3.3 Give Django the connection string

In `mysite/`, copy the example env file:

```bash
# Windows PowerShell
copy .env.example .env
# macOS / Linux / Git Bash
cp .env.example .env
```

Open `mysite/.env` and set `DATABASE_URL`. For running migrations, the **unpooled** string is the safest choice:

```dotenv
DJANGO_DEBUG=True
DATABASE_URL=postgresql://neondb_owner:********@ep-xxxx-xxxx.us-east-1.aws.neon.tech/neondb?sslmode=require
```

### 3.4 How the settings use it

Open `mysite/mysite/settings.py`. The important part:

```python
from dotenv import load_dotenv
import dj_database_url

load_dotenv(BASE_DIR / '.env')          # reads mysite/.env when it exists (local only)

DATABASE_URL = os.environ.get('DATABASE_URL')
DATABASES = {
    'default': dj_database_url.parse(
        DATABASE_URL or f'sqlite:///{BASE_DIR / "db.sqlite3"}',  # no URL → SQLite
        conn_max_age=0,            # serverless: don't hold connections open
        conn_health_checks=True,
    )
}
```

The code is identical on your laptop and on Vercel. **Only the environment changes.** Three packages in `requirements.txt` make this work:

| Package | Job |
|---------|-----|
| `psycopg[binary]` | The Postgres driver |
| `dj-database-url` | Turns the URL into Django's `DATABASES` dict |
| `python-dotenv` | Loads `.env` into environment variables locally |

### 3.5 Create the tables in Neon

```bash
python manage.py migrate
```

You should see `Applying auth.0001_initial... OK` … `Applying tasks.0001_initial... OK`. This time the tables were created **in Neon**, not in SQLite.

Create an admin user. You will use it on the live site too, because it's the same database:

```bash
python manage.py createsuperuser
```

### 3.6 See your tables in the cloud

1. Vercel → **Storage** → `taskdb` → **Open in Neon**.
2. In the Neon console, open **Tables**.
3. You should see `auth_user`, `tasks_task` and the other Django tables. Start the server (`python manage.py runserver`), sign up a new user, refresh the `auth_user` table, and the row is there.

> 💡 Migrations are **always run by you**, from your laptop, against Neon. Vercel builds and serves the app but never changes your database schema. Whenever you add or change a model: `makemigrations` → commit the migration file → `migrate` (against Neon) → push.

✅ **Checkpoint:** `python manage.py migrate` succeeds against Neon and you can see your user in the Neon **Tables** view.

---

## Part 4 — Authentication and environment variables

### 4.1 What the app does

| URL | View | Who can see it |
|-----|------|----------------|
| `/` | `accounts.views.landing_page` | Everyone |
| `/signup/` | `accounts.views.signup_page`: `SignUpForm` (a `UserCreationForm` with email), then `login()` | Everyone |
| `/login/` | Django's built-in `LoginView` with `templates/accounts/login.html` | Everyone |
| `/logout/` | Django's built-in `LogoutView` (**POST only** since Django 5, so it's a form button in `base.html`) | Logged-in users |
| `/tasks/` | `tasks.views.task_list`: list and add tasks | `@login_required` |
| `/tasks/<id>/toggle/`, `/tasks/<id>/delete/` | Mark done, delete | `@login_required`, POST only, **owner only** |
| `/admin/` | Django admin | Superusers |

Read through these files in order: `mysite/urls.py` → `accounts/forms.py` → `accounts/views.py` → `tasks/models.py` → `tasks/views.py` → `templates/base.html`.

### 4.2 The two security ideas to understand

**1. `@login_required` stops anonymous users.** Visit `/tasks/` while logged out: you are redirected to `/login/?next=/tasks/`. The redirect targets come from `settings.py`:

```python
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'task_list'
LOGOUT_REDIRECT_URL = 'landing'
```

**2. Filtering by owner stops logged-in users from touching other people's data.**

```python
task = get_object_or_404(Task, pk=pk, owner=request.user)
```

Without `owner=request.user`, any logged-in user could delete task #7 just by guessing its ID. The test `test_users_cannot_touch_each_others_tasks` in `tasks/tests.py` proves this works.

Every `<form method="post">` also includes `{% csrf_token %}`, which protects against cross-site request forgery.

### 4.3 Secrets belong in environment variables

| Variable | Locally (`mysite/.env`) | On Vercel | Who sets it |
|----------|------------------------|-----------|-------------|
| `DJANGO_SECRET_KEY` | optional: a dev-only fallback is used | **required**: the app refuses to start without it | You |
| `DATABASE_URL` | optional: SQLite is used without it | **required** | The Neon integration, automatically |
| `DJANGO_DEBUG` | defaults to `True` | defaults to `False` | Only set it to debug briefly |
| `DJANGO_ALLOWED_HOSTS` | not needed | only for a custom domain | You |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | not needed | only for a custom domain | You |

Generate a strong secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

How the settings decide where they are running: Vercel sets `VERCEL=1` during builds and at runtime.

```python
ON_VERCEL = os.environ.get('VERCEL') == '1'
DEBUG = os.environ.get('DJANGO_DEBUG', 'False' if ON_VERCEL else 'True') == 'True'
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '.vercel.app'] + env_list('DJANGO_ALLOWED_HOSTS')
CSRF_TRUSTED_ORIGINS = ['https://*.vercel.app'] + env_list('DJANGO_CSRF_TRUSTED_ORIGINS')
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')   # Vercel terminates HTTPS
```

> If a secret ever gets committed, **deleting the file is not enough**: it stays in Git history. Rotate it: generate a new `DJANGO_SECRET_KEY`, or reset the Neon password.

### 4.4 Run the tests

```bash
python manage.py test
```

All 8 tests should pass. They cover the landing, login and signup pages, the signup and login/logout flows, the login redirect, the task create/toggle/delete actions, and task isolation between users.

✅ **Checkpoint:** you can sign up, log out, log in, and add, complete and delete tasks locally against Neon, and `python manage.py test` passes.

---

## Week 1 take-home task

Before **Friday 4 December**:

1. Get the task manager fully working **against Neon** (Part 3 + Part 4 checkpoints).
2. Push it to **your own GitHub repository** using a branch and a pull request (Part 2.6).
3. Optional head start for the lab challenge: sketch which feature you'll add (Part 6).

Stuck? Post in the workshop help channel. Chapter members are on it all week.

---

## Part 5 — Deploy on Vercel (Week 2)

Since April 2026 Vercel supports Django with **zero configuration**. It finds `manage.py`, reads `WSGI_APPLICATION` from your settings, installs `requirements.txt`, and runs `collectstatic` (because `STATIC_ROOT` is set) so CSS for pages like `/admin/` is served from Vercel's CDN. You do **not** need a `vercel.json`, an `api/` folder or WhiteNoise.

### 5.1 Import the project

1. <https://vercel.com/dashboard> → **Add New…** → **Project**.
2. Under **Import Git Repository**, find your repo and click **Import**.
   *Not listed?* Click **Adjust GitHub App Permissions** and give Vercel access to that repository.
3. **Root Directory** → **Edit** → select **`mysite`** → **Continue**. This is the folder that contains `manage.py`.
   ⚠️ This is the step people miss. If you skip it, Django is not detected.
4. **Framework Preset** should now show **Django**.
5. Expand **Environment Variables** and add:

   | Key | Value |
   |-----|-------|
   | `DJANGO_SECRET_KEY` | a freshly generated key (see Part 4.3), **not** the one in your local `.env` |

6. Click **Deploy**.

### 5.2 The first build fails, and that's the lesson

The build stops with a red error. Click into the deployment and open **Build Logs**. Near the bottom:

```
django.core.exceptions.ImproperlyConfigured: DATABASE_URL is not set. Connect a Neon database
in Vercel -> Storage (or add DATABASE_URL under Settings -> Environment Variables), then redeploy.
```

Our settings refuse to run on Vercel without a database, because silently falling back to SQLite would lose data. The log tells us exactly what to do. **Reading the logs is the most important DevOps habit.**

### 5.3 Connect Neon to the project (Vercel dashboard)

1. Go to the **Storage** tab → click `taskdb`.
2. Click **Connect Project** (or open **Projects** → **Connect Project**).
3. Choose your project. Tick **Production**, **Preview** and **Development**. Click **Connect**.
4. Check it worked: **your project** → **Settings** → **Environment Variables**. You should now see `DATABASE_URL`, `DATABASE_URL_UNPOOLED` and several `PG*` / `POSTGRES_*` variables.

### 5.4 Redeploy

Environment variables only apply to **new** deployments.

**Deployments** tab → the failed deployment → **⋯** → **Redeploy** → **Redeploy**.

When the build turns green, click **Visit** (or the domain under **Domains**).

### 5.5 Test production

1. Open `https://<your-project>.vercel.app`.
2. **Sign up**, add a task, tick it, delete one.
3. Open `/admin/` and log in with the superuser you created in Part 3.5. Same database, same user.
4. In the Neon console, refresh **Tables** → `tasks_task`: your production tasks are there.

✅ **Checkpoint:** your app works on a public URL, and the data you create there shows up in Neon.

### 5.6 Continuous deployment: previews and production

```bash
git checkout -b feature/new-headline
# edit mysite/templates/accounts/landing.html — change the <h1>
git commit -am "New landing headline"
git push -u origin feature/new-headline
```

1. Open a pull request on GitHub. Within a minute the **Vercel bot comments** with a **Preview** URL: a full copy of the site built from your branch.
2. Check the preview. Happy? **Merge** the PR.
3. Vercel builds `main` and updates production automatically. Watch it in **Deployments**.
4. Broke production? In **Deployments**, choose an earlier production deployment → **⋯** → **Instant Rollback**.

> ⚠️ By default **preview deployments use the same Neon database as production**. That's fine for this workshop, but never run a destructive migration (dropping a column or table) from a branch.

### 5.7 Monitoring and logs

| Where | Shows | Use it when |
|-------|-------|-------------|
| Deployment → **Build Logs** | Installing packages, `collectstatic`, settings errors | The build is red |
| Project → **Logs** | Every request at runtime, with status codes and Python tracebacks | A page shows **500 Server Error** |
| Project → **Observability** (where available) | Traffic and errors over time | Spotting trends |

`DEBUG` is off in production, so users see a plain "Server Error (500)". The **traceback is in Logs**: filter by status `500`. Avoid setting `DJANGO_DEBUG=True` on production; it exposes your settings and code to anyone who triggers an error.

### 5.8 Optional: a custom domain

Project → **Settings** → **Domains** → add your domain and follow the DNS instructions. Then add two environment variables and redeploy:

| Key | Value |
|-----|-------|
| `DJANGO_ALLOWED_HOSTS` | `tasks.example.com` |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://tasks.example.com` |

---

## Part 6 — Lab challenge

**Deploy your task manager and add one feature of your own** (40 minutes, individually or in pairs).

Ideas:

- **Due dates**: a `DateField(null=True, blank=True)`, with overdue tasks highlighted
- **Categories or tags**, with a filter
- **Search**: `?q=` filtering with `title__icontains`
- Your own idea

The workflow for any model change:

```bash
git checkout -b feature/due-dates
# 1. edit tasks/models.py, tasks/forms.py, the template
python manage.py makemigrations       # 2. creates tasks/migrations/000X_….py
python manage.py migrate              # 3. applies it to Neon (DATABASE_URL in your .env)
python manage.py test                 # 4. still green?
git add . && git commit -m "Add due dates to tasks"
git push -u origin feature/due-dates  # 5. preview URL → check → merge → production
```

> Most common blocker: forgetting step 3. The new code reaches production but the column doesn't exist in Neon, and you get a 500 error with `column … does not exist` in **Logs**.

**Judging criteria**

1. A working public URL
2. A clean Git history (branches, pull requests, meaningful commit messages)
3. Correct use of environment variables (no secrets in the repo)
4. Quality of the added feature

Submit your **public URL** and **GitHub repo link** through the challenge form. Prizes: KES 1,500 / 1,000 / 500.

---

## Troubleshooting

### Local setup

| Symptom | Cause | Fix |
|---------|-------|-----|
| `python` opens the Microsoft Store, or isn't found | Python not installed or not on PATH | Reinstall from python.org with **"Add python.exe to PATH"** ticked; reopen the terminal |
| `pip install` fails on `psycopg-binary` ("ResolutionImpossible") | A non-standard Python (Inkscape, MSYS2, mingw) or one older than 3.12 | Install Python 3.12+ from python.org, delete `venv/`, recreate it |
| *"running scripts is disabled on this system"* | PowerShell execution policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| `No module named 'django'` / `'dj_database_url'` | venv not activated, or packages not installed | Activate the venv, then `pip install -r requirements.txt` |
| `can't open file 'manage.py'` | Wrong folder | `cd mysite` |
| `connection … failed` / timeout to Neon | Wrong or incomplete `DATABASE_URL`, or the network blocks port 5432 | Re-copy the string (it must end with `?sslmode=require`). On a restrictive network, try a phone hotspot |
| `password authentication failed` | Password was reset, or copied with `****` | Copy the string again with the secret revealed |

### On Vercel

| Symptom | Cause | Fix |
|---------|-------|-----|
| Build log: `DJANGO_SECRET_KEY is not set` | Env var missing (or added only for some environments) | Settings → Environment Variables → add it for Production and Preview → Redeploy |
| Build log: `DATABASE_URL is not set` | Neon not connected to this project | Storage → database → Connect Project (Part 5.3) → Redeploy |
| Framework shows "Other", or every URL is 404 | **Root Directory** isn't `mysite` | Settings → Build and Deployment → Root Directory → `mysite` → Redeploy |
| Build log: Django requires a newer Python | Old Python selected | `mysite/.python-version` asks for 3.12. Make sure it is committed |
| 500 error. Logs: `relation "auth_user" does not exist` | Migrations never ran against Neon | Locally, with Neon's URL in `.env`: `python manage.py migrate` |
| 500 error. Logs: `column … does not exist` | New model field not migrated | `python manage.py migrate` against Neon |
| **400 Bad Request** | Visiting from a host not in `ALLOWED_HOSTS` (custom domain) | Add `DJANGO_ALLOWED_HOSTS`, redeploy |
| **403 CSRF verification failed** on login/sign-up | Custom domain not trusted | Add `DJANGO_CSRF_TRUSTED_ORIGINS=https://your.domain`, redeploy |
| `/admin/` has no styling | `collectstatic` didn't run | Check `STATIC_ROOT` is set in settings and the Build Logs mention collecting static files |
| Changed an env var, nothing changed | Env vars apply only to new deployments | Deployments → ⋯ → Redeploy |
| First request is slow, then fast | Neon's free tier suspends when idle and wakes on the first query | Expected behaviour |
| Repo not listed when importing | Vercel's GitHub App lacks access | Import screen → Adjust GitHub App Permissions |

---

## Appendix A — Building this project from scratch

The starter repo already contains all of this. These are the commands that produced it, so you can rebuild it yourself.

```bash
mkdir django-tasks && cd django-tasks
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install Django "psycopg[binary]" dj-database-url python-dotenv
django-admin startproject mysite
cd mysite
python manage.py startapp accounts
python manage.py startapp tasks
pip freeze > requirements.txt     # then trim it to the four direct dependencies
```

Then:

1. Add `'accounts'` and `'tasks'` to `INSTALLED_APPS`, and set `TEMPLATES['DIRS'] = [BASE_DIR / 'templates']`.
2. Replace the hard-coded `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` and `DATABASES` with the environment-driven versions in `mysite/settings.py`. Add `STATIC_ROOT`, `LOGIN_URL`, `LOGIN_REDIRECT_URL` and `LOGOUT_REDIRECT_URL`.
3. Write `tasks/models.py`, then `python manage.py makemigrations tasks`.
4. Write the forms, views, URLs and templates (see the repo).
5. Add `.gitignore`, `.env.example` and `.python-version` (`3.12`).
6. `python manage.py migrate`, then `python manage.py test`.

## Appendix B — Using the Vercel CLI instead

The dashboard is enough for this workshop. If you prefer the terminal (requires Node.js):

```bash
npm i -g vercel
cd mysite
vercel link                 # link this folder to your Vercel project
vercel env pull .env        # download DATABASE_URL etc. into mysite/.env
python manage.py migrate    # migrate Neon using the pulled variables
vercel                      # deploy a preview
vercel --prod               # deploy to production
```

> `vercel env pull` writes real secrets into `.env`. It's git-ignored, so keep it that way.
