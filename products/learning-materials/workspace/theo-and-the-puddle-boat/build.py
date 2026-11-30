"""Build the imposed A3 booklet from the approved copy and selected art."""

import re
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


JOB = Path(__file__).resolve().parent
FONTS = JOB.parent / "liams-big-little-adventure/a3-imagegen-proof/fonts"
BRAND_PROOF = FONTS.parent / "liams-big-little-adventure-a3-proof-v9.pdf"
WIDTH, HEIGHT = A4
INK = HexColor("#172A4D")
BLUE = HexColor("#10409C")
ORANGE = HexColor("#C44009")
VANILLA = HexColor("#FFF8E9")
ART = {
    1: "cover.png",
    3: "story-1.png",
    4: "story-2.png",
    5: "story-3.png",
    6: "vignette.png",
    8: "back.png",
}


def manuscript():
    spec = (JOB / "BOOK_SPEC.md").read_text(encoding="utf-8")
    faces = dict(re.findall(r"^### Face (\d+) · [^\n]+\n+([\s\S]+?)(?=^##|\Z)", spec, re.M))
    title = re.search(r"^\*\*(.+)\*\*$", faces["1"], re.M).group(1)
    story = {
        face: faces[str(face)].split("\n\n*Illustration direction.", 1)[0].strip().split("\n\n")
        for face in (3, 4, 5)
    }
    return title, story


def draw_art(canvas, filename):
    with Image.open(JOB / "art" / filename) as image:
        art = image.convert("RGB")
    scale = max(WIDTH / art.width, HEIGHT / art.height)
    placed_width, placed_height = art.width * scale, art.height * scale
    canvas.drawImage(
        ImageReader(art),
        (WIDTH - placed_width) / 2,
        (HEIGHT - placed_height) / 2,
        placed_width,
        placed_height,
    )
    return 72 / scale


def draw_cover_type(canvas, title):
    logo, = (asset.image for asset in PdfReader(BRAND_PROOF).pages[0].images
             if asset.image.size == (570, 150))
    logo_width = 172
    logo_height = logo_width * logo.height / logo.width
    badge_width, badge_height = logo_width + 28, logo_height + 16
    badge_bottom = HEIGHT - 17 * mm - badge_height
    canvas.setFillColor(VANILLA)
    canvas.roundRect((WIDTH - badge_width) / 2, badge_bottom, badge_width,
                     badge_height, 13, stroke=0, fill=1)
    canvas.drawImage(ImageReader(logo), (WIDTH - logo_width) / 2,
                     badge_bottom + 8, logo_width, logo_height, mask="auto")

    first, *last_words = title.rsplit(" ", 2)
    for line, baseline, size, stroke, color in (
        (first, HEIGHT - 65 * mm, 61, 6, BLUE),
        (" ".join(last_words), HEIGHT - 95 * mm, 86, 8, ORANGE),
    ):
        max_width = WIDTH - 2 * 16 * mm - stroke
        size = min(size, size * max_width / pdfmetrics.stringWidth(line, "Nunito", size))
        x = (WIDTH - pdfmetrics.stringWidth(line, "Nunito", size)) / 2
        canvas.saveState()
        canvas.setFillColor(color)
        canvas.setStrokeColor(white)
        canvas.setLineWidth(stroke)
        canvas.setLineJoin(1)
        text = canvas.beginText(x, baseline)
        text.setFont("Nunito", size)
        text.setTextRenderMode(6)
        text.textOut(line)
        canvas.drawText(text)
        # Paint the full fill back through the glyph clip so the outline stays outside.
        canvas.rect(0, baseline - size, WIDTH, 2 * size, stroke=0, fill=1)
        canvas.restoreState()


def wrap(paragraph, width, size):
    lines = []
    line = ""
    for word in paragraph.split():
        candidate = " ".join(filter(None, (line, word)))
        if line and pdfmetrics.stringWidth(candidate, "Fredoka", size) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if lines and len(line.split()) == 1:
        previous = lines[-1].rsplit(" ", 2)
        if len(previous) == 3:
            lines[-1] = previous[0]
            line = " ".join((*previous[1:], line))
    return [*lines, line]


def draw_story(canvas, paragraphs):
    size, leading, gap = 23, 30, 12
    x = 19 * mm
    y = HEIGHT - 27 * mm
    width = WIDTH - 2 * x
    canvas.setFont("Fredoka", size)
    canvas.setFillColor(INK)
    for paragraph in paragraphs:
        for line in wrap(paragraph, width, size):
            canvas.drawString(x, y, line)
            y -= leading
        y -= gap


def verify_reader(output_pdf, title, story):
    assert len(output_pdf.pages) == 8
    for face, page in enumerate(output_pdf.pages, 1):
        assert page.rotation == 0
        for box in (page.mediabox, page.cropbox, page.trimbox, page.bleedbox):
            assert abs(float(box.width) - WIDTH) < 0.01
            assert abs(float(box.height) - HEIGHT) < 0.01
        assert len(page.images) == int(face in ART) + int(face == 1)
        text = " ".join(page.extract_text().split())
        if face == 1:
            assert text == title, text
        elif face in story:
            assert text == " ".join(story[face]), (face, text)
        else:
            assert not text, (face, text)
        if face == 1 or face in story:
            fonts = page["/Resources"]["/Font"]
            embedded = [font.get_object().get("/FontDescriptor") for font in fonts.values()]
            assert any(font and "/FontFile2" in font.get_object() for font in embedded)


def impose(reader, output, title):
    count = len(reader.pages)
    if count < 4 or count % 4:
        raise ValueError("Reader face count must be a positive multiple of four.")
    sides = []
    for offset in range(0, count // 2, 2):
        sides.extend(((count - offset, 1 + offset), (2 + offset, count - 1 - offset)))

    writer = PdfWriter()
    writer.pdf_header = reader.pdf_header
    writer.add_metadata({"/Title": title, "/Subject": "Littlewyse folded A3 booklet"})
    for left, right in sides:
        sheet = writer.add_blank_page(2 * WIDTH, HEIGHT)
        sheet.merge_page(reader.pages[left - 1])
        sheet.merge_transformed_page(reader.pages[right - 1], Transformation().translate(tx=WIDTH))
    with output.open("wb") as destination:
        writer.write(destination)

    proof = PdfReader(output)
    assert len(proof.pages) == count // 2
    assert sorted(face for side in sides for face in side) == list(range(1, count + 1))
    for sheet, (left, right) in zip(proof.pages, sides):
        assert sheet.rotation == 0
        for box in (sheet.mediabox, sheet.cropbox, sheet.trimbox, sheet.bleedbox):
            assert abs(float(box.width) - 2 * WIDTH) < 0.01
            assert abs(float(box.height) - HEIGHT) < 0.01
        panels = [reader.pages[face - 1] for face in (left, right)]
        assert " ".join(sheet.extract_text().split()) == " ".join(
            " ".join(panel.extract_text() for panel in panels).split()
        )
        assert len(sheet.images) == sum(len(panel.images) for panel in panels)
    print(f"Imposed reader faces: {sides}")


def build(output):
    pdfmetrics.registerFont(TTFont("Nunito", str(FONTS / "Nunito-Black.ttf")))
    pdfmetrics.registerFont(TTFont("Fredoka", str(FONTS / "Fredoka-Medium.ttf")))
    title, story = manuscript()
    reader_buffer = BytesIO()
    canvas = Canvas(reader_buffer, pagesize=A4, pageCompression=1)
    canvas.setTitle(title)
    canvas.setSubject("Littlewyse reading-order proof")
    for face in range(1, 9):
        if face in ART:
            print(f"Face {face}: {draw_art(canvas, ART[face]):.0f} effective ppi")
        if face == 1:
            draw_cover_type(canvas, title)
        if face in story:
            draw_story(canvas, story[face])
        canvas.showPage()
    canvas.save()
    reader = PdfReader(reader_buffer)
    verify_reader(reader, title, story)
    impose(reader, output, title)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
