import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT_DIR / ".env"

load_dotenv(ENV_PATH)

CMC_API_KEY = os.environ["CMC_API_KEY"]
TIMEOUT_REQUEST = int(os.environ["TIMEOUT_REQUEST"])
