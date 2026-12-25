"""Typeset the release specimens directly from the finished TrueType faces."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
paper, ink, accent = "#fbf7ed", "#23283c", "#9b4228"
rule = "#cbbfa6"


def face(size, region="TW", style="Regular", suffix=""):
    stem = "GenKiMinEBGaramond" + region + suffix
    return ImageFont.truetype(
        str(root / "build" / "fonts" / stem / f"{stem}-{style}.ttf"), size
    )


def page(h):
    global image, draw
    image = Image.new("RGB", (1440, h), paper)
    draw = ImageDraw.Draw(image)


def line(x, y, text, size, color=ink, **kwargs):
    font = face(size, **kwargs)
    if x + font.getlength(text) > 1400:
        raise ValueError(text)
    draw.text((x, y), text, font=font, fill=color, anchor="ls")


def save(name):
    image.save(root / "docs" / (name + ".png"))


page(574)
line(62, 72, "GENKIMIN   /   EB GARAMOND", 32, accent)
line(1035, 72, "TW     ·     Regular", 31, accent)
draw.line((64, 102, 1370, 102), fill=rule, width=2)
line(60, 238, "海邊的信", 120)
line(642, 233, "Letters by the Sea", 90, accent, style="Italic")
line(64, 345, "傍晚，潮水退到堤岸之外。她在信的末尾寫下日期，", 51)
line(64, 422, "把一枚小小的貝殼，輕輕放進信封裡。", 51)
line(65, 518, "“I will write again when the tide turns.”", 61, style="Italic")
save("reading")
page(418)
for i, r in enumerate(("TW", "TC")):
    y = 153 + 187 * i
    line(67, y, r, 60, accent, style="Bold")
    for j, c in enumerate("青清者直真令為龍"):
        line(242 + 141 * j, y, c, 112, region=r)
draw.line((66, 202, 1376, 202), fill=rule, width=2)
save("forms")
page(668)
for i, (label, style, suffix) in enumerate(
    [
        ("Original", "Regular", ""),
        ("K05", "Regular", "-K05"),
        ("K10", "Regular", "-K10"),
        ("K15", "Regular", "-K15"),
        ("Medium", "Medium", ""),
    ]
):
    y = 102 + 125 * i
    line(66, y, label, 48, accent, style="Bold")
    line(300, y, "寄往海邊的信。  Letters, 1926", 72, style=style, suffix=suffix)
    if i < 4:
        draw.line((66, y + 42, 1375, y + 42), fill=rule, width=2)
save("weights")
page(582)
for col, suffix in enumerate(("", "-K05", "-K10", "-K15")):
    x = 306 + col * 267
    line(x, 70, suffix.lstrip("-") or "Original", 40, accent)
    for row, style in enumerate(("Regular", "Italic", "Bold", "BoldItalic")):
        y = 178 + row * 115
        if col == 0:
            line(68, y, "Bold Italic" if row == 3 else style, 40, accent)
            if row < 3:
                draw.line((66, y + 39, 1375, y + 39), fill=rule, width=2)
        line(x, y, "海風 Sea", 52, style=style, suffix=suffix)
save("styles")
page(800)
for i, (r, words) in enumerate([("TWVertical", "TW"), ("TCVertical", "TC")]):
    x = 65 + i * 703
    line(x, 76, words + "  /  Vertical", 43, accent)
    draw.line((x, 103, x + 600, 103), fill=rule, width=2)
    for j, phrase in enumerate(
        [
            "「海風來了！」她說。",
            "遠方的燈塔——亮了。",
            "潮水退去，沙灘上",
            "留下《海邊的信》。",
            "書名是 Letters by the Sea。",
            "一九二六年，晴。",
        ]
    ):
        font = face(56, r)
        width = round(font.getlength(phrase))
        if width > 650:
            raise ValueError((phrase, width))
        strip = Image.new("RGB", (width + 12, 92), paper)
        ImageDraw.Draw(strip).text((4, 63), phrase, font=font, anchor="ls", fill=ink)
        image.paste(
            strip.transpose(Image.Transpose.ROTATE_270), (x + 514 - j * 101, 125)
        )
save("vertical")
