"""Build the twelve-panel Littlewyse art proof as six imposed A3 sides."""

import argparse
import json
import re
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from pypdf import PdfReader
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


JOB = Path(__file__).resolve().parent
BRAND_PROOF = JOB / "liams-big-little-adventure-a3-proof-v9.pdf"
ART = JOB / "art"
SHEET_WIDTH, HEIGHT = landscape(A3)
WIDTH = SHEET_WIDTH / 2
IMPOSITION = [(12, 1), (2, 11), (10, 3), (4, 9), (8, 5), (6, 7)]
FOLIOS = {
    3: "03-morning", 4: "04-sleeping", 5: "05-joke", 6: "06-pack",
    7: "07-backpack", 8: "08-window", 9: "09-moo", 12: "12-gate",
}
INK = HexColor("#174488")
BLUE = HexColor("#10409C")
ORANGE = HexColor("#C44009")
OWNERSHIP_PAPER = HexColor("#FDF6E8")
SUNSHINE = HexColor("#FFCB47")
MINT = HexColor("#55C5A1")
MARGIN = 27
ACTIVITY_TYPES = "Coloring · Tracing · Seek-and-find · Drawing"


def register_fonts():
    for weight in ("Medium", "SemiBold", "Bold"):
        pdfmetrics.registerFont(TTFont(weight, JOB / "fonts" / f"Fredoka-{weight}.ttf"))
    for weight in ("SemiBold", "ExtraBold", "Black"):
        pdfmetrics.registerFont(TTFont(f"Nunito{weight}", JOB / "fonts" / f"Nunito-{weight}.ttf"))


def text_lines(canvas, lines, x, y, font, size, leading, color=INK, centered=False):
    canvas.setFillColor(color)
    canvas.setFont(font, size)
    draw = canvas.drawCentredString if centered else canvas.drawString
    for line in lines:
        draw(x, y, line)
        y -= leading


def wrapped(text, font, size, max_width):
    lines = []
    line = ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if line and pdfmetrics.stringWidth(candidate, font, size) > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    return [*lines, line]


def art(canvas, name, x, y, width, height, *, cover=False):
    path = ART / f"{name}.png"
    if cover:
        with Image.open(path) as source:
            scale = min(source.width / width, source.height / height)
            cropped = ImageOps.fit(source.convert("RGB"), (round(width * scale), round(height * scale)))
            canvas.drawImage(ImageReader(cropped), x, y, width, height)
    else:
        canvas.drawImage(str(path), x, y, width, height, mask="auto",
                         preserveAspectRatio=True, anchor="c")


def wash(canvas, x, y, width, height, rgb, *, opacity, top=True):
    """Lay a soft wash over just the part of the scene that carries copy."""
    strip = Image.new("RGBA", (1, 256))
    alpha = [round(opacity * 255 * (1 - row / 255) ** 0.7) for row in range(256)]
    strip.putdata([(*rgb, value) for value in (alpha if top else alpha[::-1])])
    canvas.drawImage(ImageReader(strip), x, y, width, height, mask="auto")


def full_page(canvas, name):
    art(canvas, name, 0, 0, WIDTH, HEIGHT, cover=True)


def wordmark(canvas, logo, x, y, width):
    height = width * 150 / 570
    canvas.drawImage(logo, x, y, width, height, mask="auto")


def cover_title_line(canvas, text, y, size, color, outline_width):
    font = "NunitoBlack"
    x = (WIDTH - pdfmetrics.stringWidth(text, font, size)) / 2
    canvas.saveState()
    canvas.setFillColor(color)
    canvas.setStrokeColor(white)
    canvas.setLineWidth(outline_width)
    canvas.setLineJoin(1)
    lettering = canvas.beginText(x, y)
    lettering.setFont(font, size)
    lettering.setTextRenderMode(6)
    lettering.textOut(text)
    canvas.drawText(lettering)
    # Restore the solid fill inside the clipped glyphs to keep the outline outside.
    canvas.rect(0, y - size, WIDTH, 2 * size, stroke=0, fill=1)
    canvas.restoreState()


def folio(canvas, page):
    dx = MARGIN + 13 if page % 2 == 0 else WIDTH - MARGIN - 13
    canvas.setFillColor(SUNSHINE if page % 2 == 0 else MINT)
    canvas.circle(dx, 34, 12, fill=1, stroke=0)
    text_lines(canvas, [str(page - 2)], dx, 29.8, "Bold", 12, 0, centered=True)


def brand_mark(canvas, mark, *, on_art=False):
    x = WIDTH - MARGIN - 19
    if on_art:
        x -= 8
    canvas.drawImage(mark, x, HEIGHT - 58, 19, 16, mask="auto")


def front_cover(canvas, logo):
    full_page(canvas, "01-cover-v4")
    center = WIDTH / 2
    wordmark(canvas, logo, center - 76, 779, 152)
    text_lines(canvas, ["Little Explorers  ·  Book 01"], center, 757,
               "NunitoSemiBold", 15, 0, BLUE, centered=True)
    cover_title_line(canvas, "Liam’s Big Little", 696, 61, BLUE, 6.4)
    cover_title_line(canvas, "Adventure", 618, 95, ORANGE, 9.2)
    canvas.setFillColor(SUNSHINE)
    canvas.roundRect(center - 111, 571, 222, 34, 17, stroke=0, fill=1)
    text_lines(canvas, ["6 activities inside"], center, 579, "NunitoExtraBold", 23, 0, BLUE, centered=True)
    text_lines(canvas, [ACTIVITY_TYPES], center, 550, "NunitoSemiBold", 16, 0, BLUE, centered=True)


def ownership(canvas, mark):
    canvas.setFillColor(OWNERSHIP_PAPER)
    canvas.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)
    art(canvas, "02-ownership", WIDTH / 2 - 145, 410, 290, 290)
    text_lines(canvas, ["This book belongs to"], WIDTH / 2, 380,
               "Bold", 37, 0, BLUE, centered=True)
    canvas.setStrokeColor(BLUE)
    canvas.setLineWidth(1.1)
    canvas.line(102, 320, WIDTH - 102, 320)
    brand_mark(canvas, mark, on_art=True)


def story(canvas, mark, page, copy):
    illustrated = page in (3, 5, 9)
    if illustrated:
        full_page(canvas, FOLIOS[page] + "-v4")
    elif page == 4:
        art(canvas, FOLIOS[page], 43, 53, WIDTH - 86, 600)
    elif page == 8:
        full_page(canvas, "08-window-v2")
    else:
        art(canvas, FOLIOS[page], 0, -165, WIDTH, HEIGHT, cover=True)
    x = 74 if page in (3, 9) else 65
    y = 750
    size = {3: 29, 4: 26, 5: 24.5, 8: 26, 9: 26, 12: 26}[page]
    leading = size + 7
    accent_lines = {3: 1, 4: 2, 5: 3, 8: 1, 9: 0, 12: 0}
    line_breaks = {(3, 0): "more than", (5, 2): "Daddy asked.", (8, 0): "outside", (12, 1): "to see"}
    for index, phrase in enumerate(copy):
        accent = index == accent_lines.get(page)
        font = "SemiBold" if accent or (page == 5 and index == 0) else "Medium"
        marker = line_breaks.get((page, index))
        if marker and marker in phrase:
            before, middle, after = phrase.partition(marker)
            lines = [before.rstrip(), middle + after]
        else:
            lines = wrapped(phrase, font, size, WIDTH - 2 * x)
        if page == 3 and accent:
            highlight_width = pdfmetrics.stringWidth(lines[0], font, size) + 26
            canvas.setFillColor(HexColor("#FFE28B"))
            canvas.roundRect(x - 13, y - 8, highlight_width, size + 9, 15, fill=1, stroke=0)
        text_lines(canvas, lines, x, y, font, size, leading,
                   ORANGE if accent and page in (3, 5, 9) else BLUE if accent else INK)
        y -= len(lines) * leading
        if page == 3 and index == 0:
            y -= 9
    brand_mark(canvas, mark, on_art=illustrated)
    folio(canvas, page)


def activity_head(canvas, page, activity):
    x = MARGIN + 11 if page % 2 == 0 else MARGIN + 17
    text_lines(canvas, [activity["title"]], x, 752, "Bold", 36, 0, BLUE)
    prompt = wrapped(activity["prompts"][0], "Medium", 20, WIDTH - x - MARGIN - 20)
    text_lines(canvas, prompt, x, 714, "Medium", 20, 26)


def packing(canvas, mark, page, activity):
    if page == 6:
        full_page(canvas, "06-pack-v2")
        wash(canvas, 0, 640, WIDTH, HEIGHT - 640, (255, 232, 210), opacity=0.70)
    else:
        art(canvas, FOLIOS[page], 83, 87, WIDTH - 166, 545)
    activity_head(canvas, page, activity)
    brand_mark(canvas, mark)
    folio(canvas, page)


def search_art():
    # The key previews are details from the exact version placed on the spread.
    key_boxes = {
        "cow": (300, 610, 565, 875),
        "house": (1072, 416, 1331, 675),
        "bird": (1208, 119, 1398, 309),
        "flower": (530, 766, 686, 922),
    }
    with Image.open(ART / "10-11-search-v2.png") as source:
        scene = source.convert("RGB")
    previews = {kind: ImageReader(scene.crop(box)) for kind, box in key_boxes.items()}
    height = scene.height
    half_width = round(height * WIDTH / HEIGHT)
    panel = ImageOps.fit(scene, (half_width * 2, height))
    split = panel.width // 2
    panorama = [
        ImageReader(panel.crop((left, 0, right, panel.height)))
        for left, right in ((0, split), (split, panel.width))
    ]
    return panorama, previews


def key_preview(canvas, preview, center):
    canvas.saveState()
    circle = canvas.beginPath()
    circle.circle(center, 56, 19)
    canvas.clipPath(circle, stroke=0, fill=0)
    canvas.drawImage(preview, center - 19, 37, 38, 38)
    canvas.restoreState()


def search_panel(canvas, mark, page, activity, panorama, previews, counts):
    canvas.drawImage(panorama[page - 10], 0, 0, WIDTH, HEIGHT)
    wash(canvas, 0, 654, WIDTH, HEIGHT - 654, (230, 249, 249), opacity=0.82)
    wash(canvas, 0, 0, WIDTH, 84, (247, 252, 222), opacity=0.94, top=False)
    activity_head(canvas, page, activity)
    if page == 10:
        for i, (kind, count) in enumerate(counts.items()):
            x = 138 + 110 * i
            key_preview(canvas, previews[kind], x)
            label = f"{count} {kind}{'s' if count > 1 else ''}"
            text_lines(canvas, [label], x, 22, "SemiBold", 13, 0, centered=True)
    brand_mark(canvas, mark)
    folio(canvas, page)


def clean_copy(phrases):
    return [
        phrase.replace("'", "’").replace('"', "“", 1).replace('"', "”")
        for phrase in phrases
    ]


def verify(output_file, expected):
    reader = PdfReader(output_file)
    assert len(reader.pages) == len(IMPOSITION)
    normalize = lambda text: re.sub(r"\s+", " ", text).strip()
    for side, (left, right) in zip(reader.pages, IMPOSITION):
        assert abs(float(side.mediabox.width) - SHEET_WIDTH) < 0.01
        assert abs(float(side.mediabox.height) - HEIGHT) < 0.01
        text = normalize(side.extract_text())
        for page in (left, right):
            for phrase in expected[page]:
                if normalize(phrase) not in text:
                    raise ValueError(f"Copy lost on panel {page}: {phrase}")


def build(source_file, output_file):
    register_fonts()
    source = PdfReader(source_file)
    source_images = {image.image.width: ImageReader(BytesIO(image.data))
                     for image in source.pages[0].images}
    logo, mark = source_images[570], source_images[128]
    manuscript = json.loads((JOB.parent / "manuscript.json").read_text())
    activities = json.loads((JOB.parent / "activity-spec.json").read_text())
    panorama, previews = search_art()
    counts = activities["pictureSearch"]["counts"]
    expected = {
        1: ["Liam’s Big Little Adventure", "Little Explorers · Book 01",
            "6 activities inside", ACTIVITY_TYPES],
        2: ["This book belongs to"],
    }
    output_file.parent.mkdir(parents=True, exist_ok=True)
    canvas = Canvas(str(output_file), pagesize=(SHEET_WIDTH, HEIGHT), pageCompression=1,
                    invariant=1, pdfVersion=(1, 7))
    canvas.setTitle("Liam’s Big Little Adventure — A3 illustration proof")
    canvas.setAuthor("Littlewyse")
    canvas.setCreator("Littlewyse")
    canvas.setSubject("Opening twelve reader pages, imposed for three duplex A3 sheets")
    canvas.setViewerPreference("PrintScaling", "None")
    canvas.setViewerPreference("Duplex", "DuplexFlipShortEdge")
    for left, right in IMPOSITION:
        for position, page in enumerate((left, right)):
            canvas.saveState()
            canvas.translate(position * WIDTH, 0)
            if page == 1:
                front_cover(canvas, logo)
            elif page == 2:
                ownership(canvas, mark)
            elif page in (6, 7, 10, 11):
                activity = activities["pages"][str(page - 2)]
                expected[page] = [activity["title"], *activity["prompts"]]
                if page in (6, 7):
                    packing(canvas, mark, page, activity)
                else:
                    search_panel(canvas, mark, page, activity, panorama, previews, counts)
            else:
                expected[page] = clean_copy(manuscript[str(page - 2)])
                story(canvas, mark, page, expected[page])
            canvas.restoreState()
        canvas.showPage()
    canvas.save()
    verify(output_file, expected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path for the imposed A3 proof")
    parser.add_argument("--brand-source", type=Path, default=BRAND_PROOF,
                        help="PDF whose first side carries the Wonder Bridge lockup and bridge mark "
                             "(default: the approved v9 proof)")
    args = parser.parse_args()
    if args.output.resolve() == args.brand_source.resolve():
        parser.error("write the proof to a new path, not over the brand source")
    build(args.brand_source, args.output)
