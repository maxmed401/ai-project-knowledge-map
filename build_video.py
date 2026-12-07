"""Генерація відео «ШІ: карта знань» (6 кадрів → MP4 з плавними переходами)."""

from __future__ import annotations

import os
import subprocess

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = (11, 18, 32)
CARD = (20, 30, 50)
WHITE = (235, 242, 255)
MUTED = (148, 163, 184)
CYAN = (34, 211, 238)
PURPLE = (167, 139, 250)
GREEN = (52, 211, 153)
ORANGE = (245, 158, 11)
PINK = (244, 114, 182)
AUTHOR = "Кулинич Дмитро Андрійович · КН-2528Б"
FONTS = r"C:\Windows\Fonts"

AREAS = [
    ("Машинне навчання", "навчання на даних", CYAN),
    ("Нейронні мережі", "глибоке навчання", PURPLE),
    ("NLP", "мова та діалог", GREEN),
    ("Комп'ютерний зір", "зображення й відео", ORANGE),
    ("Робототехніка", "сприйняття → дія", PINK),
    ("Експертні системи", "знання й правила", CYAN),
]
STATE = [
    ("Генеративний ШІ", "текст · код · зображення", CYAN),
    ("Великі моделі", "трильйони параметрів", PURPLE),
    ("ШІ в індустрії", "медицина · освіта · транспорт", GREEN),
    ("Регулювання", "EU AI Act · стандарти", ORANGE),
]
FUTURE = [("AGI", "універсальні системи"), ("Агенти", "автономні дії"),
          ("Мультимодальність", "текст + зір + звук"), ("Етика", "довіра та безпека"),
          ("Енергоефективність", "менше ресурсів")]


def f(name: str, size: int):
    for cand in (name, "segoeui.ttf"):
        p = os.path.join(FONTS, cand)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def wrap(d, text, fnt, max_w):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def frame(title: str, num: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((110, 70), title, font=f("segoeuib.ttf", 62), fill=WHITE)
    d.rectangle((112, 160, 232, 166), fill=CYAN)
    d.text((110, 1000), AUTHOR, font=f("segoeui.ttf", 24), fill=MUTED)
    d.text((1800, 1000), f"{num:02d}", font=f("segoeui.ttf", 24), fill=MUTED)
    return img, d


def card(d, box, outline=None):
    d.rounded_rectangle(box, radius=28, fill=CARD, outline=outline, width=3)


def build_frames(out_dir: str) -> list[str]:
    os.makedirs(out_dir, exist_ok=True)
    paths = []

    def save(img, i):
        p = os.path.join(out_dir, f"slide{i}.png")
        img.save(p)
        paths.append(p)

    # 1
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.ellipse((1370, 180, 1780, 590), outline=PURPLE, width=8)
    d.text((1470, 300), "AI", font=f("segoeuib.ttf", 110), fill=PURPLE)
    d.text((110, 260), "ШТУЧНИЙ ІНТЕЛЕКТ", font=f("segoeuib.ttf", 110), fill=WHITE)
    d.text((114, 420), "карта знань: що це · напрями · стан · перспективи",
           font=f("segoeui.ttf", 42), fill=CYAN)
    d.rounded_rectangle((110, 560, 860, 640), radius=40, fill=CARD)
    d.text((150, 574), "Проєкт · Системи штучного інтелекту",
           font=f("segoeui.ttf", 28), fill=MUTED)
    d.text((110, 730), AUTHOR, font=f("segoeui.ttf", 32), fill=WHITE)
    save(img, 1)

    # 2
    img, d = frame("ЩО ТАКЕ ШІ", 2)
    card(d, (110, 230, 1810, 430))
    text = ("Здатність машин виконувати задачі, що потребують інтелекту: "
            "навчатися, розуміти мову, розпізнавати образи, ухвалювати рішення.")
    y = 275
    for line in wrap(d, text, f("segoeui.ttf", 34), 1640):
        d.text((160, y), line, font=f("segoeui.ttf", 34), fill=WHITE)
        y += 46
    items = [("ВУЗЬКИЙ ШІ", "вже працює", CYAN),
             ("ЗАГАЛЬНИЙ ШІ", "мета досліджень", PURPLE),
             ("СУПЕРІНТЕЛЕКТ", "гіпотеза", ORANGE)]
    for i, (t, s, c) in enumerate(items):
        x = 110 + i * 574
        card(d, (x, 530, x + 540, 800))
        d.ellipse((x + 40, 570, x + 80, 610), fill=c)
        d.text((x + 105, 565), t, font=f("segoeuib.ttf", 34), fill=WHITE)
        d.text((x + 40, 690), s, font=f("segoeui.ttf", 28), fill=c)
    save(img, 2)

    # 3
    img, d = frame("НАПРЯМИ ШІ", 3)
    for i, (name, desc, c) in enumerate(AREAS):
        col, row = i % 3, i // 3
        x, y = 110 + col * 574, 220 + row * 350
        card(d, (x, y, x + 540, y + 310))
        d.rectangle((x, y, x + 12, y + 310), fill=c)
        d.text((x + 40, y + 40), name, font=f("segoeuib.ttf", 34), fill=WHITE)
        d.text((x + 40, y + 200), desc, font=f("segoeui.ttf", 26), fill=c)
    save(img, 3)

    # 4
    img, d = frame("СУЧАСНИЙ СТАН", 4)
    for i, (t, s, c) in enumerate(STATE):
        col, row = i % 2, i // 2
        x, y = 110 + col * 860, 230 + row * 340
        card(d, (x, y, x + 810, y + 290))
        d.rectangle((x, y, x + 12, y + 290), fill=c)
        d.text((x + 50, y + 45), t, font=f("segoeuib.ttf", 38), fill=WHITE)
        d.text((x + 50, y + 185), s, font=f("segoeui.ttf", 28), fill=c)
    save(img, 4)

    # 5
    img, d = frame("ПЕРСПЕКТИВИ", 5)
    colors = [CYAN, PURPLE, GREEN, ORANGE, PINK]
    for i, (t, s) in enumerate(FUTURE):
        y = 225 + i * 150
        card(d, (110, y, 1810, y + 120))
        d.ellipse((150, y + 42, 186, y + 78), fill=colors[i])
        d.text((220, y + 30), t, font=f("segoeuib.ttf", 34), fill=WHITE)
        d.text((1000, y + 38), s, font=f("segoeui.ttf", 28), fill=MUTED)
    save(img, 5)

    # 6
    img, d = frame("ЯК ЦЕ ПОВ'ЯЗАНО", 6)
    layers = [("ДАНІ", 230, CYAN), ("МОДЕЛІ", 470, PURPLE), ("ЗАСТОСУНКИ", 710, GREEN)]
    for t, y, c in layers:
        card(d, (110, y, 500, y + 190), outline=c)
        d.text((170, y + 60), t, font=f("segoeuib.ttf", 36), fill=c)
    for y in (430, 670):
        d.polygon([(290, y), (320, y), (320, y + 20), (345, y + 20),
                   (305, y + 60), (265, y + 20), (290, y + 20)], fill=MUTED)
    card(d, (620, 470, 1280, 660))
    d.text((670, 530), "ML · нейромережі · NLP · CV", font=f("segoeuib.ttf", 30), fill=WHITE)
    d.text((670, 590), "робототехніка · експертні системи", font=f("segoeui.ttf", 26), fill=MUTED)
    card(d, (1370, 230, 1810, 420))
    d.text((1410, 285), "СТАН", font=f("segoeuib.ttf", 32), fill=GREEN)
    d.text((1410, 350), "→ перспективи", font=f("segoeui.ttf", 26), fill=ORANGE)
    save(img, 6)
    return paths


def make_video(frames: list[str], out_path: str) -> None:
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    per, fade = 6.0, 0.6
    args = [ffmpeg, "-y"]
    for p in frames:
        args += ["-loop", "1", "-t", str(per), "-r", "30", "-i", p]

    parts, last = [], "v0"
    parts.append("[0:v]scale=1920:1080,setsar=1[v0]")
    for i in range(1, len(frames)):
        parts.append(f"[{i}:v]scale=1920:1080,setsar=1[v{i}]")
        offset = round(i * (per - fade), 3)
        label = f"x{i}"
        parts.append(f"[{last}][v{i}]xfade=transition=fade:duration={fade}:offset={offset}[{label}]")
        last = label
    parts.append(f"[{last}]format=yuv420p[v]")
    args += ["-filter_complex", ";".join(parts), "-map", "[v]",
             "-c:v", "libx264", "-preset", "medium", "-crf", "20",
             "-r", "30", "-movflags", "+faststart", out_path]
    print("ffmpeg:", " ".join(args[:6]), "...")
    subprocess.run(args, check=True, capture_output=True)


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    frames_dir = os.path.join(base, "frames")
    frames = build_frames(frames_dir)
    out = os.path.join(base, "ШІ_карта_знань.mp4")
    make_video(frames, out)
    print("OK", out, round(os.path.getsize(out) / 1024 / 1024, 2), "МБ")
