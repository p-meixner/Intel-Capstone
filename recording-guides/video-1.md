# Video 1 · How I built the capstone with AI

Target 3–4 minutes. Maximum 6:00. Keep your face visible. This is a recording guide.

## 0:00 · Face on camera, then show the repository

“I used OpenAI Codex to help scope the project, implement the web app, and draft documentation. I also used Codex for a recorded committee challenge after the Purdue API route was unavailable in the session. I own the analysis and the decision. This is education, not investment advice.

“I wanted to see whether an Intel trade could satisfy both the company-level analysis and the portfolio’s rules. I reused my Project 1 Intel valuation and the Meridian mandate checks from the course labs. I connected them through a proposal to move one percentage point from diversified equity into direct Intel exposure.”

## 0:50 · Show the input packet and raw reply

“The code computes the three scenarios and mandate checks. The AI gets a small evidence packet with the dated price, base valuation, downside funding gap, and proposed weight. I asked it to identify an unresolved assumption and give the committee a check it could assign. The reply suggested investigating whether committed financing could be drawn before cash breaches the floor.”

## 1:40 · Show the validation record and guard

“The guard checks that the output has the required fields, that the evidence IDs match the chosen topic, and that the model has avoided numeric claims in free text. That is a structure check. When I looked at the evidence, the gap did not establish that any such financing was available. The response became a diligence assignment. Verify facilities and covenants, model timing and financing cost, then separately rerun the valuation test. Even if the cash problem were resolved, the price screen would still need to pass.”

## 2:40 · Show the prediction commit and result commit

“I wrote my changed-input prediction with AI off and committed it before the run. Raising the cash floor increased the downside gap and left the action at zero direct exposure. The direction matched my prediction. The cash path did change in some years because the model sold investments earlier. That is the detail I added to the validation record after seeing the result.”
