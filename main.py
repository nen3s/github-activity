import argparse
import requests
import json
from rich.console import Console
console = Console()


parser = argparse.ArgumentParser(description='Github-activity.')
parser.add_argument('username', type=str, help='Github username')
args = parser.parse_args()

print(f"Fetching Github activity for user: {args.username}")

all_events = []
url = f"https://api.github.com/users/{args.username}/events/public"
for page in range(1, 6): 
    paginated_url = f"{url}?page={page}&per_page=30"
    response = requests.get(paginated_url, headers={'User-Agent': 'github-activity-API'})
    
    if response.status_code == 404:
        print(f"Error: user '{args.username}' not found on GitHub.")
        exit()
    elif response.status_code == 403:
        print("Error: rate limit exceeded. Try again later.")
        exit()
    elif response.status_code != 200:
        print(f"Error: unexpected response ({response.status_code})")
        exit()
    
    page_data = response.json()
    if not page_data:  
        break
    all_events.extend(page_data)

data = all_events


EVENT_LABELS = {
    "PushEvent": "pushed to",
    "WatchEvent": "starred",
    "IssuesEvent": "had issue activity in",
    "IssueCommentEvent": "commented on an issue in",
    "PullRequestEvent": "had pull request activity in",
    "PullRequestReviewEvent": "reviewed a pull request in",
    "PullRequestReviewCommentEvent": "commented on a pull request review in", 
    "ForkEvent": "forked",
    "CreateEvent": "created",
}

for event in all_events:
    event_type = event["type"]
    repo_name = event["repo"]["name"]
    label = EVENT_LABELS.get(event_type, event_type)
    
    if event_type == "IssuesEvent":
      action = event["payload"]["action"]
      label = f"{action} an issue in"
      
    if event_type == "PullRequestEvent":
      action = event["payload"]["action"]
      pr_info = event["payload"].get("pull_request", {})
      if action == "closed" and pr_info.get("merged"):
          label = "merged a pull request in"
      else:
          label = f"{action} a pull request in"
      
    if event_type == "CreateEvent":
      ref_type = event["payload"]["ref_type"]
      label = f"created a {ref_type} in"
      
    if event_type == "ForkEvent":
      label = "forked"
      
    console.print(f"[bold]{args.username}[/bold] {label} [cyan]{repo_name}[/cyan]")
    
