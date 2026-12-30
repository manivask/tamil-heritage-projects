---
name: dedupe-repeat-guard
description: Prevents duplicate or overly similar topics/assets from being queued within a cooldown window.
---
# dedupe-repeat-guard

## Rules
- Computes normalized topic signature (category + subject + age_band + language).
- Persists dedupe log in `/data/peach-bun-art-studio/dedupe_log.json` (or local `data/`).
- Rejects exact or near-duplicate entries within 30 days, logging the blocked attempt.
