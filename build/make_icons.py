"""One-off: generate favicon-32.png and apple-touch-icon.png."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent


def make(size, radius, font_size, out_name):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size, size], radius=radius, fill=(15, 107, 92))
    font = ImageFont.truetype(str(ROOT / "assets/fonts/fraunces-600.ttf"), font_size)
    d.text((size / 2, size / 2), "AF", font=font, fill=(250, 247, 242),
           anchor="mm")
    img.save(ROOT / "assets" / out_name)
    print(out_name, "written")


make(32, 7, 15, "favicon-32.png")
make(180, 40, 84, "apple-touch-icon.png")
