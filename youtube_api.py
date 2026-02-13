from googleapiclient.discovery import build
from config import YOUTUBE_API_KEY, START_DATE, END_DATE

youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

def search_videos(keyword, page_token=None):
    """
    Search YouTube videos (shorts only) for a given keyword
    within START_DATE and END_DATE.
    """
    return youtube.search().list(
        q=keyword,
        part="snippet",
        type="video",
        videoDuration="short",  # Only short videos (includes Shorts)
        publishedAfter=START_DATE,
        publishedBefore=END_DATE,
        maxResults=50,
        pageToken=page_token
    ).execute()

def get_video_details(video_id):
    """
    Get details of a video by ID.
    """
    return youtube.videos().list(
        part="snippet,statistics,contentDetails",
        id=video_id
    ).execute()
