"""YouTube Shorts via l'API officielle YouTube Data v3 (OAuth)."""
from __future__ import annotations

from pathlib import Path

from ..config import DATA, ROOT

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN = DATA / "youtube_token.json"


def _credentials():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    elif not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(str(ROOT / "client_secret.json"), SCOPES)
        creds = flow.run_local_server(port=0)
    TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return creds


def authorize() -> None:
    _credentials()
    print("YouTube connecté.")


def publish(path: Path, clip: dict, cfg: dict) -> str:
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    yt = build("youtube", "v3", credentials=_credentials())
    title = clip["title"][:90]
    if "#shorts" not in title.lower():
        title = f"{title} #Shorts"
    body = {
        "snippet": {"title": title, "description": clip["caption"], "categoryId": "24"},
        "status": {"privacyStatus": cfg["youtube"]["privacy"], "selfDeclaredMadeForKids": False},
    }
    request = yt.videos().insert(part="snippet,status", body=body,
                                 media_body=MediaFileUpload(str(path), chunksize=-1, resumable=True))
    response = None
    while response is None:
        _, response = request.next_chunk()
    return f"https://youtube.com/shorts/{response['id']}"
