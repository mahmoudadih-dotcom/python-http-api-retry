# Python HTTP API Integration

## Overview
This project focuses on learning how to interact with REST APIs using Python and the `requests` library.

It covers sending HTTP requests, handling JSON responses, working with pagination, and implementing retry logic for common request failures.

## Technologies Used
- Python 3
- Requests
- REST API
- JSON
- unittest.mock

## Project Structure

```text
python-http-api-retry/
│
├── ex00/
├── ex01/
└── ex02/
    ├── ex02.py
    └── test_ex02.py
```

## Features

- Sending HTTP GET requests.
- Fetching data from a public API.
- Handling JSON responses.
- Implementing pagination.
- Handling request timeouts.
- Handling HTTP 429 (Too Many Requests).
- Handling HTTP 5xx server errors.
- Implementing retry logic with a maximum of 3 attempts.
- Testing API behavior using Mock objects.

## API Used

JSONPlaceholder:
https://jsonplaceholder.typicode.com/posts

## Running the Project

Install the required library:

```bash
pip install requests
```

Run the main script or tests:

```bash
python3 ex02.py
```

```bash
python3 test_ex02.py
```

## What I Learned

- Understanding HTTP requests and responses.
- Working with REST APIs.
- Using query parameters for pagination.
- Parsing JSON data in Python.
- Handling exceptions and HTTP status codes.
- Implementing retry mechanisms.
- Testing requests using `unittest.mock`.

## Author

Mahmoud Adeyyeh
