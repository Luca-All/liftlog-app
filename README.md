# LiftLog

A modern, offline-ready workout tracker for logging sets, reps, weights, and RIR. Track strength progress, manage machine and free-weight workouts, and monitor training volume in a clean, mobile-first interface.

## Features

- Bring your own training plan: import a `liftlog-plan.json` file, which is stored only on your device
- Includes a Claude skill that creates an evidence-based plan with you and exports it for LiftLog
- Highlights the workout that is next in your rotation and prefills your last weights
- Log weight, repetitions, and reps in reserve (RIR) for every set
- Check off exercises and use the built-in rest timer
- Review workout history, training volume, and progress charts
- Import and export local JSON backups
- Installable iPhone Progressive Web App (PWA)
- Offline app shell after the first successful online load

## Privacy

LiftLog is a static website. It ships without a training plan: your plan, workout history and active workout drafts are stored in the browser's local storage on your device. The app makes no network requests besides loading its own files. No account, backend, analytics, or cloud sync is used. GitHub Pages only serves the app files; it does not receive workout log entries.

Use the JSON backup feature in the History tab regularly. Backups include your plan. Safari's regular browser context and an installed Home Screen web app may have separate local storage. Deleting the web app or clearing Safari website data may remove local entries.

## Deploy with GitHub Pages

This repository includes a GitHub Actions workflow at `.github/workflows/pages.yml`.

1. In GitHub, open **Settings → Pages**.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Make the repository public if you are using GitHub Free. GitHub Pages sites are publicly accessible.
4. Push to `main` or run the **Deploy to GitHub Pages** workflow manually from the Actions tab.
5. The published URL will be `https://luca-all.github.io/liftlog-app/`.

## Install on iPhone

1. Open the published HTTPS URL in Safari.
2. Tap **Share → Add to Home Screen**.
3. Enable **Open as Web App**, if shown, then tap **Add**.
4. Launch LiftLog from its Home Screen icon.
5. Open it once while online so the offline app shell can be cached.
6. Tap **Datei importieren** and choose your `liftlog-plan.json` or a LiftLog backup.

## Local development

Serve this directory over localhost (rather than opening `index.html` as a file) to test the service worker and installability.

## Create a training plan with Claude

The folder [`skills/liftlog-trainingsplan`](skills/liftlog-trainingsplan) contains a Claude skill that builds an evidence-based training plan with you and exports it as `liftlog-plan.json`:

1. **Safety check** based on the PAR-Q+ (with a referral to a doctor or physiotherapist if needed).
2. **Interview** about your goal, experience, time budget, equipment, endurance training and preferences.
3. **Plan design** using current meta-analyses on weekly volume, frequency, load, proximity to failure (RIR), rest intervals and concurrent training (sources listed in the skill).
4. **Review** of the draft as a table until you are happy with it.
5. **Export** as `liftlog-plan.json`, checked with `scripts/validate_plan.py`.

How to use it:

- **Claude (app or web):** Zip the `liftlog-trainingsplan` folder and add it as a custom skill in your Claude settings. Then ask, for example: *„Erstelle mir einen Trainingsplan für LiftLog.“*
- **Claude Code:** Copy the folder to `~/.claude/skills/` (or `.claude/skills/` in a project) and ask the same.
- **Existing plan:** Attach your current `liftlog-plan.json` and ask for changes. The skill keeps existing IDs so LiftLog still matches your history and last weights.

Import the result in LiftLog via **Datei importieren** (or **Regeln → Plan ersetzen**).

The skill does not replace medical, physiotherapy or nutrition advice.

## Plan file format

The full format is documented in [`skills/liftlog-trainingsplan/plan-format.md`](skills/liftlog-trainingsplan/plan-format.md), with a generic example in [`beispiel-plan.json`](skills/liftlog-trainingsplan/beispiel-plan.json). In short: `liftlogPlan`, `name`, `description`, `workouts` (in rotation order; each with `id`, `name`, `short`, `duration`, `sets`, `description` and `exercises`), optional `schedules`, `keyRule`, `rules` and `durationNote`.

Validate a plan file with:

```sh
python3 skills/liftlog-trainingsplan/scripts/validate_plan.py liftlog-plan.json
```

Keep your own plan file out of this repository. `.gitignore` excludes `liftlog-plan*.json` and `liftlog-backup*.json`.
