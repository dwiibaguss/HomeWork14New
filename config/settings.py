
import os
from pathlib import Path
from dotenv import load_dotenv


# Root directory project
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment configuration
ENV_FILE = BASE_DIR / ".env"
load_dotenv(ENV_FILE)


# Application configuration
BASE_URL = os.getenv(
    "BASE_URL",
    "https://qa-practice.com"
)


# Browser configuration
BROWSER = os.getenv(
    "BROWSER",
    "chrome"
).lower()


HEADLESS = os.getenv(
    "HEADLESS",
    "false"
).lower() == "true"


# Selenium configuration
IMPLICIT_WAIT = 0

EXPLICIT_WAIT = 10

# Delay between automation actions (seconds)
ACTION_DELAY = 1

PAGE_LOAD_TIMEOUT = 30
