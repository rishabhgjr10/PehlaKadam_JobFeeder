- **What broke:**
  1. `normalize_city` looked up `CITY_ALIASES` without lowercasing the input, missing `"Bangalore"` and `"PUNE"`.
  2. `min_years` returned `nums[-1]` (max years) instead of the minimum, dropping `"0-2 yrs"` and `"1-3 years"` fresher posts.
  3. `dedupe` compared raw `company`, `title`, and `city` with case sensitivity, keeping duplicate posts across cases/aliases.
- **What changed:**
  - Fixed case-insensitive alias lookup, minimum-year extraction, and normalized deduplication in `jobfeed/feed.py`.
  - Added `search(jobs, city=None, role_contains=None, fresher_only=True)` (sorted newest first) and `GET /jobs` in `app.py` (FastAPI).
  - Built a mobile-first `index.html` with city filter chips and search box reading `data/jobs.json`.
- **What was thrown away:**
  - Kept zero-build vanilla HTML/CSS/JS for the frontend instead of adding a bundler or React/Vite setup.
