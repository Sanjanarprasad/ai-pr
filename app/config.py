import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

print("Loaded token:", GITHUB_TOKEN)

if not GITHUB_TOKEN:
    raise Exception("GITHUB_TOKEN not found in .env")