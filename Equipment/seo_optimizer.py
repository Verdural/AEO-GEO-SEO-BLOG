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
    # Only append CTA if meta is short — metas already ≥150 chars are considered complete
    if len(meta) < min_length and PLATFORM_NAME not in meta:
        candidate = meta + cta
        if len(candidate) <= max_length:
            return candidate
        return candidate[: max_length - 1] + "…"
    return meta


def apply_seo(draft: dict, sop_content: str) -> dict:
    if draft.get("seo_applied"):
        return draft
    for lang in ("fr", "en"):
        article = draft[lang]
        article["title"] = format_title(article["title"])
        article["meta_description"] = format_meta(article["meta_description"], lang=lang)

        body = article["body"]
        if "{{INTERNAL_LINK_1}}" not in body:
            link_text = FR_LINK_TEXT if lang == "fr" else EN_LINK_TEXT
            body += f"\n\n[{link_text}]({{{{INTERNAL_LINK_1}}}})"
        if "{{INTERNAL_LINK_2}}" not in body:
            body += f"\n\n[{PLATFORM_NAME}]({{{{INTERNAL_LINK_2}}}})"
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
    print("  SEO layer applied -> _Workspace/draft.json")


if __name__ == "__main__":
    run()
