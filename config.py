import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

print("URL:", SUPABASE_URL)
print("KEY:", SUPABASE_KEY)

START_DATE = "2025-12-10T00:00:00Z"
END_DATE = "2026-02-10T23:59:59Z"

SESSION_ID = "yt_session_2026_batch1"
SCHEMA_VERSION = "1.0"
