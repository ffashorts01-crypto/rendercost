#!/usr/bin/env python3
"""Full-page screenshots of key pages (desktop 1280, mobile 390; light + dark) with headless Chrome. Usage: screenshots.py BASE_URL OUTDIR"""
import sys, os
from playwright.sync_api import sync_playwright
base = sys.argv[1].rstrip("/"); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
pages = {"home": "/", "pricing-runway": "/ai-video/runway/pricing/", "hub-video": "/ai-video/", "calculator-video": "/calculators/video-cost/"}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for scheme in ("light", "dark"):
        for vname, (w, h, mob) in {"desktop": (1280, 900, False), "mobile": (390, 844, True)}.items():
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1 if not mob else 2, is_mobile=mob, color_scheme=scheme)
            pg = ctx.new_page()
            for name, path in pages.items():
                pg.goto(base + path, wait_until="networkidle"); pg.wait_for_timeout(300)
                suffix = "" if scheme == "light" else "-dark"
                pg.screenshot(path=f"{out}/{name}-{vname}{suffix}.png", full_page=True)
            ctx.close()
    b.close()
print(sorted(os.listdir(out)))
