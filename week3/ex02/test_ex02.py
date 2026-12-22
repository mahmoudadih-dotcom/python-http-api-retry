import requests
from ex02 import fetch_posts
from unittest.mock import patch
@patch("ex02.time.sleep")
@patch("ex02.requests.get")
def test_error(mock_get, mock_sleep):
    #mock_get.return_value.status_code = 200
    mock_get.side_effect = requests.exceptions.Timeout
    fetch_posts()
    print (f"Attempts: {mock_get.call_count}")
test_error()
