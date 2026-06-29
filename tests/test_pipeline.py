import json


def test_full_pipeline_produces_output_files(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(cfg, "OUTPUT_DIR", tmp_path / "output")
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    # Mock trend_finder: write topics.json
    sample_topics = {
        "generated_at": "2026-06-29T10:00:00",
        "vertical": "easyparking",
        "topics": [
            {
                "rank": 1,
                "title_fr": "Comment économiser sur le parking CDG",
                "title_en": "How to save on parking at CDG",
                "airport_code": "CDG",
                "airport_name_fr": "Aéroport Charles de Gaulle",
                "airport_name_en": "Charles de Gaulle Airport",
                "score": 82.5,
                "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
                "keywords_fr": ["parking CDG pas cher"],
                "keywords_en": ["cheap parking CDG"],
                "template": "how-to",
                "has_question_intent": True,
            }
        ],
    }

    def mock_trend_run():
        (tmp_path / "topics.json").write_text(
            json.dumps(sample_topics), encoding="utf-8"
        )

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_blog_response = {
        "fr": {
            "title": "Comment économiser parking CDG — EasyParking.one",
            "meta_description": "Économisez sur le parking CDG. Comparez et réservez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": body,
            "faq": [
                {"question": "Quel est le moins cher ?", "answer": "EasyParking.one compare."},
                {"question": "Comment réserver ?", "answer": "En 60 secondes."},
                {"question": "Combien ça coûte ?", "answer": "8-25€ par jour."},
            ],
        },
        "en": {
            "title": "How to Save on Parking CDG — EasyParking.one",
            "meta_description": "Save on CDG parking. Compare and book on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": body,
            "faq": [
                {"question": "What is cheapest?", "answer": "EasyParking.one compares."},
                {"question": "How to book?", "answer": "In 60 seconds."},
                {"question": "How much?", "answer": "€8-25 per day."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_blog_response))]
    mock_message.stop_reason = "end_turn"
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)
    mocker.patch("Equipment.trend_finder.run", side_effect=mock_trend_run)
    mocker.patch("Equipment.memory.get_written_topics", return_value=[])
    mocker.patch("Equipment.memory.add_written_topic")

    import Equipment.publisher as pub
    mocker.patch.object(pub, "OUTPUT_DIR", tmp_path / "output")

    import run_pipeline
    run_pipeline.run()

    output_dir = tmp_path / "output"
    md_files = list(output_dir.glob("*.md"))
    assert len(md_files) == 2
    assert any("_fr.md" in f.name for f in md_files)
    assert any("_en.md" in f.name for f in md_files)


def test_pipeline_updates_memory_after_success(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(cfg, "OUTPUT_DIR", tmp_path / "output")
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    sample_topics = {
        "generated_at": "2026-06-29T10:00:00",
        "vertical": "easyparking",
        "topics": [
            {
                "rank": 1,
                "title_fr": "Meilleur parking ORY pas cher",
                "title_en": "Cheapest parking ORY",
                "airport_code": "ORY",
                "airport_name_fr": "Aéroport d'Orly",
                "airport_name_en": "Orly Airport",
                "score": 75.0,
                "score_breakdown": {"volume": 30.0, "recency": 25.0, "aeo": 12.5},
                "keywords_fr": ["parking ORY pas cher"],
                "keywords_en": ["cheap parking ORY"],
                "template": "comparison",
                "has_question_intent": False,
            }
        ],
    }

    def mock_trend_run():
        (tmp_path / "topics.json").write_text(
            json.dumps(sample_topics), encoding="utf-8"
        )

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_blog_response = {
        "fr": {
            "title": "Meilleur parking ORY pas cher — EasyParking.one",
            "meta_description": "Trouvez le meilleur parking ORY. Comparez sur EasyParking.one.",
            "slug": "meilleur-parking-ory",
            "body": body,
            "faq": [
                {"question": "Q1?", "answer": "A1."},
                {"question": "Q2?", "answer": "A2."},
                {"question": "Q3?", "answer": "A3."},
            ],
        },
        "en": {
            "title": "Cheapest Parking ORY — EasyParking.one",
            "meta_description": "Find the cheapest parking ORY. Compare on EasyParking.one.",
            "slug": "cheapest-parking-ory",
            "body": body,
            "faq": [
                {"question": "Q1?", "answer": "A1."},
                {"question": "Q2?", "answer": "A2."},
                {"question": "Q3?", "answer": "A3."},
            ],
        },
    }

    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_blog_response))]
    mock_message.stop_reason = "end_turn"
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)
    mocker.patch("Equipment.trend_finder.run", side_effect=mock_trend_run)
    mocker.patch("Equipment.memory.get_written_topics", return_value=[])

    import Equipment.publisher as pub
    mocker.patch.object(pub, "OUTPUT_DIR", tmp_path / "output")

    import run_pipeline
    add_mock = mocker.patch.object(run_pipeline, "add_written_topic")
    run_pipeline.run()

    add_mock.assert_called_once_with("Meilleur parking ORY pas cher")


def test_pipeline_exits_on_quality_gate_exhaustion(mocker, tmp_path):
    import Equipment.config as cfg
    import Equipment.workspace as ws

    mocker.patch.object(cfg, "WORKSPACE_DIR", tmp_path)
    mocker.patch.object(cfg, "OUTPUT_DIR", tmp_path / "output")
    mocker.patch.object(ws, "WORKSPACE_DIR", tmp_path)

    sample_topics = {
        "generated_at": "2026-06-29T10:00:00",
        "vertical": "easyparking",
        "topics": [
            {
                "rank": 1,
                "title_fr": "Comment économiser sur le parking CDG",
                "title_en": "How to save on parking at CDG",
                "airport_code": "CDG",
                "airport_name_fr": "Aéroport Charles de Gaulle",
                "airport_name_en": "Charles de Gaulle Airport",
                "score": 82.5,
                "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
                "keywords_fr": ["parking CDG pas cher"],
                "keywords_en": ["cheap parking CDG"],
                "template": "how-to",
                "has_question_intent": True,
            }
        ],
    }

    def mock_trend_run():
        (tmp_path / "topics.json").write_text(
            json.dumps(sample_topics), encoding="utf-8"
        )

    body = "EasyParking.one aide. " + "mot " * 1300
    mock_blog_response = {
        "fr": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
        "en": {"title": "T", "meta_description": "M", "slug": "s", "body": body, "faq": []},
    }
    mock_message = mocker.MagicMock()
    mock_message.content = [mocker.MagicMock(text=json.dumps(mock_blog_response))]
    mock_message.stop_reason = "end_turn"
    mock_client = mocker.MagicMock()
    mock_client.messages.create.return_value = mock_message
    mocker.patch("anthropic.Anthropic", return_value=mock_client)
    mocker.patch("Equipment.trend_finder.run", side_effect=mock_trend_run)
    mocker.patch("Equipment.memory.get_written_topics", return_value=[])
    mocker.patch("Equipment.publisher.run", side_effect=ValueError("Quality gate failed: fr: word count too low"))

    import run_pipeline
    import pytest
    with pytest.raises(SystemExit) as exc_info:
        run_pipeline.run()

    assert exc_info.value.code == 1
