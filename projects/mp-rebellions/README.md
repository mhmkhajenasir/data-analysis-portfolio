# Who rebels in Parliament, and why?

Which MPs vote against their own party, and can anything about them or their constituency predict it? This project analyses all 666 House of Commons votes since the July 2024 general election: 293,882 individual votes by 648 MPs.

**Key findings**

1. **Rebellion is uncommon, and one bill dominates.** 92 of 413 Labour MPs (22%) have voted against their party at least once. The July 2025 welfare bill produced the six biggest revolts, with up to 49 Labour MPs voting against the government, and about half of all Labour rebel votes.
2. **Nothing about an MP's seat predicts who rebels.** Majority size, experience, local unemployment, local pay and gender have no clear effect. A logistic regression predicts rebels no better than guessing (cross-validated AUC 0.47).
3. **Repeat rebels form three groups.** Clustering splits Labour's 51 repeat rebels into welfare-only rebels (21), a broader left (22) and a core left (8) who rebel across most controversial votes.

![The biggest Labour rebellions since July 2024](figures/biggest_rebellions.png)

📄 **[Read the 5-page PDF report](report/mp_rebellions_report.pdf)**

## Defining a rebellion

A **rebellion** is a vote on the opposite side from the majority of the MP's own party, on the day of the vote. Free votes, where parties don't instruct their MPs, aren't counted. The data doesn't label free votes, so they are identified with a two-part rule, checked in [notebook 02](notebooks/02_define_rebellions.ipynb):

1. **Free for every party:** the assisted dying bill and related procedural votes, the June 2025 abortion decriminalisation clauses, and Ten Minute Rule motions.
2. **Free for one party:** any vote where at least 30% of a party's MPs (and at least 10 MPs) voted against the party majority. On Labour's whipped votes, the minority never exceeded 20%; on free votes it was 35–46%, so the threshold sits in a natural gap.

Only Labour, the Conservatives and the Liberal Democrats are analysed; other parties have too few MPs.

## Findings

### 1. How often do MPs rebel, and on what?

| Party | MPs | Rebelled at least once | Rebel votes |
|---|---|---|---|
| Labour | 413 | 92 (22%) | 575 |
| Conservative | 122 | 20 (16%) | 25 |
| Liberal Democrat | 72 | 21 (29%) | 35 |

![Labour rebel votes per month](figures/rebellions_over_time.png)

Outside the welfare bill, Labour rebellions come in smaller bursts on protest law, immigration, planning and university fees, usually with 15–26 rebels.

### 2. Who rebels?

![Odds ratios from the logistic regression](figures/who_rebels_odds_ratios.png)

A logistic regression tested whether a Labour MP's 2024 majority, years as an MP, being newly elected, constituency claimant rate, constituency median pay or gender predict having rebelled. None does: every confidence interval, from 1,000 bootstrap resamples, includes "no effect". The only clear factor is how many votes an MP took part in, which simply gives more chances to rebel.

The most frequent rebels are well-known members of the party's left, which suggests political views rather than electoral pressure drive rebellion. The data doesn't record factions, so this can't be tested directly.

### 3. Voting blocs

![Each row is an MP; dark cells are rebellions](figures/voting_blocs_heatmap.png)

| Group | MPs | Average rebellions | Pattern |
|---|---|---|---|
| Welfare-only rebels | 21 | 4 | The July 2025 welfare bill and almost nothing else |
| Broader left | 22 | 11 | Welfare, plus protest law, planning, fees and immigration |
| Core left | 8 | 23 | Most controversial votes, including immigration and terrorism proscription |

A single issue like welfare can unite all three groups, about 50 MPs. Most other rebellions draw mainly on the two left-wing groups, about 30 MPs.

![PCA map of Labour rebels](figures/voting_blocs_map.png)

## Method

- **Votes:** every Commons division since 17 July 2024, from the [Commons Votes API](https://commonsvotes-api.parliament.uk/).
- **MPs and elections:** party, gender, time in Parliament and 2024 election result, from the [Members API](https://members-api.parliament.uk/).
- **Constituencies:** claimant count rate (July 2024) and median full-time pay (2024) on July 2024 boundaries, from [Nomis](https://www.nomisweb.co.uk/).
- **Models:** logistic regression with bootstrap confidence intervals and 5-fold cross-validation; k-means clustering with silhouette scores; PCA for the map.
- **Tools:** Python, pandas, NumPy, scikit-learn and matplotlib, in Jupyter notebooks. About 2,000 API responses are cached locally so reruns don't download them again.

## Limitations

- **Abstentions are invisible.** An MP who deliberately abstains looks the same as one who was absent, so only votes against the party line are counted.
- **The free-vote rule is an approximation.** It's checked against known free votes, but a free vote with a lopsided result could still be counted as whipped.
- **Small numbers.** With 91 Labour rebels, the regression can only detect fairly strong effects.
- **Clustering always finds groups.** Two groups scored slightly better on the silhouette measure; three were chosen because they're easier to interpret.
- **Party at the time of the vote.** MPs who later lost the whip are counted under the party they belonged to when they voted.

## Reproduce it

Set up the environment as described in the [main README](../../README.md), then run the notebooks in order:

| Notebook | What it does |
|---|---|
| [01_download_data](notebooks/01_download_data.ipynb) | Downloads votes, MPs, election results and constituency data (about 2,000 API requests, cached) |
| [02_define_rebellions](notebooks/02_define_rebellions.ipynb) | Builds and checks the free-vote rule |
| [03_how_often](notebooks/03_how_often.ipynb) | Question 1: how often MPs rebel, and on what |
| [04_who_rebels](notebooks/04_who_rebels.ipynb) | Question 2: logistic regression |
| [05_voting_blocs](notebooks/05_voting_blocs.ipynb) | Question 3: k-means clustering and PCA |

## How this was built

I built this project with Claude, an AI assistant, as a working partner. I chose the topic and reviewed the questions and results. Claude helped with data collection, code, chart design and drafting this write-up.

## Data licence

Parliamentary data: contains Parliamentary information licensed under the [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/). Constituency data: Office for National Statistics via Nomis, licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
