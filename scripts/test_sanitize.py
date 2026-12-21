#!/usr/bin/env python3
"""Collector input sanitization: a hacked vendor page must not inject HTML/script into data or the site."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sanitize import clean_text, clean_obj
evil = ['<script>alert(1)</script>Price $10', '<img src=x onerror=alert(1)>Plan', '<iframe src="//evil"></iframe>x', 'a\x00b\x1bc', '<style>body{display:none}</style>ok', '<a href="javascript:alert(1)">buy</a>']
for e in evil:
    out = clean_text(e)
    assert "<" not in out and "onerror" not in out and "\x00" not in out and "\x1b" not in out and "javascript:" not in out.lower().replace("buy", "") or out == "buy", (e, out)
assert clean_obj({"a": ["<b>x</b>", {"b": "<script>1</script>y"}]}) == {"a": ["x", {"b": "y"}]}, clean_obj({"a": ["<b>x</b>", {"b": "<script>1</script>y"}]})
print("sanitize ok")
