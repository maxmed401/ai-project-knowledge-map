"""Проєкт «ШІ: карта знань» — генерація презентації (6 слайдів) та інфографіки.

Кулинич Дмитро Андрійович, група КН-2528Б.
"""

from __future__ import annotations

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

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

AREAS = [
    ("Машинне навчання", "навчання на даних", "◉", CYAN),
    ("Нейронні мережі", "глибоке навчання", "◈", PURPLE),
    ("NLP", "мова та діалог", "❝", GREEN),
    ("Комп'ютерний зір", "зображення й відео", "◉", ORANGE),
    ("Робототехніка", "сприйняття → дія", "⚙", PINK),
    ("Експертні системи", "знання й правила", "▣", CYAN),
]

STATE = [
    ("Генеративний ШІ", "текст · код · зображення", CYAN),
    ("Великі моделі", "трильйони параметрів", PURPLE),
    ("ШІ в індустрії", "медицина · освіта · транспорт", GREEN),
    ("Регулювання", "EU AI Act · стандарти", ORANGE),
]

FUTURE = [
    ("AGI", "універсальні системи"),
    ("Агенти", "автономні дії"),
    ("Мультимодальність", "текст + зір + звук"),
    ("Етика", "довіра та безпека"),
    ("Енергоефективність", "менше ресурсів"),
]


# ---------------------------------------------------------------------------
# PowerPoint
# ---------------------------------------------------------------------------
def _text(slide, text, x, y, w, h, size, color=WHITE, bold=False,
          align=PP_ALIGN.LEFT, font="Segoe UI", spacing=1.0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = spacing
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = font
    run.font.color.rgb = RGBColor(*color)
    return box


def _rect(slide, x, y, w, h, fill, radius=True, line=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*fill)
    if line:
        shape.line.color.rgb = RGBColor(*line)
        shape.line.width = Pt(2)
    else:
        shape.line.fill.background()
    if radius:
        try:
            shape.adjustments[0] = 0.12
        except Exception:
            pass
    return shape


def _bg(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                   Inches(13.333), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*BG)
    shape.line.fill.background()


def _footer(slide, num):
    _text(slide, AUTHOR, 0.7, 6.95, 6, 0.35, 10, MUTED)
    _text(slide, f"{num:02d}", 12.2, 6.95, 0.5, 0.35, 10, MUTED, align=PP_ALIGN.RIGHT)


def _heading(slide, text, num):
    _text(slide, text, 0.75, 0.55, 11.5, 0.9, 34, WHITE, bold=True)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.78), Inches(1.45),
                                 Inches(1.4), Inches(0.07))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(*CYAN)
    bar.line.fill.background()
    _footer(slide, num)


def build_pptx(path: str) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # 1 — титул
    s = prs.slides.add_slide(blank)
    _bg(s)
    ring = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.6), Inches(1.1),
                              Inches(3.0), Inches(3.0))
    ring.fill.background()
    ring.line.color.rgb = RGBColor(*PURPLE)
    ring.line.width = Pt(3)
    _text(s, "AI", 9.6, 1.1, 3.0, 3.0, 54, PURPLE, bold=True, align=PP_ALIGN.CENTER)
    _text(s, "ШТУЧНИЙ ІНТЕЛЕКТ", 0.9, 1.6, 8.4, 1.1, 54, WHITE, bold=True)
    _text(s, "карта знань: що це · напрями · стан · перспективи",
          0.9, 2.75, 8.4, 0.8, 22, CYAN)
    _rect(s, 0.9, 4.3, 4.55, 0.55, CARD)
    _text(s, "Проєкт · Системи штучного інтелекту", 0.9, 4.3, 4.55, 0.55, 12, MUTED,
          align=PP_ALIGN.CENTER)
    _text(s, AUTHOR, 0.9, 5.9, 8, 0.45, 16, WHITE)

    # 2 — що таке ШІ
    s = prs.slides.add_slide(blank)
    _bg(s)
    _heading(s, "ЩО ТАКЕ ШІ", 2)
    _rect(s, 0.75, 1.95, 11.8, 1.5, CARD)
    _text(s, "Здатність машин виконувати задачі, що потребують інтелекту: "
             "навчатися, розуміти мову, розпізнавати образи, ухвалювати рішення.",
          1.1, 2.05, 11.1, 1.3, 19, WHITE)
    items = [
        ("ВУЗЬКИЙ ШІ", "вже працює", CYAN),
        ("ЗАГАЛЬНИЙ ШІ", "мета досліджень", PURPLE),
        ("СУПЕРІНТЕЛЕКТ", "гіпотеза", ORANGE),
    ]
    for i, (title, sub, color) in enumerate(items):
        x = 0.75 + i * 4.0
        _rect(s, x, 4.05, 3.6, 2.05, CARD)
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.3), Inches(4.3),
                                 Inches(0.35), Inches(0.35))
        dot.fill.solid()
        dot.fill.fore_color.rgb = RGBColor(*color)
        dot.line.fill.background()
        _text(s, title, x + 0.8, 4.22, 2.6, 0.5, 18, WHITE, bold=True)
        _text(s, sub, x + 0.3, 5.1, 3.0, 0.5, 15, color)

    # 3 — напрями
    s = prs.slides.add_slide(blank)
    _bg(s)
    _heading(s, "НАПРЯМИ ШІ", 3)
    for i, (name, desc, icon, color) in enumerate(AREAS):
        col, row = i % 3, i // 3
        x, y = 0.75 + col * 4.0, 1.85 + row * 2.5
        _rect(s, x, y, 3.6, 2.15, CARD)
        _text(s, icon, x + 0.25, y + 0.18, 0.7, 0.7, 26, color,
              align=PP_ALIGN.CENTER, font="Segoe UI Symbol")
        _text(s, name, x + 1.0, y + 0.2, 2.4, 0.6, 18, WHITE, bold=True)
        _text(s, desc, x + 0.3, y + 1.25, 3.0, 0.6, 14, color)

    # 4 — сучасний стан
    s = prs.slides.add_slide(blank)
    _bg(s)
    _heading(s, "СУЧАСНИЙ СТАН", 4)
    for i, (title, sub, color) in enumerate(STATE):
        col, row = i % 2, i // 2
        x, y = 0.75 + col * 6.0, 1.95 + row * 2.35
        _rect(s, x, y, 5.65, 2.0, CARD)
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                 Inches(0.09), Inches(2.0))
        bar.fill.solid()
        bar.fill.fore_color.rgb = RGBColor(*color)
        bar.line.fill.background()
        _text(s, title, x + 0.4, y + 0.25, 4.9, 0.6, 20, WHITE, bold=True)
        _text(s, sub, x + 0.4, y + 1.1, 4.9, 0.6, 15, color)

    # 5 — перспективи
    s = prs.slides.add_slide(blank)
    _bg(s)
    _heading(s, "ПЕРСПЕКТИВИ", 5)
    for i, (title, sub) in enumerate(FUTURE):
        y = 1.8 + i * 1.02
        _rect(s, 0.75, y, 11.8, 0.85, CARD)
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.0), Inches(y + 0.27),
                                 Inches(0.3), Inches(0.3))
        dot.fill.solid()
        dot.fill.fore_color.rgb = RGBColor(*[CYAN, PURPLE, GREEN, ORANGE, PINK][i])
        dot.line.fill.background()
        _text(s, title, 1.55, y, 4.6, 0.85, 18, WHITE, bold=True)
        _text(s, sub, 6.3, y, 5.9, 0.85, 15, MUTED)

    # 6 — карта зв'язків
    s = prs.slides.add_slide(blank)
    _bg(s)
    _heading(s, "ЯК ЦЕ ПОВ'ЯЗАНО", 6)
    layers = [
        ("ДАНІ", 1.05, CYAN),
        ("МОДЕЛІ", 3.15, PURPLE),
        ("ЗАСТОСУНКИ", 5.35, GREEN),
    ]
    for title, y, color in layers:
        _rect(s, 0.75, y, 2.6, 1.35, CARD, line=color)
        _text(s, title, 0.75, y, 2.6, 1.35, 18, color, bold=True,
              align=PP_ALIGN.CENTER)
    for y in (2.4, 4.5):
        arrow = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(1.75), Inches(y),
                                   Inches(0.6), Inches(0.55))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = RGBColor(*MUTED)
        arrow.line.fill.background()

    boxes = [
        ("ML · нейромережі", 3.75, 3.05, 4.4, PURPLE),
        ("NLP · CV · роботи · ЕС", 3.75, 5.25, 8.0, GREEN),
        ("Стан → Перспективи", 9.0, 1.05, 3.55, ORANGE),
    ]
    for text, x, y, w, color in boxes:
        _rect(s, x, y, w, 1.25, CARD)
        _text(s, text, x, y, w, 1.25, 15, WHITE, align=PP_ALIGN.CENTER)
    _text(s, "навчання", 3.75, 3.35, 2.2, 0.5, 12, PURPLE)
    _text(s, "застосування", 3.75, 5.55, 2.4, 0.5, 12, GREEN)

    prs.save(path)


# ---------------------------------------------------------------------------
# Інфографіка (PNG)
# ---------------------------------------------------------------------------
W, H = 1600, 2400
FONT_DIR = r"C:\Windows\Fonts"


def font(name: str, size: int):
    for candidate in (os.path.join(FONT_DIR, name), os.path.join(FONT_DIR, "segoeui.ttf")):
        if os.path.exists(candidate):
            try:
                return ImageFont.truetype(candidate, size)
            except Exception:
                pass
    return ImageFont.load_default()


def card(draw, box, fill=CARD, outline=None, radius=24, width=2):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for w in words:
        trial = (line + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def draw_centered_lines(draw, lines, fnt, cx, y, fill, spacing=10):
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def build_png(path: str) -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_title = font("segoeuib.ttf", 96)
    f_sub = font("segoeui.ttf", 42)
    f_h = font("segoeuib.ttf", 56)
    f_card = font("segoeuib.ttf", 38)
    f_desc = font("segoeui.ttf", 30)

    d.text((90, 120), "ШТУЧНИЙ ІНТЕЛЕКТ", font=f_title, fill=WHITE)
    d.text((94, 240), "карта знань: напрями · стан · перспективи", font=f_sub, fill=CYAN)
    d.text((94, 310), AUTHOR, font=f_desc, fill=MUTED)

    # Визначення
    card(d, (90, 400, 1510, 660), fill=CARD)
    d.text((130, 435), "ЩО ТАКЕ ШІ", font=f_h, fill=PURPLE)
    definition = ("Здатність машин виконувати задачі, що потребують інтелекту: "
                  "навчатися, розуміти мову, розпізнавати образи, ухвалювати рішення.")
    y = 520
    for line in wrap(d, definition, f_desc, 1330):
        d.text((130, y), line, font=f_desc, fill=WHITE)
        y += 44

    # Напрями
    d.text((90, 720), "НАПРЯМИ", font=f_h, fill=CYAN)
    colors = [CYAN, PURPLE, GREEN, ORANGE, PINK, CYAN]
    for i, (name, desc, _icon, color) in enumerate(AREAS):
        col, row = i % 2, i // 2
        x0 = 90 + col * 760
        y0 = 810 + row * 250
        card(d, (x0, y0, x0 + 700, y0 + 215))
        d.rounded_rectangle((x0, y0, x0 + 14, y0 + 215), radius=7, fill=color)
        d.text((x0 + 50, y0 + 35), name, font=f_card, fill=WHITE)
        d.text((x0 + 50, y0 + 115), desc, font=f_desc, fill=color)

    # Стан
    d.text((90, 1600), "СУЧАСНИЙ СТАН", font=f_h, fill=GREEN)
    for i, (title, sub, color) in enumerate(STATE):
        col, row = i % 2, i // 2
        x0 = 90 + col * 760
        y0 = 1690 + row * 190
        card(d, (x0, y0, x0 + 700, y0 + 160))
        d.text((x0 + 40, y0 + 25), title, font=f_card, fill=WHITE)
        d.text((x0 + 40, y0 + 90), sub, font=f_desc, fill=color)

    # Перспективи
    d.text((90, 2110), "ПЕРСПЕКТИВИ", font=f_h, fill=ORANGE)
    chips = ["AGI", "агенти", "мультимодальність", "етика", "енергоефективність"]
    x = 90
    for text in chips:
        w = int(d.textlength(text, font=f_desc)) + 60
        d.rounded_rectangle((x, 2180, x + w, 2260), radius=40, fill=CARD,
                            outline=(60, 75, 100), width=2)
        d.text((x + 30, 2200), text, font=f_desc, fill=WHITE)
        x += w + 24

    d.text((90, 2320), "Проєкт · Системи штучного інтелекту", font=f_desc, fill=MUTED)
    img.save(path)


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    build_pptx(os.path.join(base, "ШІ_карта_знань.pptx"))
    build_png(os.path.join(base, "ШІ_інфографіка.png"))
    print("OK")
