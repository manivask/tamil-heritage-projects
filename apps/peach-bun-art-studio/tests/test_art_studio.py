"""Phase 0 tests for Peach Bun Art Studio."""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from app import app  # noqa: E402
from skills import (  # noqa: E402
    DedupeGuard,
    build_caption_v2_parent,
    build_coloring_page,
    build_four_step_panel,
    check_copyright_guard,
    get_seasonal_calendar,
    run_line_art_qa,
)


def test_panel_dimensions_and_metadata(tmp_path: Path) -> None:
    out = build_four_step_panel("Test Peach Bun", "Peach Bun", tmp_path / "panel.png")
    with Image.open(out) as img:
        assert img.size == (1080, 1350)
        assert "AI-Disclosure" in img.info
        assert "@PeachBunKids" in img.info["Author"]


def test_coloring_page_a4_and_letter_pdfs(tmp_path: Path) -> None:
    res = build_coloring_page(
        "Kutti Test",
        "3-4",
        tmp_path / "c.png",
        tmp_path / "c_a4.pdf",
        tmp_path / "c_letter.pdf",
    )
    assert res["a4_pdf"].exists() and res["a4_pdf"].stat().st_size > 1000
    assert res["letter_pdf"].exists() and res["letter_pdf"].stat().st_size > 1000


def test_qa_hard_fail_cases(tmp_path: Path) -> None:
    panel = build_four_step_panel("QA Pass", "Kutti", tmp_path / "ok.png")
    assert run_line_art_qa(panel, age_band="5-6").passed is True

    # Hard-fail: open shapes
    r1 = run_line_art_qa(panel, age_band="5-6", closed_shapes=False)
    assert r1.passed is False and "closed_shapes_failed" in r1.reasons

    # Hard-fail: thin line weight
    r2 = run_line_art_qa(panel, age_band="3-4", line_weight_px=2)
    assert r2.passed is False and any("line_weight_too_thin" in x for x in r2.reasons)

    # Hard-fail: anatomy
    r3 = run_line_art_qa(panel, age_band="5-6", anatomy_ok=False)
    assert r3.passed is False and "anatomy_check_failed" in r3.reasons

    # Hard-fail: low contrast blank gray image
    low = tmp_path / "low.png"
    Image.new("RGB", (1080, 1350), (200, 200, 200)).save(low)
    r4 = run_line_art_qa(low, age_band="5-6")
    assert r4.passed is False


def test_caption_v2_parent_rules() -> None:
    cap = build_caption_v2_parent("Draw Kutti", "3-4", "Fine motor")
    assert cap["hashtag_count"] == 5
    assert cap["cta_count"] == 1
    assert cap["has_download_placeholder"] is True


def test_dedupe_repeat_guard(tmp_path: Path) -> None:
    guard = DedupeGuard(tmp_path / "dedupe.json")
    ok1, sig1 = guard.check_and_record("4-step-draw", "Peach Bun", "5-6", "en")
    ok2, sig2 = guard.check_and_record("4-step-draw", "Peach Bun", "5-6", "en")
    assert ok1 is True
    assert ok2 is False
    assert sig1 == sig2


def test_seasonal_expiry_flag() -> None:
    cal = get_seasonal_calendar(reference_date=date(2026, 5, 1))
    pongal = next(x for x in cal if x["id"] == "pongal-kutti")
    diwali = next(x for x in cal if x["id"] == "diwali-diya")
    assert pongal["expired"] is True
    assert diwali["expired"] is False


def test_copyright_guard_blocklist() -> None:
    ok_orig, hits_orig = check_copyright_guard("Kutti Elephant & Peach Bun")
    ok_bad, hits_bad = check_copyright_guard("Draw Pikachu and Mickey Mouse")
    assert ok_orig is True and hits_orig == []
    assert ok_bad is False and "pikachu" in hits_bad and "mickey" in hits_bad


def test_api_endpoints() -> None:
    client = TestClient(app)
    assert client.get("/api/health").status_code == 200
    assert client.get("/api/calendar").status_code == 200
    assert client.get("/api/samples").json()["count"] == 7
    assert client.get("/api/shadow-preview").json()["publish_enabled"] is False
    assert client.get("/api/metrics").json()["shadow_only"] is True
