#!/usr/bin/env python3
"""Render the Vericorvia institutional executive summary as a polished PDF."""

from __future__ import annotations

import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "proposal" / "Executive_Summary.md"
OUTPUT = ROOT / "output" / "pdf" / "Vericorvia_Executive_Summary.pdf"

NAVY = colors.HexColor("#12304A")
BLUE = colors.HexColor("#176B87")
TEAL = colors.HexColor("#3AA6A0")
PALE = colors.HexColor("#EAF4F5")
INK = colors.HexColor("#1D2935")
MUTED = colors.HexColor("#60717F")
WHITE = colors.white


def ascii_safe(text: str) -> str:
    substitutions = {
        "—": "-",
        "–": "-",
        "‑": "-",
        "“": '"',
        "”": '"',
        "’": "'",
        "…": "...",
    }
    for old, new in substitutions.items():
        text = text.replace(old, new)
    return text


def inline_markup(text: str) -> str:
    text = ascii_safe(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", text)
    return text


class NumberedDocTemplate(BaseDocTemplate):
    def __init__(self, filename: str, **kwargs: object) -> None:
        super().__init__(filename, **kwargs)
        frame = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id="body",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates(PageTemplate(id="main", frames=[frame], onPage=self.decorate))

    def decorate(self, canvas: object, doc: object) -> None:
        width, height = A4
        canvas.saveState()
        if doc.page == 1:
            canvas.setFillColor(NAVY)
            canvas.rect(0, height - 48 * mm, width, 48 * mm, fill=1, stroke=0)
            canvas.setFillColor(TEAL)
            canvas.rect(0, height - 50 * mm, width, 2 * mm, fill=1, stroke=0)
        else:
            canvas.setStrokeColor(colors.HexColor("#C7D6DC"))
            canvas.setLineWidth(0.5)
            canvas.line(20 * mm, height - 16 * mm, width - 20 * mm, height - 16 * mm)
            canvas.setFillColor(MUTED)
            canvas.setFont("Helvetica", 7.5)
            canvas.drawString(20 * mm, height - 12 * mm, "Vericorvia - Institutional consultation draft")
        canvas.setStrokeColor(colors.HexColor("#C7D6DC"))
        canvas.line(20 * mm, 14 * mm, width - 20 * mm, 14 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 7.5)
        canvas.drawString(20 * mm, 9 * mm, "Version 0.1.0-policy-research | 12 July 2026")
        canvas.drawRightString(width - 20 * mm, 9 * mm, f"Page {doc.page}")
        canvas.restoreState()


def styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "cover_title": ParagraphStyle(
            "cover_title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=24,
            leading=28,
            textColor=WHITE,
            alignment=TA_LEFT,
            spaceAfter=4 * mm,
        ),
        "cover_subtitle": ParagraphStyle(
            "cover_subtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            textColor=BLUE,
            alignment=TA_LEFT,
        ),
        "kicker": ParagraphStyle(
            "kicker",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=BLUE,
            tracking=1.1,
            spaceBefore=3 * mm,
            spaceAfter=2 * mm,
        ),
        "heading": ParagraphStyle(
            "heading",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=16,
            textColor=NAVY,
            spaceBefore=5 * mm,
            spaceAfter=2.2 * mm,
            keepWithNext=True,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.4,
            leading=13.2,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=2.5 * mm,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=12.6,
            textColor=INK,
            leftIndent=5 * mm,
            firstLineIndent=-3 * mm,
            bulletIndent=0,
            spaceAfter=1.4 * mm,
        ),
        "number": ParagraphStyle(
            "number",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=12.6,
            textColor=INK,
            leftIndent=7 * mm,
            firstLineIndent=-5 * mm,
            spaceAfter=1.4 * mm,
        ),
        "callout": ParagraphStyle(
            "callout",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            textColor=NAVY,
            backColor=PALE,
            borderColor=TEAL,
            borderWidth=0.8,
            borderPadding=8,
            spaceBefore=3 * mm,
            spaceAfter=4 * mm,
        ),
        "footer_note": ParagraphStyle(
            "footer_note",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=8,
            leading=11,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceBefore=5 * mm,
        ),
    }


def build_story() -> list[object]:
    text = SOURCE.read_text(encoding="utf-8")
    lines = text.splitlines()
    style = styles()
    story: list[object] = [Spacer(1, 6 * mm)]

    title = ascii_safe(lines[0].removeprefix("# "))
    descriptor = ascii_safe(lines[2].strip("*"))
    subtitle = ascii_safe(lines[4].removeprefix("## "))
    story.append(Paragraph(title, style["cover_title"]))
    story.append(Paragraph(descriptor, style["cover_subtitle"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(subtitle, style["cover_subtitle"]))
    story.append(Spacer(1, 25 * mm))
    story.append(Paragraph("THE POLICY QUESTION", style["kicker"]))
    story.append(
        Paragraph(
            "Can Europe preserve the relationship between a commercial event, its invoice, its payment and its accounting evidence across borders and systems?",
            style["callout"],
        )
    )

    body_lines = lines[8:]
    index = 0
    bullet_buffer: list[str] = []

    def flush_bullets() -> None:
        nonlocal bullet_buffer
        if not bullet_buffer:
            return
        group = [Paragraph(f"<bullet>&bull;</bullet>{inline_markup(item)}", style["bullet"]) for item in bullet_buffer]
        story.append(KeepTogether(group))
        bullet_buffer = []

    while index < len(body_lines):
        raw = body_lines[index].strip()
        index += 1
        if not raw or raw.startswith("**Version:"):
            continue
        if raw.startswith("## "):
            flush_bullets()
            story.append(Paragraph(inline_markup(raw[3:]), style["heading"]))
        elif raw.startswith("- "):
            bullet_buffer.append(raw[2:])
        elif re.match(r"^\d+\. ", raw):
            flush_bullets()
            number, content = raw.split(". ", 1)
            story.append(Paragraph(f"<b>{number}.</b> {inline_markup(content)}", style["number"]))
        else:
            flush_bullets()
            story.append(Paragraph(inline_markup(raw), style["body"]))
    flush_bullets()
    story.append(
        Paragraph(
            "Consultation draft. Vericorvia is independent and is not endorsed by any EU institution or standards body.",
            style["footer_note"],
        )
    )
    story.append(Spacer(1, 10 * mm))
    story.append(
        Paragraph(
            "RESEARCH FIRST &nbsp;&nbsp;|&nbsp;&nbsp; REUSE FIRST &nbsp;&nbsp;|&nbsp;&nbsp; PRIVACY BY DEFAULT",
            style["callout"],
        )
    )
    return story


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = NumberedDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=22 * mm,
        bottomMargin=20 * mm,
        title="Vericorvia Executive Summary",
        author="Vericorvia — European Commercial–Financial Traceability Initiative",
        subject="Institutional consultation draft",
    )
    doc.build(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
