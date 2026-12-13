<div align="center">

<sub>ANALYTICS PORTFOLIO / PYTHON / HOSPITALITY INTELLIGENCE</sub>

# AtliQ Hospitality | Demand & Revenue Analysis

**A booking-level exploration of room utilization, market performance and revenue realization.**

Python · pandas · Matplotlib · Jupyter

[**Explore the notebook**](AtliQ_Hospitality_Analysis.ipynb.ipynb) · [**Business findings**](#02--business-findings) · [**Analysis review**](docs/analysis-review.md) · [**Portfolio**](https://arpan-data.github.io/)

![Executive hospitality case study summary based on saved notebook results](assets/01-hospitality-executive.svg)

<sub>MAY–JULY 2022 / 134,590 BOOKING RECORDS / 25 PROPERTIES / 4 CITIES</sub>

</div>

---

## 01 / Executive brief

**Business question:** Where can AtliQ Hospitality improve demand and revenue realization without relying on unverified assumptions about pricing or profitability?

This Codebasics-guided case study integrates booking transactions, property details, room categories and calendar data. The analysis extends the guided exercise with data validation, capacity-weighted occupancy, channel cancellation analysis and business recommendations.

| Realized revenue | Weekday occupancy | Weekend occupancy | Cancellation rate |
| :---: | :---: | :---: | :---: |
| **₹170.88 Cr** | **51.34%** | **73.58%** | **24.83%** |

*Cr = crore (10 million INR). Occupancy is a successful-bookings-to-valid-capacity proxy, not confirmed occupied room nights. Figures are from saved notebook outputs and arithmetic derived from them.*

## 02 / Business findings

| Signal | Evidence | Proposed decision |
| :--- | :--- | :--- |
| **Weekday demand gap** | Weekend occupancy exceeds weekday occupancy by 22.24 percentage points (difference of displayed rates). | Test weekday corporate packages and extended-stay offers. |
| **Revenue concentration** | Mumbai generated ₹66.86 Cr; Mumbai and Bangalore together account for 63.73% of realized revenue. | Compare local demand, capacity and room pricing before reallocating resources. |
| **City utilization** | Delhi leads at 60.52%; Bangalore is lowest at 55.76%. | Investigate Bangalore's demand and pricing by property and room class. |
| **Room-class mix** | Presidential 59.22%, Standard 57.84%, Elite 57.61%, Premium 57.58%. | Evaluate room rates and revenue alongside occupancy. |
| **Channel mix** | Others contributes 40.93%; MakeYourTrip is the largest named platform at 19.95%. | Break down Others and compare commissions before changing channel strategy. |
| **Cancellations** | 33,420 cancellations; channel rates span 24.30–24.99%. | Test confirmation reminders and investigate common cancellation drivers. |
| **Revenue realization** | ₹30.08 Cr recorded generated-minus-realized difference on cancelled/no-show bookings. | Verify extreme generated-revenue values; do not treat this as confirmed loss. |

![Monthly revenue and booking channel evidence](assets/02-revenue-channel-evidence.svg)

May revenue was ₹58.19 Cr, June ₹55.39 Cr (−4.81%), and July ₹57.29 Cr (+3.43%). Three months are insufficient to establish annual seasonality.

### Decision design

For a weekday demand pilot, compare similar properties and dates, and track weekday occupancy, realized revenue and room rates together. Higher occupancy alone is not evidence of higher profitability. Recommendations are proposed actions, not measured business outcomes.

### Revenue sensitivity extension

Using matched valid weekday capacity and booking records, a 10 percentage-point improvement in the booking occupancy proxy implies approximately **₹20.83 crore** in additional realized revenue over a comparable May–July period, assuming unchanged booking economics. This is an illustrative scenario, not a forecast or achieved result. [Source calculations and assumptions](docs/decision-lab.md) · [Reproduction script](analysis/decision_lab.py).

## 03 / Analytical workflow

| Stage | Implementation |
| :--- | :--- |
| **01 · Load** | Read five core CSVs using pandas; inspect shape, data types and descriptive statistics. |
| **02 · Validate** | Check booking IDs, missing guest counts, extreme revenue and inconsistent capacity. |
| **03 · Transform** | Preserve booking revenue, mark invalid guest counts missing, exclude invalid capacity from occupancy only, normalize date and day-type fields. |
| **04 · Integrate** | Merge hotel, room and date dimensions with many-to-one validation; check transaction join coverage and row count. |
| **05 · Analyze** | Use groupby, sums, ratios and percentage changes for occupancy, revenue, channel mix and cancellations. |
| **06 · Communicate** | Matplotlib charts, business findings and testable recommendations. |

### Data model

| Source | Grain / role |
| :--- | :--- |
| [fact_bookings.csv](datasets/fact_bookings.csv) | Booking ID; revenue, status, channel and property |
| [fact_aggregated_bookings.csv](datasets/fact_aggregated_bookings.csv) | Property × check-in date × room category; successful bookings and capacity |
| [dim_hotels.csv](datasets/dim_hotels.csv) | Property ID; hotel, category and city |
| [dim_rooms.csv](datasets/dim_rooms.csv) | Room ID; room class |
| [dim_date.csv](datasets/dim_date.csv) | Date; month, week and day type |
| [new_data_august.csv](datasets/new_data_august.csv) | Seven sample records, excluded from the main analysis |

The transaction and capacity branches are analyzed separately at their respective grains. The project does not join individual bookings directly to aggregated capacity.

### Python in practice

The following excerpt from the original notebook calculates weighted occupancy, rather than averaging individual percentages:

```python
day_occupancy = df.groupby("day_type")[
    ["successful_bookings", "capacity"]
].sum()

day_occupancy["occ_pct"] = (
    day_occupancy["successful_bookings"] /
    day_occupancy["capacity"] * 100
).round(2)
```

| Day type | Successful bookings | Valid capacity | Occupancy |
| :--- | ---: | ---: | ---: |
| Weekday | 84,354 | 164,296 | 51.34% |
| Weekend | 50,087 | 68,067 | 73.58% |

## 04 / Original analytical evidence

The original notebook contains code, saved results, charts and interpretation. The editorial graphics above summarize those results; the charts below are the original project images.

[**Open the complete Jupyter notebook**](AtliQ_Hospitality_Analysis.ipynb.ipynb)

<details>
<summary><b>Occupancy analysis — city and day type</b></summary>

![Original city occupancy chart](images/occupancy_by_city.png.jpeg)

![Original weekday versus weekend chart](images/weekday_vs_weekend.png.png)

</details>

<details>
<summary><b>Revenue analysis — city, month and booking platform</b></summary>

![Original city revenue chart](images/revenue_by_city.png.jpeg)

![Original monthly revenue chart](images/monthly_revenue_trend.png.jpeg)

![Original platform revenue chart](images/revenue_by_platform.png.jpeg)

</details>

## 05 / Data quality & validation

| Check | Saved evidence |
| :--- | :--- |
| Booking IDs | 134,590 records; zero duplicate booking IDs |
| Guest counts | 9 nonpositive values marked missing; 3 originally missing |
| Ratings | 77,907 missing ratings retained as missing |
| Capacity | 2 missing capacities and 6 above-capacity booking rows identified |
| Revenue reconciliation | City, month and platform outputs sum to ₹170.8771 Cr |
| Generated revenue | 5 extreme values flagged by a mean + 3 standard deviations check |
| August data | 7 sample records kept outside the primary period |

Read the [analysis review](docs/analysis-review.md) for reconciliation, metric definitions, interpretation limits and remaining checks. The saved notebook outputs were inspected; a fresh end-to-end execution has not been performed as part of this presentation update.

## 06 / Reproduce the analysis

```bash
git clone https://github.com/arpan-data/AtliQ-Hospitality-Python-Analysis.git
cd AtliQ-Hospitality-Python-Analysis
python -m pip install -r requirements.txt
jupyter notebook
```

Open [AtliQ_Hospitality_Analysis.ipynb.ipynb](AtliQ_Hospitality_Analysis.ipynb.ipynb) from the repository root, restart the kernel and run all cells. Keep the datasets directory in place. See [requirements](requirements.txt) for dependencies; pandas 2.0+ is required for mixed date parsing.

| Repository component | Purpose |
| :--- | :--- |
| [Notebook](AtliQ_Hospitality_Analysis.ipynb.ipynb) | Original exploratory analysis and saved outputs |
| [datasets/](datasets/) | Source CSV files |
| [images/](images/) | Original charts (and preserved duplicate notebook) |
| [assets/](assets/) | Portfolio summary graphics |
| [docs/](docs/) | Analysis review and reproducibility notes |

## 07 / About the project

**Arpan Das** · Data Analytics & Business Intelligence

Codebasics Data Analytics Bootcamp guided exercise, extended with additional analytical questions, validation, visualizations and recommendations. Educational portfolio project; not a commercial client engagement. Dataset ownership remains with the respective owner.

[Portfolio ↗](https://arpan-data.github.io/) · [LinkedIn ↗](https://www.linkedin.com/in/arpan-das-785799379/) · [GitHub ↗](https://github.com/arpan-data)

---

<div align="center"><sub>ARPAN DAS / PYTHON ANALYTICS PORTFOLIO</sub></div>
