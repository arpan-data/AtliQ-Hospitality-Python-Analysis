# Decision lab — revenue sensitivity

May–July 2022, weekday check-in cohorts. Calculated directly from the repository's full booking, capacity and calendar CSVs. Invalid capacity and above-capacity rows are excluded, as in the original notebook. Match on property, check-in date and room category.

| Input | Value |
| --- | ---: |
| Valid weekday capacity | 164,296 |
| Matched weekday booking records | 84,354 |
| Matched realized revenue (INR) | 1,069,607,062 |
| Revenue per booking (all statuses) | 12,679.98 |
| Checked-out bookings | 59,013 |
| Checked-out stay nights | 140,865 |
| Checked-out realized revenue (INR) | 880,648,245 |
| Revenue per checked-out stay night | 6,251.72 |

The last metric uses checkout minus check-in dates for completed bookings, assuming one room per booking. It is a stay-night proxy, not verified ADR; it includes the full stay of a weekday check-in cohort, including nights outside weekdays or the reporting period.

The aggregate field called successful_bookings matches **all booking records**, including cancellations and no-shows, in the valid weekday cohort. Therefore its ratio to capacity is a booking occupancy proxy, not physical occupancy. Multiplying a gain in that ratio directly by revenue per completed stay night would mix incompatible units.

Scenario: incremental booking records = 164,296 × uplift / 100. Incremental realized revenue = incremental records × INR 12,679.98. A 10 percentage-point gain implies approximately 16,430 additional booking records and INR 20.83 crore in incremental realized revenue over a comparable May–July period, assuming unchanged capacity, booking mix, cancellation behavior, prices and realization per booking. This is sensitivity analysis, not a forecast, profit estimate or measured impact.

[Reproduction script](../analysis/decision_lab.py) · [Original notebook](../AtliQ_Hospitality_Analysis.ipynb.ipynb). Inputs were independently aggregated from the full CSVs; the Python reproduction script has not been executed in a Python runtime during this update.
