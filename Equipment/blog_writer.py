import json
import re

import anthropic

from Equipment.config import BLUEPRINTS_DIR, CLAUDE_MODEL, PLATFORM_NAME
from Equipment.workspace import read, write

TEMPLATE_RULES = [
    (["comment", "how to", "how do", "guide", "étape", "step"], "how-to"),
    (["moins cher", "cheap", "économiser", "save", "prix", "price"], "comparison"),
    (["meilleur", "best", "top", "comparatif", "compare"], "listicle"),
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
        max_tokens=16000,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}],
    )

    if message.stop_reason == "max_tokens":
        raise ValueError(
            "Claude response was truncated (max_tokens hit). "
            "Increase max_tokens or reduce requested word count."
        )

    raw = message.content[0].text.strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON object found in Claude response: {raw[:200]!r}")
    try:
        result = json.loads(match.group())
    except json.JSONDecodeError as e:
        raise ValueError(f"Claude returned malformed JSON: {e}") from e
    for lang in ("fr", "en"):
        result[lang]["word_count"] = len(result[lang]["body"].split())
    return result


def run() -> None:
    topics_data = read("topics.json")
    if not topics_data.get("topics"):
        raise ValueError("topics.json contains no topics — run trend_finder first.")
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
    print(f"  Draft written -> _Workspace/draft.json ({blog['fr']['word_count']} words FR)")


if __name__ == "__main__":
    run()
