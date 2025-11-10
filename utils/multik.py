from googleapiclient.discovery import build
from .youtube import youtube



def search_multik_videos(cartoon_name):
    request = youtube.search().list(
        part='snippet',
        q=f'{cartoon_name} multfilmi Uzbek tilida',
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
    
