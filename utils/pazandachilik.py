from .youtube import youtube
from googleapiclient.discovery import build




def search_retsept(retsept_name):
    request = youtube.search().list(
        part='snippet',
        q=f'{retsept_name} retsepti o\'zbek tilida pazandachilik',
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
    
