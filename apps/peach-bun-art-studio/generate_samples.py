"""Generate Phase 0 shadow sample pack (7 samples) with QA evidence and caption drafts."""

from __future__ import annotations

import json
from pathlib import Path

from skills import (
    build_caption_v2_parent,
    build_coloring_page,
    build_finish_the_drawing,
    build_four_step_panel,
    build_trace_and_draw,
    build_weekly_pack_pdf,
    check_copyright_guard,
    run_line_art_qa,
)

SAMPLES_DIR = Path(__file__).resolve().parent / "samples"


def generate_all() -> dict:
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    records = []

    # 1. 4-step draw
    p1 = build_four_step_panel("Draw Peach Bun", "Peach Bun", SAMPLES_DIR / "01_four_step_peach_bun.png")
    records.append(_record("01_four_step_draw", "Draw Peach Bun in 4 Steps", "5-6", p1, [str(p1)], "Step-by-step shape confidence"))

    # 2. Coloring page (A4 + Letter PDF)
    c_files = build_coloring_page(
        "Kutti Elephant Garden",
        "3-4",
        SAMPLES_DIR / "02_coloring_kutti.png",
        SAMPLES_DIR / "02_coloring_kutti_A4.pdf",
        SAMPLES_DIR / "02_coloring_kutti_Letter.pdf",
    )
    records.append(_record("02_coloring_page", "Kutti Elephant Coloring Page", "3-4", c_files["png"], [str(v) for v in c_files.values()], "Fine motor & coloring"))

    # 3. Trace English
    t_en = build_trace_and_draw("A", "en", "A for Apple & Kili", SAMPLES_DIR / "03_trace_english_A.png", SAMPLES_DIR / "03_trace_english_A.pdf")
    records.append(_record("03_trace_english", "Trace Letter A (English)", "3-4", t_en["png"], [str(v) for v in t_en.values()], "Pre-writing & letter recognition"))

    # 4. Trace Tamil
    t_ta = build_trace_and_draw("அ", "ta", "அ - அம்மா & Peach Bun", SAMPLES_DIR / "04_trace_tamil_a.png", SAMPLES_DIR / "04_trace_tamil_a.pdf")
    records.append(_record("04_trace_tamil", "Trace Tamil Letter அ", "5-6", t_ta["png"], [str(v) for v in t_ta.values()], "Tamil letter tracing"))

    # 5. Festival / seasonal
    p5 = build_four_step_panel("Pongal Pot & Kutti", "Kutti", SAMPLES_DIR / "05_seasonal_pongal_kutti.png")
    records.append(_record("05_seasonal", "Pongal Pot & Kutti (Seasonal)", "5-6", p5, [str(p5)], "Cultural storytelling & drawing"))

    # 6. Finish-the-drawing
    p6 = build_finish_the_drawing("Kili Parrot Symmetry", SAMPLES_DIR / "06_finish_drawing_kili.png")
    records.append(_record("06_finish_the_drawing", "Finish the Drawing: Kili", "7-8", p6, [str(p6)], "Symmetry & observation"))

    # 7. Weekly pack PDF (5 pages)
    pack_pdf = build_weekly_pack_pdf(
        "Peach Bun Weekly Pack #1",
        [p1, c_files["png"], t_en["png"], t_ta["png"], p6],
        SAMPLES_DIR / "07_weekly_pack_5pages.pdf",
    )
    records.append(_record("07_weekly_pack", "Weekly Printable Pack (5 Pages)", "3-8", p1, [str(pack_pdf)], "5-day screen-free art routine"))

    manifest = {"count": len(records), "shadow_only": True, "samples": records}
    (SAMPLES_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def _record(sample_id: str, title: str, age_band: str, qa_image: Path, files: list[str], skill_focus: str) -> dict:
    allowed, hits = check_copyright_guard(title)
    qa = run_line_art_qa(qa_image, age_band=age_band)
    if not allowed or not qa.passed:
        raise RuntimeError(f"Sample {sample_id} failed gate: copyright={allowed} ({hits}), qa={qa.to_dict()}")
    caption = build_caption_v2_parent(title, age_band, skill_focus)
    return {
        "id": sample_id,
        "title": title,
        "age_band": age_band,
        "files": [Path(f).name for f in files],
        "copyright_ok": allowed,
        "qa": qa.to_dict(),
        "caption_draft": caption,
    }


if __name__ == "__main__":
    m = generate_all()
    print(f"Generated {m['count']} shadow samples successfully.")
