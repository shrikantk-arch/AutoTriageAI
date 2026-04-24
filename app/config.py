import os
from dotenv import load_dotenv

load_dotenv()

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini")

SN_INSTANCE = os.getenv("SN_INSTANCE")
SN_USERNAME = os.getenv("SN_USERNAME")
SN_PASSWORD = os.getenv("SN_PASSWORD")
SN_TABLE = os.getenv("SN_TABLE", "incident")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
MODELS_DIR = os.path.join(DATA_DIR, 'models')
DECISIONS_LOG = os.path.join(DATA_DIR, 'decisions.jsonl')

os.makedirs(MODELS_DIR, exist_ok=True)
