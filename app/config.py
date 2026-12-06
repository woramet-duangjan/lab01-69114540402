import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "textkit")
API_KEY = os.getenv("API_KEY", "")
MAX_WORDS = int(os.getenv("MAX_WORDS", "5"))
STUDENT_ID = os.getenv("STUDENT_ID", "")