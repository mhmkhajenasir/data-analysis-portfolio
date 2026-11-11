"""Build the PDF report from the figures and the results in notebooks 04-06.

Run from the repository root:
    .venv\\Scripts\\python.exe projects\\uk-stamp-duty-deadline\\report\\build_report.py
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
OUTPUT = HERE / "stamp_duty_deadline_report.pdf"

INK = colors.HexColor("#0b0b0b")
INK_2 = colors.HexColor("#52514e")
BLUE = colors.HexColor("#2a78d6")
RULE = colors.HexColor("#e4e3df")
PANEL = colors.HexColor("#f3f2ee")
CONTENT_WIDTH = A4[0] - 4 * cm

base = dict(fontName="Helvetica", textColor=INK, alignment=TA_LEFT)
TITLE = ParagraphStyle("title", **{**base, "fontName": "Helvetica-Bold"}, fontSize=22, leading=27, spaceAfter=6)
SUBTITLE = ParagraphStyle("subtitle", **{**base, "textColor": INK_2}, fontSize=11.5, leading=16, spaceAfter=14)
H1 = ParagraphStyle("h1", **{**base, "fontName": "Helvetica-Bold"}, fontSize=15, leading=19, spaceBefore=4, spaceAfter=8)
H2 = ParagraphStyle("h2", **{**base, "fontName": "Helvetica-Bold"}, fontSize=11.5, leading=15, spaceBefore=10, spaceAfter=4)
BODY = ParagraphStyle("body", **base, fontSize=10, leading=14.5, spaceAfter=6)
BULLET = ParagraphStyle("bullet", parent=BODY, leftIndent=12, bulletIndent=0, spaceAfter=4)
SMALL = ParagraphStyle("small", **{**base, "textColor": INK_2}, fontSize=8.5, leading=12)
CELL = ParagraphStyle("cell", **base, fontSize=9, leading=12)
CELL_BOLD = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")


def p(text, style=BODY):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(text, BULLET, bulletText="•") for text in items]


def figure(name, caption):
    path = FIGURES / name
    w, h = ImageReader(str(path)).getSize()
    img = Image(str(path), width=CONTENT_WIDTH, height=CONTENT_WIDTH * h / w)
    return KeepTogether([img, Spacer(1, 3), p(caption, SMALL), Spacer(1, 8)])


def table(rows, col_widths, bold_last_row=False):
    data = [[Paragraph(str(c), CELL_BOLD if r == 0 or (bold_last_row and r == len(rows) - 1) else CELL)
             for c in row] for r, row in enumerate(rows)]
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
        ("Moved, not created",
         "England's March 2025 sales were double the usual level, then fell by a third in April. "
         "Over the full year, England grew almost exactly as much as Wales: +11.7% against +11.3%."),
        ("Bigger saving, bigger rush",
         "Homes under £125k, where the tax did not change, barely moved. The £500k-625k band, "
         "where first-time buyers could save £11,250, sold at 2.7 times the expected rate."),
        ("Pricier areas rushed most",
         "London's March sales were 2.6 times expected, against 1.9 times in the rest of England "
         "and 1.1 times in Wales."),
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
    canvas.drawString(2 * cm, 1.2 * cm, "The April 2025 stamp duty deadline: a rush, not a boom")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


story = [
    p("The April 2025 stamp duty deadline: a rush, not a boom", TITLE),
    p("How 3.2 million property sales in England and Wales responded to the stamp duty "
      "rise on 1 April 2025. Data analysis portfolio project, November 2026.", SUBTITLE),
    p("Key findings", H1),
    key_findings(),
    Spacer(1, 12),
    figure("monthly_england_vs_wales.png",
           "Figure 1. Monthly sales in 2025 compared with the average of 2023 and 2024. "
           "Standard (category A) sales only."),
    p("The question", H2),
    p("On 1 April 2025, stamp duty went up for most home buyers in England. Buyers who completed "
      "before the deadline paid less, so many rushed to finish their purchases in March. This report asks "
      "three questions: did the deadline create extra sales or just move them earlier, did buyers with "
      "more to save rush more, and where was the rush strongest?"),
    PageBreak(),

    p("What changed on 1 April 2025", H1),
    table([
        ["Buyer", "Before 1 April 2025", "From 1 April 2025", "Most saved by beating the deadline"],
        ["Home mover", "0% up to £250k", "0% up to £125k, then 2% to £250k", "£2,500"],
        ["First-time buyer", "0% up to £425k; relief up to £625k", "0% up to £300k; relief up to £500k",
         "£11,250 (homes priced £500k-625k)"],
    ], [3.0, 4.2, 4.6, 5.2]),
    p("<b>Wales is the control group.</b> House purchases in Wales are taxed under Land Transaction Tax, "
      "which did not change in April 2025. Wales therefore shows how the housing market behaved without "
      "a deadline."),

    p("1. Did the deadline create sales or move them earlier?", H1),
    p("Each month of 2025 is compared with the average of the same month in 2023 and 2024. If buyers only "
      "brought their purchases forward, England's growth over the full year should end up close to "
      "Wales's."),
    table([
        ["2025 sales vs 2023-24 average", "England", "Wales", "Difference"],
        ["January-March", "+53.3%", "+17.8%", "+35.5 pts"],
        ["April-June", "-11.4%", "+12.9%", "-24.3 pts"],
        ["July-December", "+4.7%", "+8.0%", "-3.4 pts"],
        ["Full year", "+11.7%", "+11.3%", "+0.4 pts"],
    ], [6.0, 3.6, 3.6, 3.8], bold_last_row=True),
    figure("cumulative_england_vs_wales.png",
           "Figure 2. Running total of 2025 sales compared with the same months of 2023-24."),
    p("<b>Answer: mostly moved earlier.</b> England built a large lead by March, then gave it back. Its "
      "second half was also weaker than Wales's, which suggests some purchases planned for later in 2025 "
      "were brought forward too. By December the difference was 0.4 percentage points."),
    PageBreak(),

    p("2. Did buyers with more to save rush more?", H1),
    p("Sales in England are grouped into price bands where the tax saving changes. Expected sales are the "
      "2023-24 average for the same month, adjusted for each band's growth from July to December 2025."),
    table([
        ["Sale price", "Home mover saving", "First-time buyer saving", "March vs expected", "April vs expected"],
        ["Under £125k", "£0", "£0", "1.10", "0.91"],
        ["£125k-250k", "up to £2,500", "£0", "1.63", "0.74"],
        ["£250k-300k", "£2,500", "£0", "1.92", "0.70"],
        ["£300k-500k", "£2,500", "up to £6,250", "2.38", "0.51"],
        ["£500k-625k", "£2,500", "£11,250", "2.68", "0.47"],
        ["£625k+", "£2,500", "£2,500", "2.16", "0.56"],
    ], [3.0, 3.4, 4.0, 3.3, 3.3]),
    figure("rush_by_price_band.png",
           "Figure 3. Sales in March and April 2025 compared with expected, by price band (England)."),
    p("<b>Answer: yes.</b> Homes under £125k, where nobody saved anything, barely moved. The rush grew "
      "with the saving and peaked in the £500k-625k band, where first-time buyers lost their relief "
      "after the deadline. Above £625k, where everyone saved the same £2,500, the rush was smaller. "
      "April mirrored March: the bands that rushed most dropped most afterwards."),
    PageBreak(),

    p("3. Where was the rush strongest?", H1),
    p("For each local authority, March 2025 sales are compared with expected March sales."),
    table([
        ["Area", "Local authorities", "March 2025 sales", "March vs expected"],
        ["London", "32", "16,560", "2.57"],
        ["England outside London", "261", "103,334", "1.92"],
        ["Wales", "21", "3,675", "1.10"],
    ], [6.0, 3.5, 3.8, 3.7]),
    figure("rush_by_area_price.png",
           "Figure 4. March 2025 rush against median house price in 2024, by local authority."),
    p("<b>Answer: in the most expensive areas.</b> Across England's local authorities, the rush rises "
      "with house prices (rank correlation 0.77). Inner London boroughs such as Southwark, Tower Hamlets "
      "and Lambeth had about 3 times their expected sales; lower-priced areas such as Stoke-on-Trent and "
      "Hull had under 1.4 times. Welsh areas at similar prices to cheaper English areas barely moved, "
      "which points to the tax change rather than price alone."),
    PageBreak(),

    p("Method", H1),
    *bullets([
        "<b>Data:</b> HM Land Registry Price Paid Data, 2023-2026. Every residential sale in England and "
        "Wales, with price, completion date, property type and location. Only standard sales (category A) "
        "are used.",
        "<b>Baseline:</b> each 2025 month is compared with the average of the same month in 2023 and 2024. "
        "For price bands and areas, expected sales are also adjusted for growth from July to December 2025.",
        "<b>Data quality:</b> 2025 is complete. 2026 is still being registered, so it is used only in the "
        "data checks.",
        "<b>Tools:</b> Python, DuckDB (SQL), pandas and matplotlib, in Jupyter notebooks.",
    ]),
    p("Limitations", H1),
    *bullets([
        "First-time buyers can't be identified, so each price band mixes buyers who saved different amounts.",
        "The baseline covers only two years, and early 2023 was still affected by high mortgage rates.",
        "Wales is a much smaller market, and its housing trends may differ from England's for other reasons.",
        "The results compare areas, not individual buyers. 21 local authorities without a comparable "
        "baseline, mostly because of council mergers in April 2023, are excluded from the regional analysis.",
        "These are associations. The Welsh comparison and the under-£125k band strengthen the case that "
        "the tax change caused the rush, but they don't prove it.",
    ]),
    p("How this was built", H1),
    p("I built this project with Claude, an AI assistant, as a working partner. I chose the topic and "
      "questions, wrote the first exploratory analysis and reviewed each result. Claude helped with setup, "
      "code, chart design and drafting. When the first method for question 1 overstated the extra sales, "
      "we caught it and replaced it with the England and Wales comparison used here."),
    p('Code, notebooks and full method: <link href="https://github.com/mhmkhajenasir/data-analysis-portfolio/tree/main/projects/uk-stamp-duty-deadline" color="#2a78d6">github.com/mhmkhajenasir/data-analysis-portfolio</link>'),
    Spacer(1, 10),
    p("Contains HM Land Registry data © Crown copyright and database right 2026. This data is licensed "
      "under the Open Government Licence v3.0. Stamp duty rules: GOV.UK. Land Transaction Tax rules: "
      "GOV.WALES.", SMALL),
]

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=2 * cm,
    title="The April 2025 stamp duty deadline: a rush, not a boom",
    subject="Analysis of HM Land Registry Price Paid Data",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Wrote {OUTPUT}")
