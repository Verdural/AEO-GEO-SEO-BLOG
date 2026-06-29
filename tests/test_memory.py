def test_get_written_topics_returns_empty_list_when_file_missing(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    result = memory.get_written_topics()

    assert result == []


def test_add_written_topic_creates_file(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Comment économiser sur le parking CDG")

    assert (tmp_path / "written_topics.md").exists()


def test_add_written_topic_appears_in_get(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Comment économiser sur le parking CDG")
    result = memory.get_written_topics()

    assert "Comment économiser sur le parking CDG" in result


def test_add_written_topic_no_duplicates(tmp_path, monkeypatch):
    import Equipment.memory as memory
    monkeypatch.setattr(memory, "WRITTEN_TOPICS_FILE", tmp_path / "written_topics.md")

    memory.add_written_topic("Meilleur parking CDG")
    memory.add_written_topic("Meilleur parking CDG")
    result = memory.get_written_topics()

    assert result.count("Meilleur parking CDG") == 1
