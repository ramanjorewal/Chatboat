from googleapiclient.discovery import build
import config


def web_search(q: str, num=3):
    service = build("customsearch", "v1", developerKey=config.GOOGLE_API_KEY)
    res = service.cse().list(q=q, cx=config.GOOGLE_CX, num=num).execute()
    items = res.get("items", [])
    return [(it["title"], it["link"], it["snippet"]) for it in items]
