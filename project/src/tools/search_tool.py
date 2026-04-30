import requests

def search_web(query: str) -> str:
    return f"Search results for: {query}"

def read_webpage(url: str) -> str:
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.text[:2000]
    except Exception as e:
        return f"Error reading webpage: {e}"
