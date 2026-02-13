# from supabase import create_client
# from config import SUPABASE_URL, SUPABASE_KEY

# # Initialize Supabase client
# supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# def record_exists(source_id):
#     """Check if a video URL or ID already exists in the DB."""
#     try:
#         response = supabase.table("raw_records").select("source_id").eq("source_id", source_id).execute()
#         return bool(response.data)  # True if exists, False if not
#     except Exception as e:
#         print("Error checking record:", e)
#         return False

# def insert_record(record):
#     """Insert a record into Supabase."""
#     try:
#         response = supabase.table("raw_records").insert(record).execute()
#         if response.data:
#             print("Inserted successfully:", record.get("source_id"))
#             return True
#         else:
#             print("Insert failed:", record)
#             return False
#     except Exception as e:
#         print("Error inserting record:", e)
#         return False







# supabase.py

import traceback
from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY
import time

# Initialize Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Retry decorator
def retry(func, retries=3, delay=2, *args, **kwargs):
    """Retry a function if it fails."""
    for attempt in range(retries):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            traceback.print_exc()
            time.sleep(delay)
    print("All retries failed.")
    return None

def record_exists(source_id: str) -> bool:
    """Check if a video URL or ID already exists in the DB."""
    def _check():
        response = supabase.table("raw_records").select("source_id").eq("source_id", source_id).execute()
        return bool(response.data)
    result = retry(_check)
    return result if result is not None else False

def insert_record(record: dict) -> bool:
    """Insert a record into Supabase."""
    def _insert():
        response = supabase.table("raw_records").insert(record).execute()
        if response.data:
            print("Inserted successfully:", record.get("source_id"))
            return True
        else:
            print("Insert failed:", record)
            return False
    result = retry(_insert)
    return result if result is not None else False

# Test block
if __name__ == "__main__":
    test_id = "abc123"
    test_record = {"source_id": test_id, "title": "Test Video"}

    if not record_exists(test_id):
        insert_record(test_record)
    else:
        print("Record already exists.")
