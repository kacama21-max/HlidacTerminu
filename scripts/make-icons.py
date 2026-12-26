from PIL import Image, ImageDraw
import os

SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
BG = (13, 43, 62)        # tmavě modrá
CREAM = (244, 241, 232)
AMBER = (245, 166, 35)
RED = (229, 72, 77)


def draw_logo(img, scale=1.0):
    """Kalendář se zvonkem, kreslený v kódu. scale < 1 pro adaptive foreground."""
    d = ImageDraw.Draw(img)
    W, H = img.size
    # kalendář vycentrovaný, velikost podle scale
    cw, ch = W * 0.72 * scale, H * 0.66 * scale
    x0, y0 = (W - cw) / 2, (H - ch) / 2 + H * 0.03 * scale
    x1, y1 = x0 + cw, y0 + ch
    r = cw * 0.08
    # tělo kalendáře
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=CREAM)
    # horní červený pruh
    d.rounded_rectangle([x0, y0, x1, y0 + ch * 0.26], radius=r, fill=RED)
    d.rectangle([x0, y0 + ch * 0.18, x1, y0 + ch * 0.26], fill=RED)
    # kroužky nahoře
    for fx in (0.28, 0.72):
        cx = x0 + cw * fx
        d.rounded_rectangle([cx - cw * 0.035, y0 - ch * 0.07, cx + cw * 0.035, y0 + ch * 0.12],
                            radius=cw * 0.035, fill=AMBER)
    # tečky dnů
    for row in range(3):
        for col in range(4):
            cx = x0 + cw * (0.20 + col * 0.20)
            cy = y0 + ch * (0.42 + row * 0.20)
            rad = cw * 0.045
            d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=BG)
    # zvonek vpravo dole přes kalendář
    bx, by = x0 + cw * 0.78, y0 + ch * 0.80
    br = cw * 0.24
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=AMBER, outline=BG, width=max(2, int(W * 0.02 * scale)))
    # tělo zvonku
    bw, bh = br * 0.95, br * 1.05
    d.pieslice([bx - bw / 2, by - bh * 0.72, bx + bw / 2, by + bh * 0.28], 180, 360, fill=BG)
    d.rectangle([bx - bw / 2, by - bh * 0.22, bx + bw / 2, by + bh * 0.18], fill=BG)
    d.rounded_rectangle([bx - bw * 0.62, by + bh * 0.14, bx + bw * 0.62, by + bh * 0.30],
                        radius=bw * 0.08, fill=BG)
    d.ellipse([bx - br * 0.14, by + bh * 0.34, bx + br * 0.14, by + bh * 0.62], fill=BG)
    return img


for name, px in SIZES.items():
    folder = f"android/app/src/main/res/mipmap-{name}"
    os.makedirs(folder, exist_ok=True)
    img = Image.new("RGB", (px, px), BG)
    draw_logo(img)
    img.save(f"{folder}/ic_launcher.png")
    img.save(f"{folder}/ic_launcher_round.png")
    fg = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    draw_logo(fg, 0.72)
    fg.save(f"{folder}/ic_launcher_foreground.png")

vals = "android/app/src/main/res/values"
os.makedirs(vals, exist_ok=True)
open(f"{vals}/ic_launcher_background.xml", "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<resources><color name="ic_launcher_background">#0D2B3E</color></resources>\n'
)
print("icons done")
