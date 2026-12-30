# AG Prompt — Peach Bun Art Studio Agent (Phase 0 shadow sample pack)
APPROVED by owner 2026-12-30. Run in Antigravity on mini PC.
New app: /apps/peach-bun-art-studio, port 5073 (VERIFY free + registry first;
never 5060-5071). Docker, /data/peach-bun-art-studio data, LAN/Tailscale only.

## Autonomy block
Work end-to-end without asking routine approval between steps. Batch safe commands/tests.
Stop ONLY for: destructive actions, secrets/credentials, paid services, external
publishing/sending, genuinely blocking decision.
Never create a Facebook/Instagram page, never publish, never add tokens,
never expose publicly. Shadow/dry-run only. No paid APIs/billing.

## Context
Sub-brand of Peach Bun Kids (@PeachBunKids, studio 5051, mascots Peach Bun /
Kutti elephant / Kili parrot, gentle Indian/Tamil identity). Audience = parents
+ teachers printing for kids 3-8, NOT kids on Facebook.
Reference structure only: Lavi Arts 2x2 "in 4 steps" grid, seasonal-before-moment,
template-as-brand; Anonymous Group saveable utility. Never copy their art/text.
Original subjects/mascots only — NO copyrighted characters (Disney/Pokemon/etc).
Honest claims, AI disclosure metadata on every asset.

## Build Phase 0 (skills docs/skills/<name>/SKILL.md + code + tests + samples)
1. Agent app skeleton: health, queue, calendar, sample gallery, shadow preview,
   dedupe log, metrics schema (saves/shares/downloads), Homepage tile + registry
   entry draft (both copies, report diff — deploy only on Muse audit + owner go).
2. Skills: topic-seasonal-calendar, four-step-panel-builder (1080x1350, payoff
   panel bottom-right, watermark+handle), coloring-page-builder (A4+Letter PDF,
   thick closed lines, age bands 3-4/5-6/7-8), trace-and-draw (EN + Tamil letters),
   line-art-qa (closed shapes, line weight, anatomy/fingers, print-contrast,
   thumbnail legibility — hard fail, never ship failed QA), copyright-guard,
   caption-v2-parent (hook, age/skill, emoji bullets, ONE Save/Print/Share CTA,
   download-link placeholder, exactly 5 hashtags), dedupe-repeat-guard.
3. Reuse interfaces, do not fork: Social Posting Agent 5054 caption/QA patterns,
   Peach Bun character lock from 5051, Photo Agent original/licensed-only rule.
4. Sample pack (review only, nothing published): 7 samples — 4-step draw,
   coloring page, trace English, trace Tamil, festival/seasonal, finish-the-
   drawing, weekly pack PDF (5 pages). Each with caption draft + QA evidence.
5. Tests: panel/PDF dimensions, QA hard-fail cases, caption hashtag/CTA rules,
   dedupe, seasonal expiry flag, no-copyrighted-character blocklist.
   Run tests for real, paste output. Print-test checklist included.
6. Report: MUSE_REPORT-ART-STUDIO-PHASE0.md — files, test output, sample paths,
   QA evidence, gates remaining (page creation, handle, public download host,
   tokens, auto-publish — all owner decisions). Commit locally; do NOT push/
   deploy without owner go-ahead via Muse audit.
