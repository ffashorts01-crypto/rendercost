#!/usr/bin/env python3
"""Render favicon.png / favicon.ico from the RenderCost mark."""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 512
im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, S, S], radius=128, fill="#4338ca")
u = S / 32
for bx, by, bw, bh, col in ((7, 17, 4.5, 8, (255, 255, 255, 153)), (13.75, 11, 4.5, 14, (255, 255, 255, 204)), (20.5, 6, 4.5, 19, (255, 255, 255, 255))):
    d.rounded_rectangle([bx * u, by * u, (bx + bw) * u, (by + bh) * u], radius=int(1.2 * u), fill=col)
pub = os.path.join(ROOT, "site", "public")
im.resize((180, 180), Image.LANCZOS).save(os.path.join(pub, "favicon.png"))
im.save(os.path.join(pub, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
