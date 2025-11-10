from config.settings import keys
from googleapiclient.discovery import build

youtube = build('youtube','v3',developerKey=keys.api_key)