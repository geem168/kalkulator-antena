<!-- .github/copilot-instructions.md - Guidance for AI coding agents working on this repo -->

# Quick Orientation

This is a small Flask app that provides a microstrip patch antenna calculator with a single-page UI and a JSON API.

- Entry point: `app.py` (Flask app and routes).
- Lightweight API shim: `api/index.py` (inserts project root into sys.path and imports `app`).
- Templates: `templates/index.html` and `templates/landing.html` (UI, client-side fetch logic).
- Static assets: `static/css/style.css` and images under `static/img/gambar cst/<freq_dir>/`.

# Architecture & Key Flows

- Routes defined in `app.py`:
  - `/` -> landing page (GET) renders `templates/landing.html`.
  - `/calculator` -> main UI (GET/POST) renders `templates/index.html` and shows results.
  - `/api/calculator` -> JSON POST endpoint used by client-side JS to fetch results.

- Calculation logic lives in `calc()` inside `app.py` — keep changes centralized there.
- Images for each frequency are selected via `CST_FREQ_DIR` and `cst_image_relpath()`.

# Developer Workflows (explicit)

- Run locally: `python app.py` (starts Flask with `debug=True`).
- The `api/index.py` file can be used by some hosts to import the app object (it adjusts `sys.path`).
- No test suite detected — changes should be validated manually by running and exercising the UI and the `/api/calculator` POST.

# Project-specific conventions and expectations

- Form field names are fixed: `freq`, `er`, `h`, and `wo`. The API expects these names in `multipart/form-data`.
- `FREQ_OPTIONS_GHZ` is the canonical allowed frequency set — validate against it rather than hardcoding values elsewhere.
- JSON responses from `/api/calculator` follow this shape on success: `{"ok": true, "hasil": {...}, "imgs": {...}}`.
- Client-side code (in `templates/index.html`) uses `fetch()` with `FormData` and expects `data.ok`, `data.hasil`, and `data.imgs`.

# When editing or extending

- If you change the API response shape, update both `app.py` and the client JS in `templates/index.html`.
- Keep `cst_image_relpath()` and `CST_FREQ_DIR` in sync with the static image directories under `static/img/gambar cst/`.
- For new routes, follow the existing pattern: return templates for UI routes and JSON for API routes.

# Files to inspect when debugging

- `app.py` — main logic, calc(), route handlers.
- `api/index.py` — server import shim.
- `templates/index.html` — client-side JS, form names, and DOM ids used by scripts.
- `static/img/gambar cst/` — frequency-specific images referenced by `cst_image_relpath()`.

# Minimal examples (copy-paste friendly)

- Call API from tests or curl:
  - `curl -X POST -F "freq=2.4" -F "er=4.4" -F "h=1.6" -F "wo=3.0" http://localhost:5000/api/calculator`

- Add a server route that returns JSON (follow existing style):
  - modify `app.py`, add `@app.route('/api/new', methods=['GET'])` and return `jsonify({...})`.

# What NOT to change without review

- The names of form fields and the keys in JSON responses (front-end depends on them).
- `CST_FREQ_DIR` mapping and the layout of `static/img/gambar cst/*` unless you update both.

---
If any part of this summary is unclear or you want more specific examples (tests, CI guidance, or deployment notes), tell me which area to expand.
