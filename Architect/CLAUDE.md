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
