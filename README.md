# Daily Dev

[Read the digest](https://eddypinarello.github.io/daily-dev/) · [Archive](site/editions/) · [Workflow](.github/workflows/digest.yml)

GitHub Actions requests an edition at **06:00 and 16:00 Europe/Rome**, including daylight saving changes. Actual publication can lag the schedule. A manual run fills a missing current edition. Rerunning the workflow can fill missing summaries in the two most recent editions while preserving the original story selection.

Each edition selects up to 18 stories from the [Hacker News API](https://github.com/HackerNews/API), prioritizing developer topics and limiting repeat topics. It skips matching URLs and titles from the previous four editions. Scores and comments are snapshots.

Reorder [models.json](models.json) to choose which model runs first for future editions. The generator tries the listed models in order for unfinished stories. DeepSeek and Nemotron use free OpenCode endpoints. If both leave gaps, `qwen-local-free` starts [Qwen2.5 1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF) on the standard public GitHub Actions runner. Its temporary llama.cpp API listens only on localhost and requires no account. The model download is about 1.1 GB and stays outside the repo. Local desktop runs skip it. Use an empty list to turn off AI. The generator samples readable paragraphs from public HTTPS articles. When those are unavailable it uses the public HN post and selected comments. The model receives the title and relevant source text. Each summary identifies its source. No keys or paid models are used. If the model is unavailable, the page links short reader excerpts or shows just the headline and discussion. User comments represent their authors' opinions.

Open the edition menu for the weekly recap. It ranks the ten highest scoring distinct URLs from the last seven calendar days using points at collection. Reading time covers the visible digest at 220 words per minute. Markdown is for reading and JSON powers the site. No database is required.

On iPhone, open the site in Safari, tap Share, choose Add to Home Screen, turn on Open as Web App and tap Add. The app loads the live GitHub Pages site and requires an internet connection.

Expand Top 3 for linked excerpts from the highest ranked HN threads. Selection favors different authors, wording and perspectives among the first ten top-level comments. A shorter list means fewer eligible comments were available. Rankings are snapshots. Search covers archived editions. Stars and theme preferences stay in your browser. This independent site has no affiliation with Hacker News or Y Combinator.

## Local development

Run Python 3.11+ with system timezone data. No packages are required.

```sh
python3 -m unittest
python3 digest.py
python3 -m http.server 8000 --directory site
```
