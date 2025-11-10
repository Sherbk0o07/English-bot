from googleapiclient.discovery import build
from .youtube import youtube


def search_karaoke_videos(song_name):
    request = youtube.search().list(
        part='snippet',
        q=f'{song_name} karaoke',
        type='video',
        maxResults=1
    )
    response = request.execute()
    
    if response['items']:
        video = response['items'][0]
        title = video['snippet']['title']
        url = f"https://www.youtube.com/watch?v={video['id']['videoId']}"
        return title,url
    else:
        return None,None
