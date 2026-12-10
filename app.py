"""Replay a dated Intel decision and display the two investment gates."""

import argparse
from functools import partial
import html
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import math
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import committee_review
import intel_model
import mandate


ROOT = Path(__file__).resolve().parent
AS_OF = "2026-09-01"


def assess(inputs):
    if inputs["valuation_date"] != AS_OF:
        raise ValueError("Intel valuation and proposal must use the September 1, 2026 snapshot.")
    price = inputs["price"]
    if not math.isfinite(price) or price <= 0:
        raise ValueError("The INTC close must be positive and finite in USD per share.")

    cases = {}
    for name in ("low", "base", "high"):
        case = intel_model.evaluate(inputs, name)
        value = case["valuation"]["per_share"]
        gap = case["max_funding_gap"]
        if value is None or not math.isfinite(value) or not math.isfinite(gap):
            raise ValueError(f"The Intel {name} scenario did not produce a usable valuation and funding gap.")
        peak = max(case["statements"], key=lambda row: row["funding_gap"])
        cases[name] = {
            "value_usd_per_share": value,
            "funding_gap_usd_millions": gap,
            "peak_forecast_period": peak["period"],
            "forecast_cash": [
                {"period": row["period"], "cash_usd_millions": row["cash"],
                 "funding_gap_usd_millions": row["funding_gap"]}
                for row in case["statements"]
            ],
        }

    # A hypothetical one-point swap out of diversified equity preserves reserves.
    weights = [2, 2, 10, 59, 26, 0, 0, 0, 1]
    holdings = [
        *mandate.HOLDINGS,
        {"name": "Intel common stock", "issuer": "Intel", "days": 1, "reserve": False},
    ]
    checks = mandate.check_candidate(weights, holdings)
    valuation_pass = price <= cases["base"]["value_usd_per_share"]
    funding_pass = cases["low"]["funding_gap_usd_millions"] < 1e-6
    mandate_pass = all(passed for _, _, passed in checks)
    eligible = valuation_pass and funding_pass and mandate_pass
    return {
        "security": "NASDAQ: INTC common stock",
        "as_of": AS_OF,
        "close_usd_per_share": price,
        "cash_floor_usd_millions": inputs["minimum_cash"],
        "cases": cases,
        "valuation_pass": valuation_pass,
        "downside_funding_pass": funding_pass,
        "mandate_pass": mandate_pass,
        "mandate_checks": checks,
        "candidate_direct_weight_pct": weights[-1],
        "decision_direct_weight_pct": weights[-1] if eligible else 0,
        "investment_action": "Advance 1% proposal for review" if eligible else "Defer initiation",
        "system_action": "Revise before decision use",
    }


def write_output(result):
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    data = json.dumps(result, indent=2, allow_nan=False)
    (output / "baseline.json").write_text(data + "\n", encoding="utf-8")
    (output / "index.html").write_text(render(result), encoding="utf-8")


def render(result, live=False):
    rows = []
    for name, case in result["cases"].items():
        rows.append(
            f"<tr><th scope='row'>{name.title()}</th>"
            f"<td>${case['value_usd_per_share']:,.2f}</td>"
            f"<td>${case['funding_gap_usd_millions']:,.2f} million</td></tr>"
        )
    gates = [
        ("Price at or below base valuation", result["valuation_pass"]),
        ("Downside cash floor maintained", result["downside_funding_pass"]),
        ("Portfolio mandate", result["mandate_pass"]),
    ]
    gate_items = "".join(f"<li>{label} — {'Pass' if passed else 'Fail'}</li>" for label, passed in gates)
    mandate_items = "".join(
        f"<li>{html.escape(label)} — {value:.2f}% ({'Pass' if passed else 'Fail'})</li>"
        for label, value, passed in result["mandate_checks"]
    )
    review = result.get("ai_review")
    if review:
        review_html = (
            f"<p>{html.escape(review['concern'])}</p>"
            f"<p><strong>Analyst follow-up.</strong> {html.escape(review['next_check'])}</p>"
            f"<p>Evidence fields: {html.escape(', '.join(review['evidence_ids']))}.</p>"
        )
    else:
        review_html = "<p>The captured AI challenge applies to the baseline evidence packet.</p>"
    floor = result["cash_floor_usd_millions"]
    if live:
        controls = f"""
<form method="get" action="/">
<label for="case">Cash-floor scenario</label>
<select id="case" name="case">
<option value="baseline" {'selected' if floor == 5000 else ''}>Baseline · $5 billion</option>
<option value="locked" {'selected' if floor == 6000 else ''}>Locked sensitivity · $6 billion</option>
</select>
<button type="submit">Run scenario</button>
</form>
<p aria-live="polite">Calculated on request with a ${floor:,.0f} million cash floor.</p>
"""
    else:
        controls = f"<p>Saved baseline with a ${floor:,.0f} million cash floor.</p>"
    downside_rows = []
    for row in result["cases"]["low"]["forecast_cash"]:
        downside_rows.append(
            f"<tr><th scope='row'>{html.escape(row['period'])}</th>"
            f"<td>{row['cash_usd_millions']:,.2f}</td>"
            f"<td>{row['funding_gap_usd_millions']:,.2f}</td></tr>"
        )
    page = f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Intel committee decision</title>
<style>
body {{ font: 1rem/1.6 system-ui, sans-serif; max-width: 54rem; margin: 3rem auto; padding: 0 1.25rem; color: #17243a; }}
table {{ border-collapse: collapse; width: 100%; }}
td, th {{ text-align: left; border-bottom: 1px solid #ccd6e3; padding: .55rem; }}
form {{ background: #eaf1fa; padding: 1rem; border-radius: .5rem; }}
select, button {{ font: inherit; padding: .35rem; margin: .15rem; }}
summary {{ cursor: pointer; }}
</style>
<main>
<h1>Intel committee decision</h1>
<p>{result['security']} · Historical replay as of {result['as_of']} · 12–24 month monitoring horizon</p>
{controls}
<p><strong>{result['investment_action']}.</strong> Direct weight {result['decision_direct_weight_pct']}%.
Proposed direct weight {result['candidate_direct_weight_pct']}%.</p>
<p><strong>System decision.</strong> {result['system_action']}.</p>
<h2>Valuation and funding</h2>
<p>Saved close ${result['close_usd_per_share']:,.2f} per share.</p>
<table><thead><tr><th scope="col">Scenario</th><th scope="col">Value per share</th><th scope="col">Maximum funding gap</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<details><summary>Inspect downside cash forecast</summary>
<table><thead><tr><th scope="col">Period</th><th scope="col">Cash (USD millions)</th>
<th scope="col">Funding gap (USD millions)</th></tr></thead>
<tbody>{''.join(downside_rows)}</tbody></table>
</details>
<h2>Decision gates</h2><ul>{gate_items}</ul>
<details><summary>Portfolio mandate checks</summary><ul>{mandate_items}</ul></details>
<h2>AI committee challenge</h2>{review_html}
<p><a href="baseline.json">Download baseline results</a> · <a href="cash-floor-test.json">Download locked comparison</a></p>
</main></html>
"""
    return page


class DecisionHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, review, **kwargs):
        self.review = review
        super().__init__(*args, directory=ROOT / "output", **kwargs)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/":
            return super().do_GET()
        cases = parse_qs(url.query, keep_blank_values=True).get("case", ["baseline"])
        if cases not in (["baseline"], ["locked"]):
            self.send_error(400, "Choose baseline or locked.")
            return
        try:
            inputs = intel_model.load_inputs()
            if cases == ["locked"]:
                inputs["minimum_cash"] = 6000
            result = assess(inputs)
            if cases == ["baseline"] and self.review:
                result["ai_review"] = self.review
            body = render(result, live=True).encode("utf-8")
        except (OSError, KeyError, ValueError):
            self.send_error(500, "The saved Intel case could not be evaluated.")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true", help="Write the dated baseline without serving it.")
    parser.add_argument("--port", type=int, default=8000)
    review_source = parser.add_mutually_exclusive_group()
    review_source.add_argument("--purdue-model", help="Request a live challenge from the named Purdue model.")
    review_source.add_argument("--review-file", type=Path, help="Load a manually captured review.")
    args = parser.parse_args()
    result = assess(intel_model.load_inputs())
    try:
        if args.purdue_model:
            exact_prompt = committee_review.prompt(committee_review.evidence(result))
            raw = committee_review.request_review(exact_prompt, args.purdue_model)
            evidence_dir = ROOT / "evidence"
            evidence_dir.mkdir(exist_ok=True)
            (evidence_dir / "live-prompt.txt").write_text(exact_prompt, encoding="utf-8")
            (evidence_dir / "live-response.txt").write_text(raw, encoding="utf-8")
            result["ai_review"] = committee_review.validate_review(json.loads(raw))
        else:
            review_file = args.review_file or ROOT / "evidence" / "manual-response.json"
            raw = review_file.read_text(encoding="utf-8-sig")
            result["ai_review"] = committee_review.validate_review(json.loads(raw))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Review unavailable: {error}\n")
    write_output(result)
    if not args.export:
        handler = partial(DecisionHandler, review=result.get("ai_review"))
        with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
            print(f"Open http://127.0.0.1:{args.port}", flush=True)
            server.serve_forever()


if __name__ == "__main__":
    main()
