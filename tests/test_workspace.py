import json
import pytest
from pathlib import Path


def test_write_creates_file(tmp_path, monkeypatch):
    import Equipment.config as cfg
    monkeypatch.setattr(cfg, "WORKSPACE_DIR", tmp_path)
    from Equipment import workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    workspace.write("topics.json", {"topics": []})

    assert (tmp_path / "topics.json").exists()


def test_write_creates_workspace_dir_if_missing(tmp_path, monkeypatch):
    new_dir = tmp_path / "workspace"
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", new_dir)

    workspace.write("test.json", {"key": "value"})

    assert new_dir.exists()
    assert (new_dir / "test.json").exists()


def test_read_returns_dict(tmp_path, monkeypatch):
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    data = {"topics": [{"rank": 1}]}
    (tmp_path / "topics.json").write_text(json.dumps(data), encoding="utf-8")

    result = workspace.read("topics.json")

    assert result == data


def test_write_preserves_unicode(tmp_path, monkeypatch):
    import Equipment.workspace as workspace
    monkeypatch.setattr(workspace, "WORKSPACE_DIR", tmp_path)

    workspace.write("draft.json", {"title": "Aéroport Charles de Gaulle"})

    content = (tmp_path / "draft.json").read_text(encoding="utf-8")
    assert "Aéroport Charles de Gaulle" in content
