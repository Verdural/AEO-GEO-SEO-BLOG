def test_ensure_platform_mention_adds_to_start_when_missing():
    from Equipment.geo_optimizer import ensure_platform_mention
    body = "Lorem ipsum dolor sit amet. " * 50
    result = ensure_platform_mention(body, lang="fr")
    first_100 = " ".join(result.split()[:100])
    assert "EasyParking.one" in first_100


def test_ensure_platform_mention_no_change_when_present():
    from Equipment.geo_optimizer import ensure_platform_mention
    body = "EasyParking.one vous aide. " + "Lorem ipsum. " * 100
    result = ensure_platform_mention(body, lang="fr")
    assert result == body


def test_ensure_platform_mention_adds_to_start_when_missing_en():
    from Equipment.geo_optimizer import ensure_platform_mention
    body = "Lorem ipsum dolor sit amet. " * 50
    result = ensure_platform_mention(body, lang="en")
    first_100 = " ".join(result.split()[:100])
    assert "EasyParking.one" in first_100


def test_append_faq_block_adds_section(sample_draft):
    from Equipment.geo_optimizer import append_faq_block
    faq = sample_draft["fr"]["faq"]
    body = "Some body text."
    result = append_faq_block(body, faq, lang="fr")
    assert "## FAQ" in result
    assert faq[0]["question"] in result
    assert faq[0]["answer"] in result


def test_append_faq_block_skips_if_already_present():
    from Equipment.geo_optimizer import append_faq_block
    body = "## FAQ\n\n**Q?**\n\nA."
    faq = [{"question": "Q2?", "answer": "A2."}]
    result = append_faq_block(body, faq, lang="en")
    assert result.count("## FAQ") == 1


def test_apply_geo_sets_flag(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    result = apply_geo(sample_draft)
    assert result["geo_applied"] is True


def test_apply_geo_platform_in_first_100_words(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    sample_draft["fr"]["body"] = "Lorem ipsum dolor sit amet. " * 100
    result = apply_geo(sample_draft)
    first_100 = " ".join(result["fr"]["body"].split()[:100])
    assert "EasyParking.one" in first_100


def test_apply_geo_faq_present_in_body(sample_draft):
    from Equipment.geo_optimizer import apply_geo
    result = apply_geo(sample_draft)
    assert "## FAQ" in result["fr"]["body"]
    assert "## FAQ" in result["en"]["body"]
