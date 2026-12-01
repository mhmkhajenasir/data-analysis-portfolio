"""Build the PDF report from the figures and the results in notebooks 02-05.

Run from the repository root:
    .venv\\Scripts\\python.exe projects\\mp-rebellions\\report\\build_report.py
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
OUTPUT = HERE / "mp_rebellions_report.pdf"
TITLE_TEXT = "Who rebels in Parliament, and why?"
REPO = "https://github.com/mhmkhajenasir/data-analysis-portfolio/tree/main/projects/mp-rebellions"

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
        ("One bill dominates",
         "92 of 413 Labour MPs (22%) have rebelled at least once. The July 2025 welfare bill produced the "
         "six biggest revolts, with up to 49 Labour MPs, and about half of all Labour rebel votes."),
        ("The seat doesn't matter",
         "Majority size, experience, local unemployment, local pay and gender don't predict who rebels. "
         "A logistic regression does no better than guessing (AUC 0.47)."),
        ("Three groups of rebels",
         "Labour's 51 repeat rebels split into welfare-only rebels (21), a broader left (22) and a core "
         "left (8) who rebel on most controversial votes."),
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
    p("Which MPs vote against their own party, and can anything about them or their constituency predict it? "
      "All 666 House of Commons votes since the July 2024 general election: 293,882 individual votes by 648 MPs. "
      "Data analysis portfolio project, December 2026.", SUBTITLE),
    p("Key findings", H1),
    key_findings(),
    Spacer(1, 12),
    figure("biggest_rebellions.png",
           "Figure 1. The ten biggest Labour rebellions since July 2024: Labour MPs voting against the party line."),
    p("Short answer", H2),
    p("Rebels in this Parliament are mostly a small group of left-wing Labour MPs. Nothing about their seats "
      "explains it, which points to political views rather than electoral pressure. That last step is an "
      "interpretation: the data doesn't record which faction an MP belongs to."),
    PageBreak(),

    p("Defining a rebellion", H1),
    p("A <b>rebellion</b> is a vote on the opposite side from the majority of the MP's own party, on the day of "
      "the vote. Free votes, where parties don't instruct their MPs, don't count. The data doesn't label free "
      "votes, so they are identified with a two-part rule:"),
    *bullets([
        "<b>Free for every party:</b> the assisted dying bill and related procedural votes, the June 2025 abortion "
        "decriminalisation clauses, and Ten Minute Rule motions.",
        "<b>Free for one party:</b> any vote where at least 30% of a party's MPs (and at least 10 MPs) voted against "
        "the party majority. On Labour's whipped votes the minority never exceeded 20%; on free votes it was 35-46%, "
        "so the threshold sits in a natural gap.",
    ]),
    p("1. How often do MPs rebel, and on what?", H1),
    table([
        ["Party", "MPs", "Rebelled at least once", "Rebel votes"],
        ["Labour", "413", "92 (22%)", "575"],
        ["Conservative", "122", "20 (16%)", "25"],
        ["Liberal Democrat", "72", "21 (29%)", "35"],
    ], [5.0, 3.0, 5.0, 4.0]),
    figure("rebellions_over_time.png", "Figure 2. Labour rebel votes per month since July 2024."),
    p("Outside the welfare bill, Labour rebellions come in smaller bursts on protest law, immigration, planning "
      "and university fees, usually with 15-26 rebels."),
    PageBreak(),

    p("2. Who rebels?", H1),
    figure("who_rebels_odds_ratios.png",
           "Figure 3. Odds ratios from a logistic regression of having rebelled, per standard deviation, "
           "with 95% bootstrap intervals (1,000 resamples). Labour MPs only."),
    p("<b>Answer: nothing about the seat predicts it.</b> Every factor's interval includes 1, meaning no clear "
      "effect, except participation: MPs who vote more have more chances to rebel. With 5-fold cross-validation, "
      "the model's AUC is 0.47, no better than a coin toss. Rebels sit in safe and marginal seats alike. The most "
      "frequent rebels are well-known members of the party's left, which suggests rebellion is driven by political "
      "views rather than constituency pressure."),
    PageBreak(),

    p("3. Are there voting blocs within Labour?", H1),
    p("K-means clustering groups the 51 Labour MPs with at least 3 rebellions by the pattern of their rebellions "
      "across the 25 divisions where at least 5 Labour MPs rebelled."),
    figure("voting_blocs_heatmap.png", "Figure 4. Each row is an MP; dark cells are rebellions. Rows are grouped by cluster.",
           width=CONTENT_WIDTH * 0.85),
    table([
        ["Group", "MPs", "Average rebellions", "Pattern"],
        ["Welfare-only rebels", "21", "4", "The July 2025 welfare bill and almost nothing else"],
        ["Broader left", "22", "11", "Welfare, plus protest law, planning, fees and immigration"],
        ["Core left", "8", "23", "Most controversial votes, including immigration and terrorism proscription"],
    ], [3.6, 1.4, 3.0, 9.0]),
    p("A single issue like welfare can unite all three groups, about 50 MPs. Most other rebellions draw mainly on "
      "the two left-wing groups, about 30 MPs."),
    PageBreak(),

    p("Method", H1),
    *bullets([
        "<b>Votes:</b> every Commons division since 17 July 2024, from the Commons Votes API.",
        "<b>MPs and elections:</b> party, gender, time in Parliament and 2024 election result, from the Members API.",
        "<b>Constituencies:</b> claimant count rate (July 2024) and median full-time pay (2024) on July 2024 "
        "boundaries, from Nomis.",
        "<b>Models:</b> logistic regression with bootstrap confidence intervals and cross-validation; k-means "
        "clustering with silhouette scores; PCA.",
        "<b>Tools:</b> Python, pandas, NumPy, scikit-learn and matplotlib, in Jupyter notebooks.",
    ]),
    p("Limitations", H1),
    *bullets([
        "Abstentions are invisible: an MP who deliberately abstains looks the same as one who was absent.",
        "The free-vote rule is an approximation, checked against known free votes.",
        "With 91 Labour rebels, the regression can only detect fairly strong effects.",
        "Clustering always finds groups. Two groups scored slightly better on the silhouette measure; three were "
        "chosen because they're easier to interpret.",
        "MPs are counted under the party they belonged to on the day of each vote.",
    ]),
    p("How this was built", H1),
    p("I built this project with Claude, an AI assistant, as a working partner. I chose the topic and reviewed "
      "the questions and results. Claude helped with data collection, code, chart design and drafting."),
    p(f'Code, notebooks and full method: <link href="{REPO}" color="#2a78d6">'
      "github.com/mhmkhajenasir/data-analysis-portfolio</link>"),
    Spacer(1, 10),
    p("Contains Parliamentary information licensed under the Open Parliament Licence v3.0. Constituency data: "
      "Office for National Statistics via Nomis, licensed under the Open Government Licence v3.0.", SMALL),
]

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=2 * cm,
    title=TITLE_TEXT, subject="Analysis of House of Commons votes since July 2024",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Wrote {OUTPUT}")
