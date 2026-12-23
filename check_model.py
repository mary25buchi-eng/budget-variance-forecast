"""Rebuild the variance and forecast from the CSV and compare them with the workbook.

Needs openpyxl. Reads the values Excel last saved, so save the workbook first.
"""
import csv
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).parent
wb = load_workbook(HERE / "budget_variance_forecast.xlsx", data_only=True)
inputs, variance, forecast = wb["Inputs"], wb["Variance"], wb["Forecast"]
closed = inputs["B4"].value
adjustment = {inputs[f"A{r}"].value: inputs[f"B{r}"].value for r in range(10, 18)}

budget, actual = defaultdict(dict), defaultdict(dict)
with open(HERE / "data" / "budget_actuals.csv", newline="") as f:
    for row in csv.DictReader(f):
        month = int(row["month"][-2:])
        budget[row["line"]][month] = float(row["budget"])
        if row["actual"]:
            actual[row["line"]][month] = float(row["actual"])

failed = 0
for r in range(5, 13):
    line = variance[f"A{r}"].value
    ytd_budget = sum(v for m, v in budget[line].items() if m <= closed)
    ytd_actual = sum(v for m, v in actual[line].items() if m <= closed)
    remaining = sum(v for m, v in budget[line].items() if m > closed)
    full_year = ytd_actual + remaining * ytd_actual / ytd_budget * (1 + adjustment[line])
    ok = (abs(variance[f"E{r}"].value - (ytd_actual - ytd_budget)) < 0.01
          and abs(forecast[f"O{r}"].value - full_year) < 0.01)
    failed += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {line}: variance {ytd_actual - ytd_budget:,.0f}, full year {full_year:,.0f}")

print(f"\n{8 - failed} of 8 lines agree with the workbook")
raise SystemExit(1 if failed else 0)
