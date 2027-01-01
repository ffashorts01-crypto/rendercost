#!/usr/bin/env python3
"""Generate 1200x630 Open Graph PNGs in the site style (Inter static TTFs from assets/fonts). Deterministic."""
import json, os, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "public", "og")
os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "assets", "fonts")
F_REG, F_SEMI, F_BOLD = (os.path.join(FD, f"Inter-{n}.ttf") for n in ("Regular", "SemiBold", "Bold"))
from PIL import ImageFilter
W, H = 1200, 630

_BG = None
def background():
    global _BG
    if _BG is not None: return _BG.copy()
    img = Image.new("RGB", (W, H), "#08090d")
    glow = Image.new("RGB", (W, H), "#08090d")
    g = ImageDraw.Draw(glow)
    g.ellipse([620, -260, 1380, 420], fill="#3b33a8")
    g.ellipse([-300, 380, 420, 900], fill="#1b1f5e")
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.blend(img, glow, 0.85)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill="#10131c", width=1)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill="#10131c", width=1)
    _BG = img
    return img.copy()

def mark(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=int(s * .25), fill="#4338ca")
    u = s / 32
    for bx, by, bw, bh, col in ((7, 17, 4.5, 8, "#a6a1e6"), (13.75, 11, 4.5, 14, "#cdc9f1"), (20.5, 6, 4.5, 19, "#ffffff")):
        d.rounded_rectangle([x + bx * u, y + by * u, x + (bx + bw) * u, y + (by + bh) * u], radius=int(1.2 * u), fill=col)

def draw(path, kicker, title, footer="Official prices · check dates · sources"):
    img = background(); d = ImageDraw.Draw(img)
    mark(d, 64, 56, 48)
    fw = ImageFont.truetype(F_BOLD, 34)
    d.text((126, 60), "Render", font=fw, fill="#ffffff")
    d.text((126 + d.textlength("Render", font=fw), 60), "Cost", font=fw, fill="#a5a8ff")
    fk = ImageFont.truetype(F_SEMI, 24)
    kt = kicker[:60].upper()
    tw = d.textlength(kt, font=fk)
    d.rounded_rectangle([64, 188, 64 + tw + 36, 236], radius=24, fill="#171a33", outline="#3a3f8f")
    d.text((82, 198), kt, font=fk, fill="#c7c9ff")
    size = 68 if len(title) <= 46 else 56
    ft = ImageFont.truetype(F_BOLD, size)
    y = 262
    for line in textwrap.wrap(title, width=int(1070 / (size * 0.52)))[:3]:
        d.text((64, y), line, font=ft, fill="#ffffff")
        y += int(size * 1.15)
    d.line([(64, 556), (1136, 556)], fill="#262b3d", width=1)
    d.text((64, 572), footer[:90], font=ImageFont.truetype(F_REG, 22), fill="#99a2b3")
    d.text((1136, 572), "rendercost.com", font=ImageFont.truetype(F_SEMI, 22), fill="#c7c9ff", anchor="ra")
    img.save(path, "PNG", optimize=True)

tools = json.load(open(os.path.join(ROOT, "data", "tools.json")))["tools"]
events = json.load(open(os.path.join(ROOT, "data", "events.json")))["events"]
draw(os.path.join(OUT, "default.png"), "AI video, voice and image", "The real cost of AI tools")
draw(os.path.join(OUT, "video.png"), "AI video", "Cost per second of generated video")
draw(os.path.join(OUT, "voice.png"), "AI voice", "Cost per minute of speech")
draw(os.path.join(OUT, "image.png"), "AI image", "Cost per image")
draw(os.path.join(OUT, "music.png"), "AI music", "Cost per song or track")
draw(os.path.join(OUT, "stt.png"), "Speech to text", "Cost per hour of audio transcribed")
draw(os.path.join(OUT, "coding.png"), "AI coding assistants", "Price per seat per month")
draw(os.path.join(OUT, "3d.png"), "AI 3D generation", "Cost per 3D model")
draw(os.path.join(OUT, "calculator.png"), "Calculator", "Estimate your monthly AI cost")
draw(os.path.join(OUT, "shutdowns.png"), "Shut down or cut back", "What happened, how to export, what to switch to")
draw(os.path.join(OUT, "methodology.png"), "Methodology", "Open formulas, sources, check dates")
draw(os.path.join(OUT, "price-index.png"), "Open data", "RenderCost AI Price Index: median cost of AI video, voice and images")
draw(os.path.join(OUT, "llm.png"), "Text / LLM", "LLM API prices per 1M tokens and per 1,000 words")
draw(os.path.join(OUT, "embed.png"), "Free widget", "Embed verified AI prices on your site")
draw(os.path.join(OUT, "changes.png"), "Price changes", "Every verified price change we log")
for t in tools:
    draw(os.path.join(OUT, f"{t['id']}.png"), f"{t['name']} pricing", f"{t['name']}: real cost and official plans")
    if t["id"] not in ("qwen-image", "qwen-audio-asr"):  # no alternatives pages for these tools
        draw(os.path.join(OUT, f"{t['id']}-alternatives.png"), f"{t['name']} alternatives", f"What to use instead of {t['name']}")
for ev in events:
    draw(os.path.join(OUT, f"event-{ev['id']}.png"), ev["type_labels"][0], ev["title"])
draw(os.path.join(OUT, "articles.png"), "Articles", "AI pricing reports and cost questions")
for a in json.load(open(os.path.join(ROOT, "data", "articles.json")))["articles"]:
    draw(os.path.join(OUT, f"article-{a['slug']}.png"), a["og_kicker"], a["og_title"])
draw(os.path.join(OUT, "news.png"), "AI pricing news", "Verified price changes, new models and plans")
CATS = {"price_increase": "Price increase", "price_decrease": "Price decrease", "new_model": "New model", "new_plan": "New plan", "promo": "Promo", "plan_removed": "Plan removed", "upcoming_change": "Upcoming change", "shutdown": "Shutdown"}
for n in json.load(open(os.path.join(ROOT, "data", "news.json")))["posts"]:
    draw(os.path.join(OUT, f"news-{n['slug']}.png"), CATS[n["category"]], n["headline"])
print(f"OG images in {OUT}: {len(os.listdir(OUT))}")
