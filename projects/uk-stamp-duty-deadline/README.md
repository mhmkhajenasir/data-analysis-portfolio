# The April 2025 stamp duty deadline: a rush, not a boom

On 1 April 2025, stamp duty went up for most home buyers in England. This project uses 3.2 million property sales from HM Land Registry to measure how buyers responded.

**Key findings**

1. **The deadline mostly moved sales earlier rather than creating new ones.** England's sales in March 2025 were twice the 2023–24 average, then fell 33% below it in April. Over the full year, England grew almost exactly as much as Wales, where the tax did not change: +11.7% against +11.3%.
2. **Buyers with more to save rushed more.** Homes under £125k, where the tax did not change, barely moved. The £500k–625k band, where first-time buyers stood to save £11,250, had 2.7 times the expected sales in March.
3. **The rush followed house prices.** London's March sales were 2.6 times expected, against 1.9 times in the rest of England and 1.1 times in Wales.

![Monthly sales in 2025 compared with 2023-24, England and Wales](figures/monthly_england_vs_wales.png)

📄 **[Read the 5-page PDF report](report/stamp_duty_deadline_report.pdf)**

## The question

From 1 April 2025, stamp duty in England changed in two ways:

| Buyer | Before 1 April 2025 | From 1 April 2025 | Most saved by completing before the deadline |
|---|---|---|---|
| Home mover | 0% up to £250k | 0% up to £125k, then 2% to £250k | £2,500 |
| First-time buyer | 0% up to £425k; relief up to £625k | 0% up to £300k; relief up to £500k | £11,250, for homes priced £500k–625k |

Wales has its own Land Transaction Tax, which did not change, so Wales works as a **control group**: it shows what happened to the housing market without the deadline.

This project answers three questions:

1. Did the deadline create extra sales, or just move them earlier?
2. Did buyers with more to save rush more?
3. Where was the rush strongest?

## Findings

### 1. The deadline mostly moved sales earlier

| 2025 sales vs 2023–24 average | England | Wales | Difference |
|---|---|---|---|
| January–March | +53.3% | +17.8% | +35.5 pts |
| April–June | −11.4% | +12.9% | −24.3 pts |
| July–December | +4.7% | +8.0% | −3.4 pts |
| **Full year** | **+11.7%** | **+11.3%** | **+0.4 pts** |

England was far ahead of Wales by March, then gave the lead back over the rest of the year. Its second half was also weaker than Wales's, which suggests some purchases planned for later in 2025 were brought forward too.

![Running total of 2025 sales compared with 2023-24](figures/cumulative_england_vs_wales.png)

### 2. The bigger the tax saving, the bigger the rush

![March and April 2025 sales compared with expected, by price band](figures/rush_by_price_band.png)

- **Under £125k:** no buyer saved anything, and sales barely changed, at 1.1 times expected.
- **£125k to £625k:** the rush grows with the saving, from 1.6 times to 2.7 times expected.
- **£625k and above:** everyone saved the same £2,500, and the rush was smaller, at 2.2 times expected.

April mirrors March: the bands that rushed most had the deepest drop afterwards.

### 3. The rush followed house prices

![March 2025 rush against median house price, by local authority](figures/rush_by_area_price.png)

- **Across England's local authorities**, the rush rises with the area's median house price (rank correlation 0.77). The largest rushes were in inner London boroughs such as Southwark, Tower Hamlets and Lambeth, at about 3 times expected.
- **Welsh areas** at similar price levels to cheaper English areas barely moved. This suggests price alone doesn't explain the rush: the tax change does.

## Method

- **Data:** [HM Land Registry Price Paid Data](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads) for 2023–2026: every residential sale in England and Wales, with price, completion date, property type and location. Only standard sales (category A) are used.
- **Baseline:** each 2025 month is compared with the average of the same month in 2023 and 2024. In notebooks 05 and 06, expected sales are also adjusted for each group's growth from July to December 2025.
- **Data quality:** 2025 is complete. 2026 is still being registered, so it is only used in the data checks.
- **Tools:** Python, DuckDB (SQL), pandas and matplotlib, in Jupyter notebooks.

## Limitations

- **First-time buyers can't be identified.** Each price band mixes buyers who saved different amounts.
- **The baseline is short.** It covers only two years, and early 2023 was still affected by high mortgage rates after the September 2022 mini-budget.
- **Wales is a much smaller market**, and its housing trends may differ from England's for other reasons.
- **The results compare areas, not individual buyers.** Several councils merged in April 2023, so 21 areas without a comparable baseline are excluded from the regional analysis.
- **These are associations.** The Welsh comparison and the under-£125k band strengthen the case that the tax change caused the rush, but they don't prove it.

## How this was built

I built this project with Claude, an AI assistant, as a working partner. I chose the topic and questions, wrote the first exploratory analysis (notebook 03), and reviewed each result. Claude helped with setup, code, chart design and drafting this write-up. It also flagged problems along the way. One example: the first method for question 1 overstated the extra sales, so we replaced it with the England and Wales comparison used here.

## Reproduce it

From the repository root, set up the environment as described in the [main README](../../README.md). Then run the notebooks in order:

| Notebook | What it does |
|---|---|
| [01_download_data](notebooks/01_download_data.ipynb) | Downloads the Land Registry files (about 540 MB) |
| [02_check_data](notebooks/02_check_data.ipynb) | Checks data quality and completeness |
| [03_weekly_sales](notebooks/03_weekly_sales.ipynb) | Explores weekly sales and the March peak |
| [04_pull_forward](notebooks/04_pull_forward.ipynb) | Question 1: extra sales or moved earlier |
| [05_price_bands](notebooks/05_price_bands.ipynb) | Question 2: rush by tax saving |
| [06_regions](notebooks/06_regions.ipynb) | Question 3: rush by area and house price |

## Data licence

Contains HM Land Registry data © Crown copyright and database right 2026. This data is licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
