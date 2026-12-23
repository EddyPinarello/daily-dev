# Daily Dev

[Read the digest](https://eddypinarello.github.io/daily-dev/) · [Archive](site/editions/) · [Workflow](.github/workflows/digest.yml)

GitHub Actions requests an edition at **06:00 and 16:00 Europe/Rome**, including daylight saving changes. Actual publication can lag the schedule. A manual run fills a missing current edition. Published editions are immutable.

Each edition selects up to 18 stories from the [Hacker News API](https://github.com/HackerNews/API), prioritizing developer topics and limiting repeat topics. It skips matching URLs and titles from the previous four editions. Scores and comments are snapshots.

Only public post titles, post text and selected comments are sent to the free DeepSeek Flash endpoint and, if needed, a free Nemotron endpoint. No keys or paid model fallbacks are configured. AI briefs describe discussions, not the contents of linked articles. If models are unavailable, the page links short reader excerpts or shows just the headline and discussion. User comments represent their authors' opinions.

Search covers archived editions. Stars and theme preferences stay in your browser. This independent site has no affiliation with Hacker News or Y Combinator.

## Local development

Run Python 3.11+ with system timezone data. No packages are required.

```sh
python3 -m unittest
python3 digest.py
python3 -m http.server 8000 --directory site
```
