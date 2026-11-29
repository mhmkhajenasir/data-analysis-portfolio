"""Build the PDF report from the figures and the results in notebooks 03-05.

Run from the repository root:
    .venv\\Scripts\\python.exe projects\\uk-real-pay\\report\\build_report.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

HERE = Path(__file__).resolve().parent
FIGURES = HERE.parent / "figures"
OUTPUT = HERE / "uk_real_pay_report.pdf"
TITLE_TEXT = "UK real pay: 17 years without a raise"
REPO = "https://github.com/mhmkhajenasir/data-analysis-portfolio/tree/main/projects/uk-real-pay"

INK = colors.HexColor("#0b0b0b")
INK_2 = colors.HexColor("#52514e")
BLUE = colors.HexColor("#2a78d6")
RULE = colors.HexColor("#e4e3df")
PANEL = colors.HexColor("#f3f2ee")
CONTENT_WIDTH = A4[0] - 4 * cm

base = dict(fontName="Helvetica", textColor=INK, alignment=TA_LEFT)
bold = {**base, "fontName": "Helvetica-Bold"}
TITLE = ParagraphStyle("title", **bold, fontSize=22, leading=27, spaceAfter=6)
SUBTITLE = ParagraphStyle("subtitle", **{**base, "textColor": INK_2}, fontSize=11.5, leading=16, spaceAfter=14)
H1 = ParagraphStyle("h1", **bold, fontSize=15, leading=19, spaceBefore=4, spaceAfter=8)
H2 = ParagraphStyle("h2", **bold, fontSize=11.5, leading=15, spaceBefore=10, spaceAfter=4)
BODY = ParagraphStyle("body", **base, fontSize=10, leading=14.5, spaceAfter=6)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=12, bulletIndent=0, spaceAfter=4)
SMALL = ParagraphStyle("small", **{**base, "textColor": INK_2}, fontSize=8.5, leading=12)
CELL = ParagraphStyle("cell", **base, fontSize=9, leading=12)
CELL_BOLD = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")


def p(text, style=BODY):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(text, BULLET, bulletText="•") for text in items]


def figure(name, caption, width=CONTENT_WIDTH):
    path = FIGURES / name
    w, h = ImageReader(str(path)).getSize()
    img = Image(str(path), width=width, height=width * h / w)
    return KeepTogether([img, Spacer(1, 3), p(caption, SMALL), Spacer(1, 8)])


def table(rows, col_widths):
    data = [[Paragraph(str(c), CELL_BOLD if r == 0 else CELL) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=[w * cm for w in col_widths], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, INK_2),
        ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


def key_findings():
    rows = [
        ("Still not recovered",
         "UK median full-time pay was 99.5% of its 2008 level in 2025, after inflation. It fell about 7% "
         "by 2014, and the 2022-23 inflation spike set the recovery back again."),
        ("Top regions lost most",
         "London and the South East are both about 3.5% below 2008. Scotland, Wales and Northern "
         "Ireland are 4-7% above it."),
        ("The gap narrowed",
         "Lower-paid areas grew faster, and the spread of pay across local authorities fell by 23%. "
         "Part of this came from high-paid areas falling."),
    ]
    data = [[Paragraph(h, ParagraphStyle("kh", parent=CELL_BOLD, fontSize=10, textColor=BLUE)),
             Paragraph(t, ParagraphStyle("kt", parent=CELL, fontSize=9.5, leading=13))] for h, t in rows]
    t = Table(data, colWidths=[4.2 * cm, CONTENT_WIDTH - 4.2 * cm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEBELOW", (0, 0), (-1, -2), 0.6, colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(INK_2)
    canvas.drawString(2 * cm, 1.2 * cm, TITLE_TEXT)
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


story = [
    p(TITLE_TEXT, TITLE),
    p("Has UK pay recovered from the 2008 financial crisis once inflation is taken into account? "
      "Median full-time pay from the ONS Annual Survey of Hours and Earnings, 2008 to 2025. "
      "Data analysis portfolio project, November 2026.", SUBTITLE),
    p("Key findings", H1),
    key_findings(),
    Spacer(1, 12),
    figure("uk_real_pay_vs_2008.png",
           "Figure 1. UK median full-time weekly pay after inflation (CPIH, April each year), 2008 = 100."),
    p("1. Has real pay recovered nationally?", H2),
    p("Median full-time weekly pay rose from £479 in 2008 to £767 in 2025, an increase of 60%. Prices rose "
      "61% over the same period, so pay after inflation is still just below 2008. Real pay fell in 9 of the "
      "17 years since 2008."),
    PageBreak(),

    p("2. Which areas are still below 2008?", H1),
    figure("regions_over_time.png",
           "Figure 2. Real median pay by region, 2008 = 100. Four regions highlighted; the rest in grey."),
    table([
        ["Region", "Change in real pay, 2008-2025", "95% confidence interval"],
        ["London", "-3.5%", "-5.4% to -1.6%"],
        ["South East", "-3.4%", "-5.3% to -1.5%"],
        ["Other English regions", "-0.5% to +2.0%", "each includes zero"],
        ["Scotland", "+4.2%", "+1.6% to +6.7%"],
        ["Wales", "+5.3%", "+1.6% to +9.0%"],
        ["Northern Ireland", "+6.5%", "+2.1% to +11.1%"],
    ], [5.5, 5.5, 6.0]),
    p("<b>Answer: the highest-paid regions.</b> London and the South East are clearly below 2008; Scotland, "
      "Wales and Northern Ireland are clearly above. If they keep growing at their average rate since 2014, "
      "London would get back to 2008 around 2032 and the South East around 2035. That is a simple scenario, "
      "not a forecast: real pay has moved between -3.7% and +2.9% a year, too unstable to predict."),
    PageBreak(),

    p("Local authorities: most differences are noise", H1),
    p("The survey samples about 1% of jobs, so local estimates are imprecise: a typical local authority's "
      "median pay is only known to within roughly ±12%. Of 340 local authorities, 160 have estimates below "
      "2008, but only 4 are clearly below and 3 clearly above once the margin of error is taken into account."),
    figure("local_authority_change_ci.png",
           "Figure 3. Change in real pay by local authority, 2008 to 2025, with 95% confidence intervals."),
    p("<b>Lesson:</b> rankings of individual areas from this survey shouldn't be reported as findings. "
      "Regional and national figures are far more reliable."),
    PageBreak(),

    p("3. Have lower-paid areas caught up?", H1),
    figure("catch_up.png",
           "Figure 4. Starting pay (2008-10 average) against real pay growth to 2023-25, by local authority.",
           width=CONTENT_WIDTH * 0.9),
    *bullets([
        "<b>Catch-up:</b> the regression slope is -0.29 (95% CI -0.32 to -0.26). An area that started 10% below "
        "another grew about 3 percentage points more by 2023-25.",
        "<b>Not just noise:</b> noisy estimates can create false catch-up (regression to the mean). Using "
        "three-year averages, and a start year separate from the growth period, still gives a similar slope (-0.27).",
        "<b>Narrowing gap:</b> the spread of pay across local authorities fell by 23% between 2008 and 2025.",
        "<b>National Living Wage:</b> catch-up ran at about the same pace before and after 2016, so this data "
        "doesn't show that it narrowed the gap between areas.",
    ]),
    figure("pay_gap_between_areas.png",
           "Figure 5. Spread of real pay across local authorities (standard deviation of log pay).",
           width=CONTENT_WIDTH * 0.9),
    PageBreak(),

    p("Method", H1),
    *bullets([
        "<b>Pay:</b> median gross weekly pay for full-time employees, by where they live, from the ONS Annual "
        "Survey of Hours and Earnings (ASHE), downloaded from the Nomis API. Local authorities use April 2023 boundaries.",
        "<b>Inflation:</b> CPIH in April of each year, matching the survey date. All pay is in April 2025 prices.",
        "<b>Confidence intervals:</b> from the coefficient of variation ONS publishes for each estimate, treating "
        "the two years as independent. This is cautious, so the true intervals are probably narrower.",
        "<b>Tools:</b> Python, pandas, NumPy, SciPy and matplotlib, in Jupyter notebooks.",
    ]),
    p("Limitations", H1),
    *bullets([
        "Full-time employees only: part-time and self-employed workers aren't covered.",
        "Medians only: the analysis shows the middle earner, not the lowest or highest paid.",
        "ASHE changed its occupation coding in 2011 and 2021, and 2020 pay was affected by furlough.",
        "Pay is measured where people live, not where they work, so commuting affects area figures.",
        "The analysis describes what happened; it doesn't explain why.",
    ]),
    p("How this was built", H1),
    p("I built this project with Claude, an AI assistant, as a working partner. I chose the topic and reviewed "
      "the questions and results. Claude helped with data collection, code, chart design and drafting."),
    p(f'Code, notebooks and full method: <link href="{REPO}" color="#2a78d6">'
      "github.com/mhmkhajenasir/data-analysis-portfolio</link>"),
    Spacer(1, 10),
    p("Source: Office for National Statistics, Annual Survey of Hours and Earnings and Consumer Price "
      "Inflation, via Nomis and ons.gov.uk. Contains public sector information licensed under the Open "
      "Government Licence v3.0.", SMALL),
]

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=2 * cm,
    title=TITLE_TEXT, subject="Analysis of ONS Annual Survey of Hours and Earnings",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Wrote {OUTPUT}")
