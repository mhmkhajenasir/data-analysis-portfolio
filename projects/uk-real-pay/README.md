# UK real pay: 17 years without a raise

Has pay in the UK recovered from the 2008 financial crisis once inflation is taken into account? This project uses the ONS Annual Survey of Hours and Earnings to compare median full-time pay in 2008 and 2025, nationally, by region and across 340 local authorities.

**Key findings**

1. **UK real pay has still not recovered.** In 2025, median full-time weekly pay was 99.5% of its 2008 level after inflation. It hit its low point in 2014, about 7% below 2008, and the 2022–23 inflation spike set the recovery back again.
2. **The biggest losers were the highest-paid regions.** London and the South East are both about 3.5% below 2008. Scotland, Wales and Northern Ireland are 4–7% above it.
3. **Pay differences between areas have narrowed.** Areas that started with lower pay grew faster, and the spread of pay across local authorities fell by 23%. Part of this came from high-paid areas falling, not just lower-paid areas rising.

![UK real median pay compared with 2008](figures/uk_real_pay_vs_2008.png)

📄 **[Read the 5-page PDF report](report/uk_real_pay_report.pdf)**

## Findings

### 1. Real pay is still just below 2008

Median full-time weekly pay rose from £479 in 2008 to £767 in 2025, an increase of 60%. Prices (CPIH) rose 61% over the same period. Real pay fell in 9 of the 17 years.

### 2. London and the South East fell furthest

![Real pay by region compared with 2008](figures/regions_over_time.png)

![Change in real pay by region, 2008 to 2025, with confidence intervals](figures/regional_change_ci.png)

| Region | Change in real pay, 2008–2025 | 95% confidence interval |
|---|---|---|
| London | −3.5% | −5.4% to −1.6% |
| South East | −3.4% | −5.3% to −1.5% |
| Other English regions | −0.5% to +2.0% | each includes zero |
| Scotland | +4.2% | +1.6% to +6.7% |
| Wales | +5.3% | +1.6% to +9.0% |
| Northern Ireland | +6.5% | +2.1% to +11.1% |

If they keep growing at their average rate since 2014, London would get back to its 2008 level around 2032 and the South East around 2035. This is a simple scenario, not a forecast.

**Local authorities:** the survey samples about 1% of jobs, so local estimates are noisy. Of 340 local authorities, only 4 are clearly below 2008 and 3 clearly above once the margin of error is taken into account. Rankings of individual local authorities are mostly noise.

![Change in real pay by local authority, with confidence intervals](figures/local_authority_change_ci.png)

### 3. Lower-paid areas caught up

![Starting pay against pay growth, by local authority](figures/catch_up.png)

- **Catch-up:** the regression slope is −0.29 (95% CI −0.32 to −0.26). An area that started 10% below another grew about 3 percentage points more by 2023–25.
- **Not just noise:** noisy estimates can create false catch-up, a statistical effect called regression to the mean. Using three-year averages, and a start year separate from the growth period, still gives a similar result (−0.27).
- **National Living Wage:** catch-up happened at about the same pace before and after it was introduced in 2016, so this data doesn't show it narrowed the gap between areas.

![Spread of pay across local authorities, 2008 to 2025](figures/pay_gap_between_areas.png)

## Method

- **Pay:** median gross weekly pay for full-time employees, by where they live, from the ONS Annual Survey of Hours and Earnings (ASHE), downloaded from the Nomis API. Local authorities use April 2023 boundaries.
- **Inflation:** CPIH in April of each year, matching the survey date. All pay is shown in April 2025 prices.
- **Confidence intervals:** calculated from the coefficient of variation ONS publishes for each estimate, treating the two years as independent. This is cautious, so the true intervals are probably narrower.
- **Tools:** Python, pandas, NumPy, SciPy and matplotlib, in Jupyter notebooks.

## Limitations

- **Full-time employees only.** Part-time and self-employed workers aren't covered.
- **Medians only.** The analysis shows the middle earner, not what happened to the lowest or highest paid.
- **Method changes.** ASHE changed its occupation coding in 2011 and 2021, and 2020 was affected by furlough.
- **Where people live, not where they work.** Commuting, especially into London, affects area figures.
- **Associations, not causes.** The analysis describes what happened, but doesn't explain why.

## Reproduce it

Set up the environment as described in the [main README](../../README.md), then run the notebooks in order:

| Notebook | What it does |
|---|---|
| [01_download_data](notebooks/01_download_data.ipynb) | Downloads pay data from Nomis and inflation data from ONS |
| [02_check_data](notebooks/02_check_data.ipynb) | Checks coverage and precision |
| [03_national](notebooks/03_national.ipynb) | Question 1: UK real pay since 2008 |
| [04_regions_and_areas](notebooks/04_regions_and_areas.ipynb) | Question 2: regions, local authorities and the recovery scenario |
| [05_convergence](notebooks/05_convergence.ipynb) | Question 3: have lower-paid areas caught up? |

## How this was built

I built this project with Claude, an AI assistant, as a working partner. I chose the topic and reviewed the questions and results. Claude helped with data collection, code, chart design and drafting this write-up.

## Data licence

Source: Office for National Statistics, Annual Survey of Hours and Earnings and Consumer Price Inflation, via Nomis and ons.gov.uk. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
