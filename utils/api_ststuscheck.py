import requests


def check_status_code():
    response = requests.get("https://pimeyes.com/en")

    print("GET Status Code:", response.status_code)

    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
