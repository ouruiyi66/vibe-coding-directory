"""Refresh the embedded GitHub star table without changing directory content."""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

INDEX = Path(__file__).resolve().parents[2] / 'index.html'
SNAPSHOT = re.compile(r"const starsAsOf='[0-9-]+';\nconst githubStars=(\{.*?\n\});", re.S)
REPO_URL = re.compile(r'https://github\.com/([\w.-]+/[\w.-]+)(?:[/?#]|$)', re.ASCII)


class Sources(HTMLParser):
    """Match the first GitHub link in each skill's link list, just like the page."""
    def __init__(self):
        super().__init__()
        self.repos = set()
        self.active = self.links = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == 'article':
            self.active = attr.get('data-library') == 'agent'
            self.links = False
        elif self.active and 'link-list' in (attr.get('class') or '').split():
            self.links = True
        elif self.active and self.links and tag == 'a':
            match = REPO_URL.match(attr.get('href') or '')
            if match:
                repo = match[1]
                if any(part in ('.', '..') for part in repo.split('/')):
                    raise ValueError('Invalid repository URL')
                self.repos.add(repo)
                self.active = False

    def handle_endtag(self, tag):
        if tag == 'article':
            self.active = self.links = False


def fetch(repo):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'vibe-coding-directory'}
    if os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    request = Request('https://api.github.com/repos/' + repo, headers=headers)
    for attempt in range(3):
        try:
            with urlopen(request, timeout=15) as response:
                count = json.load(response)['stargazers_count']
            if type(count) is not int or count < 0:
                raise ValueError('invalid star count')
            return count
        except (URLError, TimeoutError, KeyError, ValueError) as exc:
            if isinstance(exc, HTTPError) and exc.code in (401, 403, 404, 429):
                raise
            if attempt == 2:
                raise
            time.sleep(2 ** (attempt + 1))


def refresh(html, today, lookup):
    matches = list(SNAPSHOT.finditer(html))
    if len(matches) != 1:
        raise ValueError('Expected exactly one embedded star snapshot')
    current = matches[0]
    old = json.loads(current[1])
    sources = Sources()
    sources.feed(html)
    if not sources.repos:
        raise ValueError('No GitHub sources found')
    counts, stale = {}, []
    for repo in sorted(sources.repos):
        try:
            counts[repo] = lookup(repo)
        except (URLError, TimeoutError, KeyError, ValueError) as exc:
            if isinstance(exc, HTTPError) and exc.code in (401, 403, 429):
                raise
            print(f'::warning::{repo} could not be refreshed ({exc})', file=sys.stderr)
            if repo in old:
                counts[repo] = old[repo]
            stale.append(repo)
    if len(stale) * 5 > len(sources.repos):
        raise RuntimeError('Too many unavailable repositories. Keeping the last snapshot.')
    table = json.dumps(counts, indent=2, sort_keys=True)
    updated = f"const starsAsOf='{today}';\nconst githubStars={table};"
    print(f'{len(sources.repos) - len(stale)}/{len(sources.repos)} repositories updated')
    return html[:current.start()] + updated + html[current.end():]


if __name__ == '__main__':
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    html = INDEX.read_text(encoding='utf-8')
    updated = refresh(html, today, fetch)
    if html != updated:
        INDEX.write_text(updated, encoding='utf-8')
