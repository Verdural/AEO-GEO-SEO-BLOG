from datetime import datetime, timezone

from pytrends.request import TrendReq

from Equipment.config import (
    EUROPEAN_AIRPORTS,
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
    recency_weight = max(0.0, 1.0 - (recency_days / 7)) * 35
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

    for airport_code, airport_name_fr, airport_name_en, city_fr, city_en in EUROPEAN_AIRPORTS:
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
                "recency": round(max(0.0, 1.0 - (3 / 7)) * 35, 1),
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
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "vertical": VERTICAL,
            "topics": topics,
        },
    )
    print(f"  Found {len(topics)} topics -> _Workspace/topics.json")


if __name__ == "__main__":
    run()
