# EX00 — Inspect a Public API with curl

## Overview
This project focuses on inspecting a public API using `curl` from the Linux terminal.

I used the GitHub REST API to send HTTP GET requests and examine the server responses.

## Tools Used
- Linux Terminal
- curl
- GitHub REST API

## Commands

### 1. Fetch User Data
```bash
curl https://api.github.com/users/octocat
```

This command sends an HTTP GET request to GitHub and retrieves public user information in JSON format.

### 2. Inspect Response Headers
```bash
curl -i https://api.github.com/users/octocat
```

The `-i` option displays both HTTP response headers and the response body.

## What I Learned

- What APIs are and how clients communicate with servers.
- How to send HTTP GET requests using `curl`.
- The difference between HTTP request and response.
- The difference between response headers and body.
- How to identify HTTP status codes.
- How to read JSON responses.
- How to recognize HTML error responses.
- How API rate limits work.

## Key Concepts

| Concept | Description |
|---|---|
| API | Allows applications to communicate with other services. |
| HTTP | Protocol used for communication between clients and servers. |
| GET | HTTP method used to retrieve data. |
| Headers | Additional information about an HTTP message. |
| Body | Contains the actual response data. |
| JSON | Data format commonly used by APIs. |
| Status Code | Indicates the result of an HTTP request. |
| Rate Limit | Restricts the number of requests within a time period. |

## Result

Successfully inspected a public GitHub API, retrieved JSON user data, and examined HTTP response headers and status codes using `curl`.

## Author
Mahmoud Adeyyeh
