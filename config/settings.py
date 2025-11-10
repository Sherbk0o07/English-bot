import os
import environ
from pathlib import Path
from typing import NamedTuple

BASE_DIR = Path(__file__).resolve().parent.parent

env_file = os.path.join(BASE_DIR, '.env.dev')
env = environ.Env()
environ.Env.read_env(env_file)

class KEYS(NamedTuple):
    api_key:str
    token: str
    group_id: int
    admin_id:int

try:
    keys = KEYS(
        api_key = env('API_KEY'),
        admin_id =env('ADMIN_ID'),
        token = env('BOT_TOKEN'),
        group_id = env.int('GROUP_ID'),
    )
except Exception as e:
    raise RuntimeError(
        f"Token yoki Group ID o'qishida xatolik yuz berdi: iltimos .env faylni tekshiring.{e}"
    )
