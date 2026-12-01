"""Render a PowerPoint deck to a readable PDF without requiring Office software."""
from io import BytesIO
from pathlib import Path
import sys

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.util import Inches


def color_of(fill, fallback="#ffffff"):
    try:
        if fill.type is not None and fill.fore_color.rgb is not None:
            return "#" + str(fill.fore_color.rgb)
    except Exception:
        pass
    return fallback


def render(source: Path, output: Path) -> None:
    presentation = Presentation(source)
    width = presentation.slide_width / Inches(1)
    height = presentation.slide_height / Inches(1)

    with PdfPages(output) as pdf:
        for slide in presentation.slides:
            figure, axis = plt.subplots(figsize=(width, height))
            figure.subplots_adjust(0, 0, 1, 1)
            axis.set_xlim(0, width); axis.set_ylim(height, 0); axis.axis("off")
            axis.set_facecolor(color_of(slide.background.fill, "#0b1120"))
            figure.patch.set_facecolor(axis.get_facecolor())

            for shape in slide.shapes:
                x, y = shape.left / Inches(1), shape.top / Inches(1)
                w, h = shape.width / Inches(1), shape.height / Inches(1)
                if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    image = Image.open(BytesIO(shape.image.blob)).convert("RGB")
                    axis.imshow(image, extent=(x, x + w, y + h, y), aspect="auto", zorder=2)
                    continue
                if shape.shape_type == MSO_SHAPE_TYPE.LINE:
                    axis.plot([x, x+w], [y, y+h], color="#38bdf8", linewidth=1.4, zorder=1)
                    continue
                if shape.shape_type != MSO_SHAPE_TYPE.GROUP:
                    fill = color_of(shape.fill, "none")
                    edge = color_of(shape.line, "none")
                    axis.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, linewidth=.6, zorder=0))
                if not getattr(shape, "has_text_frame", False) or not shape.text.strip():
                    continue
                paragraph = shape.text_frame.paragraphs[0]
                run = paragraph.runs[0] if paragraph.runs else None
                font_size = (run.font.size.pt if run and run.font.size else 12)
                text_color = "#ffffff"
                try:
                    if run and run.font.color and run.font.color.rgb:
                        text_color = "#" + str(run.font.color.rgb)
                except Exception:
                    pass
                horizontal = {1: "left", 2: "center", 3: "right"}.get(paragraph.alignment, "left")
                anchor = {"left": x+.05, "center": x+w/2, "right": x+w-.05}[horizontal]
                axis.text(anchor, y+h/2, shape.text, ha=horizontal, va="center", wrap=True,
                          fontsize=max(5, font_size*.72), fontweight="bold" if run and run.font.bold else "normal",
                          color=text_color, family="DejaVu Sans", zorder=3)
            pdf.savefig(figure, facecolor=figure.get_facecolor(), dpi=170)
            plt.close(figure)


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Tawazon_Survey_to_Model_Defense.pptx")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else source.with_suffix(".pdf")
    render(source, output)
    print(f"Created {output}")
