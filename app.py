from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

app = FastAPI(title="Pehla Kadam Job Feed API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"


@app.get("/")
def root():
    index_file = BASE_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"status": "ok", "endpoint": "/jobs"}


@app.get("/data/jobs.json")
def raw_jobs():
    return FileResponse(DATA_PATH, media_type="application/json")


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None, description="Filter by city name or alias"),
    q: Optional[str] = Query(default=None, description="Case-insensitive substring match on role title"),
    fresher_only: bool = Query(default=True, description="Only return fresher roles (0-1 years)"),
):
    jobs = load(DATA_PATH)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
