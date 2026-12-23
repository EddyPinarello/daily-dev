"""Read a bounded sample of public article prose without scripts or credentials."""
from html.parser import HTMLParser
import ipaddress
import re
import socket
import subprocess
from urllib.parse import urlsplit


class Prose(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.line = []
        self.blocked = 0
        self.in_text = False
        self.in_article = False
        self.article = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "aside", "form", "noscript"):
            self.blocked += 1
        if tag == "article":
            self.in_article = True
        if self.in_text and tag in ("h1", "h2", "p"):
            self.handle_endtag("p")
        if tag in ("p", "li"):
            self.in_text = True
            self.line = []

    def handle_data(self, text):
        if self.in_text and not self.blocked:
            self.line.append(text)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "aside", "form", "noscript"):
            self.blocked = max(0, self.blocked - 1)
        if tag == "article":
            self.in_article = False
        if tag in ("p", "li") and self.in_text:
            self.in_text = False
            line = " ".join("".join(self.line).split())
            if len(line) >= 55 and not re.search(r"cookie|sign (in|up)|privacy policy|newsletter|subscribe|javascript required", line, re.I):
                self.parts.append(line)
                if self.in_article:
                    self.article.append(line)

    def sample(self):
        rows = self.article if len(" ".join(self.article)) > 350 else self.parts
        text = "\n".join(dict.fromkeys(rows))
        if len(text) > 5600:
            text = text[:3200] + "\n…\n" + text[len(text)//2:len(text)//2+1200] + "\n…\n" + text[-1150:]
        return text if len(text.split()) >= 65 else ""


def extract(link):
    try:
        u = urlsplit(link)
        if u.scheme != "https" or u.port not in (443, None) or u.username is not None or not u.hostname:
            return ""
        host = u.hostname
        if host == "news.ycombinator.com" or not re.fullmatch(r"[a-z0-9.-]+", host):
            return ""
        ip = socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)[0][4][0]
        if not ipaddress.ip_address(ip).is_global or ipaddress.ip_address(ip).is_multicast:
            return ""
        # Pin the checked IP, allow no redirects, ignore .curlrc and disable URL globbing.
        result = subprocess.run(["curl", "-q", "-gsf", "--noproxy", "*", "--proto", "=https",
            "--resolve", f"{host}:443:{ip}", "--max-time", "12", "--max-filesize", "2500000",
            "--user-agent", "DailyDev/1.0 (+https://github.com/EddyPinarello/daily-dev)",
            "--write-out", "\\n%{http_code} %{content_type}", "--", link],
            stdout=subprocess.PIPE, timeout=15, check=True)
        body, _, status = result.stdout.rpartition(b"\n")
        if not status.startswith(b"200 text/html"):
            return ""
        parser = Prose()
        parser.feed(body.decode("utf-8", "replace"))
        return parser.sample()
    except (OSError, ValueError, subprocess.SubprocessError):
        return ""
