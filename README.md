# MEDDPICC Deal Coach

A small command-line tool that coaches a B2B deal the way a sales leader would: you give it your deal notes, a Claude agent assesses them against **MEDDPICC**, shows the gaps and suggests the next questions to ask the customer.

> Built by a B2B enterprise sales leader to make deal reviews faster, more honest and repeatable.

## What it does

- **Input:** deal notes as a text or Markdown file
- **Assessment** of the eight MEDDPICC elements – Metrics, Economic Buyer, Decision Criteria, Decision Process, Paper Process, Identify Pain, Champion, Competition – each scored **0** (missing), **1** (partial) or **2** (evidenced)
- **Per element:** evidence from the notes, the gap, and the next question for the customer
- **Overall:** score 0–16, deal risk (high / medium / low) and the three most important next steps
- **Output:** Markdown scorecard in the terminal and as a file; optional JSON for CRM import

Design choices:

- **Evidence over opinion.** Only what the customer said, wrote or did counts as evidenced; the seller's assumptions score 0 or 1.
- **Deterministic risk.** The model scores the elements; the total and the risk rating are calculated in code, so the same scores always give the same risk.
- **Structured output.** The agent must answer through a tool with a fixed JSON schema, which the code validates.
- **Notes are data.** The notes are passed to the model as data inside tags; instructions inside them are ignored.

## Example output

For [`examples/deal_b.md`](examples/deal_b.md) (a fictional late-stage deal):

```markdown
# MEDDPICC Scorecard: Halvorsen Medical – Demand forecasting

**Score:** 12 / 16 · **Deal risk:** medium

| Element | Score | Evidence | Gap |
|---|---|---|---|
| Metrics | 2 (evidenced) | COO quantified 4.2M EUR excess stock per year and confirmed by email a 20% reduction within 12 months. | Value of avoided stock-outs is not quantified. |
| Economic Buyer | 2 (evidenced) | COO owns the budget, met twice, joined the solution workshop. | CFO signature required above 500k EUR; CFO not met. |
| Decision Criteria | 2 (evidenced) | Forecast accuracy, time to value, ERP integration, manufacturing references. | Weighting of the criteria is unknown. |
| Decision Process | 1 (partial) | Steering committee recommendation in 4 weeks, then COO decision. | Members and dates not confirmed. |
| Paper Process | 0 (missing) | – | Procurement, legal and security not started. |
| Identify Pain | 2 (evidenced) | Excess stock and stock-outs; board will cut the working-capital budget. | – |
| Champion | 2 (evidenced) | Head of Supply Chain Planning arranged the COO meeting and presented our approach internally. | – |
| Competition | 1 (partial) | Global consultancy and a software vendor shortlisted. | Position against the software vendor unknown. |

## Top 3 next steps

1. Ask the champion to introduce procurement and legal this week and agree the paper process with dates.
2. Prepare a one-page CFO brief with the value case and request a short CFO meeting through the COO.
3. Clarify the data residency questions with Enterprise Architecture before the steering committee.
```

The full scorecard also lists the next question for every element that is not yet evidenced.

## Installation

Requires Python 3.10+ and an [Anthropic API key](https://console.anthropic.com/).

```bash
git clone https://github.com/MartinZ42/meddpicc-deal-coach.git
cd meddpicc-deal-coach
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # then add your ANTHROPIC_API_KEY
```

## Usage

```bash
python deal_coach.py examples/deal_a.md              # early-stage deal with many gaps
python deal_coach.py examples/deal_b.md --json       # also write JSON for CRM import
python deal_coach.py my_notes.md --language German   # scorecard text in another language
python deal_coach.py --from-json output/deal_b-scorecard.json   # re-render without an API call
```

Scorecards are written to `output/` (ignored by Git).

Options: `--model` (default `claude-sonnet-5-5`, or set `DEAL_COACH_MODEL`), `--out` (output folder), `--language`, `--json`, `--from-json`.

## How the scoring works

The assessment rules live in [`prompts/meddpicc.md`](prompts/meddpicc.md) – adapt them to your own sales methodology.

| Risk | Rule |
|---|---|
| high | total ≤ 7, or Economic Buyer, Identify Pain or Champion missing (0) |
| medium | total ≤ 12, or one of these three only partial (1) |
| low | otherwise |

## Tests

```bash
python -m unittest discover tests
```

The tests run offline against a stored model response; no API key needed.

## Privacy

Deal notes may contain personal and confidential data. Use the tool only with data you are allowed to process with the Anthropic API, and follow your company's rules for AI tools. The example deals in this repository are entirely fictional.

## License

MIT – see [LICENSE](LICENSE).
