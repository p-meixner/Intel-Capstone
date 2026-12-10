# Validation and AI use

The baseline is a historical replay with a September 1, 2026 decision date. The
Project 1 inputs include USD millions for the corporate forecast, USD per share
for the saved close and intrinsic value, and decimal rates. The portfolio uses
percentage weights and synthetic policy assumptions from the Meridian lab.
The [Project 1 evidence ledger](../evidence/project1-evidence-ledger.md) maps
historical facts and the saved close to original source locations. The
[assumption record](../evidence/project1-assumption-challenges.md) distinguishes
judgment inputs from observations. The app uses the saved inputs without
refreshing later market or financial data.

## Baseline evidence

| Claim | Source and transformation | Result | Decision use |
| --- | --- | --- | --- |
| Intel close exceeds base intrinsic value | Project 1 saved close compared with FCFF equity value divided by diluted shares | USD 88.97 versus USD 4.49 per share | The valuation screen fails |
| Downside financing needs exceed the modeled cash cushion | Maximum shortfall below the USD 5 billion cash floor across the downside forecast | USD 5,206.70 million | The funding screen fails |
| The candidate passes the modeled portfolio constraints | Shift one percentage point of diversified equity to direct INTC; apply Meridian checks | 14% reserve, 100% five-day liquidity, 1% largest direct issuer | The portfolio screen passes |

The USD 0.00 low-case value is the model's equity-value floor. It does not
establish that all future equity outcomes are worthless. The dated screening
values do not support a present-day trade. The mandate check omits indirect
issuer exposure and relies on the classroom liquidity assumptions.

## Checks run

| Check | Expected | Observed |
| --- | --- | --- |
| Known answer for reserve minimum | Four USD 0.75 million distributions divided by USD 100 million gives 3% | Passed |
| Cross-component contradiction | A mandate-compliant 1% proposal stays at 0% when valuation and funding fail | Passed |
| Handoff failure fixture | A September 2 valuation date must be refused against the September 1 proposal before evaluating scenarios | Passed |
| AI guard fixtures | Accept valid structure, reject a mismatched evidence ID and a numeric assertion in free text | Passed |
| Local HTTP smoke check | App returns HTTP 200 and renders the deferral action | Passed |

The date check is a refusal fixture.

## README cold run

On December 10, 2026, Codex copied the source and evidence into a fresh Windows
temporary directory using Python 3.12.14 and excluded all prebuilt outputs.
The README command `python app.py` served the page at
`http://127.0.0.1:8000/` with HTTP 200. The deferral and captured AI follow-up
were visible. Running `python cash_floor_test.py` also succeeded. Both JSON
outputs matched the frozen copies byte for byte. Elapsed time was 0.52 seconds
for startup, HTTP verification and sensitivity reproduction in this run. The
clean-copy run encountered no setup failure. A separate human reviewer and
second machine have yet to confirm the README.

## Three priority failure modes

| Failure | Why it matters | Decisive check and response |
| --- | --- | --- |
| Stale or mismatched valuation and close | Could change whether price is supported | Corporate analyst reconciles date and price basis before rerunning both screens. Block decision output on a mismatched date. |
| Incomplete financing assumptions | Could reverse the funding screen and change the equity bridge | Corporate analyst verifies facilities and terms, then models draws and costs. Keep system approval on hold until reviewed. |
| Indirect exposure or unrealistic liquidity | Could overturn portfolio admissibility | Risk owner verifies underlying holdings, aggregation and stress liquidity. Keep the proposed weight at zero until the policy screen is supportable. |

## AI use and challenge protocol

OpenAI Codex assisted with scope, implementation, and drafting. The student
reviews the analysis and owns the final decision. Record the exposed model and
interaction date for each material use as the submission is finalized.

The AI review must surface a decision-sensitive assumption and propose an
evidence check. The accepted check belongs in the committee packet and must be
resolved or carried forward as an explicit condition of system use.

1. Generate the exact prompt from the baseline with
   `python committee_review.py`. Save the prompt and unedited model output
   with the tool, exposed model, and interaction date.
2. Save the raw JSON reply and run
   `python committee_review.py --review path/to/reply.json`. Preserve a rejected
   reply and its error if the guard rejects it.
3. Check whether the cited items support the concern, whether its proposed
   check is actionable, and whether it introduces an unsupported factual claim.
   Record the student's challenge, correction, or rejection and why it affects
   the committee decision. Passing the structural guard does not verify the
   review's reasoning.

### Executed manual review

On December 10, 2026, `python app.py --export --purdue-model gpt-oss:120b`
stopped before network transmission because this session did not have a Purdue
API credential. The Purdue account and key requirements are documented by
[RCAC](https://docs.rcac.purdue.edu/services/genai/api/). The manual fallback used
OpenAI Codex in this workspace session. The exact underlying model revision
was not exposed. See the [exact prompt](../evidence/manual-prompt.txt) and
[raw generated reply](../evidence/manual-response.json).

**Guard result and effective challenge.** The raw output passed the structure
and evidence-ID checks. The cited evidence establishes a modeled gap. It says
nothing about unused committed credit. The possible liquidity remedy is
therefore accepted only as a diligence question. Before treating it as a funding
improvement, verify the size, timing, conditions, covenants and ability to draw.
Recalculate financing costs and the claims bridge, then retest the valuation
gate separately. Closing the funding gap alone leaves the valuation screen
failed. System approval remains `Revise`; the follow-up is an explicit
condition in the committee memo. The student should confirm this disposition
before recording Video 1.

## Locked Changed-Input Record

### Locked Changed-Input Prediction

Date and time: December 10, 2026, 6:26 PM

Input change: Raise Intel’s minimum cash floor from $5 billion to $6 billion. Keep all other model inputs, the proposed 1% Intel position, and the portfolio rules the same.

1. I predict Intel’s downside funding gap will increase because Intel is now required to keep more cash on hand while its projected cash remains the same.

2. I predict Intel will fail the downside funding check because it already failed with a $5 billion cash floor, and increasing it to $6 billion makes the requirement even harder to meet.

3. I predict the proposed 1% Intel position will pass the portfolio mandate checks because changing Intel’s minimum cash floor does not change the portfolio’s proposed holdings or its rules.

4. I predict the app will defer the purchase and keep Intel at 0% because even though the proposed 1% position still passes the portfolio mandate checks, Intel fails the downside funding check. Increasing the cash floor only makes the original funding issue worse.

### Observed result

The prediction was [committed to GitHub before the changed run](https://github.com/p-meixner/Intel-Capstone/commit/f1c732c8839e3180f5fc9c1b8b16b2d9fe5f836b).
Reproduce from the repository root with `python cash_floor_test.py`.
The script compares two runs of the same dated inputs and replaces only
`minimum_cash` from USD 5,000 million to USD 6,000 million. See the
[executed comparison](../output/cash-floor-test.json).

| Measure | Baseline | Changed | Compared with prediction |
| --- | --- | --- | --- |
| Peak downside funding gap | USD 5,206.70 million | USD 6,206.70 million | Increased as predicted |
| Downside funding check | Fail | Fail | Matched |
| Mandate check for the proposed 1% weight | Pass | Pass | Matched |
| Investment action and direct weight | Defer, 0% | Defer, 0% | Matched |
| Base intrinsic value | USD 4.49/share | USD 4.30/share | Additional observed effect |

The direction and decision matched. The predicted explanation assumed projected
cash would stay the same. The model actually sells available short-term
investments to meet the higher floor, changing projected downside cash in
FY2027–FY2029. By FY2031 both cases reach the same projected cash balance of
negative USD 206.70 million. That is a modeled financing shortfall, with the
higher floor increasing the peak gap by USD 1,000 million. The higher floor also
reduces excess cash counted in the equity bridge by USD 1,000 million, lowering
base and high intrinsic value by about USD 0.19 per share. The valuation check
continues to fail and the portfolio inputs remain the same.
