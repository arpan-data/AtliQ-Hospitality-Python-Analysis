"""Reproduce the portfolio decision-lab inputs from the original CSV files.
Run from repository root: python analysis/decision_lab.py
"""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1] / "datasets"
book = pd.read_csv(root / "fact_bookings.csv")
cap = pd.read_csv(root / "fact_aggregated_bookings.csv")
date = pd.read_csv(root / "dim_date.csv")
date["date"] = pd.to_datetime(date["date"], format="%d-%b-%y")
date["day_type"] = date["day_type"].replace("weekeday", "weekday")
book["check_in_date"] = pd.to_datetime(book["check_in_date"], format="mixed", dayfirst=True)
book["checkout_date"] = pd.to_datetime(book["checkout_date"], format="mixed", dayfirst=True)
cap["check_in_date"] = pd.to_datetime(cap["check_in_date"], format="%d-%b-%y")
keys = ["property_id", "check_in_date", "room_category"]
cap = cap.loc[(cap.capacity > 0) & (cap.successful_bookings <= cap.capacity)].merge(
    date[["date", "day_type"]], left_on="check_in_date", right_on="date", validate="many_to_one"
)
weekday = cap.loc[cap.day_type.eq("weekday")]
matched = book.merge(weekday[keys], on=keys, validate="many_to_one")
assert len(matched) == weekday.successful_bookings.sum()
assert matched.booking_id.is_unique
stays = matched.loc[matched.booking_status.eq("Checked Out")].copy()
stays["stay_nights"] = (stays.checkout_date - stays.check_in_date).dt.days
assert stays.stay_nights.gt(0).all()
capacity = weekday.capacity.sum()
rate = matched.revenue_realized.mean()
print("Weekday capacity:", capacity)
print("Matched booking records:", len(matched))
print("Matched realized revenue:", matched.revenue_realized.sum())
print("Revenue per booking:", rate)
print("Checked-out bookings:", len(stays))
print("Checked-out stay nights:", stays.stay_nights.sum())
print("Checked-out realized revenue:", stays.revenue_realized.sum())
print("Revenue per checked-out stay night:", stays.revenue_realized.sum() / stays.stay_nights.sum())
print("10 pp scenario, INR crore:", capacity * 0.10 * rate / 1e7)
