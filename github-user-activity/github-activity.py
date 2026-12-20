import json
import sys
import urllib.error
import urllib.request

HOST = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10",
    "User-Agent": "sh-github-activity",
}


def get_user_events(username):
    """Fetch a GitHub user's recent public events. Returns only the first page (30 events)."""
    url = f"{HOST}/users/{username}/events"
    req = urllib.request.Request(url, headers=HEADERS)

    with urllib.request.urlopen(req, timeout=10) as res:
        return json.loads(res.read())


def format_event(event):
    """Return a one-line description of a GitHub event."""
    event_type = event["type"]
    repo = event["repo"]["name"]
    match event_type:
        case "PushEvent":
            return f"- Pushed to {repo}"
        case "IssuesEvent":
            action = event["payload"]["action"]
            return f"- {action.capitalize()} an issue in {repo}"
        case "WatchEvent":
            return f"- Starred {repo}"
        case "ForkEvent":
            return f"- Forked {repo}"
        case "CreateEvent":
            ref_type = event["payload"]["ref_type"]
            return f"- Created {ref_type} in {repo}"
        case _:
            return f"- {event_type.replace('Event', '')} in {repo}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Provide a Github username.", file=sys.stderr)
        sys.exit(2)

    username = sys.argv[1]
    try:
        events = get_user_events(username)

        if not events:
            print(f"No recent public activity found for user '{username}'")
            sys.exit(0)

        for event in events:
            event_msg = format_event(event)
            print(event_msg)

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"User {username} not found", file=sys.stderr)
            sys.exit(1)
        else:
            print(f"Http error {e.code}: {e.reason}", file=sys.stderr)
            sys.exit(1)

    except TimeoutError:
        print("Error: Request timed out while connecting to GitHub.", file=sys.stderr)
        sys.exit(1)

    except urllib.error.URLError as e:
        if isinstance(e.reason, TimeoutError):
            print(
                "Error: Request timed out while connecting to GitHub.", file=sys.stderr
            )
            sys.exit(1)
        print(f"Connection error: {e.reason}", file=sys.stderr)
        sys.exit(1)
