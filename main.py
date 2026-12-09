import json
import sys

import requests

from src.github_client import get_repositories

username = input("Enter Github Username: ").strip()

if not username:
    print("Username cannot be empty.")
    sys.exit()

try:
    repositories = get_repositories(username)

except requests.exceptions.HTTPError as error:
    if error.response.status_code == 404:
        print("Github username not found.")
    else:
        print(f"Http Error: {error}")

except requests.exceptions.RequestException as error:
    print(f"Connection error: {error}")

else: 


    all_repository=[]

    for repo in repositories:
        repository = {
            "name":repo.get("name"),
            "description":repo.get("description"),
            "stars":repo.get("stargazers_count"),
            "forks":repo.get("forks_count"),
            "language":repo.get("language"),
            "updated_at":repo.get("updated_at"),
            "url": repo.get("html_url")
        }
        all_repository.append(repository)

    print(f"Found {len(repositories)} repositories.")

    with open("data/repositories.json","w",encoding='utf-8') as file:
        json.dump(all_repository,file,ensure_ascii=False,indent=4)  


    with open("data/repositories.json","r",encoding='utf-8') as file:
        saved_repository = json.load(file)

