# Intel direct-equity capstone design

The intended user is a hypothetical investment committee evaluating whether to initiate a direct INTC common-stock position. Start with zero direct exposure and use a 12–24 month monitoring horizon. The working case replays the September 1, 2026 decision with the saved Project 1 snapshot. Any later assessment needs refreshed evidence and a new as-of date.

## Reuse and decision flow

1. Reuse Project 1's Intel model, dated inputs, and evidence. Carry the issuer, security, date, price basis, USD per-share valuation, and financing status into the investment decision.
2. Adapt the Weeks 13–14 Meridian mandate checks for weights, liquidity, reserve, and issuer concentration. Use a hypothetical candidate funded from an identified sleeve and document any assumptions added for this demonstration.
3. Evaluate investment eligibility with two gates. The valuation and funding policy determines whether a candidate advances. The mandate determines whether the proposed weight is admissible. If either gate fails, keep direct exposure at zero and record the reason. Explain any valuation margin, funding tolerance, or sizing constraint before relying on it.

## Validation priorities

- Check issuer, security, date, price basis, and units at the handoff. The app should block a recommendation on a mismatch or missing material input and name the field that failed.
- Verify a known answer for the mandate and show that a candidate can pass one gate and fail the other. Show both gate results so the reviewer can see which evidence controls the action.
- Specify the changed input and units before the student writes the AI-off prediction. Preserve the student's own prediction and expected decision effect in a GitHub commit before execution.
- Use the required generative AI call to challenge the investment thesis against a bounded evidence packet. Require evidence references for material claims and guard unsupported output. Record an actual violation or substantive challenge and its disposition before relying on the AI review in the committee packet.

The committee packet will give the investment action and a separate approve, revise, defer, or reject judgment for system use. The memo, validation record, launch-post draft, and video scripts will use the same verified output.
