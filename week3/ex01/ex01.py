import requests
all_posts = []
url = "https://jsonplaceholder.typicode.com/posts"

for page in range(1, 5):

    respons = requests.get(url, params={"_page": page, "_limit": 5})
    data = respons.json()

    print(f"page: {page}")
    all_posts.extend(data)
    for post in data:
        print(post["title"])
print(len(all_posts))
print (all_posts[0]["title"])
