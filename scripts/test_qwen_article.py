#!/usr/bin/env python3
"""Self-test for the article generator clean-up and banned-word rules (no network, no build)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qwen_article as q

paths = {"/llm/gpt-6-2-sol-vs-claude-sonnet-5-5/", "/ai-voice/murf/pricing/"}
notes = []
c = lambda t: q.clean_text_field(t, paths, notes, "t")

assert c("a<br>b<br/>c<br />d") == "a; b; c; d"
assert c("x <b>bold</b> and <em>it</em>") == "x bold and it"
assert c("see <script>alert(1)</script>") == "see <script>alert(1)</script>"  # real HTML still rejected later
assert c("if x < 5 and y > 3") == "if x < 5 and y > 3"
assert c("[A](/llm/claude-sonnet-5-5-vs-gpt-6-2-sol/)") == "[A](/llm/gpt-6-2-sol-vs-claude-sonnet-5-5/)"
assert c("[B](/nope/page/)") == "B"
assert c("[C](/ai-voice/murf/pricing/)") == "[C](/ai-voice/murf/pricing/)"
assert c("[D](https://example.com/x)") == "[D](https://example.com/x)"

hit = lambda t: (q.banned_hit(t).group(0) if q.banned_hit(t) else None)
for t in ["human voice actor review time", "under review", "manual review process"]:
    assert hit(t) is None, t
for t in ["our review of Runway", "user reviews", "customer reviews", "we reviewed it", "the review", "5 stars",
          "rated", "ratings", "testimonial", "<script>x</script>", "{x}", "editorial review of Runway"]:
    assert hit(t) is not None, t

art = {"lead": "a<br>b", "sections": [{"h2": "Short answer", "blocks": [
    {"type": "p", "text": "[B](/missing/)"},
    {"type": "table", "columns": ["x", "y"], "rows": [{"cells": ["1", "2"], "note": "voice actor review time"}]}]}],
    "faq": [{"q": "q<br/>", "a": "a"}]}
out = q.sanitize_article(art, paths)
assert art["lead"] == "a; b" and art["sections"][0]["blocks"][0]["text"] == "B" and art["faq"][0]["q"] == "q", art
assert len(out) == 3, out
assert q.sanitize_article({"sections": None}, paths) == []
print("qwen_article clean-up ok")
