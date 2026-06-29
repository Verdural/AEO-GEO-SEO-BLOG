# AEO-GEO-SEO-BLOG

Fully autonomous bilingual (FR/EN) blog pipeline for EasyParking.one.

## Three Engine Model
- **Architect** (Claude): reads Blueprints, makes decisions → `Architect/`
- **Blueprints** (SOPs): standing rules for every stage → `Blueprints/`
- **Equipment** (Python): executes each stage → `Equipment/`

## Run the pipeline
```bash
python run_pipeline.py
```

## Project context
See `Architect/CLAUDE.md` for full EasyParking.one context and routing logic.
See `docs/superpowers/specs/2026-06-29-aeo-geo-seo-blog-design.md` for full design spec.
