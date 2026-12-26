"""Request one page as a browser and as each AI agent, then compare what came back. Standard library only.

Usage
  python edge_check.py https://example.com/pricing/
  python edge_check.py https://example.com/pricing/ --must "from $20 a month" --wait 3

Run it only on a site the person owns or may test. It sends one request per agent with a pause between.
It copies the agent's user agent string but not its IP address, so read the results like this.
  A block here can also be a firewall correctly refusing a fake agent. Confirm in the firewall log.
  A pass here means the user agent rule is open. It does not prove the real agent's IP range is.
"""
import re
import sys
import time
import urllib.error
import urllib.request

BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
# Short forms that carry the token firewalls match on. Copy the full strings from the vendor pages when precision matters.
AGENTS = [
    ("browser", BROWSER),
    ("OAI-SearchBot", "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)"),
    ("ChatGPT-User", "Mozilla/5.0 (compatible; ChatGPT-User/1.0; +https://openai.com/bot)"),
    ("Claude-SearchBot", "Mozilla/5.0 (compatible; Claude-SearchBot/1.0)"),
    ("Claude-User", "Mozilla/5.0 (compatible; Claude-User/1.0)"),
    ("PerplexityBot", "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)"),
    ("Perplexity-User", "Mozilla/5.0 (compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)"),
    ("Googlebot", "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"),
    ("Bingbot", "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)"),
    ("GPTBot", "Mozilla/5.0 (compatible; GPTBot/1.0; +https://openai.com/gptbot)"),
    ("ClaudeBot", "Mozilla/5.0 (compatible; ClaudeBot/1.0)"),
]
CHALLENGE = re.compile(r"just a moment|attention required|verify you are human|checking your browser|captcha|"
                       r"access denied|request unsuccessful|pardon our interruption|enable javascript and cookies", re.I)
LIMIT = 5 * 1024 * 1024


def words(html):
    html = re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1>", " ", html)
    return len(re.findall(r"\w+", re.sub(r"(?s)<[^>]+>", " ", html)))


def fetch(url, agent):
    request = urllib.request.Request(url, headers={"User-Agent": agent, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(request, timeout=30) as reply:
            return reply.status, reply.geturl(), reply.headers, reply.read(LIMIT).decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, url, error.headers, error.read(LIMIT).decode("utf-8", "replace")
    except (urllib.error.URLError, OSError) as error:
        return 0, url, {}, str(error)


def judge(status, count, body, base, must):
    if status == 0:
        return "FAIL no connection"
    if status != 200:
        return f"FAIL status {status}"
    if must and must.lower() not in body.lower():
        return "FAIL key text missing"
    if CHALLENGE.search(body) and count < 300:
        return "FAIL looks like a challenge page"
    if base and count < base * 0.6:
        return "CHECK far less text than the browser got"
    return "pass"


def main(argv):
    if not argv or not argv[0].startswith(("http://", "https://")):
        print(__doc__)
        return 2
    must = argv[argv.index("--must") + 1] if "--must" in argv else ""
    wait = float(argv[argv.index("--wait") + 1]) if "--wait" in argv else 2.0
    base, failed = None, 0
    print("| Agent | Status | Words without scripts | Final address | X-Robots-Tag | Result |\n|---|---|---|---|---|---|")
    for i, (name, agent) in enumerate(AGENTS):
        if i:
            time.sleep(wait)
        status, final, headers, body = fetch(argv[0], agent)
        count = words(body) if status else 0
        if name == "browser":
            base = count
        result = judge(status, count, body, base, must)
        failed += result.startswith("FAIL")
        tag = headers.get("X-Robots-Tag", "") or "none"
        print(f"| {name} | {status or 'none'} | {count} | {final} | {tag} | {result} |")
    if base is not None and base < 150:
        print("\nNote: the browser request also got very little text. The page probably builds its content with JavaScript.")
    print(f"\nFailed {failed} of {len(AGENTS)}. A fail means confirm in the firewall log before changing a rule.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
