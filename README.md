# Intel committee decision

OpenAI Codex assisted with scoping, code, and drafting. The student owns the final analysis and decision. Education, not investment advice.

Run from this directory with Python 3.12 or newer. No third-party packages are required for the baseline.

```text
python app.py
```

Open <http://127.0.0.1:8000>. Select the baseline or locked cash-floor sensitivity and click **Run scenario** to recalculate the decision. Expand the downside cash forecast and portfolio mandate sections to inspect the evidence. Stop the app with Ctrl+C. Run `python app.py --export` to regenerate the [visible report](output/index.html) and [baseline data](output/baseline.json) without starting a server.

The app replays the September 1, 2026 decision. It uses the saved Project 1 Intel model and inputs and the Labs 13–14 Meridian mandate code. The copy of the mandate accepts a proposal-specific holdings list. The hypothetical proposal moves one percentage point from diversified equity into Intel. The proposed portfolio holds a 14% eligible reserve against the course mandate's 3% minimum. The issuer cap applies to direct exposure.

The prototype requires the saved close to be at or below base scenario intrinsic value, the downside cash forecast to meet its cash floor, and the proposed portfolio to pass the mandate. These are draft screening rules. A favorable screen advances the proposal for committee review. The system-use recommendation is to revise before relying on this prototype.

See the [design](design.md) for the intended user, data exchange, and validation scope.

See the [decision memo](docs/decision-memo.md) and the [validation record](docs/validation-and-ai-use.md) for the committee recommendation and the AI review protocol.

The baseline displays the captured manual AI review and its follow-up. To request a current review, set `GENAI_API_KEY` securely in your environment and run `python app.py --purdue-model gpt-oss:120b`, substituting a model available to your account. See [.env.example](.env.example) for the optional variable. The recorded output is structurally validated before display. The analyst must verify the meaning and evidence before acting on it.
