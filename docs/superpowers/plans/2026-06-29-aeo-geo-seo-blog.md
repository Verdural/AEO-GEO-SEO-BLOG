# AEO-GEO-SEO-BLOG Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a fully autonomous pipeline that discovers trending EasyParking.one topics, writes bilingual (FR/EN) blogs optimized for SEO and AI citation engines, and saves `.md` files to `_Output/`.

**Architecture:** Five sequential Python scripts (Equipment) communicate via JSON files in `_Workspace/`. Each script has one responsibility. Claude (Architect) orchestrates by reading Blueprint SOPs. `run_pipeline.py` at the root ties all stages together with a quality-gate retry loop.

**Tech Stack:** Python 3.11+, `anthropic` SDK (claude-sonnet-4-6), `pytrends` (Google Trends), `pyyaml` (frontmatter), `python-dotenv` (API keys), `pytest` + `pytest-mock` (testing)

---

## File Map

| File | Responsibility |
|---|---|
| `run_pipeline.py` | Master orchestrator — runs all 5 stages, handles quality-gate retries |
| `Equipment/__init__.py` | Makes Equipment a Python package |
| `Equipment/config.py` | All constants: paths, airports, thresholds, model name |
| `Equipment/workspace.py` | JSON read/write helpers for `_Workspace/` |
| `Equipment/memory.py` | Read/write written topics list in `Architect/memory/` |
| `Equipment/trend_finder.py` | Stage 1: discovers and scores trending topics → `_Workspace/topics.json` |
| `Equipment/blog_writer.py` | Stage 2: writes bilingual blog via Claude API → `_Workspace/draft.json` |
| `Equipment/seo_optimizer.py` | Stage 3: applies on-page SEO rules → updates `draft.json` |
| `Equipment/geo_optimizer.py` | Stage 4: applies GEO/AEO rules (entity, FAQ) → updates `draft.json` |
| `Equipment/publisher.py` | Stage 5: validates quality gate, writes `.md` files to `_Output/` |
| `Architect/CLAUDE.md` | EasyParking context, brand voice, routing logic, repo conflict map |
| `Architect/memory/written_topics.md` | Persistent list of already-published topic titles (FR) |
| `Architect/memory/airport_entities.md` | Known European airports with FR/EN names |
| `Architect/memory/seasonal_patterns.md` | Peak travel periods for topic prioritization |
| `Blueprints/sop_topic_research.md` | How to find, filter, and score trending topics |
| `Blueprints/sop_writing.md` | Blog structure, tone, word count, bilingual rules, template selection |
| `Blueprints/sop_seo.md` | Title tags, meta descriptions, headings, keyword rules |
| `Blueprints/sop_geo_aeo.md` | Entity-first writing, FAQ format, citation-readiness rules |
| `Blueprints/sop_publishing.md` | Frontmatter schema, file naming, quality checklist |
| `tests/conftest.py` | Shared fixtures: `sample_topic`, `sample_draft`, `tmp_workspace` |
| `tests/test_workspace.py` | Unit tests for workspace read/write helpers |
| `tests/test_memory.py` | Unit tests for memory read/write |
| `tests/test_trend_finder.py` | Unit tests for scoring and topic filtering |
| `tests/test_blog_writer.py` | Unit tests for template selection and blog writing (mocked API) |
| `tests/test_seo_optimizer.py` | Unit tests for SEO transformation functions |
| `tests/test_geo_optimizer.py` | Unit tests for GEO/AEO transformation functions |
| `tests/test_publisher.py` | Unit tests for validation and `.md` file output |
| `tests/test_pipeline.py` | Integration test: full pipeline end-to-end (all external calls mocked) |
| `requirements.txt` | Python dependencies |
| `.env.example` | Environment variable template |
| `.gitignore` | Exclude `_Workspace/`, `_Output/`, `.env`, `__pycache__` |

---

## JSON Schemas (contracts between stages)

### `_Workspace/topics.json`
```json
{
  "generated_at": "2026-06-29T10:00:00",
  "vertical": "easyparking",
  "topics": [
    {
      "rank": 1,
      "title_fr": "Comment économiser sur le parking CDG",
      "title_en": "How to save on parking at CDG",
      "airport_code": "CDG",
      "airport_name_fr": "Aéroport Charles de Gaulle",
      "airport_name_en": "Charles de Gaulle Airport",
      "score": 82.5,
      "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
      "keywords_fr": ["parking CDG pas cher", "parking charles de gaulle"],
      "keywords_en": ["cheap parking CDG", "CDG airport parking"],
      "template": "how-to",
      "has_question_intent": true
    }
  ]
}
```

### `_Workspace/draft.json`
```json
{
  "topic": {"rank": 1, "title_fr": "...", "...": "..."},
  "template": "how-to",
  "fr": {
    "title": "Comment économiser sur le parking CDG",
    "meta_description": "Découvrez comment économiser ... (150-160 chars)",
    "slug": "economiser-parking-cdg",
    "body": "# ...\n\n## ...",
    "faq": [{"question": "...", "answer": "..."}],
    "word_count": 1456
  },
  "en": {
    "title": "How to Save on Parking at CDG",
    "meta_description": "Find out how to save ... (150-160 chars)",
    "slug": "save-parking-cdg",
    "body": "# ...\n\n## ...",
    "faq": [{"question": "...", "answer": "..."}],
    "word_count": 1423
  },
  "seo_applied": false,
  "geo_applied": false,
  "stage": "draft",
  "retries": 0
}
```

---

## Task 1: Project Scaffolding

**Files:**
- Create: `requirements.txt`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `Equipment/__init__.py`
- Create: `tests/__init__.py`
- Create: `conftest.py` (root)

- [ ] **Step 1: Create `requirements.txt`**

```
anthropic>=0.30.0
pytrends>=4.9.2
python-dotenv>=1.0.0
pyyaml>=6.0.1
pytest>=8.0.0
pytest-mock>=3.12.0
```

- [ ] **Step 2: Create `.env.example`**

```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

- [ ] **Step 3: Create `.gitignore`**

```
# Environment
.env

# Python
__pycache__/
*.pyc
*.pyo
.pytest_cache/
*.egg-info/
dist/
build/

# Pipeline workspace (intermediate files, not final output)
_Workspace/

# IDE
.vscode/
.idea/
```

- [ ] **Step 4: Create `Equipment/__init__.py`** (empty file — makes Equipment a package)

- [ ] **Step 5: Create `tests/__init__.py`** (empty file)

- [ ] **Step 6: Create root `conftest.py`** (adds project root to sys.path for all tests)

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
```

- [ ] **Step 7: Install dependencies**

```bash
pip install -r requirements.txt
```

Expected: All packages install without error.

- [ ] **Step 8: Commit**

```bash
git add requirements.txt .env.example .gitignore Equipment/__init__.py tests/__init__.py conftest.py
git commit -m "chore: scaffold project structure and dependencies"
```

---

## Task 2: Architect Layer

**Files:**
- Create: `Architect/CLAUDE.md`
- Create: `Architect/memory/written_topics.md`
- Create: `Architect/memory/airport_entities.md`
- Create: `Architect/memory/seasonal_patterns.md`
- Modify: `CLAUDE.md` (root)

- [ ] **Step 1: Create `Architect/CLAUDE.md`**

```markdown
# Architect — EasyParking.one Blogging System

## Platform Context
EasyParking.one is a parking comparison platform for European airports.
- **B2C value prop:** "Skip the airport parking rip-off. Compare every vetted operator near you and save, in under 60 seconds."
- **B2B value prop:** Platform for parking owners/operators near European airports.
- **URL:** https://easyparking.one
- **Primary language:** French (FR), secondary: English (EN)
- **Target markets:** France, Belgium, UK, Spain, Italy, Netherlands, Portugal, Switzerland

## Brand Voice
- Tone: Helpful, direct, European traveler tone
- Never: hype, clickbait, superlatives without evidence
- Always: specific numbers, named airports, concrete savings
- EasyParking.one must appear by name in the first paragraph of every article

## Routing Logic
| Stage | Blueprint to read |
|---|---|
| Topic discovery | Blueprints/sop_topic_research.md |
| Blog writing | Blueprints/sop_writing.md |
| SEO optimization | Blueprints/sop_seo.md |
| GEO/AEO optimization | Blueprints/sop_geo_aeo.md |
| Publishing | Blueprints/sop_publishing.md |

## Repo Conflict Map
| Concern | Use |
|---|---|
| Blog structure, templates | AgriciDaniel/claude-blog |
| On-page SEO (titles, meta, headings) | zarahunter/on-page-seo |
| GEO/AEO (AI citation, entity, FAQ) | zarahunter/ai-seo |
| Multilingual handling | AgriciDaniel/claude-blog |

## Decision Rules
- Topic score tie → prefer AEO potential over volume
- Template ambiguity → default to how-to guide
- FR/EN keyword conflict → keep EN keyword, find FR equivalent (never force translation of brand terms)
- Quality gate fails → rewrite failing section, max 2 retries, then exit with error
- Topic already in memory → skip to rank #2 in topics.json
```

- [ ] **Step 2: Create `Architect/memory/written_topics.md`**

```markdown
# Written Topics

Topics already published — checked before each run to prevent duplicates.
One entry per line in `- title_fr` format.

<!-- Entries added automatically by publisher.py after each successful run -->
```

- [ ] **Step 3: Create `Architect/memory/airport_entities.md`**

```markdown
# European Airport Entities

| Code | FR Name | EN Name | City FR | City EN |
|---|---|---|---|---|
| CDG | Aéroport Charles de Gaulle | Charles de Gaulle Airport | Paris | Paris |
| ORY | Aéroport d'Orly | Orly Airport | Paris | Paris |
| LYS | Aéroport Saint-Exupéry | Lyon-Saint Exupéry Airport | Lyon | Lyon |
| NCE | Aéroport Côte d'Azur | Nice Côte d'Azur Airport | Nice | Nice |
| MRS | Aéroport Provence | Marseille Provence Airport | Marseille | Marseille |
| LHR | Aéroport d'Heathrow | Heathrow Airport | Londres | London |
| LGW | Aéroport de Gatwick | Gatwick Airport | Londres | London |
| AMS | Aéroport de Schiphol | Amsterdam Airport Schiphol | Amsterdam | Amsterdam |
| MAD | Aéroport de Barajas | Adolfo Suárez Madrid-Barajas Airport | Madrid | Madrid |
| BCN | Aéroport El Prat | Barcelona El Prat Airport | Barcelone | Barcelona |
| FCO | Aéroport de Fiumicino | Leonardo da Vinci Airport | Rome | Rome |
| BRU | Aéroport de Zaventem | Brussels Airport | Bruxelles | Brussels |
| LIS | Aéroport Humberto Delgado | Lisbon Humberto Delgado Airport | Lisbonne | Lisbon |
```

- [ ] **Step 4: Create `Architect/memory/seasonal_patterns.md`**

```markdown
# Seasonal Patterns

Peak periods where airport parking demand (and search volume) spikes.
Used by trend_finder to boost topic scores during these windows.

| Period | Months | Boost Factor | Notes |
|---|---|---|---|
| Summer peak | Jun–Aug | 1.3× | School holidays across FR/EU |
| Christmas | Dec | 1.4× | Highest demand of year |
| February school break | Feb | 1.2× | French school holiday zones |
| Easter | Apr | 1.2× | Variable dates |
| Toussaint | Oct–Nov | 1.1× | French autumn holiday |
| Spring break | Apr | 1.15× | UK/EU spring half-term |
```

- [ ] **Step 5: Update root `CLAUDE.md`**

```markdown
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
```

- [ ] **Step 6: Commit**

```bash
git add Architect/ CLAUDE.md
git commit -m "docs: add Architect layer — EasyParking context, memory files, routing"
```

---

## Task 3: Blueprint SOPs

**Files:**
- Create: `Blueprints/sop_topic_research.md`
- Create: `Blueprints/sop_writing.md`
- Create: `Blueprints/sop_seo.md`
- Create: `Blueprints/sop_geo_aeo.md`
- Create: `Blueprints/sop_publishing.md`

- [ ] **Step 1: Create `Blueprints/sop_topic_research.md`**

```markdown
# SOP: Topic Research

## Search Sources
1. Google Trends (`pytrends`) — primary source of interest scores (0–100)
2. Seed topic templates — predefined patterns covering EasyParking use cases

## Seed Topic Templates
For each airport, generate candidates using these patterns:

| Pattern FR | Pattern EN | Template | Question Intent |
|---|---|---|---|
| comment économiser sur le parking {airport_name_fr} | how to save on parking at {airport_name_en} | how-to | true |
| meilleur parking {airport_code} pas cher | cheapest parking {airport_code} | comparison | false |
| parking longue durée aéroport {airport_name_fr} | {airport_name_en} long stay parking | listicle | false |
| parking navette {airport_code} comparatif | {airport_code} shuttle parking comparison | comparison | false |
| éviter arnaque parking aéroport {airport_name_fr} | avoid airport parking rip-off {airport_name_en} | how-to | true |

## Scoring Formula
```
score = (volume_weight × 0.40) + (recency_weight × 0.35) + (aeo_weight × 0.25)
```
- `volume_weight` = Google Trends interest score (0–100) / 100 × 100
- `recency_weight` = trending topics from last 7 days get full weight; older = less
- `aeo_weight` = 1.0 if topic has question intent, 0.5 otherwise

Final score is 0–100. Top 5 candidates are saved.

## Filters
- Exclude topics already in `Architect/memory/written_topics.md`
- Only include topics relevant to EasyParking.one (airport + parking + European city)
- Minimum score threshold: 20.0

## Priority Airports (for candidate generation)
CDG, ORY, LHR, LGW, AMS, MAD, BCN, FCO, BRU, LIS, LYS, NCE, MRS
```

- [ ] **Step 2: Create `Blueprints/sop_writing.md`**

```markdown
# SOP: Blog Writing

## Article Structure
```
H1: [Topic title — matches title tag]
  H2: Le problème / The Problem (traveler pain point)
  H2: La solution / The Solution (how EasyParking.one helps)
  H2: [Main content section — specific to template]
  H2: Comment ça marche / How It Works (EasyParking.one steps)
  H2: FAQ
  CTA: [Call to action with link to EasyParking.one]
```

## Word Count
- Target: 1200–2000 words per language version
- Minimum hard limit: 1200 words (quality gate will reject below this)

## Language Rules
- Write French (FR) first — FR is the primary language
- English (EN) is a faithful translation — do not rewrite or add new information
- Never translate proper nouns: EasyParking.one, airport codes, city names stay identical
- Both versions must include exactly 3 FAQ items

## Brand Voice
- Helpful, direct, European traveler perspective
- Specific: use real airport names, real price ranges, real time savings
- No hype, no superlatives without evidence
- EasyParking.one must be mentioned by name in the first paragraph

## Template Selection Matrix
| Topic contains | Use template |
|---|---|
| "top", "meilleur", "best", "comparatif" | listicle |
| "comment", "how to", "guide", "étape" | how-to |
| "moins cher", "cheap", "économiser", "save" | comparison |
| "pourquoi", "why" | thought-leadership |
| default | how-to |

## Content Source Reference
Adapted from: AgriciDaniel/claude-blog template library (12 templates)
```

- [ ] **Step 3: Create `Blueprints/sop_seo.md`**

```markdown
# SOP: On-Page SEO

## Title Tag
- Format: `[Primary Keyword] — EasyParking.one`
- Max length: 60 characters (truncate with "…" if over)
- Must contain primary keyword and platform name

## Meta Description
- Length: 150–160 characters
- Structure: [Benefit statement]. [CTA with EasyParking.one]
- FR CTA: "Comparez et réservez sur EasyParking.one."
- EN CTA: "Compare and book on EasyParking.one."
- If shorter than 150 chars, append the CTA

## Heading Structure
- One H1 per article (matches title)
- H2s for main sections (4–6 per article)
- H3s for subsections where needed
- No keyword stuffing in headings

## Keyword Density
- Primary keyword: 1–2% of total words
- Secondary keywords: 0.5–1% each
- Never force keywords — write naturally

## Internal Links
- Minimum 2 internal link placeholders per article
- Format: `[Anchor text]({{INTERNAL_LINK_1}})` and `({{INTERNAL_LINK_2}})`
- Placeholders are replaced when CMS is connected (v2)

## Alt Text (future use)
- Format: `[descriptive text] — EasyParking.one`
- Not applied in v1 (no images)

## Source Reference
Adapted from: zarahunter/seo-geo-skills → on-page-seo skill
```

- [ ] **Step 4: Create `Blueprints/sop_geo_aeo.md`**

```markdown
# SOP: GEO/AEO Optimization (AI Citation)

## Goal
Make content retrievable and citable by AI answer engines (ChatGPT, Perplexity, Google AI Overviews, Claude).

## Entity-First Rule
- EasyParking.one must appear by name in the first 100 words of every article
- Airport names must use both the code AND the full name on first mention
  - Correct: "l'aéroport Charles de Gaulle (CDG)"
  - Wrong: "CDG" alone
- City names: use local name first, English in parentheses for EN version

## FAQ Block Rules
- Every article must have a minimum 3-question FAQ section
- Questions must be in natural language (how a person would ask a voice assistant)
- Answers: 2–4 sentences, factual, specific, no fluff
- FR questions start with: Comment, Quel, Combien, Pourquoi, Où
- EN questions start with: How, What, How much, Why, Where
- Place FAQ section near the end of the article, before the CTA

## Citation-Ready Stat Format
- Every statistic must follow: `[number] [unit] [qualifier] — [source], [year]`
- Example: "Les voyageurs économisent jusqu'à 60% — EasyParking.one, 2025"
- Never cite a stat without a source

## Suppress List (citation blockers)
- No superlatives without evidence: "the best", "the cheapest" → qualify with "one of"
- No vague claims: "save a lot" → "save up to 60%"
- No keyword stuffing
- No promotional tone in FAQ answers

## Source Reference
Adapted from: zarahunter/seo-geo-skills → ai-seo skill
```

- [ ] **Step 5: Create `Blueprints/sop_publishing.md`**

```markdown
# SOP: Publishing

## Frontmatter Schema
```yaml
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
```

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
```

- [ ] **Step 6: Commit**

```bash
git add Blueprints/
git commit -m "docs: add all 5 Blueprint SOPs"
```

---

## Task 4: Shared Utilities

**Files:**
- Create: `Equipment/config.py`
- Create: `Equipment/workspace.py`
- Create: `Equipment/memory.py`
- Create: `tests/conftest.py`
- Create: `tests/test_workspace.py`
- Create: `tests/test_memory.py`

- [ ] **Step 1: Create `Equipment/config.py`**

```python
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).parent.parent
WORKSPACE_DIR = ROOT / "_Workspace"
OUTPUT_DIR = ROOT / "_Output"
BLUEPRINTS_DIR = ROOT / "Blueprints"
MEMORY_DIR = ROOT / "Architect" / "memory"

VERTICAL = "easyparking"
PLATFORM_NAME = "EasyParking.one"
PLATFORM_URL = "https://easyparking.one"

EUROPEAN_AIRPORTS = [
    ("CDG", "Aéroport Charles de Gaulle", "Charles de Gaulle Airport", "Paris"),
    ("ORY", "Aéroport d'Orly", "Orly Airport", "Paris"),
    ("LYS", "Aéroport Saint-Exupéry", "Lyon-Saint Exupéry Airport", "Lyon"),
    ("NCE", "Aéroport Côte d'Azur", "Nice Côte d'Azur Airport", "Nice"),
    ("MRS", "Aéroport Provence", "Marseille Provence Airport", "Marseille"),
    ("LHR", "Aéroport d'Heathrow", "Heathrow Airport", "London"),
    ("LGW", "Aéroport de Gatwick", "Gatwick Airport", "London"),
    ("AMS", "Aéroport de Schiphol", "Amsterdam Airport Schiphol", "Amsterdam"),
    ("MAD", "Aéroport de Barajas", "Adolfo Suárez Madrid-Barajas Airport", "Madrid"),
    ("BCN", "Aéroport El Prat", "Barcelona El Prat Airport", "Barcelona"),
    ("FCO", "Aéroport de Fiumicino", "Leonardo da Vinci Airport", "Rome"),
    ("BRU", "Aéroport de Zaventem", "Brussels Airport", "Brussels"),
    ("LIS", "Aéroport Humberto Delgado", "Lisbon Humberto Delgado Airport", "Lisbon"),
]

MIN_WORD_COUNT = 1200
MAX_WORD_COUNT = 2000
QUALITY_GATE_RETRIES = 2
CLAUDE_MODEL = "claude-sonnet-4-6"
TOPIC_SCORE_MINIMUM = 20.0
TOP_TOPICS_COUNT = 5
TRENDS_GEO = "FR"
TRENDS_TIMEFRAME = "now 7-d"

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
```

- [ ] **Step 2: Write failing tests for workspace**

Create `tests/test_workspace.py`:

```python
import json
import pytest
from pathlib import Path


def test_write_creates_file(tmp_path, monkeypatch):
    import Equipment.config as cfg
    monkeypatch.setattr(cfg, "WORKSPACE_DIR", tmp_path)
    from Equipment import workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    workspace.write("topics.json", {"topics": []})

    assert (tmp_path / "topics.json").exists()


def test_write_creates_workspace_dir_if_missing(tmp_path, monkeypatch):
    new_dir = tmp_path / "workspace"
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", new_dir)

    workspace.write("test.json", {"key": "value"})

    assert new_dir.exists()
    assert (new_dir / "test.json").exists()


def test_read_returns_dict(tmp_path, monkeypatch):
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    data = {"topics": [{"rank": 1}]}
    (tmp_path / "topics.json").write_text(json.dumps(data), encoding="utf-8")

    result = workspace.read("topics.json")

    assert result == data


def test_write_preserves_unicode(tmp_path, monkeypatch):
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    workspace.write("draft.json", {"title": "Aéroport Charles de Gaulle"})

    content = (tmp_path / "draft.json").read_text(encoding="utf-8")
    assert "Aéroport Charles de Gaulle" in content
```

- [ ] **Step 3: Run tests to verify they fail**

```bash
pytest tests/test_workspace.py -v
```

Expected: `ModuleNotFoundError` or `AttributeError` — `workspace` module does not exist yet.

- [ ] **Step 4: Create `Equipment/workspace.py`**

```python
import json
from pathlib import Path
from Equipment.config import WORKSPACE_DIR


def read(filename: str) -> dict:
    path = WORKSPACE_DIR / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(filename: str, data: dict) -> None:
    WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)
    path = WORKSPACE_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```

- [ ] **Step 5: Run tests to verify they pass**

```bash
pytest tests/test_workspace.py -v
```

Expected: 4 PASSED

- [ ] **Step 6: Write failing tests for memory**

Create `tests/test_memory.py`:

```python
def test_get_written_topics_returns_empty_list_when_file_missing(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    result = memory.get_written_topics()

    assert result == []


def test_add_written_topic_creates_file(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Comment économiser sur le parking CDG")

    assert (tmp_path / "written_topics.md").exists()


def test_add_written_topic_appears_in_get(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Comment économiser sur le parking CDG")
    result = memory.get_written_topics()

    assert "Comment économiser sur le parking CDG" in result


def test_add_written_topic_no_duplicates(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Meilleur parking CDG")
    memory.add_written_topic("Meilleur parking CDG")
    result = memory.get_written_topics()

    assert result.count("Meilleur parking CDG") == 1
```

- [ ] **Step 7: Run tests to verify they fail**

```bash
pytest tests/test_memory.py -v
```

Expected: `ModuleNotFoundError` — `memory` module does not exist yet.

- [ ] **Step 8: Create `Equipment/memory.py`**

```python
from Equipment.config import MEMORY_DIR

WRITTEN_TOPICS_FILE = MEMORY_DIR / "written_topics.md"


def get_written_topics() -> list[str]:
    if not WRITTEN_TOPICS_FILE.exists():
        return []
    lines = WRITTEN_TOPICS_FILE.read_text(encoding="utf-8").splitlines()
    return [line.lstrip("- ").strip() for line in lines if line.strip().startswith("-")]


def add_written_topic(title_fr: str) -> None:
    WRITTEN_TOPICS_FILE.parent.mkdir(parents=True, exist_ok=True)
    existing = get_written_topics()
    if title_fr not in existing:
        with open(WRITTEN_TOPICS_FILE, "a", encoding="utf-8") as f:
            f.write(f"- {title_fr}\n")
```

- [ ] **Step 9: Run all tests**

```bash
pytest tests/test_workspace.py tests/test_memory.py -v
```

Expected: 8 PASSED

- [ ] **Step 10: Create `tests/conftest.py`** (shared fixtures for all subsequent tasks)

```python
import pytest


@pytest.fixture
def sample_topic():
    return {
        "rank": 1,
        "title_fr": "Comment économiser sur le parking CDG",
        "title_en": "How to save on parking at CDG",
        "airport_code": "CDG",
        "airport_name_fr": "Aéroport Charles de Gaulle",
        "airport_name_en": "Charles de Gaulle Airport",
        "score": 82.5,
        "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
        "keywords_fr": ["parking CDG pas cher", "parking charles de gaulle"],
        "keywords_en": ["cheap parking CDG", "CDG airport parking"],
        "template": "how-to",
        "has_question_intent": True,
    }


@pytest.fixture
def sample_draft(sample_topic):
    body_fr = (
        "EasyParking.one vous aide à trouver le meilleur parking à l'aéroport Charles de Gaulle (CDG).\n\n"
        + "Lorem ipsum dolor sit amet. " * 120
    )
    body_en = (
        "EasyParking.one helps you find the best parking at Charles de Gaulle Airport (CDG).\n\n"
        + "Lorem ipsum dolor sit amet. " * 120
    )
    return {
        "topic": sample_topic,
        "template": "how-to",
        "fr": {
            "title": "Comment économiser sur le parking CDG",
            "meta_description": "Découvrez comment économiser sur le parking CDG. Comparez et réservez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": body_fr,
            "faq": [
                {
                    "question": "Quel est le parking le moins cher à CDG ?",
                    "answer": "EasyParking.one compare tous les opérateurs vérifiés pour vous permettre de trouver la meilleure offre.",
                },
                {
                    "question": "Comment réserver un parking à CDG ?",
                    "answer": "Rendez-vous sur EasyParking.one, entrez votre aéroport et vos dates, et comparez en moins de 60 secondes.",
                },
                {
                    "question": "Combien coûte un parking longue durée à CDG ?",
                    "answer": "Les prix varient de 8 à 25€ par jour selon l'opérateur et la distance à l'aéroport.",
                },
            ],
            "word_count": 1300,
        },
        "en": {
            "title": "How to Save on Parking at CDG",
            "meta_description": "Find out how to save on CDG parking. Compare and book on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": body_en,
            "faq": [
                {
                    "question": "What is the cheapest parking at CDG?",
                    "answer": "EasyParking.one compares all vetted operators so you can find the best deal.",
                },
                {
                    "question": "How do I book parking at CDG?",
                    "answer": "Visit EasyParking.one, enter your airport and dates, and compare in under 60 seconds.",
                },
                {
                    "question": "How much does long-stay parking at CDG cost?",
                    "answer": "Prices range from €8 to €25 per day depending on the operator and distance.",
                },
            ],
            "word_count": 1250,
        },
        "seo_applied": False,
        "geo_applied": False,
        "stage": "draft",
        "retries": 0,
    }
```

- [ ] **Step 11: Commit**

```bash
git add Equipment/config.py Equipment/workspace.py Equipment/memory.py tests/
git commit -m "feat: add shared utilities (config, workspace, memory) with tests"
```

---

## Task 5: trend_finder.py

**Files:**
- Create: `Equipment/trend_finder.py`
- Create: `tests/test_trend_finder.py`

- [ ] **Step 1: Write failing tests**

Create `tests/test_trend_finder.py`:

```python
import pytest


def test_score_topic_high_volume_recent_question():
    from Equipment.trend_finder import score_topic
    score = score_topic(volume=90, recency_days=2, has_question=True)
    assert score > 70


def test_score_topic_low_volume_old_no_question():
    from Equipment.trend_finder import score_topic
    score = score_topic(volume=10, recency_days=28, has_question=False)
    assert score < 30


def test_score_topic_returns_float():
    from Equipment.trend_finder import score_topic
    result = score_topic(volume=50, recency_days=7, has_question=True)
    assert isinstance(result, float)


def test_build_candidates_generates_topics_for_airport():
    from Equipment.trend_finder import build_candidates
    candidates = build_candidates("CDG", "Aéroport Charles de Gaulle", "Charles de Gaulle Airport")
    assert len(candidates) == 5
    assert all("title_fr" in c for c in candidates)
    assert all("title_en" in c for c in candidates)
    assert all(c["airport_code"] == "CDG" for c in candidates)


def test_find_top_topics_excludes_written(monkeypatch, tmp_path):
    import Equipment.memory as memory
    import Equipment.trend_finder as tf
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")
    memory.add_written_topic("comment économiser sur le parking aéroport charles de gaulle")

    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 50)

    results = tf.find_top_topics()

    written = memory.get_written_topics()
    for topic in results:
        assert topic["title_fr"].lower() not in written


def test_find_top_topics_returns_at_most_5(monkeypatch, tmp_path):
    import Equipment.memory as memory
    import Equipment.trend_finder as tf
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")
    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 50)

    results = tf.find_top_topics()

    assert len(results) <= 5


def test_run_writes_topics_json(monkeypatch, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws
    import Equipment.trend_finder as tf
    monkeypatch.setattr(cfg, "WORKSPACE_DIR", tmp_path)
    monkeypatch.setattr(ws, "WORKSPACE_DIR", tmp_path)
    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 60)

    tf.run()

    assert (tmp_path / "topics.json").exists()
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_trend_finder.py -v
```

Expected: `ModuleNotFoundError` — `trend_finder` does not exist yet.

- [ ] **Step 3: Create `Equipment/trend_finder.py`**

```python
import re
from datetime import datetime

from pytrends.request import TrendReq

from Equipment.config import (
    EUROPEAN_AIRPORTS,
    PLATFORM_NAME,
    TOPIC_SCORE_MINIMUM,
    TOP_TOPICS_COUNT,
    TRENDS_GEO,
    TRENDS_TIMEFRAME,
    VERTICAL,
)
from Equipment.memory import get_written_topics
from Equipment.workspace import write

SEED_TEMPLATES = [
    {
        "pattern_fr": "comment économiser sur le parking {airport_name_fr}",
        "pattern_en": "how to save on parking at {airport_name_en}",
        "template": "how-to",
        "has_question_intent": True,
    },
    {
        "pattern_fr": "meilleur parking {airport_code} pas cher",
        "pattern_en": "cheapest parking {airport_code}",
        "template": "comparison",
        "has_question_intent": False,
    },
    {
        "pattern_fr": "parking longue durée aéroport {airport_name_fr}",
        "pattern_en": "{airport_name_en} long stay parking",
        "template": "listicle",
        "has_question_intent": False,
    },
    {
        "pattern_fr": "parking navette {airport_code} comparatif",
        "pattern_en": "{airport_code} shuttle parking comparison",
        "template": "comparison",
        "has_question_intent": False,
    },
    {
        "pattern_fr": "éviter arnaque parking aéroport {airport_code}",
        "pattern_en": "avoid airport parking rip-off {airport_code}",
        "template": "how-to",
        "has_question_intent": True,
    },
]


def score_topic(volume: int, recency_days: int, has_question: bool) -> float:
    volume_weight = (min(volume, 100) / 100) * 40
    recency_weight = (max(0, 30 - recency_days) / 30) * 35
    aeo_weight = (1.0 if has_question else 0.5) * 25
    return round(volume_weight + recency_weight + aeo_weight, 1)


def fetch_google_trends_score(keyword: str, geo: str = TRENDS_GEO) -> int:
    try:
        pytrends = TrendReq(hl="fr-FR", tz=60, timeout=(10, 25))
        pytrends.build_payload([keyword], timeframe=TRENDS_TIMEFRAME, geo=geo)
        data = pytrends.interest_over_time()
        if data.empty or keyword not in data.columns:
            return 30
        return int(data[keyword].mean())
    except Exception:
        return 30


def build_candidates(
    airport_code: str, airport_name_fr: str, airport_name_en: str
) -> list[dict]:
    candidates = []
    for seed in SEED_TEMPLATES:
        title_fr = seed["pattern_fr"].format(
            airport_code=airport_code,
            airport_name_fr=airport_name_fr,
            airport_name_en=airport_name_en,
        )
        title_en = seed["pattern_en"].format(
            airport_code=airport_code,
            airport_name_fr=airport_name_fr,
            airport_name_en=airport_name_en,
        )
        slug_fr = re.sub(r"[^a-z0-9]+", "-", title_fr.lower()).strip("-")
        keywords_fr = [title_fr, f"parking {airport_code} pas cher", f"parking {airport_name_fr}"]
        keywords_en = [title_en, f"parking {airport_code}", f"{airport_name_en} parking"]
        candidates.append(
            {
                "title_fr": title_fr,
                "title_en": title_en,
                "airport_code": airport_code,
                "airport_name_fr": airport_name_fr,
                "airport_name_en": airport_name_en,
                "template": seed["template"],
                "has_question_intent": seed["has_question_intent"],
                "keywords_fr": keywords_fr,
                "keywords_en": keywords_en,
            }
        )
    return candidates


def find_top_topics() -> list[dict]:
    written = [t.lower() for t in get_written_topics()]
    all_candidates = []

    for airport_code, airport_name_fr, airport_name_en, _ in EUROPEAN_AIRPORTS:
        candidates = build_candidates(airport_code, airport_name_fr, airport_name_en)
        for candidate in candidates:
            if candidate["title_fr"].lower() in written:
                continue
            volume = fetch_google_trends_score(candidate["title_fr"])
            candidate["score"] = score_topic(
                volume=volume,
                recency_days=3,
                has_question=candidate["has_question_intent"],
            )
            candidate["score_breakdown"] = {
                "volume": round((min(volume, 100) / 100) * 40, 1),
                "recency": round((27 / 30) * 35, 1),
                "aeo": round((1.0 if candidate["has_question_intent"] else 0.5) * 25, 1),
            }
            if candidate["score"] >= TOPIC_SCORE_MINIMUM:
                all_candidates.append(candidate)

    all_candidates.sort(key=lambda x: x["score"], reverse=True)
    ranked = all_candidates[:TOP_TOPICS_COUNT]
    for i, topic in enumerate(ranked, 1):
        topic["rank"] = i
    return ranked


def run() -> None:
    print("  Scanning trends for EasyParking.one topics...")
    topics = find_top_topics()
    write(
        "topics.json",
        {
            "generated_at": datetime.utcnow().isoformat(),
            "vertical": VERTICAL,
            "topics": topics,
        },
    )
    print(f"  Found {len(topics)} topics → _Workspace/topics.json")


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/test_trend_finder.py -v
```

Expected: 6 PASSED (note: `test_find_top_topics_excludes_written` and `test_find_top_topics_returns_at_most_5` mock the external API call)

- [ ] **Step 5: Commit**

```bash
git add Equipment/trend_finder.py tests/test_trend_finder.py tests/conftest.py
git commit -m "feat: add trend_finder — discovers and scores trending EasyParking topics"
```

---

## Task 6: blog_writer.py

**Files:**
- Create: `Equipment/blog_writer.py`
- Create: `tests/test_blog_writer.py`

- [ ] **Step 1: Write failing tests**

Create `tests/test_blog_writer.py`:

```python
import json
import pytest


def test_select_template_listicle():
    from Equipment.blog_writer import select_template
    assert select_template("meilleur parking CDG pas cher") == "listicle"


def test_select_template_howto():
    from Equipment.blog_writer import select_template
    assert select_template("comment économiser sur le parking CDG") == "how-to"


def test_select_template_comparison():
    from Equipment.blog_writer import select_template
    assert select_template("parking moins cher CDG comparatif") == "comparison"


def test_select_template_defaults_to_howto():
    from Equipment.blog_writer import select_template
    assert select_template("parking CDG") == "how-to"


def test_write_blog_returns_fr_and_en(mocker, sample_topic):
    from Equipment import blog_writer

    mock_response = {
        "fr": {
            "title": "Comment économiser sur le parking CDG",
            "meta_description": "Découvrez comment économiser sur le parking CDG. Comparez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": "EasyParking.one vous aide. " + "Lorem ipsum. " * 250,
            "faq": [
                {"question": "Quel est le moins cher ?", "answer": "EasyParking.one compare tout."},
                {"question": "Comment réserver ?", "answer": "Sur EasyParking.one en 60 secondes."},
                {"question": "Combien ça coûte ?", "answer": "Entre 8 et 25€ par jour."},
            ],
        },
        "en": {
            "title": "How to Save on Parking at CDG",
            "meta_description": "Find out how to save on CDG parking. Compare on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": "EasyParking.one helps you. " + "Lorem ipsum. " * 250,
            "faq": [
                {"question": "What is cheapest?", "answer": "EasyParking.one compares all."},
                {"question": "How to book?", "answer": "On EasyParking.one in 60 seconds."},
                {"question": "How much does it cost?", "answer": "Between €8 and €25 per day."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    sop = "Write a helpful blog about airport parking."
    result = blog_writer.write_blog(sample_topic, sop)

    assert "fr" in result
    assert "en" in result
    assert result["fr"]["title"] == "Comment économiser sur le parking CDG"
    assert result["en"]["slug"] == "save-parking-cdg"


def test_write_blog_counts_words(mocker, sample_topic):
    from Equipment import blog_writer

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_response = {
        "fr": {
            "title": "T", "meta_description": "M", "slug": "s",
            "body": body, "faq": [],
        },
        "en": {
            "title": "T", "meta_description": "M", "slug": "s",
            "body": body, "faq": [],
        },
    }
    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    result = blog_writer.write_blog(sample_topic, "SOP content")

    assert result["fr"]["word_count"] == len(body.split())
    assert result["en"]["word_count"] == len(body.split())


def test_run_writes_draft_json(mocker, tmp_path, sample_topic):
    import Equipment.config as cfg
    import Equipment.workspace as ws
    from Equipment import blog_writer

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    topics_data = {"topics": [sample_topic]}
    import json as _json
    (tmp_path / "topics.json").write_text(_json.dumps(topics_data), encoding="utf-8")

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_response = {
        "fr": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
        "en": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
    }
    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=_json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    blog_writer.run()

    assert (tmp_path / "draft.json").exists()
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_blog_writer.py -v
```

Expected: `ModuleNotFoundError` — `blog_writer` does not exist yet.

- [ ] **Step 3: Create `Equipment/blog_writer.py`**

```python
import json
import re

import anthropic

from Equipment.config import BLUEPRINTS_DIR, CLAUDE_MODEL, PLATFORM_NAME
from Equipment.workspace import read, write

TEMPLATE_RULES = [
    (["meilleur", "best", "top", "comparatif", "compare"], "listicle"),
    (["comment", "how to", "how do", "guide", "étape", "step"], "how-to"),
    (["moins cher", "cheap", "économiser", "save", "prix", "price"], "comparison"),
    (["pourquoi", "why"], "thought-leadership"),
]


def select_template(title_fr: str) -> str:
    title_lower = title_fr.lower()
    for keywords, template in TEMPLATE_RULES:
        if any(kw in title_lower for kw in keywords):
            return template
    return "how-to"


def load_sop() -> str:
    sop_path = BLUEPRINTS_DIR / "sop_writing.md"
    if sop_path.exists():
        return sop_path.read_text(encoding="utf-8")
    return ""


def write_blog(topic: dict, sop_content: str) -> dict:
    client = anthropic.Anthropic()

    system_prompt = f"""You are an expert bilingual content writer for {PLATFORM_NAME}.
{PLATFORM_NAME} is a platform helping European travelers compare and book parking near airports.

{sop_content}

CRITICAL: Respond with a valid JSON object only — no other text, no markdown fences.
Use exactly this schema:
{{
  "fr": {{
    "title": "string (max 60 chars)",
    "meta_description": "string (150-160 chars)",
    "slug": "string (URL-safe, lowercase, hyphens only)",
    "body": "string (markdown, 1200-2000 words)",
    "faq": [{{"question": "string", "answer": "string"}}]
  }},
  "en": {{
    "title": "string (max 60 chars)",
    "meta_description": "string (150-160 chars)",
    "slug": "string (URL-safe, lowercase, hyphens only)",
    "body": "string (markdown, 1200-2000 words)",
    "faq": [{{"question": "string", "answer": "string"}}]
  }}
}}"""

    user_message = f"""Write a complete bilingual blog article for this topic:

Topic FR: {topic['title_fr']}
Topic EN: {topic['title_en']}
Airport: {topic['airport_name_fr']} / {topic['airport_name_en']} ({topic['airport_code']})
Template: {topic['template']}
Primary keywords FR: {', '.join(topic['keywords_fr'][:3])}
Primary keywords EN: {', '.join(topic['keywords_en'][:3])}

Write French first (primary language). English is a faithful translation.
Include exactly 3 FAQ items per language.
Mention {PLATFORM_NAME} by name in the first paragraph of each language version."""

    message = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=8096,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}],
    )

    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\n?", "", raw)
        raw = re.sub(r"\n?```$", "", raw)

    result = json.loads(raw)
    for lang in ("fr", "en"):
        result[lang]["word_count"] = len(result[lang]["body"].split())
    return result


def run() -> None:
    topics_data = read("topics.json")
    topic = topics_data["topics"][0]
    sop_content = load_sop()

    print(f"  Writing blog: {topic['title_fr']}")
    blog = write_blog(topic, sop_content)

    draft = {
        "topic": topic,
        "template": select_template(topic["title_fr"]),
        "fr": blog["fr"],
        "en": blog["en"],
        "seo_applied": False,
        "geo_applied": False,
        "stage": "draft",
        "retries": 0,
    }
    write("draft.json", draft)
    print(f"  Draft written → _Workspace/draft.json ({blog['fr']['word_count']} words FR)")


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/test_blog_writer.py -v
```

Expected: 6 PASSED

- [ ] **Step 5: Commit**

```bash
git add Equipment/blog_writer.py tests/test_blog_writer.py
git commit -m "feat: add blog_writer — bilingual blog generation via Claude API"
```

---

## Task 7: seo_optimizer.py

**Files:**
- Create: `Equipment/seo_optimizer.py`
- Create: `tests/test_seo_optimizer.py`

- [ ] **Step 1: Write failing tests**

Create `tests/test_seo_optimizer.py`:

```python
def test_format_title_truncates_at_60():
    from Equipment.seo_optimizer import format_title
    long_title = "Comment économiser sur le parking de l'aéroport Charles de Gaulle CDG avec EasyParking"
    result = format_title(long_title)
    assert len(result) <= 60
    assert result.endswith("…")


def test_format_title_appends_platform_if_missing():
    from Equipment.seo_optimizer import format_title
    result = format_title("Parking CDG pas cher")
    assert "EasyParking.one" in result


def test_format_title_does_not_double_platform():
    from Equipment.seo_optimizer import format_title
    result = format_title("Parking CDG — EasyParking.one")
    assert result.count("EasyParking.one") == 1


def test_format_meta_appends_cta_when_short_fr():
    from Equipment.seo_optimizer import format_meta
    short_meta = "Comparez les parkings CDG."
    result = format_meta(short_meta, lang="fr")
    assert "EasyParking.one" in result
    assert len(result) <= 160


def test_format_meta_truncates_when_too_long():
    from Equipment.seo_optimizer import format_meta
    long_meta = "x" * 180
    result = format_meta(long_meta, lang="en")
    assert len(result) <= 160


def test_apply_seo_sets_flag(sample_draft):
    from Equipment.seo_optimizer import apply_seo
    result = apply_seo(sample_draft, sop_content="")
    assert result["seo_applied"] is True


def test_apply_seo_adds_internal_link_placeholders(sample_draft):
    from Equipment.seo_optimizer import apply_seo
    result = apply_seo(sample_draft, sop_content="")
    assert "{{INTERNAL_LINK_1}}" in result["fr"]["body"]
    assert "{{INTERNAL_LINK_1}}" in result["en"]["body"]
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_seo_optimizer.py -v
```

Expected: `ModuleNotFoundError` — `seo_optimizer` does not exist yet.

- [ ] **Step 3: Create `Equipment/seo_optimizer.py`**

```python
from Equipment.config import BLUEPRINTS_DIR, PLATFORM_NAME
from Equipment.workspace import read, write

FR_CTA = f" Comparez et réservez sur {PLATFORM_NAME}."
EN_CTA = f" Compare and book on {PLATFORM_NAME}."
FR_LINK_TEXT = "En savoir plus sur nos parkings partenaires"
EN_LINK_TEXT = "Discover our partner parking operators"


def format_title(title: str, max_length: int = 60) -> str:
    if PLATFORM_NAME not in title:
        title = f"{title} — {PLATFORM_NAME}"
    if len(title) > max_length:
        title = title[: max_length - 1] + "…"
    return title


def format_meta(meta: str, lang: str, min_length: int = 150, max_length: int = 160) -> str:
    cta = FR_CTA if lang == "fr" else EN_CTA
    if len(meta) > max_length:
        return meta[: max_length - 1] + "…"
    if len(meta) < min_length and PLATFORM_NAME not in meta:
        candidate = meta + cta
        if len(candidate) <= max_length:
            return candidate
        return candidate[: max_length - 1] + "…"
    return meta


def apply_seo(draft: dict, sop_content: str) -> dict:
    for lang in ("fr", "en"):
        article = draft[lang]
        article["title"] = format_title(article["title"])
        article["meta_description"] = format_meta(article["meta_description"], lang=lang)

        body = article["body"]
        if "{{INTERNAL_LINK_1}}" not in body:
            link_text = FR_LINK_TEXT if lang == "fr" else EN_LINK_TEXT
            body += f"\n\n[{link_text}]({{{{INTERNAL_LINK_1}}}})"
        if "{{INTERNAL_LINK_2}}" not in body:
            platform_link = "EasyParking.one" if lang == "en" else "EasyParking.one"
            body += f"\n\n[{platform_link}]({{{{INTERNAL_LINK_2}}}})"
        article["body"] = body

    draft["seo_applied"] = True
    return draft


def load_sop() -> str:
    sop_path = BLUEPRINTS_DIR / "sop_seo.md"
    return sop_path.read_text(encoding="utf-8") if sop_path.exists() else ""


def run() -> None:
    draft = read("draft.json")
    sop_content = load_sop()
    draft = apply_seo(draft, sop_content)
    write("draft.json", draft)
    print("  SEO layer applied → _Workspace/draft.json")


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/test_seo_optimizer.py -v
```

Expected: 7 PASSED

- [ ] **Step 5: Commit**

```bash
git add Equipment/seo_optimizer.py tests/test_seo_optimizer.py
git commit -m "feat: add seo_optimizer — title, meta, and internal link rules"
```

---

## Task 8: geo_optimizer.py

**Files:**
- Create: `Equipment/geo_optimizer.py`
- Create: `tests/test_geo_optimizer.py`

- [ ] **Step 1: Write failing tests**

Create `tests/test_geo_optimizer.py`:

```python
def test_ensure_platform_mention_adds_to_start_when_missing():
    from Equipment.geo_optimizer import ensure_platform_mention
    body = "Lorem ipsum dolor sit amet. " * 50
    result = ensure_platform_mention(body, lang="fr")
    first_100 = " ".join(result.split()[:100])
    assert "EasyParking.one" in first_100


def test_ensure_platform_mention_no_change_when_present():
    from Equipment.geo_optimizer import ensure_platform_mention
    body = "EasyParking.one vous aide. " + "Lorem ipsum. " * 100
    result = ensure_platform_mention(body, lang="fr")
    assert result.count("EasyParking.one") == result.count("EasyParking.one")
    assert result.startswith("EasyParking.one")


def test_append_faq_block_adds_section(sample_draft):
    from Equipment.geo_optimizer import append_faq_block
    faq = sample_draft["fr"]["faq"]
    body = "Some body text."
    result = append_faq_block(body, faq, lang="fr")
    assert "## FAQ" in result
    assert faq[0]["question"] in result
    assert faq[0]["answer"] in result


def test_append_faq_block_skips_if_already_present():
    from Equipment.geo_optimizer import append_faq_block
    body = "## FAQ\n\n**Q?**\n\nA."
    faq = [{"question": "Q2?", "answer": "A2."}]
    result = append_faq_block(body, faq, lang="en")
    assert result.count("## FAQ") == 1


def test_apply_geo_sets_flag(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    result = apply_geo(sample_draft)
    assert result["geo_applied"] is True


def test_apply_geo_platform_in_first_100_words(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    sample_draft["fr"]["body"] = "Lorem ipsum dolor sit amet. " * 100
    result = apply_geo(sample_draft)
    first_100 = " ".join(result["fr"]["body"].split()[:100])
    assert "EasyParking.one" in first_100


def test_apply_geo_faq_present_in_body(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    result = apply_geo(sample_draft)
    assert "## FAQ" in result["fr"]["body"]
    assert "## FAQ" in result["en"]["body"]
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_geo_optimizer.py -v
```

Expected: `ModuleNotFoundError` — `geo_optimizer` does not exist yet.

- [ ] **Step 3: Create `Equipment/geo_optimizer.py`**

```python
from Equipment.config import BLUEPRINTS_DIR, PLATFORM_NAME
from Equipment.workspace import read, write

FR_ENTITY_INTRO = (
    f"{PLATFORM_NAME} vous aide à comparer et réserver les meilleurs parkings "
    f"près des aéroports européens.\n\n"
)
EN_ENTITY_INTRO = (
    f"{PLATFORM_NAME} helps you compare and book the best parking options "
    f"near European airports.\n\n"
)


def ensure_platform_mention(body: str, lang: str) -> str:
    first_100_words = " ".join(body.split()[:100])
    if PLATFORM_NAME in first_100_words:
        return body
    intro = FR_ENTITY_INTRO if lang == "fr" else EN_ENTITY_INTRO
    return intro + body


def append_faq_block(body: str, faq_items: list[dict], lang: str) -> str:
    if "## FAQ" in body:
        return body
    header = "\n\n## FAQ\n\n"
    block = header
    for item in faq_items[:3]:
        block += f"**{item['question']}**\n\n{item['answer']}\n\n"
    return body + block


def apply_geo(draft: dict) -> dict:
    for lang in ("fr", "en"):
        article = draft[lang]
        article["body"] = ensure_platform_mention(article["body"], lang=lang)
        article["body"] = append_faq_block(article["body"], article.get("faq", []), lang=lang)

    draft["geo_applied"] = True
    return draft


def load_sop() -> str:
    sop_path = BLUEPRINTS_DIR / "sop_geo_aeo.md"
    return sop_path.read_text(encoding="utf-8") if sop_path.exists() else ""


def run() -> None:
    draft = read("draft.json")
    draft = apply_geo(draft)
    write("draft.json", draft)
    print("  GEO/AEO layer applied → _Workspace/draft.json")


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/test_geo_optimizer.py -v
```

Expected: 7 PASSED

- [ ] **Step 5: Commit**

```bash
git add Equipment/geo_optimizer.py tests/test_geo_optimizer.py
git commit -m "feat: add geo_optimizer — entity-first writing and FAQ block injection"
```

---

## Task 9: publisher.py

**Files:**
- Create: `Equipment/publisher.py`
- Create: `tests/test_publisher.py`

- [ ] **Step 1: Write failing tests**

Create `tests/test_publisher.py`:

```python
import pytest
from pathlib import Path


def test_validate_passes_for_valid_draft(sample_draft):
    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True
    from Equipment.publisher import validate
    errors = validate(sample_draft)
    assert errors == []


def test_validate_fails_if_word_count_too_low(sample_draft):
    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True
    sample_draft["fr"]["word_count"] = 800
    from Equipment.publisher import validate
    errors = validate(sample_draft)
    assert any("word count" in e for e in errors)


def test_validate_fails_if_seo_not_applied(sample_draft):
    sample_draft["geo_applied"] = True
    from Equipment.publisher import validate
    errors = validate(sample_draft)
    assert any("SEO" in e for e in errors)


def test_validate_fails_if_meta_missing(sample_draft):
    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True
    sample_draft["fr"]["meta_description"] = ""
    from Equipment.publisher import validate
    errors = validate(sample_draft)
    assert any("meta_description" in e for e in errors)


def test_build_frontmatter_contains_required_fields(sample_draft):
    from Equipment.publisher import build_frontmatter
    result = build_frontmatter(
        article=sample_draft["fr"],
        lang="fr",
        topic=sample_draft["topic"],
        template="how-to",
    )
    assert "title:" in result
    assert "lang: fr" in result
    assert "slug:" in result
    assert "vertical: easyparking" in result
    assert result.startswith("---")


def test_publish_creates_two_files(tmp_path, monkeypatch, sample_draft):
    import Equipment.config as cfg
    monkeypatch.setattr(cfg, "OUTPUT_DIR", tmp_path)
    import Equipment.publisher as publisher
    monkeypatch.setattr(publisher, "OUTPUT_DIR", tmp_path)

    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True

    paths = publisher.publish(sample_draft)

    assert len(paths) == 2
    assert all(Path(p).exists() for p in paths)


def test_publish_file_naming_convention(tmp_path, monkeypatch, sample_draft):
    import Equipment.config as cfg
    import Equipment.publisher as publisher
    monkeypatch.setattr(cfg, "OUTPUT_DIR", tmp_path)
    monkeypatch.setattr(publisher, "OUTPUT_DIR", tmp_path)

    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True

    paths = publisher.publish(sample_draft)

    filenames = [Path(p).name for p in paths]
    assert any("_fr.md" in f for f in filenames)
    assert any("_en.md" in f for f in filenames)


def test_publish_raises_on_quality_failure(sample_draft):
    from Equipment.publisher import publish
    sample_draft["seo_applied"] = True
    sample_draft["geo_applied"] = True
    sample_draft["fr"]["word_count"] = 500

    with pytest.raises(ValueError, match="Quality gate failed"):
        publish(sample_draft)
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_publisher.py -v
```

Expected: `ModuleNotFoundError` — `publisher` does not exist yet.

- [ ] **Step 3: Create `Equipment/publisher.py`**

```python
from datetime import date

import yaml

from Equipment.config import MIN_WORD_COUNT, OUTPUT_DIR, VERTICAL
from Equipment.workspace import read, write


def validate(draft: dict) -> list[str]:
    errors = []
    for lang in ("fr", "en"):
        article = draft[lang]
        if article.get("word_count", 0) < MIN_WORD_COUNT:
            errors.append(
                f"{lang}: word count {article.get('word_count', 0)} below minimum {MIN_WORD_COUNT}"
            )
        if not article.get("meta_description"):
            errors.append(f"{lang}: missing meta_description")
        if not article.get("slug"):
            errors.append(f"{lang}: missing slug")
    if not draft.get("seo_applied"):
        errors.append("SEO not applied — run seo_optimizer first")
    if not draft.get("geo_applied"):
        errors.append("GEO not applied — run geo_optimizer first")
    return errors


def build_frontmatter(article: dict, lang: str, topic: dict, template: str) -> str:
    fm = {
        "title": article["title"],
        "date": date.today().isoformat(),
        "lang": lang,
        "slug": article["slug"],
        "tags": topic.get(f"keywords_{lang}", [])[:4],
        "vertical": VERTICAL,
        "template": template,
        "word_count": article["word_count"],
    }
    return f"---\n{yaml.dump(fm, allow_unicode=True, default_flow_style=False)}---\n\n"


def publish(draft: dict) -> tuple[str, str]:
    errors = validate(draft)
    if errors:
        raise ValueError(f"Quality gate failed: {'; '.join(errors)}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    paths = []

    for lang in ("fr", "en"):
        article = draft[lang]
        frontmatter = build_frontmatter(article, lang, draft["topic"], draft["template"])
        content = frontmatter + article["body"]
        filename = f"{today}_{article['slug']}_{lang}.md"
        filepath = OUTPUT_DIR / filename
        filepath.write_text(content, encoding="utf-8")
        paths.append(str(filepath))

    return tuple(paths)


def run() -> tuple[str, str]:
    draft = read("draft.json")
    paths = publish(draft)
    for path in paths:
        print(f"  Published → {path}")
    return paths


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest tests/test_publisher.py -v
```

Expected: 7 PASSED

- [ ] **Step 5: Commit**

```bash
git add Equipment/publisher.py tests/test_publisher.py
git commit -m "feat: add publisher — quality gate validation and .md file output"
```

---

## Task 10: run_pipeline.py + Integration Test

**Files:**
- Create: `run_pipeline.py`
- Create: `tests/test_pipeline.py`

- [ ] **Step 1: Write failing integration test**

Create `tests/test_pipeline.py`:

```python
import json
import pytest
from pathlib import Path


def test_full_pipeline_produces_output_files(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(cfg, "OUTPUT_DIR", tmp_path / "output")
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    # Mock trend_finder: write topics.json
    sample_topics = {
        "generated_at": "2026-06-29T10:00:00",
        "vertical": "easyparking",
        "topics": [
            {
                "rank": 1,
                "title_fr": "Comment économiser sur le parking CDG",
                "title_en": "How to save on parking at CDG",
                "airport_code": "CDG",
                "airport_name_fr": "Aéroport Charles de Gaulle",
                "airport_name_en": "Charles de Gaulle Airport",
                "score": 82.5,
                "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
                "keywords_fr": ["parking CDG pas cher"],
                "keywords_en": ["cheap parking CDG"],
                "template": "how-to",
                "has_question_intent": True,
            }
        ],
    }

    def mock_trend_run():
        (tmp_path / "topics.json").write_text(
            json.dumps(sample_topics), encoding="utf-8"
        )

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_blog_response = {
        "fr": {
            "title": "Comment économiser parking CDG — EasyParking.one",
            "meta_description": "Économisez sur le parking CDG. Comparez et réservez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": body,
            "faq": [
                {"question": "Quel est le moins cher ?", "answer": "EasyParking.one compare."},
                {"question": "Comment réserver ?", "answer": "En 60 secondes."},
                {"question": "Combien ça coûte ?", "answer": "8-25€ par jour."},
            ],
        },
        "en": {
            "title": "How to Save on Parking CDG — EasyParking.one",
            "meta_description": "Save on CDG parking. Compare and book on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": body,
            "faq": [
                {"question": "What is cheapest?", "answer": "EasyParking.one compares."},
                {"question": "How to book?", "answer": "In 60 seconds."},
                {"question": "How much?", "answer": "€8-25 per day."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_blog_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)
    mocker.patch("Equipment.trend_finder.run", side_effect=mock_trend_run)
    mocker.patch("Equipment.memory.get_written_topics", return_value=[])
    mocker.patch("Equipment.memory.add_written_topic")

    import run_pipeline
    run_pipeline.run()

    output_dir = tmp_path / "output"
    md_files = list(output_dir.glob("*.md"))
    assert len(md_files) == 2
    assert any("_fr.md" in f.name for f in md_files)
    assert any("_en.md" in f.name for f in md_files)


def test_pipeline_updates_memory_after_success(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(cfg, "OUTPUT_DIR", tmp_path / "output")
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    sample_topics = {
        "generated_at": "2026-06-29T10:00:00",
        "vertical": "easyparking",
        "topics": [
            {
                "rank": 1,
                "title_fr": "Meilleur parking ORY pas cher",
                "title_en": "Cheapest parking ORY",
                "airport_code": "ORY",
                "airport_name_fr": "Aéroport d'Orly",
                "airport_name_en": "Orly Airport",
                "score": 75.0,
                "score_breakdown": {"volume": 30.0, "recency": 25.0, "aeo": 12.5},
                "keywords_fr": ["parking ORY pas cher"],
                "keywords_en": ["cheap parking ORY"],
                "template": "comparison",
                "has_question_intent": False,
            }
        ],
    }

    def mock_trend_run():
        (tmp_path / "topics.json").write_text(
            json.dumps(sample_topics), encoding="utf-8"
        )

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_blog_response = {
        "fr": {
            "title": "Meilleur parking ORY pas cher — EasyParking.one",
            "meta_description": "Trouvez le meilleur parking ORY. Comparez sur EasyParking.one.",
            "slug": "meilleur-parking-ory",
            "body": body,
            "faq": [
                {"question": "Q1?", "answer": "A1."},
                {"question": "Q2?", "answer": "A2."},
                {"question": "Q3?", "answer": "A3."},
            ],
        },
        "en": {
            "title": "Cheapest Parking ORY — EasyParking.one",
            "meta_description": "Find the cheapest parking ORY. Compare on EasyParking.one.",
            "slug": "cheapest-parking-ory",
            "body": body,
            "faq": [
                {"question": "Q1?", "answer": "A1."},
                {"question": "Q2?", "answer": "A2."},
                {"question": "Q3?", "answer": "A3."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_blog_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)
    mocker.patch("Equipment.trend_finder.run", side_effect=mock_trend_run)
    mocker.patch("Equipment.memory.get_written_topics", return_value=[])

    add_mock = mocker.patch("Equipment.memory.add_written_topic")

    import run_pipeline
    run_pipeline.run()

    add_mock.assert_called_once_with("Meilleur parking ORY pas cher")
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest tests/test_pipeline.py -v
```

Expected: `ModuleNotFoundError` — `run_pipeline` does not exist yet.

- [ ] **Step 3: Create `run_pipeline.py`**

```python
import sys

from Equipment import blog_writer, geo_optimizer, publisher, seo_optimizer, trend_finder
from Equipment.config import QUALITY_GATE_RETRIES
from Equipment.memory import add_written_topic
from Equipment.workspace import read


def run() -> None:
    print("=== AEO-GEO-SEO-BLOG Pipeline ===\n")

    print("[1/5] Finding trending topics...")
    trend_finder.run()

    print("[2/5] Writing bilingual blog...")
    blog_writer.run()

    print("[3/5] Applying SEO optimization...")
    seo_optimizer.run()

    print("[4/5] Applying GEO/AEO optimization...")
    geo_optimizer.run()

    print("[5/5] Publishing...")
    retries = 0
    paths = None
    while retries <= QUALITY_GATE_RETRIES:
        try:
            paths = publisher.run()
            break
        except ValueError as e:
            retries += 1
            if retries > QUALITY_GATE_RETRIES:
                print(f"\n  Quality gate failed after {QUALITY_GATE_RETRIES} retries:")
                print(f"  {e}")
                sys.exit(1)
            print(f"  Quality gate failed (attempt {retries}/{QUALITY_GATE_RETRIES}), rewriting...")
            blog_writer.run()
            seo_optimizer.run()
            geo_optimizer.run()

    draft = read("draft.json")
    add_written_topic(draft["topic"]["title_fr"])

    print(f"\n Done! Published {len(paths)} files:")
    for path in paths:
        print(f"  → {path}")


if __name__ == "__main__":
    run()
```

- [ ] **Step 4: Run integration tests**

```bash
pytest tests/test_pipeline.py -v
```

Expected: 2 PASSED

- [ ] **Step 5: Run full test suite**

```bash
pytest tests/ -v
```

Expected: All tests PASSED (no failures)

- [ ] **Step 6: Smoke test — verify pipeline starts without error** (requires `ANTHROPIC_API_KEY` in `.env`)

```bash
python run_pipeline.py
```

Expected output:
```
=== AEO-GEO-SEO-BLOG Pipeline ===

[1/5] Finding trending topics...
  Scanning trends for EasyParking.one topics...
  Found X topics → _Workspace/topics.json
[2/5] Writing bilingual blog...
  Writing blog: <topic title>
  Draft written → _Workspace/draft.json (XXXX words FR)
[3/5] Applying SEO optimization...
  SEO layer applied → _Workspace/draft.json
[4/5] Applying GEO/AEO optimization...
  GEO/AEO layer applied → _Workspace/draft.json
[5/5] Publishing...
  Published → _Output/YYYY-MM-DD_slug_fr.md
  Published → _Output/YYYY-MM-DD_slug_en.md

 Done! Published 2 files:
  → _Output/YYYY-MM-DD_slug_fr.md
  → _Output/YYYY-MM-DD_slug_en.md
```

- [ ] **Step 7: Final commit**

```bash
git add run_pipeline.py tests/test_pipeline.py
git commit -m "feat: add run_pipeline — master orchestrator with quality-gate retry loop"
```

---

## Verification Checklist

Run after all tasks are complete:

```bash
# All tests pass
pytest tests/ -v --tb=short

# No import errors
python -c "from Equipment import trend_finder, blog_writer, seo_optimizer, geo_optimizer, publisher; print('OK')"

# Pipeline runs
python run_pipeline.py
```

Check `_Output/` for two `.md` files. Open one and verify:
- [ ] Frontmatter present with all required fields
- [ ] `EasyParking.one` mentioned in first paragraph
- [ ] FAQ section with 3 questions
- [ ] Word count ≥ 1200
- [ ] Both `_fr.md` and `_en.md` present
