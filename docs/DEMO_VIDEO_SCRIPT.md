# Demo video: recording script

**Goal:** a 20–25 minute screen recording that shows the whole project end to end, from an empty Vercel dashboard to a live Django task manager on Neon with automatic deploys. It doubles as the catch-up resource for anyone who misses a session.

**Format:** 1080p screen capture plus voice-over, chaptered so it can be split into short clips per session.

---

## Before you record

### Tools

- **OBS Studio** (free, <https://obsproject.com>). Use a Display Capture or Window Capture source, record at 1920×1080, 30 fps, MKV, then **File → Remux to MP4**.
  Alternatives: Windows **Clipchamp** screen recorder, or **Win + Alt + R** (Xbox Game Bar, records a single window).
- A headset or USB mic. Record in a quiet room and do a 10-second test first.

### Screen setup

- [ ] Browser zoom **125%**, VS Code zoom **+2** (`Ctrl + =`), terminal font **18pt+**.
- [ ] Close email, chat and notification popups (Windows: **Focus assist / Do not disturb** on).
- [ ] Use a separate browser profile with **no saved passwords and no other bookmarks**.
- [ ] Hide the bookmarks bar.
- [ ] Have the repository already pushed to GitHub, with a **fresh clone** in a short path like `C:\demo\django-tasks`.
- [ ] The facilitator's machine has **Python 3.12+ from python.org** (`python -c "import sysconfig; print(sysconfig.get_platform())"` must say `win-amd64`, not `mingw…`).

### Secrets safety (important)

- [ ] Use a **throwaway** Neon database (`demo-taskdb`) and a throwaway Vercel project for the recording.
- [ ] Never show the full `DATABASE_URL` or secret key on screen. Click "reveal" only off-camera, or **blur it in editing**.
- [ ] **After recording:** reset the Neon role password (Neon console → Roles) and delete the demo project, or regenerate the `DJANGO_SECRET_KEY`.

### Dry run

Do one full run-through without recording (that's the proposal's "full dry run of the deployment"). Note anywhere the dashboard labels differ from this script and update it.

---

## Shot list

Timings are targets. **Bold text in quotes** is suggested narration: read it naturally, not word for word.

### Chapter 0 — Intro (0:00–1:00)

| On screen | Action / narration |
|-----------|--------------------|
| Slide 1 (cover) | **"In this video we take a Django app from a laptop to a live URL, with a Neon Postgres database, deployed on Vercel. Everything is free."** |
| The finished live site | Sign up, add two tasks, tick one. **"This is what we'll build: accounts, tasks stored in the cloud, and every git push deploys automatically."** |
| Slide 4 (DevOps loop) | **"Code, push, build, deploy, monitor. By the end, the only manual step is git push."** |

### Chapter 1 — Run it locally (1:00–4:00)

| On screen | Action / narration |
|-----------|--------------------|
| Terminal | `git clone …` then `cd django-tasks` |
| Terminal | `python --version` → **"Django 6 needs 3.12 or newer, from python.org."** |
| Terminal | `python -m venv venv` → `venv\Scripts\activate` → point at the `(venv)` prompt |
| Terminal | `cd mysite` → `pip install -r requirements.txt` (cut the waiting in editing) |
| Terminal | `python manage.py migrate` → `python manage.py runserver` |
| Browser `127.0.0.1:8000` | Sign up, add a task. **"Right now this uses a local SQLite file. That won't work on a serverless host, so next we get a real database."** |
| VS Code | Show `.gitignore`: **"venv, .env and the SQLite file never go to GitHub."** |

### Chapter 2 — GitHub workflow (4:00–6:30)

| On screen | Action / narration |
|-----------|--------------------|
| Terminal | `git checkout -b feature/readme-tweak`, edit one line in README, `git commit -am "…"`, `git push -u origin feature/readme-tweak` |
| GitHub | **Compare & pull request** → **Create** → **Merge**. **"Branch, pull request, merge. Next week every pull request also gets a preview deployment."** |
| Terminal | `git checkout main` → `git pull` |

### Chapter 3 — Neon from the Vercel dashboard (6:30–11:00)

| On screen | Action / narration |
|-----------|--------------------|
| vercel.com/dashboard | Click **Storage** → **Create Database** → **Neon** → **Continue** |
| Region dialog | Pick **Washington, D.C. (iad1)**. **"Same region as Vercel's functions, so queries are fast."** |
| Plan / name | Free, `demo-taskdb` → **Create** |
| Database page | Show the connection-details section. **"Two strings: pooled DATABASE_URL for the app, and unpooled for migrations. These contain a password, so treat them like one."** *(Reveal off-camera / blur.)* |
| VS Code | `copy .env.example .env`, paste `DATABASE_URL=…` (blurred) |
| VS Code | Open `settings.py`, highlight `load_dotenv` and `dj_database_url.parse`. **"Same code everywhere. No URL means SQLite, a URL means Neon."** |
| Terminal | `python manage.py migrate`. **"These tables are being created in the cloud now."** |
| Terminal | `python manage.py createsuperuser` |
| Vercel → Storage → **Open in Neon** → **Tables** | Show `auth_user`, `tasks_task`. Sign up a user locally, refresh `auth_user`, and the row appears. |

### Chapter 4 — Authentication and secrets (11:00–14:30)

| On screen | Action / narration |
|-----------|--------------------|
| VS Code `mysite/urls.py` | **"Login and logout are Django's built-in views. Sign-up is a ten-line view."** |
| VS Code `tasks/views.py` | Highlight `@login_required` and `owner=request.user`. **"The first line keeps strangers out. The second stops logged-in users from touching each other's tasks by guessing an ID."** |
| Browser | Log out, visit `/tasks/` → redirected to login. Log in → back to tasks. |
| VS Code `settings.py` | Highlight the `DJANGO_SECRET_KEY` block and `ON_VERCEL`. **"On Vercel the app refuses to start without a real secret key. A loud failure beats a silently insecure site."** |
| Terminal | Generate a key with the one-liner (blur the output). |
| Terminal | `python manage.py test` → 8 tests OK |

### Chapter 5 — Deploy on Vercel (14:30–20:30)

| On screen | Action / narration |
|-----------|--------------------|
| Vercel dashboard | **Add New…** → **Project** → **Import** the repo |
| Configure screen | **Root Directory → Edit → `mysite`**. Pause on it: **"This is the step everyone misses. It's the folder with manage.py."** |
| Configure screen | Framework Preset shows **Django**. **"No vercel.json, no api folder: Vercel detects Django on its own."** |
| Environment Variables | Add `DJANGO_SECRET_KEY` (value blurred) → **Deploy** |
| Build fails | Open **Build Logs**, scroll to the red `DATABASE_URL is not set` line, and zoom in. **"We expected this. The log tells us exactly what's wrong. Reading logs is the core DevOps skill."** |
| Storage → demo-taskdb | **Connect Project** → choose the project → tick Production, Preview, Development → **Connect** |
| Project → Settings → Environment Variables | Show `DATABASE_URL` now present (values hidden) |
| Deployments | **⋯** → **Redeploy** → wait for green (cut the wait) |
| Live URL | Sign up, add a task. Open `/admin/` and log in with the superuser from Chapter 3. **"Same database, so the same admin user."** |
| Neon Tables | Refresh `tasks_task`: the production task is there. |

### Chapter 6 — Push to deploy (20:30–23:30)

| On screen | Action / narration |
|-----------|--------------------|
| VS Code | New branch `feature/new-headline`, change the `<h1>` in `landing.html`, commit, push |
| GitHub PR | Open the PR. Wait for the **Vercel bot comment** and click the **Preview** link. **"A full copy of the site, built from this branch only."** |
| GitHub | **Merge** |
| Vercel → Deployments | Production build starts automatically → green |
| Live URL | Refresh: the new headline is live. **"That's the whole loop: code, push, build, deploy."** |
| Vercel → Logs | Show request logs. **"When something breaks at runtime, the traceback is here."** |

### Chapter 7 — Wrap-up (23:30–24:30)

| On screen | Action / narration |
|-----------|--------------------|
| Slide 22 (lab challenge) | **"Your turn: deploy yours and add one feature: due dates, categories or search."** |
| Repo README | **"Every step is written up in docs/TUTORIAL.md. See you in the lab."** |

---

## Editing checklist

- [ ] Blur every secret: connection strings, the secret key, the `.env` file contents, and email addresses you don't want public.
- [ ] Cut `pip install` and build waits down to 2–3 seconds (or speed them up 8×).
- [ ] Add chapter markers matching the chapters above (YouTube: timestamps in the description).
- [ ] Add captions (YouTube auto-captions, then correct "Neon", "Vercel", "Django", "psycopg").
- [ ] Export 1080p MP4. Upload unlisted first and watch it once at 1.5× for leaks.
- [ ] **Rotate the demo secrets** (see "Secrets safety" above).

## Suggested YouTube description

```
DevOps for Modern Web Applications — IET On Campus Chapter, Strathmore University

Build and deploy a Django app with a Neon Postgres database on Vercel.

0:00 Intro
1:00 Run it locally
4:00 GitHub workflow
6:30 Neon database from the Vercel dashboard
11:00 Authentication & secrets
14:30 Deploy on Vercel (and read the logs)
20:30 Push to deploy: previews and production
23:30 Lab challenge

Code and written tutorial: <repo link>
```
