"""Peach Bun Art Studio Agent (Phase 0 Shadow) — FastAPI App on Port 5073."""

from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from skills import (
    AI_DISCLOSURE,
    BRAND_HANDLE,
    DedupeGuard,
    build_caption_v2_parent,
    check_copyright_guard,
    get_seasonal_calendar,
)

PORT = int(os.getenv("PORT", "5073"))
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "data")))
SAMPLES_DIR = BASE_DIR / "samples"

DATA_DIR.mkdir(parents=True, exist_ok=True)
QUEUE_FILE = DATA_DIR / "queue.json"
METRICS_FILE = DATA_DIR / "metrics.json"
DEDUPE_FILE = DATA_DIR / "dedupe_log.json"

if not QUEUE_FILE.exists():
    QUEUE_FILE.write_text("[]", encoding="utf-8")
if not METRICS_FILE.exists():
    METRICS_FILE.write_text(
        json.dumps({"saves": 0, "shares": 0, "downloads": 0, "shadow_only": True}, indent=2),
        encoding="utf-8",
    )

dedupe_guard = DedupeGuard(DEDUPE_FILE)
app = FastAPI(title="Peach Bun Art Studio", version="0.1.0-shadow")


class QueueItemIn(BaseModel):
    title: str
    category: str
    subject: str
    age_band: str = "5-6"
    language: str = "en"
    skill_focus: str = "Fine motor & creativity"


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "service": "peach-bun-art-studio",
        "port": PORT,
        "mode": "shadow",
        "brand": BRAND_HANDLE,
        "ai_disclosure": AI_DISCLOSURE,
    }


@app.get("/api/calendar")
def calendar() -> dict[str, Any]:
    return {"items": get_seasonal_calendar()}


@app.get("/api/queue")
def get_queue() -> dict[str, Any]:
    items = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))
    return {"count": len(items), "items": items}


@app.post("/api/queue")
def add_to_queue(item: QueueItemIn) -> dict[str, Any]:
    allowed, hits = check_copyright_guard(f"{item.title} {item.subject}")
    if not allowed:
        raise HTTPException(status_code=400, detail=f"Blocked by copyright-guard: {hits}")

    ok, sig = dedupe_guard.check_and_record(item.category, item.subject, item.age_band, item.language)
    if not ok:
        raise HTTPException(status_code=409, detail=f"Blocked by dedupe-repeat-guard: {sig}")

    caption = build_caption_v2_parent(item.title, item.age_band, item.skill_focus)
    entry = {
        **item.model_dump(),
        "signature": sig,
        "caption": caption,
        "status": "shadow_queued",
        "created_at": datetime.utcnow().isoformat(),
    }
    items = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))
    items.append(entry)
    QUEUE_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")
    return entry


@app.get("/api/samples")
def samples() -> dict[str, Any]:
    manifest = SAMPLES_DIR / "manifest.json"
    if manifest.exists():
        return json.loads(manifest.read_text(encoding="utf-8"))
    return {"count": 0, "samples": []}


@app.get("/api/shadow-preview")
def shadow_preview() -> dict[str, Any]:
    data = samples()
    return {"mode": "shadow_dry_run", "publish_enabled": False, "samples": data.get("samples", [])}


@app.get("/api/dedupe-log")
def dedupe_log() -> dict[str, Any]:
    entries = dedupe_guard.load()
    return {"count": len(entries), "entries": entries}


@app.get("/api/metrics")
def metrics() -> dict[str, Any]:
    return json.loads(METRICS_FILE.read_text(encoding="utf-8"))


@app.get("/", response_class=HTMLResponse)
def dashboard() -> str:
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Peach Bun Art Studio (Shadow)</title>
<style>body{{font-family:system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem;background:#fffaf5;color:#2b2118}}
.badge{{background:#ffe8d6;padding:4px 10px;border-radius:12px;font-size:0.85rem}}</style></head>
<body>
<h1>🎨 Peach Bun Art Studio <span class="badge">Phase 0 Shadow • Port {PORT}</span></h1>
<p>Sub-brand of <strong>{BRAND_HANDLE}</strong> — Parents &amp; Teachers Printable Art (Ages 3–8). Dry-run only; no publishing.</p>
<ul>
<li><a href="/api/health">/api/health</a></li>
<li><a href="/api/calendar">/api/calendar</a></li>
<li><a href="/api/samples">/api/samples</a></li>
<li><a href="/api/shadow-preview">/api/shadow-preview</a></li>
<li><a href="/api/queue">/api/queue</a></li>
<li><a href="/api/dedupe-log">/api/dedupe-log</a></li>
<li><a href="/api/metrics">/api/metrics</a></li>
</ul></body></html>"""


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=PORT)
