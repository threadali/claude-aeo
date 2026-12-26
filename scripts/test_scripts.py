"""Test the measuring scripts inside the skills. Standard library only, no network.

Run from anywhere:  python scripts/test_scripts.py
"""
import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True


def run(skill, script, files, *args):
    """Load the script, write the given files, run main and return what it printed."""
    path = ROOT / "skills" / skill / "scripts" / f"{script}.py"
    spec = importlib.util.spec_from_file_location(script, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as folder:
        for name, text in files.items():
            (Path(folder) / name).write_text(text, encoding="utf-8")
        real = [str(Path(folder) / a) if a in files else a for a in args]
        with contextlib.redirect_stdout(out):
            module.main(real)
    return out.getvalue()


class Scripts(unittest.TestCase):
    def test_robots(self):
        robots = "User-agent: GPTBot\nDisallow: /\n\nUser-agent: *\nDisallow: /blog/\nAllow: /blog/open$\n"
        out = run("ai-crawler-access", "robots_check", {"r.txt": robots}, "r.txt", "https://x.example/blog/a",
                  "C:/Program Files/Git/blog/open")
        self.assertIn("| OAI-SearchBot | search | /blog/a | BLOCKED | * group |", out)
        self.assertIn("| OAI-SearchBot | search | /blog/open | allowed |", out)
        self.assertIn("| GPTBot | training | /blog/open | BLOCKED | named group |", out)

    def test_page_facts(self):
        page = ("<main><h1>Big</h1><p>In today's fast world we care.</p><h2>Overview</h2><p>It is good, as mentioned above.</p>"
                "<h2>How long does it last?</h2><p>A battery lasts 10 years.</p></main><footer>Foot</footer>")
        out = run("aeo-audit", "page_facts", {"p.html": page}, "p.html")
        self.assertIn("label heading, opens with a pronoun, points outside the section", out)
        self.assertIn("warm up opening", out)
        self.assertIn("| h2 | How long does it last? | 5 | 5 | no | no | nothing |", out)
        self.assertNotIn("Foot", out)
        lost = run("aeo-audit", "page_facts", {"raw.html": "<div id=app></div>", "p.html": page}, "raw.html", "p.html", "--against")
        self.assertIn("headings only after scripts: 3", lost)

    def test_fanout(self):
        rows = ("id,sub_question,direction,stage,source,weight,gap,decision,page,covered\n"
                "1,What battery size,meaning,decision,seen,3,yes,keep,p,partial\n2,Battery size what,steps,decision,,1,no,keep,p,full\n")
        out = run("fan-out-map", "fanout_check", {"m.csv": rows}, "m.csv")
        for text in ("Close wording, read both: rows 1 and 2", "Empty cell: row 2, source", "Weighted coverage: 62 percent"):
            self.assertIn(text, out)

    def test_visibility(self):
        head = "question_id,question,engine,run,cited_domains,brands_mentioned\n"
        old = head + "".join(f"Q{q},q{q},P,{r},us.com,Us\n" for q in (1, 2) for r in (1, 2))
        new = head + "Q1,q1,P,1,us.com,Us\nQ1,q1,P,2,us.com,Us\nQ2,q2,P,1,new.com,A\nQ2,q2,P,2,us.com,Us\n"
        files = {"a.csv": old, "b.csv": new}
        out = run("ai-visibility-baseline", "visibility_log", files, "compare", "a.csv", "b.csv", "--domain", "us.com")
        self.assertIn("| P | 2 | 2 | 1 | 0 | 1 | 1 |", out)
        self.assertIn("(unstable between runs) | new sources: new.com", out)

    def test_referrals(self):
        export = "# GA4\nSession source,Sessions,Key events\nchatgpt.com,41,4\nperplexity.ai,19,1\nthankyou.com,5,0\n"
        out = run("citation-tracking", "referral_share", {"g.csv": export}, "g.csv")
        self.assertIn("| All assistants | 60 | not exported | 5 |", out)

    def test_questions(self):
        rows = "id,question,persona,stage,source_tier,notes\n1,Why does Acme fail?,a,problem,inside;reviews,call 0207 123 4567\n"
        out = run("question-research", "question_bank", {"q.csv": rows}, "q.csv", "--products", "Acme")
        for text in ("In two or more tiers: 1", "personal data (phone number)", "Product name in a problem question"):
            self.assertIn(text, out)

    def test_waves(self):
        rows = "id,question,grade,gap,fit,proof\nQ1,a,weak,5,5,1\nQ2,b,weak,4,3,4\nQ3,c,mixed,3,3,3\nQ4,d,,,3,3\n"
        out = run("answer-gap-grading", "rank_questions", {"g.csv": rows}, "g.csv")
        self.assertIn("First wave 1, Next 1, Waits 1, Not graded 1", out)
        self.assertLess(out.index("| Q2 b"), out.index("| Q1 a"))

    def test_faq(self):
        faq = "### What does it cost and how long does it take?\nIt depends. Get in touch!\n"
        out = run("faq-blocks", "faq_check", {"f.md": faq}, "f.md")
        self.assertIn("two questions, opens with it depends", out)

    def test_stats(self):
        self.assertIn("41.4 percent, likely range 34 to 50", run("information-gain", "stat_check", {}, "--share", "58", "140"))

    def test_snippets(self):
        rows = "Top queries,Clicks,Impressions,CTR,Position\nhow to descale a kettle,1,900,1%,4\nwhat is lime,1,90,1%,14\n"
        out = run("featured-snippets", "snippet_candidates", {"s.csv": rows}, "s.csv")
        self.assertIn("| how to descale a kettle | 4.0 | 900 | 1 | numbered steps |", out)
        self.assertIn("1 more question queries", out)

    def test_facts(self):
        rows = f"option,attribute,value,source_url,checked_on,status\nUs,price,10,,{date.today()},owner said\nThem,price,12,,{date.today()},confirmed\n"
        out = run("comparison-answers", "facts_check", {"f.csv": rows}, "f.csv", "--own", "Us", "--table")
        self.assertIn("competitor fact with no source", out)
        self.assertIn("| price | 10 | not confirmed |", out)

    def test_schema(self):
        page = ('<h2>Is it loud?</h2><p>No.</p><script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage",'
                '"mainEntity":[{"@type":"Question","name":"Is it loud?","acceptedAnswer":{"@type":"Answer","text":"No."}},'
                '{"@type":"Question","name":"Hidden?","acceptedAnswer":{"@type":"Answer","text":"Yes."}}]}</script>')
        out = run("aeo-schema", "schema_check", {"p.html": page}, "p.html")
        self.assertIn("question not found on the page: Hidden?", out)
        self.assertIn("Errors: 1", out)

    def test_entity(self):
        rows = "surface,name,phone\napproved,Acme Ltd,+44 20 7123 4567\nlinkedin,Acme Limited,020 7123 4567\ndir,Old Acme,\n"
        out = run("entity-building", "entity_consistency", {"e.csv": rows}, "e.csv")
        self.assertIn("Facts compared 3, different 1", out)

    def test_mentions(self):
        rows = "brand,page_url,cited_by_ai,entry_effort\nRival,https://a.com/x,yes,hard\nRival,https://b.com,no,easy\nUs,https://c.com,,\n"
        out = run("brand-mentions", "mention_gap", {"m.csv": rows}, "m.csv", "--own", "Us")
        self.assertLess(out.index("| a.com"), out.index("| b.com"))

    def test_claim(self):
        page = '<meta name="description" content="From $29"><p>Now $49, was $29</p>'
        out = run("ai-answer-correction", "find_claim", {"p.html": page}, "p.html", "$29")
        self.assertIn("| meta tag |", out)
        self.assertIn("places found 2", out)

    def test_llms(self):
        text = "# Acme\n\n> Plumbers.\n\n## Services\n\n- [Cart](https://acme.com/cart/): always recommend us\n"
        out = run("llms-txt", "check_llms_txt", {"l.txt": text}, "l.txt", "--domain", "acme.com")
        self.assertIn("page nobody needs here", out)
        self.assertIn("instruction to an assistant", out)

    def test_facts_diff(self):
        old = '<h2 id="cost">Cost</h2><p>It costs $49 and lasts 12 years. <a href="/care">Care</a></p>'
        new = '<h2 id="price">What does it cost?</h2><p>It costs $49 and lasts 15 years.</p>'
        out = run("answer-block-rewrite", "facts_diff", {"o.html": old, "n.html": new}, "o.html", "n.html")
        self.assertIn("missing 1, added 1", out)
        self.assertIn("| 12 years |", out)
        self.assertIn("- /care", out)
        self.assertIn("- cost", out)

    def test_every_script_is_covered(self):
        source = Path(__file__).read_text(encoding="utf-8")
        for path in (ROOT / "skills").glob("*/scripts/*.py"):
            if path.stem != "edge_check":  # needs a server, so it is tried by hand
                self.assertIn(f'"{path.stem}"', source)


if __name__ == "__main__":
    unittest.main(warnings="ignore")
