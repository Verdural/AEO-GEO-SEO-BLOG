from datetime import date

import yaml

from Equipment.config import MIN_WORD_COUNT, OUTPUT_DIR, VERTICAL
from Equipment.workspace import read, write


def validate(draft: dict) -> list[str]:
    errors = []
    for lang in ("fr", "en"):
        article = draft[lang]
        # Count from actual body — seo/geo stages add content after word_count is set
        actual_count = len(article.get("body", "").split())
        article["word_count"] = actual_count
        if actual_count < MIN_WORD_COUNT:
            errors.append(
                f"{lang}: word count {actual_count} below minimum {MIN_WORD_COUNT}"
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
        print(f"  Published -> {path}")
    return paths


if __name__ == "__main__":
    run()
