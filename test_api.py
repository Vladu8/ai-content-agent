import json
try:
    import requests
except Exception:
    requests = None


def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    if requests:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            print("Request failed with status code:", response.status_code)
            return []
        return response.json()
    # fallback to urllib if requests is not available
    from urllib.request import urlopen, Request
    req = Request(url, headers={"User-Agent": "python-urllib"})
    try:
        with urlopen(req, timeout=10) as resp:
            if resp.status != 200:
                print("Request failed with status code:", resp.status)
                return []
            return json.load(resp)
    except Exception as e:
        print("Request failed:", e)
        return []


posts = fetch_posts()

print("Number of posts received:", len(posts))

if posts:
    first_post = posts[0]

    print("\nFirst post:")
    print("Title:", first_post["title"])
    print("Body:", first_post["body"])