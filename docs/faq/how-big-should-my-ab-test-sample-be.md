# How big should my A/B test sample be?

It depends on your baseline conversion rate and the smallest lift you care about. Compute it instead of guessing:

```bash
python3 skills/pm-calc/pm_calc.py ab-size --baseline 10% --mde 5%
```

```text
Baseline 10.00% -> target 15.00% (alpha 0.05, power 0.8)
Per arm: 686
Total (2 arms): 1,372
```

- `--mde` is an absolute lift in percentage points. Add `--relative` to mean "10% better than baseline".
- Defaults: two-sided alpha 0.05 and power 0.8. Change them with `--alpha` and `--power`.
- `--arms 3` sizes a test with two variants and a control.

The script uses the standard two-proportion normal approximation without continuity correction. Small lifts on low baselines need large samples: if the test would take more than about eight weeks at your traffic, the `experiment-design` skill tells you it is underpowered and suggests alternatives.
