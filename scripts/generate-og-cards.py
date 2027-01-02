from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets/images"
FONTS = Path("/usr/share/fonts/truetype/dejavu")

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONTS / name), size)

def make_card(lang, name, subtitle, topics):
    img = Image.new("RGB", (1200, 630), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    photo = Image.open(ASSETS / "ivan-shirinsky.jpg").convert("RGB")
    photo = ImageOps.fit(photo, (350, 450))
    img.paste(photo, (60, 90))

    draw.rectangle((0, 0, 1200, 12), fill="#4051B5")

    x = 465

    draw.text((x, 105), name,
              font=font(43, True), fill="#20242B")

    draw.multiline_text((x, 190), subtitle,
                        font=font(32), fill="#4051B5",
                        spacing=12)

    draw.line((x, 310, 1130, 310), fill="#D8DCE5", width=2)

    draw.multiline_text((x, 345), topics,
                        font=font(27), fill="#454B55",
                        spacing=15)

    draw.text((x, 510), "ivanshirinsky.com",
              font=font(26), fill="#4051B5")

    img.save(ASSETS / f"og-default-{lang}.png", optimize=True)

make_card(
    "ru",
    "Иван Ширинский",
    "Ревматология и\nклинические исследования",
    "Остеоартрит\nМультиморбидность\nДоказательная медицина"
)

make_card(
    "en",
    "Ivan V. Shirinsky",
    "Rheumatology and\nClinical Research",
    "Osteoarthritis\nMultimorbidity\nEvidence-Based Medicine"
)
