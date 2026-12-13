# How do I compute LTV when churn is unknown?

You do not. LTV = ARPA x gross margin / monthly churn, and with no measured churn the result is a guess dressed up as a number. Using the contract length instead (for example, "12-month contracts, so lifetime is 12 months") assumes every customer renews exactly once and never churns early, which overstates LTV.

The calculator refuses:

```bash
python3 skills/pm-calc/pm_calc.py saas --arpa 100 --margin 80% --cac 1200
```

```text
| Metric | Value |
|---|---|
| LTV | refused |
| LTV:CAC | refused |
| CAC payback (months) | 15 |

- LTV refused: monthly churn is unknown or zero. Measure churn first; do not substitute the contract term.
```

What you can use meanwhile:

- CAC payback = CAC / (ARPA x margin). It needs no churn and answers "how long until a customer pays back what we spent?".
- Early retention curves from the first cohorts, tracked monthly, until churn stabilises.

Once you have a measured monthly churn rate, pass it with `--churn 2.5%`.
