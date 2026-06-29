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
    if draft.get("geo_applied"):
        return draft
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
    print("  GEO/AEO layer applied -> _Workspace/draft.json")


if __name__ == "__main__":
    run()
