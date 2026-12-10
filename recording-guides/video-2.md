# Video 2 · Technical overview and validation

Target 4–5 minutes. Maximum 10:00. Keep your face visible. This is a recording guide.

## 0:00 · Show the README and run the app

“I used OpenAI Codex to help build the app and document the tests, and I used it in the captured committee challenge. I own the analysis and decision. This is education, not investment advice. The baseline runs with Python 3.12 and the standard library. From the repository root, I run python app.py and open the local address from the README.”

## 0:40 · Show inputs.json, intel_model.py, and mandate.py

“The dated Project 1 inputs feed the low, base, and high cash-flow forecasts. The reused model discounts free cash flow, bridges enterprise value to common equity, and divides by diluted shares. The app compares that per-share value with the saved close. It checks the downside peak cash shortfall separately. For the mandate, I start with the course’s hypothetical portfolio and move one percentage point from diversified equity to Intel.”

## 1:45 · Expand the mandate checks

“I compare the close of eighty-eight dollars and ninety-seven cents with a base valuation of four dollars and forty-nine cents. The downside funding gap is about five point two one billion dollars. Both corporate screens fail. The proposal passes the portfolio checks. The app therefore keeps direct exposure at zero. The date mismatch test is separate. A September second valuation date is refused before the scenario logic runs.”

## 2:45 · Show the prediction, then run the locked sensitivity and expand the downside cash forecast

“I locked the prediction on GitHub before changing the cash floor from five to six billion dollars. The peak downside funding gap rose by one billion dollars, to about six point two one billion dollars. The portfolio mandate and action held. Some earlier cash balances increased because the model sells available short-term investments to meet the floor. The higher floor also reduced excess cash in the equity bridge, lowering the base valuation to about four dollars and thirty cents per share.”

## 4:00 · Return to the baseline and show the AI challenge

“The app can request a Purdue review or replay the captured manual output. Either route goes through the same structure and citation guard. The committee still needs to verify any proposed financing and rerun both gates. The output is a historical replay. The system recommendation is to revise before decision use.”
