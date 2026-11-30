"""Brand cover for a photo that already has a black backdrop: adds the KM logo and a title.
The photo itself is not retouched (nails and skin untouched), only cropped/resized to 4:5.

usage: python3 scripts/photo_title.py IN.jpg OUT.jpg
Layout tuned for a composition with free black space top-right and bottom-right.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
FONTS = os.path.join(os.path.dirname(__file__), "..", "public", "fonts")
GOLD = (201, 164, 107)
GOLD_LIGHT = (226, 196, 140)
IVORY = (236, 230, 218)

W, H = 2160, 2700  # 4:5, 2x of 1080x1350 for crisp text
img = Image.open(src).convert("RGB")
sw, sh = img.size
scale = max(W / sw, H / sh)
img = img.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
l, t = (img.width - W) // 2, (img.height - H) // 2
img = img.crop((l, t, l + W, t + H))
d = ImageDraw.Draw(img)
s = W / 1080

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), int(size * s))

def spaced_width(text, f, sp):
    return sum(d.textlength(c, font=f) for c in text) + sp * s * (len(text) - 1)

def spaced(x, y, text, f, fill, sp):
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + sp * s

def diamond_line(x0, x1, y, col, diamond_at=None):
    d.line([(x0, y), (x1, y)], fill=col, width=int(1.5 * s))
    if diamond_at is not None:
        r = 4.5 * s
        cx = diamond_at
        d.polygon([(cx, y - r), (cx + r, y), (cx, y + r), (cx - r, y)], fill=col)

# --- logo, top-right ---
fk = font("Cormorant.ttf", 58)
kw, mw = d.textlength("K", font=fk), d.textlength("M", font=fk)
logo_w = kw + mw - 8 * s
right = W - 80 * s
lx, ly = right - logo_w, 48 * s
d.text((lx, ly), "K", font=fk, fill=GOLD_LIGHT)
d.text((lx + kw - 8 * s, ly + 14 * s), "M", font=fk, fill=GOLD_LIGHT)
fs = font("Cinzel.ttf", 11)
cx = lx + logo_w / 2
tw = spaced_width("NAIL ARTIST", fs, 2)
spaced(cx - tw / 2, ly + 84 * s, "NAIL ARTIST", fs, GOLD, 2)
diamond_line(cx - tw / 2 - 4, cx + tw / 2 + 4, ly + 108 * s, GOLD, cx)

# --- title, bottom-right, right-aligned ---
ft = font("Cinzel.ttf", 78)
fi = font("Cormorant-Italic.ttf", 88)
fsub = font("Cormorant.ttf", 21)
y = 1010 * s
w = spaced_width("ICE", ft, 8)
spaced(right - w, y, "ICE", ft, IVORY, 8)
q = d.textlength("Queen", font=fi)
d.text((right - q, y + 72 * s), "Queen", font=fi, fill=GOLD_LIGHT)
sub = "НАРОЩУВАННЯ · СТИЛЕТ"
w = spaced_width(sub, fsub, 3)
spaced(right - w, y + 200 * s, sub, fsub, GOLD, 3)
diamond_line(right - 110 * s, right, y + 245 * s, GOLD, right - 110 * s)

img.save(dst, quality=95)
img.resize((1080, 1350), Image.LANCZOS).save(dst.replace(".jpg", "_1080.jpg"), quality=95)
print("ok")
