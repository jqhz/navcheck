import json
import math
import time
import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

USERNAME = input("enter username: ")
SEASON = input("enter season: ")

def fetch_profile(USERNAME, SEASON):

    PROFILE_URL = f"https://api.mcsrranked.com/users/{USERNAME}?season={SEASON}"
    headers = {"Private-Key": api_key}
    profile = requests.get(PROFILE_URL, headers=headers)
    profile_data = profile.json()
    total_matches = profile_data["data"]["statistics"]["season"]["playedMatches"]["ranked"]

    print(f"Total matches played: {total_matches}")

    pages = math.ceil(total_matches / 100)

    all_matches = []
    before = None
    for page in range(pages):
        url = f"https://api.mcsrranked.com/users/{USERNAME}/matches?count=100&type=2&season={SEASON}&excludedecay=true"

        if before:
            url += f"&before={before}"

        response = requests.get(url)
        response_data = response.json()
        matches = response_data["data"]

        # if not matches:
        #     break

        # all_matches.extend(matches)
        for match in matches:
            if match.get("forfeited") is True:
                continue
            match_data = requests.get(f"https://api.mcsrranked.com/matches/{match['id']}", headers=headers).json()
            all_matches.append(match_data)

        print(len(matches))

        before = matches[-1]["id"]
    with open(f"./data/{USERNAME}_season_{SEASON}_matches.json", "w") as f:
        json.dump(
            {
                "username": USERNAME,
                "season": SEASON,
                "total_matches": total_matches,
                "data": all_matches
            }, 
            f, 
            indent=4)
    print(f"Saved {len(all_matches)} matches to file.")
    return f"./data/{USERNAME}_season_{SEASON}_matches.json"#, profile_data["uuid"]

user_data = fetch_profile(USERNAME, SEASON)

def analyze_stronghold(JSON, UUID):
    with open(JSON, "r") as f:
        json_data = json.load(f)
    
    matches = json_data["data"]

    for match in matches:
        if match.get("forfeited") is True:
            continue
        
#f user_data:
    #analyze_stronghold(user_data[0], user_data[1])