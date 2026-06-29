import json
import pytest


def test_select_template_listicle():
    from Equipment.blog_writer import select_template
    assert select_template("meilleur parking CDG pas cher") == "listicle"


def test_select_template_howto():
    from Equipment.blog_writer import select_template
    assert select_template("comment économiser sur le parking CDG") == "how-to"


def test_select_template_comparison():
    from Equipment.blog_writer import select_template
    assert select_template("parking moins cher CDG comparatif") == "comparison"


def test_select_template_defaults_to_howto():
    from Equipment.blog_writer import select_template
    assert select_template("parking CDG") == "how-to"


def test_write_blog_returns_fr_and_en(mocker, sample_topic):
    from Equipment import blog_writer

    mock_response = {
        "fr": {
            "title": "Comment économiser sur le parking CDG",
            "meta_description": "Découvrez comment économiser sur le parking CDG. Comparez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": "EasyParking.one vous aide. " + "Lorem ipsum. " * 250,
            "faq": [
                {"question": "Quel est le moins cher ?", "answer": "EasyParking.one compare tout."},
                {"question": "Comment réserver ?", "answer": "Sur EasyParking.one en 60 secondes."},
                {"question": "Combien ça coûte ?", "answer": "Entre 8 et 25€ par jour."},
            ],
        },
        "en": {
            "title": "How to Save on Parking at CDG",
            "meta_description": "Find out how to save on CDG parking. Compare on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": "EasyParking.one helps you. " + "Lorem ipsum. " * 250,
            "faq": [
                {"question": "What is cheapest?", "answer": "EasyParking.one compares all."},
                {"question": "How to book?", "answer": "On EasyParking.one in 60 seconds."},
                {"question": "How much does it cost?", "answer": "Between €8 and €25 per day."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    sop = "Write a helpful blog about airport parking."
    result = blog_writer.write_blog(sample_topic, sop)

    assert "fr" in result
    assert "en" in result
    assert result["fr"]["title"] == "Comment économiser sur le parking CDG"
    assert result["en"]["slug"] == "save-parking-cdg"


def test_write_blog_counts_words(mocker, sample_topic):
    from Equipment import blog_writer

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_response = {
        "fr": {
            "title": "T", "meta_description": "M", "slug": "s",
            "body": body, "faq": [],
        },
        "en": {
            "title": "T", "meta_description": "M", "slug": "s",
            "body": body, "faq": [],
        },
    }
    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    result = blog_writer.write_blog(sample_topic, "SOP content")

    assert result["fr"]["word_count"] == len(body.split())
    assert result["en"]["word_count"] == len(body.split())


def test_run_writes_draft_json(mocker, tmp_path, sample_topic):
    import Equipment.config as cfg
    import Equipment.workspace as ws
    from Equipment import blog_writer

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    topics_data = {"topics": [sample_topic]}
    import json as _json
    (tmp_path / "topics.json").write_text(_json.dumps(topics_data), encoding="utf-8")

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_response = {
        "fr": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
        "en": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
    }
    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=_json.dumps(mock_response))]
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)

    blog_writer.run()

    assert (tmp_path / "draft.json").exists()


def test_run_raises_on_empty_topics(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws
    from Equipment import blog_writer

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    import json as _json
    (tmp_path / "topics.json").write_text(_json.dumps({"topics": []}), encoding="utf-8")

    with pytest.raises(ValueError, match="no topics"):
        blog_writer.run()
