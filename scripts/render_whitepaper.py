#!/usr/bin/env python3
"""Compile the Vericorvia white paper and evidence annexes into an A4 PDF."""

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
OUTPUT = ROOT / "output" / "pdf" / "Vericorvia_Technical_White_Paper.pdf"
SOURCES = [
    ("Technical white paper", ROOT / "whitepaper" / "WhitePaper.md"),
    ("Annex A - Evidence matrix", ROOT / "research" / "Evidence_Matrix.md"),
    ("Annex B - Coverage matrix", ROOT / "research" / "Coverage_Matrix.md"),
    ("Annex C - Standards landscape", ROOT / "research" / "Standards_Landscape.md"),
    ("Annex D - SEPA remittance trace", ROOT / "research" / "SEPA_Remittance_Trace.md"),
    ("Annex E - ERP and bank interface sample", ROOT / "research" / "ERP_Bank_Interface_Sample.md"),
    ("Annex F - International comparison", ROOT / "research" / "International_Comparison.md"),
    ("Annex G - Cost measurement protocol", ROOT / "research" / "Cost_Measurement_Protocol.md"),
    ("Annex H - Privacy and security threat model", ROOT / "research" / "Privacy_Security_Threat_Model.md"),
    ("Annex I - H0-H3 decision readiness", ROOT / "research" / "Decision_Readiness.md"),
    ("Annex J - Pilot study protocol", ROOT / "pilot" / "Study_Protocol.md"),
    ("Annex K - Result and decision rubric", ROOT / "pilot" / "Result_Rubric.md"),
]

NAVY = colors.HexColor("#12304A")
BLUE = colors.HexColor("#176B87")
TEAL = colors.HexColor("#3AA6A0")
PALE = colors.HexColor("#EAF4F5")
PALE_BLUE = colors.HexColor("#F2F6F9")
INK = colors.HexColor("#1D2935")
MUTED = colors.HexColor("#60717F")
RULE = colors.HexColor("#C8D8E0")
WHITE = colors.white


def ascii_safe(text: str) -> str:
    for old, new in {"—": "-", "–": "-", "‑": "-", "“": '"', "”": '"', "’": "'", "…": "...", "×": "x", "→": "->", "│": "|", "└": "+", "┘": "+", "─": "-"}.items():
        text = text.replace(old, new)
    return text


def inline(text: str) -> str:
    value = html.escape(ascii_safe(text), quote=False)
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", value)
    value = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r"<u>\1</u> [\2]", value)
    return value


class WhitePaperDoc(BaseDocTemplate):
    def __init__(self, filename: str) -> None:
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=20 * mm,
            rightMargin=20 * mm,
            topMargin=21 * mm,
            bottomMargin=19 * mm,
            title="Vericorvia Technical White Paper",
            author="Vericorvia - European Commercial-Financial Traceability Initiative",
            subject="Research edition with evidence and pilot annexes",
        )
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="main", frames=[frame], onPage=self.decorate))

    def decorate(self, canvas: object, doc: object) -> None:
        width, height = A4
        canvas.saveState()
        if doc.page == 1:
            canvas.setFillColor(NAVY)
            canvas.rect(0, height - 72 * mm, width, 72 * mm, fill=1, stroke=0)
            canvas.setFillColor(TEAL)
            canvas.rect(0, height - 73.5 * mm, width, 1.5 * mm, fill=1, stroke=0)
        else:
            canvas.setStrokeColor(RULE)
            canvas.line(20 * mm, height - 13 * mm, width - 20 * mm, height - 13 * mm)
            canvas.setFillColor(MUTED)
            canvas.setFont("Helvetica", 7.8)
            canvas.drawString(20 * mm, height - 10 * mm, "Vericorvia - Technical research edition")
        canvas.setStrokeColor(RULE)
        canvas.line(20 * mm, 13 * mm, width - 20 * mm, 13 * mm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 7.8)
        canvas.drawString(20 * mm, 8 * mm, "Version 0.1.0-research | 23 December 2026 | Non-normative")
        canvas.drawRightString(width - 20 * mm, 8 * mm, f"Page {doc.page}")
        canvas.restoreState()


def styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "cover": ParagraphStyle("Cover", parent=base["Title"], fontName="Helvetica-Bold", fontSize=30, leading=34, textColor=WHITE, spaceAfter=8 * mm),
        "cover_sub": ParagraphStyle("CoverSub", parent=base["Normal"], fontName="Helvetica", fontSize=13.5, leading=18, textColor=colors.HexColor("#D5EEF0")),
        "edition": ParagraphStyle("Edition", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=TEAL, spaceAfter=3 * mm),
        "part": ParagraphStyle("Part", parent=base["Title"], fontName="Helvetica-Bold", fontSize=23, leading=28, textColor=NAVY, spaceAfter=4 * mm),
        "path": ParagraphStyle("Path", parent=base["Normal"], fontName="Courier", fontSize=8.3, leading=11, textColor=MUTED, spaceAfter=7 * mm),
        "h1": ParagraphStyle("H1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=17.5, leading=21, textColor=NAVY, spaceBefore=5 * mm, spaceAfter=4 * mm),
        "h2": ParagraphStyle("H2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=BLUE, spaceBefore=4 * mm, spaceAfter=2 * mm),
        "h3": ParagraphStyle("H3", parent=base["Heading3"], fontName="Helvetica-Bold", fontSize=10.8, leading=13.5, textColor=NAVY, spaceBefore=3 * mm, spaceAfter=1.5 * mm),
        "body": ParagraphStyle("Body", parent=base["BodyText"], fontName="Helvetica", fontSize=9.25, leading=12.8, textColor=INK, spaceAfter=2.5 * mm),
        "bullet": ParagraphStyle("Bullet", parent=base["BodyText"], fontName="Helvetica", fontSize=9.1, leading=12.6, textColor=INK, leftIndent=5 * mm, firstLineIndent=-3.5 * mm, bulletIndent=0, spaceAfter=1.4 * mm),
        "number": ParagraphStyle("Number", parent=base["BodyText"], fontName="Helvetica", fontSize=9.1, leading=12.6, textColor=INK, leftIndent=6 * mm, firstLineIndent=-4 * mm, spaceAfter=1.5 * mm),
        "quote": ParagraphStyle("Quote", parent=base["BodyText"], fontName="Helvetica", fontSize=9.8, leading=14, textColor=NAVY, backColor=PALE, borderColor=TEAL, borderWidth=0.7, borderPadding=6, spaceBefore=3 * mm, spaceAfter=4 * mm),
        "code": ParagraphStyle("Code", parent=base["Code"], fontName="Courier", fontSize=7.7, leading=10.2, textColor=INK, backColor=PALE_BLUE, borderPadding=5, leftIndent=2 * mm, rightIndent=2 * mm, spaceAfter=3 * mm),
        "record": ParagraphStyle("Record", parent=base["BodyText"], fontName="Helvetica", fontSize=7.8, leading=10.5, textColor=INK, backColor=PALE_BLUE, borderColor=RULE, borderWidth=0.4, borderPadding=4, spaceAfter=2 * mm),
        "contents": ParagraphStyle("Contents", parent=base["BodyText"], fontName="Helvetica", fontSize=10, leading=14, textColor=INK, leftIndent=4 * mm, firstLineIndent=-4 * mm, spaceAfter=1.5 * mm),
        "closing": ParagraphStyle("Closing", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=10.5, leading=15, textColor=TEAL, alignment=TA_CENTER, spaceBefore=8 * mm),
    }


def table_records(lines: list[str], style: dict[str, ParagraphStyle]) -> list[object]:
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines]
    if len(rows) < 2:
        return [Paragraph(inline(line), style["code"]) for line in lines]
    headers = rows[0]
    output: list[object] = []
    for row in rows[2:]:
        pairs = []
        for index, value in enumerate(row):
            if value and index < len(headers):
                pairs.append(f"<b>{inline(headers[index])}:</b> {inline(value)}")
        if pairs:
            output.append(Paragraph("<br/>".join(pairs), style["record"]))
    return output


def render_source(label: str, path: Path, style: dict[str, ParagraphStyle]) -> list[object]:
    lines = path.read_text(encoding="utf-8").splitlines()
    story: list[object] = [PageBreak(), Paragraph(label, style["part"]), Paragraph(str(path.relative_to(ROOT)), style["path"])]
    bullets: list[str] = []
    code: list[str] = []
    table: list[str] = []
    in_code = False

    def flush_bullets() -> None:
        nonlocal bullets
        if bullets:
            story.append(KeepTogether([Paragraph(f"<bullet>&bull;</bullet>{inline(item)}", style["bullet"]) for item in bullets]))
            bullets = []

    def flush_code() -> None:
        nonlocal code
        if code:
            story.append(Paragraph("<br/>".join(inline(line).replace(" ", "&nbsp;") for line in code), style["code"]))
            code = []

    def flush_table() -> None:
        nonlocal table
        if table:
            story.extend(table_records(table, style))
            table = []

    for raw in lines:
        line = raw.strip()
        if line.startswith("```"):
            flush_bullets(); flush_table()
            if in_code:
                flush_code()
            in_code = not in_code
            continue
        if in_code:
            code.append(raw.rstrip())
            continue
        if line.startswith("|"):
            flush_bullets()
            table.append(line)
            continue
        flush_table()
        if not line or line == "---":
            flush_bullets()
            continue
        if line.startswith("### "):
            flush_bullets(); story.append(Paragraph(inline(line[4:]), style["h3"]))
        elif line.startswith("## "):
            flush_bullets(); story.append(Paragraph(inline(line[3:]), style["h2"]))
        elif line.startswith("# "):
            flush_bullets(); story.append(Paragraph(inline(line[2:]), style["h1"]))
        elif line.startswith("> "):
            flush_bullets(); story.append(Paragraph(inline(line[2:]), style["quote"]))
        elif line.startswith("- "):
            bullets.append(line[2:])
        elif re.match(r"^\d+\. ", line):
            flush_bullets()
            number, content = line.split(". ", 1)
            story.append(Paragraph(f"<b>{number}.</b> {inline(content)}", style["number"]))
        else:
            flush_bullets(); story.append(Paragraph(inline(line), style["body"]))
    flush_bullets(); flush_code(); flush_table()
    return story


def build_story() -> list[object]:
    style = styles()
    total_words = sum(len(path.read_text(encoding="utf-8").split()) for _, path in SOURCES)
    story: list[object] = [
        Paragraph("Vericorvia", style["cover"]),
        Paragraph("Technical White Paper", style["cover_sub"]),
        Spacer(1, 30 * mm),
        Paragraph("Research edition with evidence and pilot annexes", style["part"]),
        Paragraph("NON-NORMATIVE | H0-H3 DECISION PENDING", style["edition"]),
        Paragraph(
            f"This compiled dossier contains {len(SOURCES)} versioned source documents and approximately {total_words:,} source words. Compilation preserves evidence labels; it does not convert desk research or synthetic tests into proof of a market gap.",
            style["quote"],
        ),
        Spacer(1, 5 * mm),
        Paragraph("Contents", style["h1"]),
    ]
    for index, (label, path) in enumerate(SOURCES, 1):
        story.append(Paragraph(f"<b>{index}.</b> {inline(label)}<br/><font name='Courier' size='8'>{path.relative_to(ROOT)}</font>", style["contents"]))
    for label, path in SOURCES:
        story.extend(render_source(label, path, style))
    story.append(Paragraph("RESEARCH FIRST | REUSE FIRST | PRIVACY BY DEFAULT", style["closing"]))
    return story


def main() -> None:
    for _, path in SOURCES:
        if not path.exists():
            raise FileNotFoundError(path)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    WhitePaperDoc(str(OUTPUT)).build(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
