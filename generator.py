import os
from PIL import Image, ImageDraw, ImageFont


def generate_image(text):
    width, height = 800, 500

    img = Image.new("RGB", (width, height), color=(255, 230, 200))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()

    draw.text((50, 150), text, fill=(0, 0, 0), font=font)

    if not os.path.exists("static"):
        os.makedirs("static")

    path = "static/poster.png"
    img.save(path)

    return "poster.png"