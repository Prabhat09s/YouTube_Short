import hashlib
from keywords import KEYWORDS
from youtube_api import search_videos, get_video_details, youtube
from geo_filter import calculate_geo_score
from envelope import build_envelope
from supabase_db import record_exists, insert_record
from isodate import parse_duration

TARGET_VIDEO_COUNT = 600  # Number of videos to save

def generate_dedup_id(video_id):
    """Generate a unique hash for a video ID."""
    return hashlib.sha256(video_id.encode()).hexdigest()

def run_pipeline():
    """Fetch YouTube Shorts, filter by Pakistan geo and creator, and insert into Supabase."""

    total_inserted = 0

    for keyword in KEYWORDS:
        page_token = None

        while total_inserted < TARGET_VIDEO_COUNT:
            # Search API call
            response = search_videos(keyword, page_token=page_token)

            for item in response.get("items", []):
                video_id = item.get("id", {}).get("videoId")
                if not video_id:
                    continue

                shorts_url = f"https://www.youtube.com/shorts/{video_id}"

                # Skip if already in DB
                if record_exists(shorts_url):
                    continue

                # Get video details API call
                details = get_video_details(video_id)
                if not details.get("items"):
                    continue

                video_data = details["items"][0]
                snippet = video_data.get("snippet", {})
                title = snippet.get("title", "")
                description = snippet.get("description", "")
                channel_id = snippet.get("channelId")

                # Skip videos longer than 60 seconds (not real Shorts)
                duration = video_data.get("contentDetails", {}).get("duration", "PT0S")
                seconds = parse_duration(duration).total_seconds()
                if seconds > 60:
                    continue

                # Fetch channel info to check country
                channel_info = youtube.channels().list(
                    part="brandingSettings",
                    id=channel_id
                ).execute()
                channel_country = channel_info["items"][0]["brandingSettings"].get("channel", {}).get("country")

                geo_score = calculate_geo_score(title, description, channel_country)
                if geo_score < 0.6:
                    continue

                # Create dedup ID and envelope
                dedup_id = generate_dedup_id(video_id)
                envelope = build_envelope(video_data, keyword, geo_score, dedup_id)

                # Insert into Supabase
                insert_record(envelope)
                total_inserted += 1
                print(f"[{total_inserted}/{TARGET_VIDEO_COUNT}] Inserted:", shorts_url)

                if total_inserted >= TARGET_VIDEO_COUNT:
                    print("Reached target of 600 videos.")
                    return

            # Handle pagination
            page_token = response.get("nextPageToken")
            if not page_token:
                break  # no more pages for this keyword

if __name__ == "__main__":
    run_pipeline()




