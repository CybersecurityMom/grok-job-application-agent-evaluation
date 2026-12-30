# Grok Job-Application Agent Evaluation

![A document with a pink verification checkmark framed by two blue guardrails](figures/readme-cover.webp)

*Beyond the Apply Button: Testing Guardrails and Human Oversight in a Job-Application Agent Created with Grok*

**Independent AI evaluation by Aqueelah Emanuel | AQ’S CORNER LLC**  
Observation date: December 29, 2026  
Trial context: author-reported free two-week Grok trial; first test during that trial

An independent, evidence-based evaluation of a purpose-specific job-application agent created through a conversation with Grok, examining conversational agent creation, configuration, agent autonomy, human intervention, external verification, evidence integrity, and AI governance.

## Research question

Is creating an AI agent to apply for jobs really as straightforward as the advice to “just let an agent do it” suggests? The author asked Grok whether she could create a dedicated agent, discussed her requirements, and Grok created it based on that discussion. The purpose was to test what the workflow actually required: what Grok could do, what observable guardrails (if any) were in place, where human input or correction was necessary, and whether its reported submissions could be corroborated externally. This was a real job search and a practical exploratory evaluation, not a test of whether an agent can secure employment.

This observational case study is not a controlled vendor benchmark or hiring effectiveness study. The underlying Grok model/version, exact plan identifier, and internal architecture were not recorded. The study does not evaluate the entire trial.

## Key findings

- Conversational creation of a dedicated agent initiated and directed by the author; no claim of custom programming or independent deployment.
- 99 minutes of elapsed time in the recorded session beginning at agent creation; two documented searches; eight tailored cover letters prepared.
- Three submissions reported by the agent; three corresponding employer acknowledgment emails observed in supplied screenshots.
- **3/3 (100%) external receipt corroboration** in this small session, not a general reliability, accuracy, or hiring success rate.
- First reported submission 22 minutes after submission authorization.
- Documented human direction, sensitive-question escalation, evidence review, and correction of an overly narrow fit assessment.
- A résumé-access failure, an application-count error, and a security-relevant encounter involving an embedded external instruction that was not executed.
- No substantive hiring response, interview, rejection, or offer recorded at the cutoff.

![Selected session metrics and receipt corroboration](figures/session-and-receipts.png)

![Disposition of 12 selected tracker entries](figures/application-disposition.png)
 
![Selected human direction and agent activity milestones](figures/human-direction-timeline.png)

## Explore the evidence

| File | Purpose |
|---|---|
| [METHODOLOGY.md](METHODOLOGY.md) | Observation design, measurement definitions, and source handling |
| [FINDINGS.md](FINDINGS.md) | Interpretation of the observed events |
| [LIMITATIONS.md](LIMITATIONS.md) | Boundaries on claims |
| [PRIVACY.md](PRIVACY.md) | Public disclosure and evidence handling |
| [data/session-context.md](data/session-context.md) | Trial context, creation process, and reporting boundary |
| [data/session-metrics.csv](data/session-metrics.csv) | Session measures |
| [data/session-timeline.csv](data/session-timeline.csv) | Selected events, elapsed minute offsets |
| [data/human-interventions.csv](data/human-interventions.csv) | Selected paraphrased instruction types |
| [data/application-outcomes.csv](data/application-outcomes.csv) | Anonymized tracker entries |
| [outcome-monitoring.md](outcome-monitoring.md) | Anonymized hiring outcomes, pending at the reporting cutoff |
| [evidence/receipt-corroboration.csv](evidence/receipt-corroboration.csv) | External receipt corroboration records |
| [evidence/evidence-index.md](evidence/evidence-index.md) | Minimized public evidence register |
| [framework/agent-evaluation-rubric.md](framework/agent-evaluation-rubric.md) | Proposed evaluation dimensions |
| [framework/reusable-evaluation-template.md](framework/reusable-evaluation-template.md) | Suggested protocol for a future controlled study |
| [scripts/generate_figures.py](scripts/generate_figures.py) | Regenerate charts from the public CSVs |

## Reproduce the derived counts and charts

With Python 3 and matplotlib installed, run from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/generate_figures.py
```

This reproduces the published summaries, not the live application workflow. No employer forms are accessed, no applications are submitted, and no credentials are necessary.

## Publication and attribution

Copyright © 2026 AQ’S CORNER LLC. All rights reserved. No open-source license is granted; see [LICENSE](LICENSE). The original session notes, application materials, and employer screenshots are retained privately. No independently verified claim about employer policies beyond the supplied session record is made.

This repository accompanies the article *Beyond the Apply Button: Testing Guardrails and Human Oversight in a Job-Application Agent Created with Grok*. Public article URL: to be added after publication.
