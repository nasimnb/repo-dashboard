import requests


def get_repositories(username):
    url = f"https://api.github.com/users/{username}/repos"

    
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()
    
    