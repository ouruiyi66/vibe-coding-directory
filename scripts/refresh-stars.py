"""Refresh the directory's embedded GitHub star counts before publishing."""
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import json
import re


class Repositories(HTMLParser):
    active = False

    def __init__(self):
        super().__init__()
        self.repos = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.active = attrs.get("data-library") == "agent"
        if self.active and tag == "a":
            match = re.match(r"https://github\.com/([\w.-]+/[\w.-]+)", attrs.get("href", ""))
            if match:
                self.repos.add(match[1])

    def handle_endtag(self, tag):
        if tag == "article":
            self.active = False


def stars(repo):
    request = Request("https://github.com/" + repo, headers={"User-Agent": "vibe-coding-directory"})
    with urlopen(request, timeout=20) as response:
        match = re.search(rb'"stargazerCount":(\d+)', response.read())
        if not match:
            raise RuntimeError(f"No star count for {repo}. Keeping the previous snapshot.")
        return int(match[1])


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "index.html"
    html = target.read_text(encoding="utf-8")
    parser = Repositories()
    parser.feed(html)
    if not parser.repos:
        raise RuntimeError("No repositories found.")
    counts = {repo: stars(repo) for repo in sorted(parser.repos)}
    date = datetime.now(timezone.utc).date().isoformat()
    snapshot = f"const starsAsOf='{date}';\nconst githubStars=" + json.dumps(counts, indent=2) + ";"
    updated, n = re.subn(r"const starsAsOf='[^']+';\nconst githubStars=\{[^}]*\};", snapshot, html)
    if n != 1:
        raise RuntimeError("Could not locate a unique snapshot.")
    target.write_text(updated, encoding="utf-8")
    print(f"Updated {len(counts)} repositories as of {date} UTC.")
