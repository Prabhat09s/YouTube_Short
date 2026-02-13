import uuid
from datetime import datetime
from config import SESSION_ID, SCHEMA_VERSION

def build_envelope(video_data, keyword, geo_score, dedup_id):

    snippet = video_data["snippet"]
    stats = video_data.get("statistics", {})

    video_id = video_data["id"]
    shorts_url = f"https://www.youtube.com/shorts/{video_id}"

    return {
        "envelope_id": str(uuid.uuid4()),
        "session_id": SESSION_ID,
        "schema_version": SCHEMA_VERSION,
        "record_version": 1,
        "source_zone": "surface",
        "source_type": "social",
        "source_name": "YouTube",
        "source_id": shorts_url,

        "collection": {
            "method": "youtube_api_scrape",
            "keyword_trigger": keyword,
            "geo_filter": "Pakistan"
        },

        "provenance": {
            "original_url": shorts_url,
            "channel_name": snippet["channelTitle"],
            "collected_at": datetime.utcnow().isoformat()
        },

        "metadata": {
            "title": snippet["title"],
            "description": snippet.get("description", ""),
            "upload_date": snippet["publishedAt"]
        },

        "structured": {
            "keywords_matched": [keyword]
        },

        "unstructured": {
            "summary": snippet["title"]
        },

        "media": {
            "video_url": shorts_url,
            "thumbnail": snippet["thumbnails"]["default"]["url"]
        },

        "engagement": {
            "views": stats.get("viewCount"),
            "likes": stats.get("likeCount"),
            "comments": stats.get("commentCount")
        },

        "raw_payload": video_data,

        "embeddings": None,

        "access_control": {
            "rbac_tags": [],
            "sensitivity": "open"
        },

        "processing": {
            "dedup_id": dedup_id,
            "geo_confidence": geo_score
        },

        "audit": {
            "history": [],
            "created_at": datetime.utcnow().isoformat()
        }
    }
