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
    sample_draft["fr"]["body"] = "Too short body."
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
    sample_draft["fr"]["body"] = "Too short."

    with pytest.raises(ValueError, match="Quality gate failed"):
        publish(sample_draft)
