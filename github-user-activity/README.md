# GitHub User Activity CLI

A lightweight command-line interface (CLI) built with Python to fetch and display the recent public activity of any GitHub user.

This project is based on the [GitHub User Activity](https://roadmap.sh/projects/github-user-activity) challenge from roadmap.sh.

## Features

- **Zero external dependencies**: Built strictly using Python's standard library (`urllib.request`, `json`, `sys`).
- **Clean output formatting**: Translates raw GitHub event payloads (`PushEvent`, `IssuesEvent`, `WatchEvent`, `ForkEvent`, `CreateEvent`, etc.) into human-readable messages.
- **Robust error handling**: Properly handles invalid usernames (`404`), network failures, and connection timeouts via `stderr` and standard exit codes.

## Requirements

- Python 3.10 or higher (uses structural pattern matching `match/case`).

## Usage

Clone the repository and run the script directly from your terminal by passing a GitHub username as an argument:

```bash
git clone https://github.com/AndreaBordaF/workflow-lab.git
cd workflow-lab/github-user-activity
python3 github_activity.py <username>
```

If you just want to try the script without cloning the repository, you can download it directly using `curl`:

```bash
curl -fLO https://raw.githubusercontent.com/AndreaBordaF/workflow-lab/main/github-user-activity/github-activity.py
```

Then run the script:

```bash
python3 github-activity.py
```

### Example

```bash
~$ python3 github_activity.py kamranahmedse
- Pushed changes to kamranahmedse/developer-roadmap
- Opened a new issue in kamranahmedse/developer-roadmap
- Starred kamranahmedse/developer-roadmap
```

## Notes on GitHub's Events API

- **30-day window**: GitHub's public events endpoint (`/users/{username}/events`) only returns public activity from the **last 30 days** (up to 300 events total, 30 per page by default).
- **Push payloads**: Following GitHub's Events API payload updates, `PushEvent` objects no longer include commit counts or commit lists directly in the event payload.
