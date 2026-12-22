#!/usr/bin/env python3
"""Render the full Vericorvia policy proposal as a reviewable A4 PDF."""

from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "proposal" / "Proposal_to_European_Commission.md"
OUTPUT = ROOT / "output" / "pdf" / "Vericorvia_Policy_Proposal.pdf"

NAVY = colors.HexColor("#12304A")
BLUE = colors.HexColor("#176B87")
TEAL = colors.HexColor("#3AA6A0")
PALE = colors.HexColor("#EAF4F5")
INK = colors.HexColor("#1D2935")
MUTED = colors.HexColor("#60717F")
RULE = colors.HexColor("#C8D8E0")
WHITE = colors.white


def ascii_safe(text: str) -> str:
    for old, new in {"—": "-", "–": "-", "‑": "-", "“": '"', "”": '"', "’": "'", "…": "..."}.items():
        text = text.replace(old, new)
    return text


def inline(text: str) -> str:
    value = html.escape(ascii_safe(text), quote=False)
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", value)
    value = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", value)
    return value


class PolicyDoc(BaseDocTemplate):
    def __init__(self, filename: str) -> None:
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=22 * mm,
            rightMargin=22 * mm,
            topMargin=22 * mm,
            bottomMargin=20 * mm,
            title="Vericorvia Policy Proposal",
            author="Vericorvia - European Commercial-Financial Traceability Initiative",
            subject="Research and pilot proposal to European institutions",
        )
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="main", frames=[frame], onPage=self.decorate))

    def decorate(self, canvas: object, doc: object) -> None:
        width, height = A4
        canvas.saveState()
        if doc.page == 1:
            canvas.setFillColor(NAVY)
            canvas.rect(0, height - 66 * mm, width, 66 * mm, fill=1, stroke=0)
            canvas.setFillColor(TEAL)
            canvas.rect(0, height - 67.5 * mm, width, 1.5 * mm, fill=1, stroke=0)
        else:
            canvas.setStrokeColor(RULE)
            canvas.line(22 * mm, height - 14 * mm, width - 22 * mm, height - 14 * mm)
            canvas.setFillColor(MUTED)
            canvas.setFont("Helvetica", 8)
            canvas.drawString(22 * mm, height - 11 * mm, "Vericorvia - Policy consultation draft")
        canvas.setStrokeColor(RULE)
        canvas.line(22 * mm, 14 * mm, width - 22 * mm, 14 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(22 * mm, 9 * mm, "Version 0.1.0-policy-research | 23 December 2026")
        canvas.drawRightString(width - 22 * mm, 9 * mm, f"Page {doc.page}")
        canvas.restoreState()


def styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "cover": ParagraphStyle("Cover", parent=base["Title"], fontName="Helvetica-Bold", fontSize=29, leading=33, textColor=WHITE, spaceAfter=9 * mm),
        "cover_sub": ParagraphStyle("CoverSub", parent=base["Normal"], fontName="Helvetica", fontSize=14, leading=18, textColor=colors.HexColor("#D5EEF0")),
        "meta": ParagraphStyle("Meta", parent=base["Normal"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=MUTED, spaceAfter=2 * mm),
        "h1": ParagraphStyle("H1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=NAVY, spaceAfter=7 * mm),
        "h2": ParagraphStyle("H2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=BLUE, spaceBefore=5 * mm, spaceAfter=2.5 * mm),
        "h3": ParagraphStyle("H3", parent=base["Heading3"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=NAVY, spaceBefore=3 * mm, spaceAfter=1.5 * mm),
        "body": ParagraphStyle("Body", parent=base["BodyText"], fontName="Helvetica", fontSize=10.2, leading=14.3, textColor=INK, spaceAfter=3.1 * mm),
        "bullet": ParagraphStyle("Bullet", parent=base["BodyText"], fontName="Helvetica", fontSize=10.1, leading=14, textColor=INK, leftIndent=5 * mm, firstLineIndent=-3.5 * mm, bulletIndent=0, spaceAfter=1.8 * mm),
        "number": ParagraphStyle("Number", parent=base["BodyText"], fontName="Helvetica", fontSize=10.1, leading=14, textColor=INK, leftIndent=6 * mm, firstLineIndent=-4 * mm, spaceAfter=2 * mm),
        "quote": ParagraphStyle("Quote", parent=base["BodyText"], fontName="Helvetica", fontSize=11.3, leading=16, textColor=NAVY, backColor=PALE, borderColor=TEAL, borderWidth=0.8, borderPadding=7, leftIndent=1 * mm, rightIndent=1 * mm, spaceBefore=4 * mm, spaceAfter=5 * mm),
        "safeguard": ParagraphStyle("Safeguard", parent=base["BodyText"], fontName="Helvetica", fontSize=9.8, leading=14, textColor=NAVY, backColor=PALE, borderPadding=5, spaceAfter=3 * mm),
        "closing": ParagraphStyle("Closing", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=TEAL, alignment=TA_CENTER, spaceBefore=8 * mm),
    }


def build_story() -> list[object]:
    raw_lines = SOURCE.read_text(encoding="utf-8").splitlines()
    style = styles()
    story: list[object] = [
        Paragraph("Vericorvia", style["cover"]),
        Paragraph("European Commercial-Financial Traceability Initiative", style["cover_sub"]),
        Spacer(1, 27 * mm),
        Paragraph("Research and pilot proposal to European institutions", style["h1"]),
        Paragraph("Consultation draft - evidence programme, not a request for a new standard", style["quote"]),
    ]
    section_count = 0
    bullet_buffer: list[str] = []

    def flush_bullets() -> None:
        nonlocal bullet_buffer
        if bullet_buffer:
            story.append(KeepTogether([Paragraph(f"<bullet>&bull;</bullet>{inline(item)}", style["bullet"]) for item in bullet_buffer]))
            bullet_buffer = []

    for raw in raw_lines[3:]:
        line = raw.strip()
        if not line or line == "---":
            flush_bullets()
            continue
        if line.startswith("# "):
            flush_bullets()
            section_count += 1
            # Keep the short conclusion with the preceding success criteria so
            # the institutional edition remains inside the 10-15 page target.
            if section_count < 13:
                story.append(PageBreak())
            else:
                story.append(Spacer(1, 7 * mm))
            story.append(Paragraph(inline(line[2:]), style["h1"]))
        elif line.startswith("## "):
            flush_bullets()
            story.append(Paragraph(inline(line[3:]), style["h2"]))
        elif line.startswith("### "):
            flush_bullets()
            story.append(Paragraph(inline(line[4:]), style["h3"]))
        elif line.startswith("> "):
            flush_bullets()
            story.append(Paragraph(inline(line[2:]), style["quote"]))
        elif line.startswith("- "):
            bullet_buffer.append(line[2:])
        elif re.match(r"^\d+\. ", line):
            flush_bullets()
            number, content = line.split(". ", 1)
            story.append(Paragraph(f"<b>{number}.</b> {inline(content)}", style["number"]))
        elif line.startswith("**Safeguard:**"):
            flush_bullets()
            story.append(Paragraph(inline(line), style["safeguard"]))
        elif line.startswith("**") and line.endswith("**"):
            flush_bullets()
            story.append(Paragraph(inline(line), style["meta"]))
        else:
            flush_bullets()
            story.append(Paragraph(inline(line), style["body"]))
    flush_bullets()
    story.append(Paragraph("RESEARCH FIRST | REUSE FIRST | PRIVACY BY DEFAULT", style["closing"]))
    if section_count != 13:
        raise ValueError(f"expected 13 main proposal sections, found {section_count}")
    return story


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    PolicyDoc(str(OUTPUT)).build(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
