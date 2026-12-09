# MEDDPICC Deal Coach

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg) ![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)

**Turn your deal notes into a sales leader's deal review in under a minute.** A Claude agent assesses the notes against MEDDPICC, shows what is evidenced and what is missing, and suggests the next questions to ask the customer.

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

<img src="docs/images/meddpicc_deal_coach.jpg" alt="MEDDPICC Deal Coach: deal notes in, coaching out" width="200">
<br>

<a href="/examples/Scorecard-Deal-B.html">
<img src="/docs/images/Scorecard-Deal-B.jpg" alt="Sample Scorecard Deal B" style="width:150px;height:50px;">
</a>



## Why

It is evident that deal reviews frequently rely on intuitive judgement. For instance, a cordial contact is designated a "champion," while a desired budget is labelled as "approved." MEDDPICC resolves this issue, provided it is applied with consistent rigour. This tool is designed to accomplish precisely that objective; it meticulously calculates the customer's verbal utterances, written statements, and behavioural data, subsequently transforming every lacuna into a definitive subsequent inquiry.

## Quick start

```bash
git clone https://github.com/MartinZ42/meddpicc-deal-coach.git && cd meddpicc-deal-coach
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
cp .env.example .env            # add your ANTHROPIC_API_KEY
python deal_coach.py examples/deal_b.md
```

## Example

**Input** – an excerpt from [`examples/deal_b.md`](examples/deal_b.md), a fictional late-stage deal:

```markdown
- Champion: Sara Lind, Head of Supply Chain Planning. She set up the meeting with the COO,
  shared the internal business-case template and presented our approach in their steering committee.
- Procurement: we have not talked to procurement yet. Legal review of our contract template
  not started. Security questionnaire expected, not received.
```

**Output** – real result of `python deal_coach.py examples/deal_b.md` (2026-11-29):

> **Score:** 12 / 16 · **Deal risk:** medium
>
> The deal is well qualified on the front end. The COO is the economic buyer and has confirmed a quantified pain and goal in writing. Sara Lind is a proven champion. The biggest risks are the untouched paper process (procurement, legal and security, with an open data residency issue), the CFO sign-off above 500k EUR, and the unknown position against the software vendor. Together these threaten the target signature at the end of next quarter.

| Element | Score | Evidence (shortened) |
|---|---|---|
| Metrics | 2 (evidenced) | 4.2M EUR excess stock per year; 20% reduction goal confirmed in writing |
| Economic Buyer | 2 (evidenced) | COO owns the budget, met twice, joined the workshop |
| Decision Criteria | 2 (evidenced) | Forecast accuracy, time to value, ERP integration, manufacturing references |
| Decision Process | 1 (partial) | Steering committee in 4 weeks, then COO; CFO signs above 500k EUR |
| Paper Process | 0 (missing) | Procurement, legal and security not started |
| Identify Pain | 2 (evidenced) | Excess stock and stock-outs; board will cut working-capital budget |
| Champion | 2 (evidenced) | Set up the COO meeting, shared the business-case template, presented internally |
| Competition | 1 (partial) | Global consultancy and software vendor shortlisted; vendor position unknown |

**Top 3 next steps**

1. With Sara Lind and COO Tomas Rieger, confirm that the CFO must sign, and get an introduction to the CFO. Agree what the CFO needs to see, using the 840k EUR business case built on Sara's template.
2. Start the paper process now. With Sara, get an introduction to procurement and legal. Send the contract template and ask for the security questionnaire. Also set up a session with the Head of Enterprise Architecture to settle the data residency questions.
3. With Sara, get feedback on the software vendor and learn how the steering committee will weigh the criteria. Prepare a differentiation message on accuracy, time to value, ERP integration and manufacturing references before the recommendation in 4 weeks.

<details>
<summary><b>Full scorecard with gaps and next questions</b></summary>

# MEDDPICC Scorecard: Halvorsen Medical – Demand forecasting

**Score:** 12 / 16 · **Deal risk:** medium · **Date:** 2026-11-29 · **Source:** `examples/deal_b.md`

The deal is well qualified on the front end. The COO is the economic buyer and has confirmed a quantified pain and goal in writing. Sara Lind is a proven champion. The biggest risks are the untouched paper process (procurement, legal and security, with an open data residency issue), the CFO sign-off above 500k EUR, and the unknown position against the software vendor. Together these threaten the target signature at the end of next quarter.

| Element | Score | Evidence | Gap |
|---|---|---|---|
| Metrics | 2 (evidenced) | COO Tomas Rieger cited 4.2M EUR excess stock per year and confirmed in writing (email after workshop) a goal of 20% reduction within 12 months, roughly 840k EUR per year. | Stock-out impact is not quantified. The 840k EUR figure is the seller's calculation, and it is not clear whether the CFO accepts it as a baseline. |
| Economic Buyer | 2 (evidenced) | COO Tomas Rieger owns the budget. The seller has met him twice and he joined the solution workshop. His view is known: he set the 20% goal in writing. | The CFO signs above 500k EUR, and this deal is 640k EUR. The CFO is not engaged, and the notes do not say whether the COO's decision is enough. The COO's view of the proposal and price is not documented. |
| Decision Criteria | 2 (evidenced) | Criteria from the RFP and the COO: forecast accuracy, time to value, ERP integration, references in manufacturing. | Weighting and the informal criteria are unknown. Price and data residency are not listed as criteria, although IT has raised data residency. Thresholds for accuracy and time to value are not defined. |
| Decision Process | 1 (partial) | Steering committee recommendation in 4 weeks, then COO decision, with the CFO signing above 500k EUR. | No dates for the COO and CFO steps. Steering committee members and their stance are unknown. The notes do not show whether the customer described the process or whether it is the seller's understanding. Nothing shows how the timeline fits the target signature at the end of next quarter. |
| Paper Process | 0 (missing) | Procurement not yet contacted, legal review of the contract template not started, security questionnaire expected but not received. | No information on procurement steps, legal timeline or security review. The open data residency question from IT is a possible blocker. There is no time estimate against the target signature. |
| Identify Pain | 2 (evidenced) | The COO said forecast errors cause 4.2M EUR excess stock a year and regular stock-outs at two plants. If nothing changes, the board will cut next year's working-capital budget. | The cost of stock-outs and the operational effect on the plants are not detailed. The board consequence comes from the COO but is not quantified. |
| Champion | 2 (evidenced) | Sara Lind, Head of Supply Chain Planning, set up the COO meeting, shared the internal business-case template and presented the approach in the steering committee. These actions cost her effort and show influence. | Her influence over the steering committee vote and the CFO is not confirmed. There is no evidence she will help with procurement, legal or IT objections. Her view on the software vendor is unknown. |
| Competition | 1 (partial) | Two shortlisted competitors: a global consultancy (Sara says it is 'too expensive and too slow') and a software vendor with its own tool. Internal build was rejected because the data team is fully booked. | Nothing is known about the software vendor, which looks like the bigger threat. The consultancy view comes from the champion only, not the decision makers. Our position on price and differentiation is not documented. Doing nothing is covered by the board risk but is not assessed as an alternative. |

## Next questions for the customer

- **Decision Process:** Who sits on the steering committee, what will they discuss in four weeks, and what happens between their recommendation and the CFO's signature?
- **Paper Process:** Which procurement, legal and security steps do you need for a contract of this size, and how long did they take for your last comparable purchase?
- **Competition:** How do you see the software vendor's tool compared with our approach, and what would make you prefer one over the other?

## Top 3 next steps

1. With Sara Lind and COO Tomas Rieger, confirm that the CFO must sign, and get an introduction to the CFO. Agree what the CFO needs to see, using the 840k EUR business case built on Sara's template.
2. Start the paper process now. With Sara, get an introduction to procurement and legal. Send the contract template and ask for the security questionnaire. Also set up a session with the Head of Enterprise Architecture to settle the data residency questions.
3. With Sara, get feedback on the software vendor and learn how the steering committee will weigh the criteria. Prepare a differentiation message on accuracy, time to value, ERP integration and manufacturing references before the recommendation in 4 weeks.

_Scores: 0 = missing, 1 = partial, 2 = evidenced. Risk is calculated from the scores, not by the model._

</details>

Note the detail: the agent marks the 840k EUR figure as the *seller's* calculation and spots that a 640k EUR deal needs the CFO, who has not been met – exactly what a sales leader would ask in a deal review.

## What it assesses

| Element | Evidenced (2) when the notes show … |
|---|---|
| **M**etrics | a quantified business impact the customer confirmed |
| **E**conomic Buyer | the budget owner is known, met, and their view is known |
| **D**ecision Criteria | the criteria the customer will use to choose |
| **D**ecision Process | the steps, people and dates until the decision |
| **P**aper Process | procurement, legal, security and contract steps |
| **I**dentify Pain | a business problem in the customer's words, with its cost |
| **C**hampion | an influential insider who has already acted for the seller – a friendly contact is not enough |
| **C**ompetition | the alternatives, including in-house build and doing nothing |

Each element scores **0** (missing), **1** (partial) or **2** (evidenced). The total (0–16) and a deal risk are calculated in code:

| Risk | Rule |
|---|---|
| high | total ≤ 7, or Economic Buyer, Identify Pain or Champion missing (0) |
| medium | total ≤ 12, or one of these three only partial (1) |
| low | otherwise |

## How it works

1. **Read** the deal notes (`.md` or `.txt`).
2. **Assess:** a Claude agent applies the rules in [`prompts/meddpicc.md`](prompts/meddpicc.md) and is instructed to answer through a tool with a fixed JSON schema.
3. **Validate:** the code checks the answer, sums the score and calculates the risk.
4. **Output:** a Markdown scorecard in the terminal and in `output/`, optionally JSON for CRM import.
5. **Act:** the seller takes the next questions and steps into the next customer conversation.

Design choices:

- **Evidence over opinion.** Only what the customer said, wrote or did counts as evidenced.
- **Deterministic risk.** The same scores always give the same risk, independent of the model.
- **Validated output.** Answers that do not match the schema are rejected instead of silently accepted.
- **Notes are data.** The notes are passed inside tags; instructions inside them are ignored.
- **Adaptable rules.** The assessment rules are a Markdown file – adapt them to your own sales methodology without touching the code.

## Installation

Requires Python 3.10+ and an [Anthropic API key](https://console.anthropic.com/) with some credit. A run costs a few cents.

```bash
git clone https://github.com/MartinZ42/meddpicc-deal-coach.git
cd meddpicc-deal-coach
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # then add your ANTHROPIC_API_KEY
```

Never commit your `.env`; it is listed in `.gitignore`.

## Usage

```bash
python deal_coach.py examples/deal_a.md              # early-stage deal with many gaps
python deal_coach.py examples/deal_b.md --json       # also write JSON for CRM import
python deal_coach.py my_notes.md --language German   # scorecard text in another language
python deal_coach.py --from-json output/deal_b-scorecard.json   # re-render without an API call
```

| Option | Effect |
|---|---|
| `--json` | also write the scorecard as JSON |
| `--language` | language of the scorecard text (default: English) |
| `--model` | Claude model (default `claude-sonnet-5-5`, or set `DEAL_COACH_MODEL` in `.env`) |
| `--out` | output folder (default `output/`, ignored by Git) |
| `--from-json` | render a saved scorecard again, no API call |

## Tests

```bash
python -m unittest discover tests
```

The tests run offline against a stored model response; no API key needed.

## Limitations

- One notes file per run; no CRM or e-mail integration yet.
- The assessment is only as good as the notes. Missing notes mean low scores, not necessarily a weak deal.
- Results can vary slightly between runs, as with any language model. The risk rule itself is deterministic.
- The rules are written for B2B enterprise sales with long cycles and several decision makers.

## Roadmap

- Simple web interface (Streamlit) to paste notes and view the scorecard
- API endpoint (FastAPI) so tools like n8n or a CRM can request a scorecard
- Comparison of two scorecards over time to show deal progress
- Rule sets for other qualification methods

## Responsible use

- The scorecard is generated by an AI model. It supports, but does not replace, the seller's own judgement – check the results before acting on them.
- Deal notes often contain personal and confidential data. Use the tool only with data you are allowed to process with the Anthropic API, and follow your company's rules for AI tools.
- All companies, people and figures in this repository are fictional.

## Contributing

Issues and suggestions are welcome – for example ideas for better rules, new output formats or integrations. Please open an issue before larger changes, and never include real customer data in issues or examples.

## About the author

Built by a B2B enterprise sales leader who has spent the last five years building sales organisations for data, cloud and AI companies in DACH. His work encompasses full-cycle sales of software, IT consulting and implementation projects, with deal values ranging from €50K to over €2M. His sales cycles typically span two to ten months, involving numerous decision makers, RFPs and procurement processes. With 25 years of sales and leadership experience, as well as hands-on knowledge of agentic AI. The Deal Coach is part of his larger personal framework for AI-assisted sales work.

## License

MIT – see [LICENSE](LICENSE)...
