#!/usr/bin/env python3
"""Product math for AI agents: RICE, ICE, WSJF, A/B sample size and SaaS unit economics."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist
from typing import Any

FRACTION_FIELDS = {"confidence", "baseline", "mde", "margin", "churn", "alpha", "power"}

MODELS: dict[str, dict[str, Any]] = {
    "rice": {
        "fields": ["reach", "impact", "confidence", "effort"],
        "positive": ["effort"],
        "label": "RICE",
    },
    "ice": {
        "fields": ["impact", "confidence", "ease"],
        "positive": [],
        "label": "ICE",
    },
    "wsjf": {
        "fields": ["cost_of_delay", "job_size"],
        "positive": ["job_size"],
        "label": "WSJF",
    },
}


class CalcError(ValueError):
    """Raised with every problem found, one per line."""

    def __init__(self, problems: list[str]) -> None:
        self.problems = problems
        super().__init__("\n".join(problems))


def parse_number(raw: Any, field: str, fraction: bool | None = None) -> float:
    """Parse a strict number; '5%' becomes 0.05. Fraction fields must end up between 0 and 1."""
    if fraction is None:
        fraction = field in FRACTION_FIELDS
    if isinstance(raw, bool):
        raise ValueError(f"{field}: expected a number, got {raw!r}")
    if isinstance(raw, (int, float)):
        value = float(raw)
    else:
        text = str(raw).strip().replace(",", "").replace("_", "")
        if not text:
            raise ValueError(f"{field}: value is empty")
        percent = text.endswith("%")
        if percent:
            text = text[:-1].strip()
        try:
            value = float(text)
        except ValueError:
            raise ValueError(f"{field}: {raw!r} is not a number") from None
        if percent:
            value /= 100
    if not math.isfinite(value):
        raise ValueError(f"{field}: {raw!r} is not a finite number")
    if value < 0:
        raise ValueError(f"{field}: {raw!r} must not be negative")
    if fraction and value > 1:
        raise ValueError(f"{field}: {raw!r} is above 1; write it as a percent (80%) or a decimal (0.8)")
    return value


def load_rows(path: str) -> list[dict[str, Any]]:
    """Read a CSV or JSON (list of objects) backlog file."""
    file = Path(path)
    if not file.exists():
        raise CalcError([f"file not found: {path}"])
    text = file.read_text(encoding="utf-8-sig")
    if file.suffix.lower() == ".json":
        data = json.loads(text)
        if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
            raise CalcError([f"{path}: JSON must be a list of objects"])
        return data
    return [dict(r) for r in csv.DictReader(text.splitlines())]


def score_rows(model: str, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Score and rank rows; raises CalcError listing every missing or bad field in every row."""
    spec = MODELS[model]
    problems: list[str] = []
    scored: list[dict[str, Any]] = []
    if not rows:
        raise CalcError(["no rows to score"])
    for index, row in enumerate(rows, start=1):
        label = f"row {index}" + (f" (id={row['id']})" if row.get("id") not in (None, "") else "")
        missing = [f for f in ["id", "title", *spec["fields"]] if row.get(f) in (None, "")]
        if missing:
            problems.append(f"{label}: missing {', '.join(missing)}")
            continue
        values: dict[str, float] = {}
        for field in spec["fields"]:
            try:
                values[field] = parse_number(row[field], field)
            except ValueError as err:
                problems.append(f"{label}: {err}")
        for field in spec["positive"]:
            if values.get(field) == 0:
                problems.append(f"{label}: {field} must be greater than 0")
        if len(values) != len(spec["fields"]) or any(values.get(f) == 0 for f in spec["positive"]):
            continue
        scored.append({"id": str(row["id"]), "title": str(row["title"]), **values, "score": _score(model, values)})
    if problems:
        raise CalcError(problems)
    ranked = sorted(scored, key=lambda r: -r["score"])
    for rank, row in enumerate(ranked, start=1):
        row["rank"] = rank
    return ranked


def _score(model: str, v: dict[str, float]) -> float:
    if model == "rice":
        return round(v["reach"] * v["impact"] * v["confidence"] / v["effort"], 4)
    if model == "ice":
        return round(v["impact"] * v["confidence"] * v["ease"], 4)
    return round(v["cost_of_delay"] / v["job_size"], 4)


def _fmt(value: Any) -> str:
    if isinstance(value, float):
        return f"{value:,.2f}".rstrip("0").rstrip(".") if value != int(value) else f"{int(value):,}"
    return str(value).replace("|", "\\|")


def ranked_table(model: str, ranked: list[dict[str, Any]]) -> str:
    """Render ranked rows as a Markdown table."""
    fields = MODELS[model]["fields"]
    header = ["Rank", "ID", "Title", *[f.replace("_", " ").title() for f in fields], MODELS[model]["label"]]
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]
    for row in ranked:
        cells = [row["rank"], row["id"], row["title"], *[row[f] for f in fields], row["score"]]
        lines.append("| " + " | ".join(_fmt(c) for c in cells) + " |")
    return "\n".join(lines)


def ab_size(baseline: float, mde: float, alpha: float = 0.05, power: float = 0.8,
            relative: bool = False, arms: int = 2) -> dict[str, Any]:
    """Per-arm sample size for a two-sided two-proportion z-test (normal approximation)."""
    problems = []
    if not 0 < baseline < 1:
        problems.append("baseline: must be between 0 and 1 (exclusive)")
    if mde <= 0:
        problems.append("mde: must be greater than 0")
    if not 0 < alpha < 1:
        problems.append("alpha: must be between 0 and 1 (exclusive)")
    if not 0 < power < 1:
        problems.append("power: must be between 0 and 1 (exclusive)")
    if arms < 2:
        problems.append("arms: must be at least 2")
    if problems:
        raise CalcError(problems)
    target = baseline * (1 + mde) if relative else baseline + mde
    if target >= 1:
        raise CalcError([f"baseline + lift = {target:.4f}, which is not a valid rate below 1"])
    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_beta = NormalDist().inv_cdf(power)
    pooled = (baseline + target) / 2
    numerator = (z_alpha * math.sqrt(2 * pooled * (1 - pooled))
                 + z_beta * math.sqrt(baseline * (1 - baseline) + target * (1 - target))) ** 2
    per_arm = math.ceil(numerator / (target - baseline) ** 2)
    return {"baseline": baseline, "target": round(target, 6), "alpha": alpha, "power": power,
            "arms": arms, "per_arm": per_arm, "total": per_arm * arms}


def saas(arpa: float | None, margin: float | None, churn: float | None, cac: float | None) -> dict[str, Any]:
    """LTV, LTV:CAC and CAC payback; LTV is refused when monthly churn is unknown or zero."""
    result: dict[str, Any] = {"arpa": arpa, "margin": margin, "churn": churn, "cac": cac,
                              "ltv": None, "ltv_cac": None, "payback_months": None, "notes": []}
    missing = [n for n, v in (("arpa", arpa), ("margin", margin)) if v is None]
    if missing:
        raise CalcError([f"missing {', '.join(missing)}: needed for every SaaS metric"])
    assert arpa is not None and margin is not None
    monthly_profit = arpa * margin
    if churn is None or churn == 0:
        result["notes"].append("LTV refused: monthly churn is unknown or zero. Measure churn first; "
                               "do not substitute the contract term.")
    else:
        result["ltv"] = round(monthly_profit / churn, 2)
    if cac is None:
        result["notes"].append("LTV:CAC and payback skipped: CAC not given.")
    elif cac == 0:
        result["notes"].append("LTV:CAC and payback skipped: CAC is 0.")
    else:
        if result["ltv"] is not None:
            result["ltv_cac"] = round(result["ltv"] / cac, 2)
        if monthly_profit == 0:
            result["notes"].append("Payback refused: ARPA x margin is 0.")
        else:
            result["payback_months"] = round(cac / monthly_profit, 2)
    return result


def _optional(raw: str | None, field: str) -> float | None:
    return None if raw is None else parse_number(raw, field)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pm_calc.py", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in MODELS:
        p = sub.add_parser(name, help=f"rank a backlog CSV/JSON by {MODELS[name]['label']}")
        p.add_argument("file")
        p.add_argument("--json", action="store_true")
    ab = sub.add_parser("ab-size", help="sample size per arm for a conversion A/B test")
    ab.add_argument("--baseline", required=True, help="current conversion rate, e.g. 5%% or 0.05")
    ab.add_argument("--mde", required=True, help="smallest lift worth detecting, absolute unless --relative")
    ab.add_argument("--relative", action="store_true", help="treat --mde as a relative lift (10%% of baseline)")
    ab.add_argument("--alpha", default="0.05")
    ab.add_argument("--power", default="0.8")
    ab.add_argument("--arms", type=int, default=2)
    ab.add_argument("--json", action="store_true")
    s = sub.add_parser("saas", help="LTV, LTV:CAC and CAC payback from monthly numbers")
    s.add_argument("--arpa", required=True, help="average monthly revenue per account")
    s.add_argument("--margin", required=True, help="gross margin, e.g. 80%% or 0.8")
    s.add_argument("--churn", help="monthly logo churn, e.g. 2%%; leave out if not measured")
    s.add_argument("--cac", help="customer acquisition cost per account")
    s.add_argument("--json", action="store_true")
    return parser


def run(argv: list[str]) -> tuple[int, str]:
    """Run the CLI and return (exit code, output text)."""
    args = build_parser().parse_args(argv)
    try:
        if args.command in MODELS:
            ranked = score_rows(args.command, load_rows(args.file))
            return 0, json.dumps(ranked, indent=2) if args.json else ranked_table(args.command, ranked)
        if args.command == "ab-size":
            problems = []
            values: dict[str, float] = {}
            for field in ("baseline", "alpha", "power"):
                try:
                    values[field] = parse_number(getattr(args, field), field)
                except ValueError as err:
                    problems.append(str(err))
            try:
                values["mde"] = parse_number(args.mde, "mde", fraction=not args.relative)
            except ValueError as err:
                problems.append(str(err))
            if problems:
                raise CalcError(problems)
            res = ab_size(values["baseline"], values["mde"], values["alpha"], values["power"],
                          args.relative, args.arms)
            if args.json:
                return 0, json.dumps(res, indent=2)
            return 0, (f"Baseline {res['baseline']:.2%} -> target {res['target']:.2%} "
                       f"(alpha {res['alpha']}, power {res['power']})\n"
                       f"Per arm: {res['per_arm']:,}\nTotal ({res['arms']} arms): {res['total']:,}")
        problems = []
        parsed: dict[str, float | None] = {}
        for field in ("arpa", "margin", "churn", "cac"):
            try:
                parsed[field] = _optional(getattr(args, field), field)
            except ValueError as err:
                problems.append(str(err))
        if problems:
            raise CalcError(problems)
        res = saas(parsed["arpa"], parsed["margin"], parsed["churn"], parsed["cac"])
        if args.json:
            return 0, json.dumps(res, indent=2)
        lines = ["| Metric | Value |", "|---|---|"]
        for key, label in (("ltv", "LTV"), ("ltv_cac", "LTV:CAC"), ("payback_months", "CAC payback (months)")):
            lines.append(f"| {label} | {'refused' if res[key] is None else _fmt(float(res[key]))} |")
        return 0, "\n".join(lines + [""] + [f"- {n}" for n in res["notes"]]).rstrip()
    except CalcError as err:
        return 2, "error:\n" + "\n".join(f"- {p}" for p in err.problems)


def main() -> None:
    code, text = run(sys.argv[1:])
    print(text, file=sys.stderr if code else sys.stdout)
    sys.exit(code)


if __name__ == "__main__":
    main()
