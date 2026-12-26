"""Read a robots.txt file and say what each AI agent may fetch. Standard library only, no network.

Usage
  python robots_check.py robots.txt /  /pricing/  /blog/post-1/
  curl -s https://example.com/robots.txt | python robots_check.py - / /pricing/
  python robots_check.py robots.txt / --json

Rules follow RFC 9309. The group that names the agent wins over the * group, groups that name the
same agent are merged, the longest matching rule wins, and Allow wins a tie.
"""
import json
import re
import sys
from urllib.parse import urlsplit

# agent token, vendor, purpose. Purpose is search, user (a person asked), training or control token.
AGENTS = [
    ("OAI-SearchBot", "OpenAI", "search"),
    ("ChatGPT-User", "OpenAI", "user"),
    ("GPTBot", "OpenAI", "training"),
    ("Claude-SearchBot", "Anthropic", "search"),
    ("Claude-User", "Anthropic", "user"),
    ("ClaudeBot", "Anthropic", "training"),
    ("PerplexityBot", "Perplexity", "search"),
    ("Perplexity-User", "Perplexity", "user"),
    ("Googlebot", "Google", "search"),
    ("Google-Extended", "Google", "control"),
    ("Bingbot", "Microsoft", "search"),
    ("Applebot", "Apple", "search"),
    ("Applebot-Extended", "Apple", "control"),
    ("DuckAssistBot", "DuckDuckGo", "search"),
    ("MistralAI-Index", "Mistral", "search"),
    ("MistralAI-User", "Mistral", "user"),
    ("MistralAI-Training", "Mistral", "training"),
    ("Amzn-SearchBot", "Amazon", "search"),
    ("Amzn-User", "Amazon", "user"),
    ("Amazonbot", "Amazon", "training"),
    ("meta-webindexer", "Meta", "search"),
    ("meta-externalfetcher", "Meta", "user"),
    ("meta-externalagent", "Meta", "training"),
    ("CCBot", "Common Crawl", "training"),
    ("Bytespider", "ByteDance", "training"),
]
KNOWN = {"user-agent", "allow", "disallow", "sitemap", "crawl-delay", "host", "clean-param", "content-signal"}


def parse(text):
    groups, notes, sitemaps = [], [], []
    agents, rules, open_agents = [], [], False
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip().lstrip("\ufeff")
        if not line:
            continue
        if ":" not in line:
            notes.append(f"line {number}: no colon, ignored by crawlers: {line[:60]}")
            continue
        key, value = (part.strip() for part in line.split(":", 1))
        key = key.lower()
        if key == "sitemap":
            sitemaps.append(value)
            continue
        if key not in KNOWN:
            notes.append(f"line {number}: unknown field '{key}', ignored by crawlers")
            continue
        if key == "user-agent":
            if not open_agents:
                agents, rules = [], []
                groups.append((agents, rules))
                open_agents = True
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            open_agents = False
            if not groups:
                notes.append(f"line {number}: rule before any User-agent line, ignored by crawlers")
                continue
            if value and not value.startswith(("/", "*")):
                notes.append(f"line {number}: path '{value}' does not start with a slash")
            if value:
                rules.append((key, value, number))
        elif key == "crawl-delay":
            notes.append(f"line {number}: crawl-delay is read by some agents and ignored by Google")
    return groups, sitemaps, notes


def rules_for(agent, groups):
    token = agent.lower()
    named = [g for g in groups if token in g[0]]
    chosen = named or [g for g in groups if "*" in g[0]]
    source = "named group" if named else ("* group" if chosen else "no group")
    return [rule for g in chosen for rule in g[1]], source


def matches(pattern, path):
    end = pattern.endswith("$")
    body = pattern[:-1] if end else pattern
    regex = "".join(".*" if c == "*" else re.escape(c) for c in body)
    return re.match(regex + ("$" if end else ""), path) is not None


def verdict(rules, path):
    best = None
    for kind, pattern, line in rules:
        if matches(pattern, path):
            key = (len(pattern), kind == "allow")
            if best is None or key > best[0]:
                best = (key, kind, pattern, line)
    if best is None:
        return "allowed", "no rule matches"
    return ("allowed" if best[1] == "allow" else "BLOCKED"), f"{best[1]} {best[2]} (line {best[3]})"


def clean_path(value):
    """Accept /path, a full URL, or a path that Git Bash on Windows rewrote to C:/Program Files/Git/path."""
    if value.startswith(("http://", "https://")):
        parts = urlsplit(value)
        return (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
    rewritten = re.match(r"^[A-Za-z]:[\\/](?:.*?[\\/])?Git([\\/].*)$", value)
    if rewritten:
        return rewritten.group(1).replace("\\", "/")
    if re.match(r"^[A-Za-z]:", value):
        sys.exit(f"'{value}' looks like a file path your shell changed. Pass the full page address instead.")
    return value if value.startswith("/") else "/" + value


def main(argv):
    as_json = "--json" in argv
    args = [a for a in argv if a != "--json"]
    if not args:
        print(__doc__)
        return 2
    raw = sys.stdin.buffer.read() if args[0] == "-" else open(args[0], "rb").read()
    text = raw.decode("utf-8", errors="replace")
    paths = [clean_path(a) for a in args[1:]] or ["/"]
    groups, sitemaps, notes = parse(text)
    if text.lstrip("\ufeff \r\n\t").lower().startswith(("<!doctype", "<html")):
        notes.insert(0, "this is an HTML page, not a robots.txt file. The server may be returning a challenge or a 404 page")
    if len(raw) > 500 * 1024:
        notes.append("file is over 500 KiB. Crawlers only have to read the first 500 KiB (RFC 9309)")
    if not sitemaps:
        notes.append("no Sitemap line")
    rows = []
    for agent, vendor, purpose in AGENTS:
        rules, source = rules_for(agent, groups)
        for path in paths:
            state, why = verdict(rules, path)
            rows.append({"agent": agent, "vendor": vendor, "purpose": purpose, "path": path,
                         "verdict": state, "source": source, "rule": why})
    blocked = [r for r in rows if r["verdict"] == "BLOCKED" and r["purpose"] in ("search", "user")]
    if as_json:
        print(json.dumps({"rows": rows, "sitemaps": sitemaps, "notes": notes,
                          "search_or_user_agents_blocked": len(blocked)}, indent=2))
        return 0
    print("| Agent | Purpose | Path | Verdict | Read from | Rule |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['agent']} | {r['purpose']} | {r['path']} | {r['verdict']} | {r['source']} | {r['rule']} |")
    print(f"\nSitemaps: {', '.join(sitemaps) or 'none'}")
    for note in notes:
        print("Note:", note)
    print(f"Search or user agents blocked on the paths tested: {len(blocked)}")
    print("Not tested here: firewall, CDN and bot protection. Use edge_check.py for those.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
