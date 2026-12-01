"""Shared setup for the MP rebellion notebooks: load data, flag free votes, find rebellions, chart style."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parent.parent / "data" / "raw"
ELECTION = pd.Timestamp("2024-07-04")

# Parties that normally whip their MPs and are big enough to analyse
WHIPPED = ["Labour", "Conservative", "Liberal Democrat"]

# A party is treated as having a free vote when at least this share of its MPs voted against the party majority
FREE_VOTE_SHARE = 0.30
MIN_VOTERS = 10

# Free votes for every party that the share rule can miss, because one side was much bigger
FREE_FOR_ALL_TITLES = ["Terminally Ill Adults", "Ten Minute Rule", "10 Minute Rule"]
FREE_FOR_ALL_IDS = {
    2058,  # Crime and Policing Bill, New Clause 1: decriminalising abortion (June 2025)
    2059,  # Crime and Policing Bill, New Clause 106: decriminalising abortion (June 2025)
}

# Chart colours: fixed order, one per series
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK_SECONDARY, GRID, MUTED = "#0b0b0b", "#52514e", "#e4e3df", "#c9c8c2"


def load_divisions() -> pd.DataFrame:
    divisions = pd.read_csv(RAW / "divisions.csv", parse_dates=["date"])
    # Short bill or motion name: the part of the title before the first colon, with stage names removed
    divisions["bill"] = (divisions["title"].str.split(":").str[0]
                         .str.replace(r"\s+(Committee|Report Stage)$", "", regex=True)
                         .str.replace("Independent Payment", "Independence Payment", regex=False)
                         .str.strip())
    return divisions


def free_for_all(divisions: pd.DataFrame) -> set:
    """Division ids that were free votes for every party."""
    by_title = divisions["title"].str.contains("|".join(FREE_FOR_ALL_TITLES), case=False)
    ids = set(divisions.loc[by_title, "division_id"]) | FREE_FOR_ALL_IDS
    # Closure motions (votes to end a debate) held on the same day as an assisted dying debate
    dying_days = set(divisions.loc[divisions["title"].str.contains("Terminally Ill"), "date"])
    closures = divisions["title"].str.startswith("Closure") & divisions["date"].isin(dying_days)
    return ids | set(divisions.loc[closures, "division_id"])


def party_lines(votes: pd.DataFrame, divisions: pd.DataFrame) -> pd.DataFrame:
    """For each division and whipped party: how the party voted, its party line and whether it was a free vote."""
    lines = (votes[votes["party"].isin(WHIPPED)]
             .groupby(["division_id", "party", "vote"]).size().unstack(fill_value=0).reset_index())
    lines.columns.name = None
    lines["voted"] = lines["aye"] + lines["no"]
    lines["line"] = np.where(lines["aye"] >= lines["no"], "aye", "no")
    lines["minority_share"] = lines[["aye", "no"]].min(axis=1) / lines["voted"]
    # The share rule needs enough voters to mean anything: a 2-3 split among 5 MPs is not a free vote
    split = (lines["minority_share"] >= FREE_VOTE_SHARE) & (lines["voted"] >= MIN_VOTERS)
    lines["free_vote"] = split | lines["division_id"].isin(free_for_all(divisions))
    return lines


def load_votes() -> pd.DataFrame:
    """Every vote by an MP of a whipped party on a whipped division, with a `rebel` flag.

    A rebellion is a vote on the opposite side from the majority of the MP's own party,
    using the party the MP belonged to on the day of the vote.
    """
    votes = pd.read_csv(RAW / "votes.csv")
    divisions = load_divisions()
    lines = party_lines(votes, divisions)
    whipped = votes.merge(lines[["division_id", "party", "line", "free_vote"]], on=["division_id", "party"])
    whipped = whipped[~whipped["free_vote"]].drop(columns="free_vote")
    whipped["rebel"] = whipped["vote"] != whipped["line"]
    return whipped.merge(divisions[["division_id", "date", "title", "bill"]], on="division_id")


def load_members() -> pd.DataFrame:
    """MPs with their 2024 election result and constituency economics."""
    members = pd.read_csv(RAW / "members.csv", parse_dates=["seat_start"])
    economics = pd.read_csv(RAW / "constituency_economics.csv")
    members["majority_pct"] = members["majority"] / members["turnout"] * 100
    members["years_as_mp"] = ((ELECTION - members["seat_start"]).dt.days / 365.25).clip(lower=0)
    members["new_in_2024"] = members["seat_start"] >= ELECTION
    return members.merge(economics, on="constituency", how="left")


def apply_style() -> None:
    """Quiet axes and grid so the data stands out."""
    plt.rcParams.update({
        "figure.figsize": (11, 5),
        "figure.facecolor": "#fcfcfb",
        "axes.facecolor": "#fcfcfb",
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK_SECONDARY,
        "axes.titlecolor": INK,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_SECONDARY,
        "ytick.color": INK_SECONDARY,
        "lines.linewidth": 2,
        "legend.frameon": False,
    })
