# -*- coding: utf-8 -*-
"""按设计稿生成 App 图标：青蓝(#3FC8D8) → 紫红(#C2388F) 对角渐变，
   5 根白色圆头声波柱居中错落，背后极淡竖向刻度线，顶部一层轻微高光。"""
import json
import os

from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "Resources", "Assets.xcassets", "AppIcon.appiconset")
S = 1024
C1 = (63, 200, 216)
C2 = (194, 56, 143)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def base_icon():
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        for x in range(0, S, 2):
            t = (x / S) * 0.68 + (y / S) * 0.32
            d.line([(x, y), (x + 1, y)], fill=lerp(C1, C2, t))

    ticks = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    td = ImageDraw.Draw(ticks)
    for i in range(-7, 8):
        x = S // 2 + i * 52
        h = 232
        td.line([(x, S // 2 - h // 2), (x, S // 2 + h // 2)], fill=(255, 255, 255, 24), width=2)
    img = Image.alpha_composite(img.convert("RGBA"), ticks)

    bars = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bars)
    heights = [296, 448, 592, 448, 296]
    bar_w, gap = 84, 34
    total = bar_w * 5 + gap * 4
    x = (S - total) // 2
    cy = S // 2
    for h in heights:
        y0 = cy - h // 2
        bd.rounded_rectangle([x, y0, x + bar_w, y0 + h], radius=bar_w // 2, fill=(255, 255, 255, 255))
        x += bar_w + gap

    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 40), (0, 6), bars.split()[3].filter(ImageFilter.GaussianBlur(16)))
    img = Image.alpha_composite(img, shadow)
    img = Image.alpha_composite(img, bars)

    gloss = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gloss)
    for i in range(220):
        a = int(46 * (1 - i / 220) ** 2)
        gd.line([(0, i), (S, i)], fill=(255, 255, 255, a))
    img = Image.alpha_composite(img, gloss)
    return img.convert("RGB")


def main():
    os.makedirs(OUT, exist_ok=True)
    master = base_icon()
    specs = [(20, 2), (20, 3), (29, 2), (29, 3), (40, 2), (40, 3), (60, 2), (60, 3)]
    images = []
    for base, scale in specs:
        px = base * scale
        name = "icon-%d.png" % px
        master.resize((px, px), Image.LANCZOS).save(os.path.join(OUT, name), optimize=True)
        images.append({"filename": name, "idiom": "iphone", "scale": "%dx" % scale, "size": "%dx%d" % (base, base)})
    master.save(os.path.join(OUT, "icon-1024.png"), optimize=True)
    images.append({"filename": "icon-1024.png", "idiom": "ios-marketing", "scale": "1x", "size": "1024x1024"})
    with open(os.path.join(OUT, "Contents.json"), "w") as f:
        json.dump({"images": images, "info": {"author": "xcode", "version": 1}}, f, indent=2)
    root = os.path.join(os.path.dirname(__file__), "..", "Resources", "Assets.xcassets", "Contents.json")
    with open(root, "w") as f:
        json.dump({"info": {"author": "xcode", "version": 1}}, f, indent=2)
    print("icons ->", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
