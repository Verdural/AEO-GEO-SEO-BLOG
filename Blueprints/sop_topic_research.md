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
| éviter arnaque parking aéroport {airport_code} | avoid airport parking rip-off {airport_code} | how-to | true |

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
