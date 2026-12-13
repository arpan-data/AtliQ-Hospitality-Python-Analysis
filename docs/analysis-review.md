# Analysis review and evidence

This review was prepared from the original notebook's saved cell outputs and source code, not a fresh execution. Cell numbers below are one-based notebook positions (including Markdown). The original notebook, data and charts are unchanged.

## Reconciliation

| Check | Evidence | Result |
| --- | --- | --- |
| Booking grain | Cells 7, 10, 72 | 134,590 records; zero duplicate booking IDs; post-join row count and city coverage assertions |
| Revenue totals | Cells 73, 79, 84 | City, month and platform outputs each sum to INR 1,708,771,229 (170.8771 crore) |
| Cancellation totals | Cells 89–92 | 33,420 / 134,590 = 24.83% |
| Occupancy denominator | Cell 54 | Weekday 84,354 / 164,296; weekend 50,087 / 68,067; combined 134,441 / 232,363 = 57.86% |
| Guest count handling | Cells 9, 17–19, 32 | 3 missing and 9 nonpositive counts; 12 missing after correction, with booking revenue retained |
| Capacity quality | Cells 35–37, 67 | 2 missing capacities and 6 rows with bookings above capacity identified; 9,192 rows in merged occupancy analysis |
| Generated-revenue anomalies | Cell 25 | Five records exceed the global mean + 3 standard deviations threshold; retained for investigation |
| August scope | Cells 66–70 | Seven sample records, kept separate from the May–July period |

The executive and channel graphics are presentation summaries derived from these saved results. They are not screenshots or newly executed notebook outputs.

## Interpretation and next checks

- **Occupancy:** The numerator is successful bookings, not independently observed occupied room nights. Keep the weighted denominator; do not average row-level percentages. Validate whether booking counts match the intended capacity grain and whether excluded rows are source errors.
- **Join coverage:** Many-to-one validation is useful but does not establish completeness for inner joins. Add unmatched-key and pre/post-join row-count checks for the room and hotel joins in the occupancy branch.
- **Revenue:** The notebook retains suspicious generated revenue values, including INR 2,000,000 on a cancelled record with INR 4,420 realized. The recorded INR 30.08 crore difference is not a verified loss or a recovery forecast. Confirm values against source records before using them for decisions. The global outlier threshold is exploratory and sensitive to extreme values.
- **Dates:** The notebook uses mixed day-first parsing for transaction check-in dates. Confirm valid dates and date ranges after parsing; month totals are grouped by check-in date, not payment or accounting recognition date.
- **Channels:** Revenue shares and cancellation rates are not channel profitability. Commission and acquisition cost data are missing. The source platform label is `makeyourtrip`.
- **Recommendations:** Weekday packages and reminders are hypotheses to test. Compare comparable properties and dates; track realized revenue, room rates, occupancy and cancellation rates. No uplift has been measured.
- **Reproducibility:** The original notebook has saved outputs with no recorded error outputs. A fresh run from the repository root is still required to confirm current dependency compatibility and results. The recorded kernel version is Python 3.14.6; pandas mixed-format parsing requires pandas 2.0 or later.

## Source

[Original notebook](../AtliQ_Hospitality_Analysis.ipynb.ipynb) · [Datasets](../datasets/) · [Original charts](../images/)

Codebasics-guided educational case study. Dataset rights remain with their respective owner.
