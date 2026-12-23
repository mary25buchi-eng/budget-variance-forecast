# Budget Variance and Forecast Model

An Excel model that compares budget with actuals, flags what needs attention and forecasts the full year.

## What the sample shows

With nine months closed, operating profit is $65,100 (8.3%) below budget, and the forecast points to a full-year shortfall of about $83,800.

- Subscription revenue is $62,200 behind, only 3.1% of its budget but the largest dollar gap.
- Contractors are $36,000 (18.2%) over budget.
- Services revenue is $50,700 ahead, which hides part of the problem.

Subscription revenue does not trigger the review flag, because a line must pass both the dollar and the percentage threshold. That is a limit of using fixed thresholds: a small percentage on a large line still matters.

## How it works

| Sheet | Purpose |
|---|---|
| Inputs | Closed month, review thresholds and forecast adjustments |
| Budget, Actuals | Monthly figures by line |
| Variance | Year-to-date variance, effect on profit and review flag |
| Forecast | Full-year outlook against budget, with a chart |

Closed months use actuals. Each remaining month is budget x year-to-date performance x (1 + adjustment). Change the blue cells on Inputs and everything recalculates.

## Check it

`check_model.py` rebuilds each line from `data/budget_actuals.csv` and compares it with the workbook.

```
pip install openpyxl
python check_model.py
```

## Limits

The forecast assumes that performance so far continues, so it will miss sudden changes unless they are entered as adjustments.

## About this project

This is a portfolio sample, not client or employer work. The company and all figures are invented. Prepared with AI assistance.

## Author

Mary Odere, CFA charterholder, ACCA member, MBA
