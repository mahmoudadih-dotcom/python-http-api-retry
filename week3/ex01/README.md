# EX01 — Paginated API Data Fetching with Python

## Overview
This project demonstrates how to fetch data from a public REST API using Python and the `requests` library.

The project uses JSONPlaceholder, a free fake REST API, to retrieve posts through pagination.

## Technologies Used
- Python 3
- Requests Library
- REST API
- JSON
- HTTP GET
- Pagination

## What I Learned
- How to send HTTP GET requests using `requests`.
- How to pass query parameters using `params`.
- How to convert JSON responses into Python data using `.json()`.
- How pagination works in REST APIs.
- How to use `for` loops to fetch multiple pages.
- How to collect data from multiple pages into one list using `.extend()`.
- How to access specific fields inside dictionaries.

## Project Implementation

The script retrieves 4 pages from the API, with 5 posts per page.

**Total retrieved posts: 20**

API Endpoint:
`https://jsonplaceholder.typicode.com/posts`

## Example Code

```python
import requests

all_posts = []
url = "https://jsonplaceholder.typicode.com/posts"

for page in range(1, 5):
    response = requests.get(
        url,
        params={"_page": page, "_limit": 5}
    )

    data = response.json()

    print(f"Page: {page}")

    all_posts.extend(data)

    for post in data:
        print(post["title"])

print("Total posts:", len(all_posts))
```

## How to Run

Install the Requests library:

```bash
pip install requests
```

Run the script:

```bash
python3 ex01.py
```

## Key Result

Successfully retrieved and collected 20 posts from 4 API pages into a single Python list.

## Author
Mahmoud Adeyyeh

