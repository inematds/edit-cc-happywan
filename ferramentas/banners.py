#!/usr/bin/env python3
"""Make localized previews and the guide's chapter strip from the approved art."""
from pathlib import Path
import json

from PIL import Image, ImageDraw, ImageFont, ImageOps

GUIDE = Path(__file__).resolve().parents[1] / "guia"
ASSETS = GUIDE / "assets"
SOURCE = ASSETS / "hero.png"
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def font(size):
    return ImageFont.truetype(FONT, size)

art = Image.open(SOURCE).convert("RGB")
for lang in ("pt", "en", "es"):
    suffix = "" if lang == "pt" else "-" + lang
    words = json.loads((GUIDE / f"conteudo.{lang}.json").read_text())
    hero = ImageOps.fit(art, (1400, 788))
    title = {"pt": "EDITE COM", "en": "EDIT WITH", "es": "EDITA CON"}[lang]
    ink = ImageDraw.Draw(hero)
    ink.text((62, 292), title, font=font(69), fill="#ffffff")
    ink.text((62, 374), "HAPPYWAN", font=font(91), fill="#fed48a")
    ink.text((65, 505), "CLAUDE CODE  /  INEMA.CLUB", font=font(27), fill="#dae4f2")
    hero.save(ASSETS / f"banner{suffix}.jpg", quality=92, optimize=True)

    strip = Image.new("RGB", (1400, 560), "#0e1019")
    ink = ImageDraw.Draw(strip)
    ink.text((60, 47), words["roteiro_label"], font=font(52), fill="white")
    ink.line((68, 333, 1332, 333), fill="#d8a344", width=3)
    for index, word in enumerate(words["grade"]):
        x = 60 + index * 215
        tile = ImageOps.fit(art.crop((590 + (index % 3) * 124, 78 + (index // 3) * 210,
                                     965 + (index % 3) * 124, 470 + (index // 3) * 210)), (195, 154))
        strip.paste(tile, (x, 155))
        ink.rounded_rectangle((x, 155, x + 195, 309), radius=6, outline="#65718f", width=2)
        ink.ellipse((x + 91, 326, x + 104, 339), fill="#ffda94")
        ink.text((x + 98, 377), word, anchor="mt", font=font(28), fill="#ffffff")
    ink.text((62, 484), "INEMA.CLUB", font=font(32), fill="#f8c874")
    strip.save(ASSETS / f"banner-grade{suffix}.jpg", quality=91, optimize=True)
