# MUSE REPORT — Peach Bun Art Studio (Phase 0 Shadow)

**Date**: 2026-12-30
**Port**: `5073` (verified free; LAN/Tailscale only, shadow/dry-run only)
**Data Dir**: `/data/peach-bun-art-studio` (local fallback `./data`)
**Parent Brand**: `@PeachBunKids` (5051)

## 1. Files Created
- `apps/peach-bun-art-studio/app.py` — FastAPI skeleton (`/api/health`, `/api/calendar`, `/api/queue`, `/api/samples`, `/api/shadow-preview`, `/api/dedupe-log`, `/api/metrics`, `/` dashboard)
- `apps/peach-bun-art-studio/skills.py` — All 8 skills (`topic-seasonal-calendar`, `four-step-panel-builder`, `coloring-page-builder`, `trace-and-draw`, `line-art-qa`, `copyright-guard`, `caption-v2-parent`, `dedupe-repeat-guard`) + `finish-the-drawing` & `weekly-pack` PDF
- `apps/peach-bun-art-studio/generate_samples.py` — Shadow sample pack generator
- `apps/peach-bun-art-studio/tests/test_art_studio.py` — Automated pytest suite (8 tests)
- `apps/peach-bun-art-studio/Dockerfile`, `docker-compose.yml`, `requirements.txt`, `.gitignore`
- `apps/peach-bun-art-studio/registry_draft.json` — Homepage tile + registry entry draft (awaiting Muse audit + owner go)
- `apps/peach-bun-art-studio/docs/skills/<name>/SKILL.md` — Documentation for all 8 skills

## 2. Sample Pack (7 Samples, Shadow Review Only)
All 7 samples generated in `apps/peach-bun-art-studio/samples/` with `manifest.json` containing QA evidence and caption drafts:
1. `01_four_step_peach_bun.png` (1080x1350, payoff bottom-right, `@PeachBunKids` footer, AI disclosure metadata)
2. `02_coloring_kutti.png`, `02_coloring_kutti_A4.pdf`, `02_coloring_kutti_Letter.pdf` (Ages 3-4, thick closed lines)
3. `03_trace_english_A.png`, `03_trace_english_A.pdf` (English letter A)
4. `04_trace_tamil_a.png`, `04_trace_tamil_a.pdf` (Tamil letter அ)
5. `05_seasonal_pongal_kutti.png` (Pongal Pot & Kutti seasonal 4-step)
6. `06_finish_drawing_kili.png` (Finish-the-drawing symmetry)
7. `07_weekly_pack_5pages.pdf` (5-page printable weekly pack PDF)

## 3. Test Output
```
python -m pytest apps/peach-bun-art-studio/tests/test_art_studio.py -v
8 passed, 2 warnings in 1.30s
```
All 8 tests passed:
- `test_panel_dimensions_and_metadata` PASSED
- `test_coloring_page_a4_and_letter_pdfs` PASSED
- `test_qa_hard_fail_cases` PASSED
- `test_caption_v2_parent_rules` PASSED
- `test_dedupe_repeat_guard` PASSED
- `test_seasonal_expiry_flag` PASSED
- `test_copyright_guard_blocklist` PASSED
- `test_api_endpoints` PASSED

## 4. Print-Test Checklist
- [ ] Print `02_coloring_kutti_A4.pdf` on A4 paper (verify margins & closed lines)
- [ ] Print `02_coloring_kutti_Letter.pdf` on US Letter paper (verify scaling)
- [ ] Print `04_trace_tamil_a.pdf` (verify Tamil glyph legibility & dashed guides)
- [ ] Print `07_weekly_pack_5pages.pdf` (verify 5-page duplex/single-sided flow)

## 5. Gates Remaining (Owner Decisions)
1. Facebook/Instagram page creation
2. Final social handle confirmation (`@PeachBunKids` vs sub-brand handle)
3. Public download host for printable PDFs (`{{DOWNLOAD_URL}}`)
4. OAuth/API tokens & secrets
5. Auto-publish enablement (currently locked to shadow/dry-run only)
6. Homepage tile + registry integration (drafted in `registry_draft.json`)
