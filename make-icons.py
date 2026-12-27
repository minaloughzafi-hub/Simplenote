# يولّد أيقونات أندرويد من icon.png ويضعها في مشروع android
from PIL import Image, ImageDraw
import os

RES = "android/app/src/main/res"
src = Image.open("icon.png").convert("RGBA")
bg = src.getpixel((2, 2))[:3]

def save(path, im):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)

def rounded(im, radius_ratio):
    s = im.width
    m = Image.new("L", (s * 4, s * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s * 4 - 1, s * 4 - 1], radius=s * 4 * radius_ratio, fill=255)
    out = im.copy()
    out.putalpha(m.resize((s, s), Image.LANCZOS))
    return out

def circle(im):
    s = im.width
    m = Image.new("L", (s * 4, s * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, s * 4 - 1, s * 4 - 1], fill=255)
    out = im.copy()
    out.putalpha(m.resize((s, s), Image.LANCZOS))
    return out

dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for n, m in dens.items():
    # الأيقونة التكيفية (108dp): الصورة مصغرة داخل المنطقة الآمنة فوق نفس لون الخلفية
    fg = int(108 * m)
    canvas = Image.new("RGBA", (fg, fg), bg + (255,))
    inner = src.resize((int(fg * 0.66), int(fg * 0.66)), Image.LANCZOS)
    canvas.alpha_composite(inner, ((fg - inner.width) // 2, (fg - inner.height) // 2))
    save(f"{RES}/mipmap-{n}/ic_launcher_foreground.png", canvas)

    sz = int(48 * m)
    base = src.resize((sz, sz), Image.LANCZOS)
    save(f"{RES}/mipmap-{n}/ic_launcher.png", rounded(base, 0.22))
    save(f"{RES}/mipmap-{n}/ic_launcher_round.png", circle(base))

hexbg = "#%02X%02X%02X" % bg
os.makedirs(f"{RES}/values", exist_ok=True)
with open(f"{RES}/values/ic_launcher_background.xml", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">%s</color>\n</resources>\n' % hexbg)
print("icons done, background", hexbg)
