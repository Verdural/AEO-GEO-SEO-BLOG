# SOP: Publishing

## Frontmatter Schema
````yaml
---
title: "string"
date: YYYY-MM-DD
lang: fr | en
slug: "string (URL-safe, lowercase, hyphens)"
tags: [list of up to 4 keywords]
vertical: easyparking
template: "string"
word_count: integer
---
````

## File Naming Convention
```
_Output/YYYY-MM-DD_slug_fr.md
_Output/YYYY-MM-DD_slug_en.md
```
Example:
```
_Output/2026-06-29_economiser-parking-cdg_fr.md
_Output/2026-06-29_save-parking-cdg_en.md
```

## Quality Checklist (all must pass before saving)
- [ ] word_count ≥ 1200 for both FR and EN
- [ ] meta_description present and non-empty for both languages
- [ ] slug present and URL-safe for both languages
- [ ] All frontmatter fields populated
- [ ] seo_applied = true in draft.json
- [ ] geo_applied = true in draft.json

## On Quality Failure
- Trigger blog rewrite (Stage 2) and re-run stages 3–4
- Max 2 retry attempts
- After 2 failures: exit pipeline with error message listing failures

## Memory Update
After successful publish: append `- {title_fr}` to `Architect/memory/written_topics.md`
