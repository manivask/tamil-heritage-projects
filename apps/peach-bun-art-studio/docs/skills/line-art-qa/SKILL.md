---
name: line-art-qa
description: Hard-fail quality assurance gate for all generated art assets. Never ship failed QA.
---
# line-art-qa

## Checks (Hard Fail)
1. **Closed shapes**: Contour/region continuity check (no broken outer boundary).
2. **Line weight**: Minimum stroke width meets age-band threshold.
3. **Anatomy / fingers**: Structural sanity check (no extra/malformed limbs or fingers metadata flag).
4. **Print-contrast**: Foreground-to-background contrast ratio >= 7.0:1 (pure white background, dark ink).
5. **Thumbnail legibility**: Downsampled 270x337 thumbnail retains clear silhouette & readable title.

If ANY check fails, `passed = False` and the asset is **hard-blocked** from queue/export.
