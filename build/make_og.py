"""One-off: generate assets/og-image.png (1200x630)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 630

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
# Gradient ivory -> pale teal, kiri ke kanan
c1, c2 = (250, 247, 242), (207, 227, 221)
for x in range(W):
    t = x / W
    col = tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
    d.line([(x, 0), (x, H)], fill=col)

fraunces = ImageFont.truetype(str(ROOT / "assets/fonts/fraunces-600.ttf"), 110)
inter = ImageFont.truetype(str(ROOT / "assets/fonts/inter-500.ttf"), 44)
inter_small = ImageFont.truetype(str(ROOT / "assets/fonts/inter-500.ttf"), 30)

d.rectangle([80, 176, 200, 182], fill=(15, 107, 92))          # garis aksen teal
d.text((80, 220), "Ahmad Fahmy", font=fraunces, fill=(28, 27, 26))
d.text((84, 370), "Fullstack Software Engineer", font=inter, fill=(15, 107, 92))
d.text((84, 520), "Eka Hospital · Banten, Indonesia", font=inter_small, fill=(138, 133, 128))

img.save(ROOT / "assets/og-image.png", optimize=True)
print("og-image.png written")
