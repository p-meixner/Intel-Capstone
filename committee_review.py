"""Prepare and validate the manual generative-AI committee challenge."""

import argparse
import json
import os
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
REVIEW_ITEMS = {
    "valuation": ("saved_close", "base_value"),
    "funding": ("downside_funding_gap",),
    "mandate": ("proposed_weight", "mandate_checks"),
}


def evidence(result):
    return {
        "security": result["security"],
        "as_of": result["as_of"],
        "saved_close": {"amount": result["close_usd_per_share"], "unit": "USD/share"},
        "base_value": {"amount": result["cases"]["base"]["value_usd_per_share"], "unit": "USD/share"},
        "downside_funding_gap": {
            "amount": result["cases"]["low"]["funding_gap_usd_millions"],
            "unit": "USD millions",
        },
        "proposed_weight": {"amount": result["candidate_direct_weight_pct"], "unit": "percent"},
        "mandate_checks": result["mandate_checks"],
    }


def prompt(packet):
    return (
        "Act as a skeptical reviewer for a hypothetical investment committee. "
        "Using only the dated evidence below, identify the single most important "
        "unresolved assumption that could reverse the screening result. Explain "
        "how it affects the committee's decision and propose a specific check "
        "the committee can ask an analyst to perform. Do not provide a trade, "
        "price target, forecast, or new factual claim. Return one JSON object "
        "with exactly four keys: focus, evidence_ids, concern, next_check. "
        "Choose focus from valuation, funding, or mandate. Use exactly the "
        "corresponding evidence identifiers: valuation uses saved_close and "
        "base_value; funding uses downside_funding_gap; mandate uses "
        "proposed_weight and mandate_checks. Supply plain text in concern and "
        "next_check without numeric figures.\n\n"
        + json.dumps(packet, indent=2)
    )


def validate_review(review):
    if not isinstance(review, dict) or set(review) != {"focus", "evidence_ids", "concern", "next_check"}:
        raise ValueError("Review must contain exactly focus, evidence_ids, concern, and next_check.")
    focus = review["focus"]
    if not isinstance(focus, str) or focus not in REVIEW_ITEMS:
        raise ValueError("Invalid focus. Choose valuation, funding, or mandate.")
    identifiers = review["evidence_ids"]
    if (
        not isinstance(identifiers, list)
        or any(not isinstance(item, str) for item in identifiers)
        or sorted(identifiers) != sorted(REVIEW_ITEMS[focus])
    ):
        raise ValueError("Evidence identifiers must match the selected focus.")
    for field in ("concern", "next_check"):
        value = review[field]
        if not isinstance(value, str) or not value.strip() or len(value) > 700:
            raise ValueError(f"{field} must contain 1 to 700 characters.")
        if any(character.isnumeric() for character in value):
            raise ValueError(f"{field} contains a numeric claim. Use the supplied evidence fields for figures.")
    return review


def request_review(exact_prompt, model):
    key = os.environ.get("GENAI_API_KEY")
    if not key:
        raise ValueError("Purdue API unavailable in this session: GENAI_API_KEY is not set.")
    body = {
        "model": model,
        "messages": [{"role": "user", "content": exact_prompt}],
        "stream": False,
    }
    request = Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=60) as response:
            payload = json.load(response)
        return payload["choices"][0]["message"]["content"]
    except (URLError, TimeoutError, KeyError, IndexError, TypeError, ValueError) as error:
        raise ValueError(f"Purdue API review failed ({type(error).__name__}).") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", type=Path, help="Validate the pasted model JSON.")
    args = parser.parse_args()
    if args.review:
        try:
            validate_review(json.loads(args.review.read_text(encoding="utf-8-sig")))
        except ValueError as error:
            parser.exit(1, f"Review rejected: {error}\n")
        print("Structure and citations passed. Human review of the meaning is still required.")
    else:
        baseline = json.loads((ROOT / "output" / "baseline.json").read_text(encoding="utf-8"))
        print(prompt(evidence(baseline)))


if __name__ == "__main__":
    main()
