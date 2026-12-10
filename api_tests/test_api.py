import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get(path):
    """Call the API and print what came back."""
    response = requests.get(f"{BASE_URL}{path}")
    print(f"\nGET {path}")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
    return response


def test_get_post_returns_200():
    response = get("/posts/1")
    assert response.status_code == 200


def test_post_has_a_title():
    response = get("/posts/1")
    data = response.json()
    assert "title" in data
    assert data["title"] != ""


def test_missing_post_returns_404():
    response = get("/posts/99999")
    assert response.status_code == 404
