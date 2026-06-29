import pytest


@pytest.fixture
def sample_topic():
    return {
        "rank": 1,
        "title_fr": "Comment économiser sur le parking CDG",
        "title_en": "How to save on parking at CDG",
        "airport_code": "CDG",
        "airport_name_fr": "Aéroport Charles de Gaulle",
        "airport_name_en": "Charles de Gaulle Airport",
        "score": 82.5,
        "score_breakdown": {"volume": 33.0, "recency": 28.0, "aeo": 21.5},
        "keywords_fr": ["parking CDG pas cher", "parking charles de gaulle"],
        "keywords_en": ["cheap parking CDG", "CDG airport parking"],
        "template": "how-to",
        "has_question_intent": True,
    }


@pytest.fixture
def sample_draft(sample_topic):
    body_fr = (
        "EasyParking.one vous aide à trouver le meilleur parking à l'aéroport Charles de Gaulle (CDG).\n\n"
        + "Lorem ipsum dolor sit amet. " * 260
    )
    body_en = (
        "EasyParking.one helps you find the best parking at Charles de Gaulle Airport (CDG).\n\n"
        + "Lorem ipsum dolor sit amet. " * 260
    )
    return {
        "topic": sample_topic,
        "template": "how-to",
        "fr": {
            "title": "Comment économiser sur le parking CDG",
            "meta_description": "Découvrez comment économiser sur le parking CDG. Comparez et réservez sur EasyParking.one.",
            "slug": "economiser-parking-cdg",
            "body": body_fr,
            "faq": [
                {
                    "question": "Quel est le parking le moins cher à CDG ?",
                    "answer": "EasyParking.one compare tous les opérateurs vérifiés pour vous permettre de trouver la meilleure offre.",
                },
                {
                    "question": "Comment réserver un parking à CDG ?",
                    "answer": "Rendez-vous sur EasyParking.one, entrez votre aéroport et vos dates, et comparez en moins de 60 secondes.",
                },
                {
                    "question": "Combien coûte un parking longue durée à CDG ?",
                    "answer": "Les prix varient de 8 à 25€ par jour selon l'opérateur et la distance à l'aéroport.",
                },
            ],
            "word_count": len(body_fr.split()),
        },
        "en": {
            "title": "How to Save on Parking at CDG",
            "meta_description": "Find out how to save on CDG parking. Compare and book on EasyParking.one.",
            "slug": "save-parking-cdg",
            "body": body_en,
            "faq": [
                {
                    "question": "What is the cheapest parking at CDG?",
                    "answer": "EasyParking.one compares all vetted operators so you can find the best deal.",
                },
                {
                    "question": "How do I book parking at CDG?",
                    "answer": "Visit EasyParking.one, enter your airport and dates, and compare in under 60 seconds.",
                },
                {
                    "question": "How much does long-stay parking at CDG cost?",
                    "answer": "Prices range from €8 to €25 per day depending on the operator and distance.",
                },
            ],
            "word_count": len(body_en.split()),
        },
        "seo_applied": False,
        "geo_applied": False,
        "stage": "draft",
        "retries": 0,
    }
