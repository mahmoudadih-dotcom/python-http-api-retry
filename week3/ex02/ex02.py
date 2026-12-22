import requests
import time


def fetch_posts():
    all_posts = []
    url = "https://jsonplaceholder.typicode.com/posts"

    for page in range(1, 5):
        attempt = 0

        while attempt < 3:
            attempt += 1

            try:
                respons = requests.get(
                    url,
                    params={"_page": page, "_limit": 5},
                    timeout=5
                )

            except requests.exceptions.Timeout:
                print("Request timed out!")
                time.sleep(3)
                continue

            if respons.status_code == 429:
                print("Too many requests!")
                time.sleep(3)
                continue

            if respons.status_code >= 500:
                print("Server Error!")
                time.sleep(3)
                continue

            print(respons.status_code)

            data = respons.json()
            print(f"page: {page}")

            all_posts.extend(data)

            for post in data:
                print(post["title"])

            break

    print(len(all_posts))
    return all_posts
