import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).parent.parent
WORKSPACE_DIR = ROOT / "_Workspace"
OUTPUT_DIR = ROOT / "_Output"
BLUEPRINTS_DIR = ROOT / "Blueprints"
MEMORY_DIR = ROOT / "Architect" / "memory"

VERTICAL = "easyparking"
PLATFORM_NAME = "EasyParking.one"
PLATFORM_URL = "https://easyparking.one"

EUROPEAN_AIRPORTS = [
    ("CDG", "Aéroport Charles de Gaulle", "Charles de Gaulle Airport", "Paris", "Paris"),
    ("ORY", "Aéroport d'Orly", "Orly Airport", "Paris", "Paris"),
    ("LYS", "Aéroport Saint-Exupéry", "Lyon-Saint Exupéry Airport", "Lyon", "Lyon"),
    ("NCE", "Aéroport Côte d'Azur", "Nice Côte d'Azur Airport", "Nice", "Nice"),
    ("MRS", "Aéroport Provence", "Marseille Provence Airport", "Marseille", "Marseille"),
    ("LHR", "Aéroport d'Heathrow", "Heathrow Airport", "Londres", "London"),
    ("LGW", "Aéroport de Gatwick", "Gatwick Airport", "Londres", "London"),
    ("AMS", "Aéroport de Schiphol", "Amsterdam Airport Schiphol", "Amsterdam", "Amsterdam"),
    ("MAD", "Aéroport de Barajas", "Adolfo Suárez Madrid-Barajas Airport", "Madrid", "Madrid"),
    ("BCN", "Aéroport El Prat", "Barcelona El Prat Airport", "Barcelone", "Barcelona"),
    ("FCO", "Aéroport de Fiumicino", "Leonardo da Vinci Airport", "Rome", "Rome"),
    ("BRU", "Aéroport de Zaventem", "Brussels Airport", "Bruxelles", "Brussels"),
    ("LIS", "Aéroport Humberto Delgado", "Lisbon Humberto Delgado Airport", "Lisbonne", "Lisbon"),
]

MIN_WORD_COUNT = 1200
MAX_WORD_COUNT = 2000
QUALITY_GATE_RETRIES = 2
CLAUDE_MODEL = "claude-sonnet-4-6"
TOPIC_SCORE_MINIMUM = 20.0
TOP_TOPICS_COUNT = 5
TRENDS_GEO = "FR"
TRENDS_TIMEFRAME = "now 7-d"

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
