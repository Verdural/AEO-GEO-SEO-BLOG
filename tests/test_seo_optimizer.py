def test_format_title_truncates_at_60():
    from Equipment.seo_optimizer import format_title
    long_title = "Comment économiser sur le parking de l'aéroport Charles de Gaulle CDG avec EasyParking"
    result = format_title(long_title)
    assert len(result) <= 60
    assert result.endswith("…")


def test_format_title_appends_platform_if_missing():
    from Equipment.seo_optimizer import format_title
    result = format_title("Parking CDG pas cher")
    assert "EasyParking.one" in result


def test_format_title_does_not_double_platform():
    from Equipment.seo_optimizer import format_title
    result = format_title("Parking CDG — EasyParking.one")
    assert result.count("EasyParking.one") == 1


def test_format_meta_appends_cta_when_short_fr():
    from Equipment.seo_optimizer import format_meta
    short_meta = "Comparez les parkings CDG."
    result = format_meta(short_meta, lang="fr")
    assert "EasyParking.one" in result
    assert len(result) <= 160


def test_format_meta_truncates_when_too_long():
    from Equipment.seo_optimizer import format_meta
    long_meta = "x" * 180
    result = format_meta(long_meta, lang="en")
    assert len(result) <= 160


def test_apply_seo_sets_flag(sample_draft):
    from Equipment.seo_optimizer import apply_seo
    result = apply_seo(sample_draft, sop_content="")
    assert result["seo_applied"] is True


def test_apply_seo_adds_internal_link_placeholders(sample_draft):
    from Equipment.seo_optimizer import apply_seo
    result = apply_seo(sample_draft, sop_content="")
    assert "{{INTERNAL_LINK_1}}" in result["fr"]["body"]
    assert "{{INTERNAL_LINK_1}}" in result["en"]["body"]
    assert "{{INTERNAL_LINK_2}}" in result["fr"]["body"]
    assert "{{INTERNAL_LINK_2}}" in result["en"]["body"]
