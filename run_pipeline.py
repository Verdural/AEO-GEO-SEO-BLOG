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
    paths = None
    # Allow up to QUALITY_GATE_RETRIES rewrite attempts after the initial try
    for attempt in range(QUALITY_GATE_RETRIES + 1):
        try:
            paths = publisher.run()
            break
        except ValueError as e:
            if attempt == QUALITY_GATE_RETRIES:
                print(f"\n  Quality gate failed after {QUALITY_GATE_RETRIES} retries:")
                print(f"  {e}")
                sys.exit(1)
            print(f"  Quality gate failed (attempt {attempt + 1}/{QUALITY_GATE_RETRIES}), rewriting...")
            blog_writer.run()
            seo_optimizer.run()
            geo_optimizer.run()

    draft = read("draft.json")
    add_written_topic(draft["topic"]["title_fr"])

    print(f"\n Done! Published {len(paths)} files:")
    for path in paths:
        print(f"  -> {path}")


if __name__ == "__main__":
    run()
