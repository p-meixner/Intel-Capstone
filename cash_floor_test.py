"""Reproduce the locked Intel cash-floor sensitivity."""

import json

import app
import intel_model


def main():
    inputs = intel_model.load_inputs()
    original_floor = inputs["minimum_cash"]
    if original_floor != 5000:
        raise ValueError("The locked test requires the original USD 5 billion cash floor.")
    baseline = app.assess(inputs)
    changed_floor = 6000
    changed = app.assess({**inputs, "minimum_cash": changed_floor})
    result = {
        "input": "minimum_cash",
        "unit": "USD millions",
        "baseline_value": original_floor,
        "changed_value": changed_floor,
        "baseline": baseline,
        "changed": changed,
    }
    output = app.ROOT / "output" / "cash-floor-test.json"
    output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    assert changed["as_of"] == baseline["as_of"]
    assert changed["mandate_checks"] == baseline["mandate_checks"]
    print(output)


if __name__ == "__main__":
    main()
