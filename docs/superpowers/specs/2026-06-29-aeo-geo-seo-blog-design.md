# AEO-GEO-SEO-BLOG — Design Spec
**Date:** 2026-06-29  
**Status:** Approved  
**Project:** Fully autonomous bilingual blog pipeline for EasyParking.one

---

## 1. Purpose

Build a fully autonomous blogging system that:
1. Discovers trending topics relevant to EasyParking.one
2. Writes a full bilingual blog (French + English)
3. Applies SEO and GEO/AEO optimization
4. Saves two `.md` files to `_Output/` — zero human input required per run

---

## 2. Three Engine Model

| Engine | Role | Location |
|---|---|---|
| **Architect** | Claude — reads Blueprints, makes decisions, resolves conflicts, maintains memory | `Architect/` |
| **Blueprints** | SOPs and plans — standing instructions for every stage | `Blueprints/` |
| **Equipment** | Python scripts — execute each stage mechanically | `Equipment/` |

Everything else in the project (workspace, output, sources) serves these three engines.

---

## 3. Folder Structure

```
AEO-GEO-SEO-BLOG/
│
├── Architect/
│   ├── CLAUDE.md                 ← Platform context, brand voice, routing logic, repo conflict map
│   └── memory/                   ← Persistent state: written topics, airport entities, seasonal patterns
│
├── Blueprints/
│   ├── sop_topic_research.md
│   ├── sop_writing.md
│   ├── sop_seo.md
│   ├── sop_geo_aeo.md
│   └── sop_publishing.md
│
├── Equipment/
│   ├── trend_finder.py
│   ├── blog_writer.py
│   ├── seo_optimizer.py
│   ├── geo_optimizer.py
│   └── publisher.py
│
├── _Workspace/                   ← Temp JSON handoff files (not committed)
│   ├── topics.json
│   ├── draft.json
│   └── final.json
│
├── _Output/                      ← Final .md files (committed)
├── _Sources/                     ← Reference repos and initial prompts
│   ├── Skills.txt
│   └── Prompt_Initial.txt
│
├── docs/
│   └── superpowers/specs/        ← Design and planning docs
│
├── run_pipeline.py               ← Master orchestrator
└── CLAUDE.md                     ← Root-level Claude instructions
```

---

## 4. Pipeline — Stage by Stage

### Stage 1 — `trend_finder.py`
- Sources: Google Trends, Reddit (r/travel, r/solotravel), SerpAPI news, airport-specific search queries
- Filters for EasyParking.one relevance: European airports, traveler pain points, parking operators
- Scores each topic on: estimated search volume + recency + AEO citation potential
- Output: `_Workspace/topics.json` — top 5 ranked candidates with scores and source URLs

### Stage 2 — `blog_writer.py`
- Reads `topics.json`, selects rank #1 topic
- Reads `Blueprints/sop_writing.md` for structure, tone, and template rules
- Calls Claude API to write full blog
- Writes French first; English is a full translation (not a rewrite)
- Selects content template automatically: how-to guide, listicle, FAQ, comparison, pillar page, etc.
- Output: `_Workspace/draft.json` — raw blog content in both languages

### Stage 3 — `seo_optimizer.py`
- Reads `draft.json` + `Blueprints/sop_seo.md`
- Injects: optimized title tag, meta description, H1/H2/H3 heading structure, keyword density check, internal link placeholders, image alt text format
- Output: updated `draft.json`

### Stage 4 — `geo_optimizer.py`
- Reads `draft.json` + `Blueprints/sop_geo_aeo.md`
- Structures content for AI engine citation:
  - FAQ schema blocks (question/answer format)
  - Entity-first writing (EasyParking.one named in first 100 words)
  - Citation-ready stat format (sourced, specific, factual)
  - Removes promotional tone that blocks AI citations
- Output: updated `draft.json`

### Stage 5 — `publisher.py`
- Reads final `draft.json`
- Validates quality checklist: min 1200 words, both languages present, frontmatter complete
- On failure: triggers Architect rewrite (max 2 retries)
- Names files: `YYYY-MM-DD_slug_fr.md` and `YYYY-MM-DD_slug_en.md`
- Saves both to `_Output/`

**One run → two files.**

---

## 5. Blueprint SOPs — Content Rules

### `sop_topic_research.md`
- Search sources and query templates for EasyParking.one context
- Scoring formula: `score = (volume_weight * 0.4) + (recency_weight * 0.35) + (aeo_potential * 0.25)`
- Known European airport list (CDG, LHR, AMS, MAD, FCO, BRU, LIS, etc.)
- Traveler pain point taxonomy: price, convenience, trust, distance, shuttle

### `sop_writing.md`
- Structure: H1 (topic) → H2 (problem) → H2 (solution) → H2 (how EasyParking.one helps) → H2 (FAQ) → CTA
- Word count: 1200–2000 words per language
- Brand voice: helpful, direct, European traveler tone — no hype, no clickbait
- FR is primary language; EN is a faithful translation
- Template selection matrix: topic type → template (listicle if "top X", FAQ if question-form, how-to if instructional, etc.)
- Drawn from: AgriciDaniel/claude-blog template library

### `sop_seo.md`
- Title tag: `[Primary Keyword] — EasyParking.one | [Modifier]` (max 60 chars)
- Meta description: benefit-led, 150–160 chars, includes CTA
- Heading rules: one H1, H2s as topic sections, H3s as subsections
- Keyword density: primary keyword 1–2%, secondary 0.5–1%
- Internal links: minimum 2 placeholders per article
- Drawn from: zarahunter/seo-geo-skills → on-page-seo skill

### `sop_geo_aeo.md`
- Every article must include a minimum 3-question FAQ block in structured Q&A format
- Entity presence: platform name, specific airport names, city names — explicit and consistent
- Stat format: `[number] + [unit] + [source] + [year]` (e.g. "Travelers save up to 60% — EasyParking.one, 2025")
- Suppress: superlatives without evidence, vague claims, keyword stuffing
- Bilingual entity consistency: same entity names in FR and EN (no translation of proper nouns)
- Drawn from: zarahunter/seo-geo-skills → ai-seo skill

### `sop_publishing.md`
- Frontmatter schema:
  ```yaml
  ---
  title: ""
  date: YYYY-MM-DD
  lang: fr | en
  slug: ""
  tags: []
  vertical: easyparking
  template: ""
  word_count: 0
  ---
  ```
- File naming: `YYYY-MM-DD_slug_fr.md` / `YYYY-MM-DD_slug_en.md`
- Quality gate: word_count ≥ 1200, both language files present, all frontmatter fields populated

---

## 6. Architect — Decision Rules

### `Architect/CLAUDE.md` contains:
- EasyParking.one platform summary: airport parking comparison for European travelers + B2B for parking operators
- Target markets: France, Belgium, UK, Spain, Italy, Netherlands, Portugal
- Brand voice rules
- Routing: which SOP applies at which stage
- Repo conflict map (see below)

### Architect Memory (`Architect/memory/`)
- `written_topics.md` — topics already published (prevent duplicates)
- `airport_entities.md` — known European airports with local names (FR + EN)
- `seasonal_patterns.md` — peak travel periods (school holidays, summer, Christmas)

### Architect Decision Points
| Situation | Decision |
|---|---|
| Topic score tie | Prefer AEO potential over volume |
| Template ambiguity | Default to how-to guide |
| FR/EN keyword conflict | Keep EN keyword, find FR equivalent — never force a translation |
| Quality gate fails | Rewrite failing section, max 2 retries, then flag to user |
| Topic already written | Skip to rank #2 in topics.json |

---

## 7. Reference Repo Conflict Map

Both reference repos touch SEO. Here is the explicit routing to avoid conflicts:

| Concern | Use repo | Reason |
|---|---|---|
| Blog structure, templates, content format | AgriciDaniel/claude-blog | Most complete template library (12 types), 5-gate quality system |
| On-page SEO (titles, meta, headings, keywords) | zarahunter/on-page-seo | Purpose-built, cleaner rules |
| GEO/AEO (AI citation, entity, FAQ structure) | zarahunter/ai-seo | Only repo with explicit AI citation optimization |
| Multilingual handling | AgriciDaniel/claude-blog | Has hreflang + multilingual sub-skill |
| Image/audio generation | AgriciDaniel/claude-blog | Not in scope for v1 |

---

## 8. Output Example

```
_Output/
├── 2026-06-29_meilleur-parking-cdg-pas-cher_fr.md
└── 2026-06-29_best-cheap-parking-cdg_en.md
```

Each file: frontmatter + 1200–2000 words + H1/H2/H3 structure + FAQ block + internal link placeholders.

---

## 9. Out of Scope (v1)

- Publishing to WordPress, Ghost, or any CMS (v2)
- Image generation (v2)
- Scheduling / cron automation (v2)
- Analytics feedback loop (v3)
- Additional verticals beyond EasyParking.one (v2)

---

## 10. Success Criteria

- `run_pipeline.py` runs end-to-end with zero manual input
- Two `.md` files produced per run (FR + EN)
- Each file passes the quality checklist in `sop_publishing.md`
- No topic is written twice (memory check)
- Both SEO and GEO/AEO layers are applied and verifiable in the output
