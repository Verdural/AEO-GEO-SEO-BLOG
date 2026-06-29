import pytest


def test_score_topic_high_volume_recent_question():
    from Equipment.trend_finder import score_topic
    score = score_topic(volume=90, recency_days=2, has_question=True)
    assert score > 70


def test_score_topic_low_volume_old_no_question():
    from Equipment.trend_finder import score_topic
    score = score_topic(volume=10, recency_days=28, has_question=False)
    assert score < 30


def test_score_topic_returns_float():
    from Equipment.trend_finder import score_topic
    result = score_topic(volume=50, recency_days=7, has_question=True)
    assert isinstance(result, float)


def test_build_candidates_generates_topics_for_airport():
    from Equipment.trend_finder import build_candidates
    candidates = build_candidates("CDG", "Aéroport Charles de Gaulle", "Charles de Gaulle Airport")
    assert len(candidates) == 5
    assert all("title_fr" in c for c in candidates)
    assert all("title_en" in c for c in candidates)
    assert all(c["airport_code"] == "CDG" for c in candidates)


def test_find_top_topics_excludes_written(monkeypatch, tmp_path):
    import Equipment.memory as memory
    import Equipment.trend_finder as tf
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")
    memory.add_written_topic("comment économiser sur le parking aéroport charles de gaulle")

    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 50)

    results = tf.find_top_topics()

    written = memory.get_written_topics()
    for topic in results:
        assert topic["title_fr"].lower() not in written


def test_find_top_topics_returns_at_most_5(monkeypatch, tmp_path):
    import Equipment.memory as memory
    import Equipment.trend_finder as tf
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")
    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 50)

    results = tf.find_top_topics()

    assert len(results) <= 5


def test_run_writes_topics_json(monkeypatch, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws
    import Equipment.trend_finder as tf
    monkeypatch.setattr(cfg, "WORKSPACE_DIR", tmp_path)
    monkeypatch.setattr(ws, "WORKSPACE_DIR", tmp_path)
    monkeypatch.setattr(tf, "fetch_google_trends_score", lambda kw, geo="FR": 60)

    tf.run()

    assert (tmp_path / "topics.json").exists()
