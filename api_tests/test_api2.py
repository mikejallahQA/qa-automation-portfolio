import pytest
import requests

@pytest.mark.xfail(reason="DuckDuckGo returns 202 to scripted requests, even with a browser User-Agent")
@pytest.mark.duckduckgo
@pytest.mark.api
def test_duckduckgo_instant_answer_api():

    # Arrange
    url = "https://api.duckduckgo.com/?q=python+programming&format=json"

    # Act
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
    response = requests.get(url, headers=headers)
    body = response.json()

    # Assert
    assert response.status_code == 200
    assert 'Python' in body ['AbstractText']
