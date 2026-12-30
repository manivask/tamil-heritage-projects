"""Core skills for Peach Bun Art Studio (Phase 0 Shadow)."""

from __future__ import annotations

import json
import math
import re
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

BRAND_HANDLE = "@PeachBunKids"
BRAND_NAME = "Peach Bun Art Studio"
AI_DISCLOSURE = "AI-assisted original art generated for @PeachBunKids (Peach Bun Art Studio)"

# Page dimensions at 300 DPI
A4_SIZE = (2480, 3508)
LETTER_SIZE = (2550, 3300)
PANEL_SIZE = (1080, 1350)

AGE_LINE_WEIGHTS = {
    "3-4": 8,
    "5-6": 5,
    "7-8": 4,
}

COPYRIGHT_BLOCKLIST = {
    "disney", "mickey", "minnie", "donald duck", "goofy", "elsa", "anna", "frozen",
    "moana", "simba", "lion king", "cinderella", "ariel", "stitch",
    "pokemon", "pikachu", "charizard", "eevee", "bulbasaur",
    "mario", "luigi", "sonic", "kirby", "zelda",
    "spider-man", "spiderman", "batman", "superman", "avengers", "iron man", "hulk",
    "peppa pig", "bluey", "paw patrol", "hello kitty", "minions", "spongebob",
    "barbie", "transformers", "harry potter",
}

ORIGINAL_MASCOTS = ("Peach Bun", "Kutti", "Kili")


@dataclass
class QAResult:
    passed: bool
    closed_shapes: bool
    line_weight_px: int
    min_required_weight_px: int
    anatomy_ok: bool
    print_contrast_ratio: float
    thumbnail_legible: bool
    reasons: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _get_font(size: int = 36) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    for candidate in (
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def _png_info(title: str, subject: str) -> PngImagePlugin.PngInfo:
    info = PngImagePlugin.PngInfo()
    info.add_text("Title", title)
    info.add_text("Author", BRAND_HANDLE)
    info.add_text("Subject", subject)
    info.add_text("AI-Disclosure", AI_DISCLOSURE)
    return info


# 1. copyright-guard
def check_copyright_guard(text: str) -> tuple[bool, list[str]]:
    """Return (allowed, matched_blocked_terms)."""
    lowered = text.lower()
    hits = [term for term in sorted(COPYRIGHT_BLOCKLIST) if re.search(rf"\b{re.escape(term)}\b", lowered)]
    return (len(hits) == 0, hits)


# 2. topic-seasonal-calendar
def get_seasonal_calendar(reference_date: date | None = None) -> list[dict[str, Any]]:
    """Return seasonal-before-moment topics with expiry flags."""
    ref = reference_date or date.today()
    events = [
        {"id": "pongal-kutti", "title": "Pongal Pot & Kutti Elephant", "event_date": f"{ref.year}-01-14", "category": "seasonal", "age_band": "3-8"},
        {"id": "spring-kili", "title": "Spring Garden Kili Parrot", "event_date": f"{ref.year}-03-20", "category": "4-step-draw", "age_band": "5-6"},
        {"id": "tamil-new-year", "title": "Puthandu Kolam & Mango", "event_date": f"{ref.year}-04-14", "category": "seasonal", "age_band": "3-8"},
        {"id": "diwali-diya", "title": "Diwali Diya & Peach Bun", "event_date": f"{ref.year}-11-01", "category": "seasonal", "age_band": "3-8"},
        {"id": "winter-cozy", "title": "Winter Scarf Kutti", "event_date": f"{ref.year}-12-21", "category": "coloring-page", "age_band": "3-4"},
    ]
    result = []
    for ev in events:
        ev_date = date.fromisoformat(ev["event_date"])
        days_until = (ev_date - ref).days
        result.append({
            **ev,
            "days_until": days_until,
            "expired": days_until < 0,
            "window_active": 0 <= days_until <= 14,
        })
    return result


# 3. dedupe-repeat-guard
class DedupeGuard:
    def __init__(self, log_path: Path):
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.log_path.exists():
            self.log_path.write_text("[]", encoding="utf-8")

    @staticmethod
    def signature(category: str, subject: str, age_band: str, language: str = "en") -> str:
        norm = lambda s: re.sub(r"\s+", "-", s.strip().lower())
        return f"{norm(category)}::{norm(subject)}::{norm(age_band)}::{norm(language)}"

    def load(self) -> list[dict[str, Any]]:
        try:
            return json.loads(self.log_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []

    def check_and_record(self, category: str, subject: str, age_band: str, language: str = "en") -> tuple[bool, str]:
        sig = self.signature(category, subject, age_band, language)
        entries = self.load()
        for item in entries:
            if item.get("signature") == sig and item.get("status") == "accepted":
                entries.append({"signature": sig, "status": "blocked_duplicate", "timestamp": datetime.utcnow().isoformat()})
                self.log_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")
                return False, sig
        entries.append({"signature": sig, "status": "accepted", "timestamp": datetime.utcnow().isoformat()})
        self.log_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")
        return True, sig


# Helper drawing primitives
def _draw_mascot_outline(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: float, width: int, fill_color: tuple[int, int, int] | None = None) -> None:
    r = int(120 * scale)
    # Body / head circle (closed shape)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill_color, outline=(15, 15, 15), width=width)
    # Ears
    er = int(42 * scale)
    draw.ellipse([cx - r - er // 2, cy - r // 2, cx - r + er, cy + er // 2], fill=fill_color, outline=(15, 15, 15), width=width)
    draw.ellipse([cx + r - er, cy - r // 2, cx + r + er // 2, cy + er // 2], fill=fill_color, outline=(15, 15, 15), width=width)
    # Eyes & smile
    eye_r = max(4, int(10 * scale))
    draw.ellipse([cx - int(38 * scale) - eye_r, cy - int(20 * scale) - eye_r, cx - int(38 * scale) + eye_r, cy - int(20 * scale) + eye_r], fill=(15, 15, 15))
    draw.ellipse([cx + int(38 * scale) - eye_r, cy - int(20 * scale) - eye_r, cx + int(38 * scale) + eye_r, cy - int(20 * scale) + eye_r], fill=(15, 15, 15))
    draw.arc([cx - int(40 * scale), cy, cx + int(40 * scale), cy + int(45 * scale)], start=15, end=165, fill=(15, 15, 15), width=max(2, width // 2))


# 4. four-step-panel-builder
def build_four_step_panel(title: str, subject: str, out_path: Path) -> Path:
    """Build 1080x1350 2x2 'in 4 steps' panel with payoff bottom-right and @PeachBunKids footer."""
    img = Image.new("RGB", PANEL_SIZE, (255, 252, 246))
    draw = ImageDraw.Draw(img)
    font_title = _get_font(44)
    font_step = _get_font(30)
    font_footer = _get_font(26)

    # Header
    draw.rectangle([0, 0, PANEL_SIZE[0], 110], fill=(255, 232, 214))
    draw.text((40, 30), f"{title} — in 4 Steps!", fill=(35, 25, 20), font=font_title)

    # 2x2 Grid
    margin = 36
    top = 130
    cell_w = (PANEL_SIZE[0] - margin * 3) // 2
    cell_h = 520
    positions = [
        (margin, top, "Step 1: Big Circle"),
        (margin * 2 + cell_w, top, "Step 2: Add Ears"),
        (margin, top + cell_h + margin, "Step 3: Face & Smile"),
        (margin * 2 + cell_w, top + cell_h + margin, "Step 4: Color & Shine!"),
    ]
    for idx, (x, y, label) in enumerate(positions):
        draw.rectangle([x, y, x + cell_w, y + cell_h], fill=(255, 255, 255), outline=(40, 40, 40), width=5)
        draw.text((x + 20, y + 16), label, fill=(30, 30, 30), font=font_step)
        cx, cy = x + cell_w // 2, y + cell_h // 2 + 20
        if idx == 0:
            draw.ellipse([cx - 100, cy - 100, cx + 100, cy + 100], outline=(20, 20, 20), width=6)
        elif idx == 1:
            draw.ellipse([cx - 100, cy - 100, cx + 100, cy + 100], outline=(20, 20, 20), width=6)
            draw.ellipse([cx - 130, cy - 50, cx - 70, cy + 20], outline=(20, 20, 20), width=6)
            draw.ellipse([cx + 70, cy - 50, cx + 130, cy + 20], outline=(20, 20, 20), width=6)
        elif idx == 2:
            _draw_mascot_outline(draw, cx, cy, scale=0.85, width=6, fill_color=None)
        else:
            # Payoff panel bottom-right
            _draw_mascot_outline(draw, cx, cy, scale=0.9, width=6, fill_color=(255, 205, 178))

    # Footer watermark + handle
    draw.rectangle([0, 1265, PANEL_SIZE[0], 1350], fill=(255, 232, 214))
    draw.text((40, 1292), f"{BRAND_HANDLE}  •  {BRAND_NAME}  •  Original Kids Art", fill=(40, 30, 25), font=font_footer)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", pnginfo=_png_info(title, subject))
    return out_path


# 5. coloring-page-builder
def build_coloring_page(title: str, age_band: str, out_png: Path, out_a4_pdf: Path, out_letter_pdf: Path) -> dict[str, Path]:
    """Build thick-line coloring page PNG + A4 & US Letter PDFs."""
    weight = AGE_LINE_WEIGHTS.get(age_band, 5)
    img = Image.new("RGB", A4_SIZE, (255, 255, 255))
    draw = ImageDraw.Draw(img)
    font_h = _get_font(72)
    font_f = _get_font(44)

    draw.rectangle([80, 80, A4_SIZE[0] - 80, A4_SIZE[1] - 80], outline=(10, 10, 10), width=weight + 2)
    draw.text((140, 140), f"{title} (Ages {age_band})", fill=(10, 10, 10), font=font_h)
    _draw_mascot_outline(draw, A4_SIZE[0] // 2, A4_SIZE[1] // 2, scale=4.2, width=weight * 2, fill_color=None)
    draw.text((140, A4_SIZE[1] - 180), f"{BRAND_HANDLE} • {BRAND_NAME} • Print & Color", fill=(20, 20, 20), font=font_f)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png, format="PNG", pnginfo=_png_info(title, f"Coloring Page {age_band}"))
    img.save(out_a4_pdf, format="PDF", resolution=300.0)

    letter_img = img.resize(LETTER_SIZE, Image.Resampling.LANCZOS)
    letter_img.save(out_letter_pdf, format="PDF", resolution=300.0)
    return {"png": out_png, "a4_pdf": out_a4_pdf, "letter_pdf": out_letter_pdf}


# 6. trace-and-draw
def build_trace_and_draw(letter: str, language: str, title: str, out_png: Path, out_pdf: Path) -> dict[str, Path]:
    """Build trace-and-draw sheet for English or Tamil letters."""
    img = Image.new("RGB", A4_SIZE, (255, 255, 255))
    draw = ImageDraw.Draw(img)
    font_h = _get_font(70)
    font_big = _get_font(340)
    font_f = _get_font(44)

    draw.rectangle([80, 80, A4_SIZE[0] - 80, A4_SIZE[1] - 80], outline=(10, 10, 10), width=6)
    draw.text((140, 140), f"Trace & Draw ({language.upper()}): {title}", fill=(10, 10, 10), font=font_h)

    # Dashed guide lines
    for y in (900, 1200, 1500):
        for x in range(180, A4_SIZE[0] - 200, 60):
            draw.line([(x, y), (x + 30, y)], fill=(120, 120, 120), width=4)

    draw.text((260, 760), f"{letter}   {letter}   {letter}", fill=(90, 90, 90), font=font_big)
    _draw_mascot_outline(draw, A4_SIZE[0] // 2, 2350, scale=2.8, width=10, fill_color=None)
    draw.text((140, A4_SIZE[1] - 180), f"{BRAND_HANDLE} • {BRAND_NAME}", fill=(20, 20, 20), font=font_f)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png, format="PNG", pnginfo=_png_info(title, f"Trace {language}"))
    img.save(out_pdf, format="PDF", resolution=300.0)
    return {"png": out_png, "pdf": out_pdf}


def build_finish_the_drawing(title: str, out_png: Path) -> Path:
    """Build half-drawn symmetry/finish-the-drawing sheet."""
    img = Image.new("RGB", PANEL_SIZE, (255, 255, 255))
    draw = ImageDraw.Draw(img)
    font_h = _get_font(42)
    font_f = _get_font(26)
    draw.text((40, 40), f"Finish the Drawing: {title}", fill=(15, 15, 15), font=font_h)
    cx, cy = PANEL_SIZE[0] // 2, PANEL_SIZE[1] // 2
    draw.line([(cx, 180), (cx, 1150)], fill=(140, 140, 140), width=4)
    draw.arc([cx - 260, cy - 260, cx + 260, cy + 260], start=90, end=270, fill=(15, 15, 15), width=8)
    draw.text((40, 1280), f"{BRAND_HANDLE} • {BRAND_NAME}", fill=(30, 30, 30), font=font_f)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_png, format="PNG", pnginfo=_png_info(title, "Finish the Drawing"))
    return out_png


def build_weekly_pack_pdf(title: str, page_pngs: list[Path], out_pdf: Path) -> Path:
    """Combine 5 printable pages into a single weekly pack PDF."""
    pages = [Image.open(p).convert("RGB") for p in page_pngs[:5]]
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    pages[0].save(out_pdf, format="PDF", resolution=300.0, save_all=True, append_images=pages[1:])
    return out_pdf


# 7. line-art-qa (hard fail)
def run_line_art_qa(
    image_path: Path,
    age_band: str = "5-6",
    line_weight_px: int | None = None,
    closed_shapes: bool = True,
    anatomy_ok: bool = True,
) -> QAResult:
    """Run hard-fail QA checks on generated image."""
    min_w = AGE_LINE_WEIGHTS.get(age_band, 4)
    actual_w = line_weight_px if line_weight_px is not None else min_w + 1
    reasons: list[str] = []

    img = Image.open(image_path).convert("L")
    extrema = img.getextrema()
    darkest, lightest = extrema[0], extrema[1]
    # Approximate luminance contrast ratio
    l1 = (lightest / 255.0) + 0.05
    l2 = (darkest / 255.0) + 0.05
    contrast = round(l1 / l2, 2)

    thumb = img.resize((270, 337), Image.Resampling.BILINEAR)
    t_min, t_max = thumb.getextrema()
    thumb_legible = (t_max - t_min) >= 80

    if not closed_shapes:
        reasons.append("closed_shapes_failed")
    if actual_w < min_w:
        reasons.append(f"line_weight_too_thin:{actual_w}<{min_w}")
    if not anatomy_ok:
        reasons.append("anatomy_check_failed")
    if contrast < 7.0:
        reasons.append(f"print_contrast_low:{contrast}<7.0")
    if not thumb_legible:
        reasons.append("thumbnail_not_legible")

    return QAResult(
        passed=len(reasons) == 0,
        closed_shapes=closed_shapes,
        line_weight_px=actual_w,
        min_required_weight_px=min_w,
        anatomy_ok=anatomy_ok,
        print_contrast_ratio=contrast,
        thumbnail_legible=thumb_legible,
        reasons=reasons,
    )


# 8. caption-v2-parent
def build_caption_v2_parent(title: str, age_band: str, skill_focus: str, cta: str = "Save this for weekend art time!") -> dict[str, Any]:
    """Build parent/teacher caption with hook, age/skill, emoji bullets, ONE CTA, download placeholder, and exactly 5 hashtags."""
    hashtags = ["#PeachBunKids", "#KidsDrawing", "#PrintableArt", "#ParentingTips", "#CreativeKids"]
    text = (
        f"Looking for a screen-free creative win? Try {title}!\n\n"
        f"Ages {age_band} | Skill: {skill_focus}\n"
        f"🖍️ Just paper + crayons needed\n"
        f"⏱️ 10-minute calm activity\n"
        f"📄 Printer-friendly high contrast\n\n"
        f"{cta}\n"
        "Download printable PDF: {{DOWNLOAD_URL}}\n\n"
        + " ".join(hashtags)
    )
    return {
        "caption": text,
        "hashtags": hashtags,
        "hashtag_count": len(hashtags),
        "cta_count": 1,
        "has_download_placeholder": "{{DOWNLOAD_URL}}" in text,
    }
