from Equipment.config import MEMORY_DIR

WRITTEN_TOPICS_FILE = MEMORY_DIR / "written_topics.md"


def get_written_topics() -> list[str]:
    if not WRITTEN_TOPICS_FILE.exists():
        return []
    lines = WRITTEN_TOPICS_FILE.read_text(encoding="utf-8").splitlines()
    return [line.removeprefix("- ").strip() for line in lines if line.strip().startswith("-")]


def add_written_topic(title_fr: str) -> None:
    WRITTEN_TOPICS_FILE.parent.mkdir(parents=True, exist_ok=True)
    existing = get_written_topics()
    if title_fr not in existing:
        with open(WRITTEN_TOPICS_FILE, "a", encoding="utf-8") as f:
            f.write(f"- {title_fr}\n")
