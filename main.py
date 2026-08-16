import argparse
import requests
import json

parser = argparse.ArgumentParser(description='Github-activity.')
parser.add_argument('username', type=str, help='Github username')
args = parser.parse_args()

print(f"Fetching Github activity for user: {args.username}")

url = f"https://api.github.com/users/{args.username}/events/public"
response = requests.get(url, headers={'User-Agent': 'github-activity-API'})
print(f"Response status code: {response.status_code}")
data = response.json()
print(data)
print(json.dumps(data, indent=4))