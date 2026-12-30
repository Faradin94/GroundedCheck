<div align="center">
  <h1>GroundedCheck</h1>
  <p><strong>Verify AI answers. Trace evidence. Make informed review decisions.</strong></p>
  <img src="docs/banner.svg" alt="GroundedCheck | Claim-level AI answer verification" width="100%">
  <p><a href="docs/GroundedCheck-Manager.pptx"><strong>Manager presentation</strong></a> · <a href="#quick-start">Run the checker</a> · <a href="docs/results.md">Test report</a> · <a href="docs/architecture.md">Architecture</a> · <a href="mailto:fardinawati82@gmail.com?subject=GroundedCheck%20premium%20demo"><strong>Request premium access</strong></a></p>
</div>

## The problem

AI assistants can produce fluent answers that contain incorrect policy details, fabricated fees or unsupported promises. GroundedCheck is a claim-level review tool designed to help teams identify these issues before sending an answer to a customer. It compares each statement against the reference supplied by the reviewer.

![Actual premium desktop interface](docs/light.jpg)

### What it does

- Accept a reference document excerpt and AI-generated answer.
- Separate the answer into short claims.
- Provide a verdict, explanation and matching evidence for each claim.
- Distinguish supported, contradicted and unsupported statements.
- Calculate the share of claims supported by the reference.
- Let a human reviewer decide what to keep, correct or investigate.

## See it in action

**Reference**  
Customers may return items within 30 days. Refunds are processed within 5 business days. The exchange window is 14 days.

| AI answer | Verdict | Evidence / action |
|---|---|---|
| Items can be returned within 30 days. | 🟢 Supported | Returns within 30 days |
| Refunds are issued within 5 business days. | 🟢 Supported | Refunds within 5 business days |
| The exchange window is 30 days. | 🔴 Contradicted | The exchange window is 14 days |
| Return shipping is free. | 🟠 Unsupported | The reference does not establish the fee |

**Result — 50% grounded (2/4 claims supported).** Unsupported does not mean a claim is false in the real world. It means support could not be established from this reference.

## Quick start

This repository contains a standalone, executable Python baseline, examples, tests and documentation. It requires Python 3.10+ and no external packages, API key or model download.

```bash
git clone https://github.com/Faradin94/GroundedCheck.git
cd GroundedCheck
python groundedcheck.py
python -m unittest -v
```

Check your own inputs from a terminal.

```bash
python groundedcheck.py --reference "Revenue was ₹50 crore." --answer "Revenue was ₹100 crore." --json
```

For text files use `--reference-file policy.txt --answer-file answer.txt --json`. On Windows, use `py -3` if the `python` command is unavailable.

## Architecture and engineering decisions

```mermaid
flowchart LR
    R[Reference] --> N[Split and normalize]
    A[AI answer] --> N
    N --> M[Compare each claim with individual passages]
    M --> V[Verdict and evidence]
    V --> S[Summary and review]
```

The public baseline uses deterministic rules, ordered token comparison, decimal normalization and narrow checks for numeric differences and explicit negation. It retains original evidence and avoids combining unrelated passages. The premium edition extends the rules and provides a responsive review interface with a local Python HTTP service.

| Technology | Use |
|---|---|
| Python standard library | Claim extraction, comparison, CLI, validation and JSON reports |
| Regular expressions, Unicode and Decimal | Text processing and numerical comparisons |
| unittest | Reproducible functional and regression tests |
| HTML, CSS, JavaScript (premium) | Responsive interface, evidence selection, theme and reports |
| Python HTTP service (premium) | Local analysis requests and response handling |
| Git and GitHub | Source review, project documentation and version history |
| Codex | AI-assisted implementation, debugging and test generation |

The checker does not run a trained language model. This makes observed decisions reproducible and easy to inspect, with a trade-off in semantic coverage. [Read the architecture and limitations](docs/architecture.md).

## Public assignment vs. GroundedCheck Premium

The public assignment is a self-contained, runnable baseline for technical evaluation. GroundedCheck Premium extends the claim-verification approach with additional grounding rules and an interactive review experience.

| Component | Public assignment | Premium application |
|---|---|---|
| Interface | Python CLI | Responsive, iOS-inspired web interface |
| Backend | Python | Local Python HTTP service in the portable edition |
| Engine | Deterministic baseline | Extended deterministic grounding rules |
| Output | Text or JSON | Visual results, evidence inspection and report exports |
| Technologies | Python standard library | HTML, CSS, JavaScript and Python |
| Evidence review | Original source excerpts | Interactive source selection and verdict filtering |
| User experience | Terminal-based workflow | Desktop, tablet and mobile layouts with light and dark modes |
| Automated testing | 18/18 passing tests | 63/63 passing tests in the portable edition |
| Availability | Public GitHub repository | Private premium source and restricted hosted demo |

The premium implementation also completed 100 successful local HTTP requests and achieved 28/30 correct classifications (93.33%) on a small internal synthetic evaluation. See the [test report](docs/results.md) for scope, failure cases and limitations.

**[Request a live premium walkthrough or source access](mailto:fardinawati82@gmail.com?subject=GroundedCheck%20premium%20demo)** — contact Fardin Awati to discuss the full application, access or integration opportunities.

## Premium product gallery

Actual screenshots from the running premium application. The mobile and tablet views were captured at simulated browser viewport sizes.

### Desktop · dark mode and evidence review

![Premium desktop dark mode](docs/dark.jpg)

### Mobile · custom input and claim evidence

<div align="center">
  <img src="docs/phone-entry.jpg" alt="Mobile custom input at 390 pixels" width="38%">
  <img src="docs/phone-source.jpg" alt="Mobile contradiction and reference evidence" width="38%">
</div>

### Tablet · analysis and report export

<div align="center">
  <img src="docs/tablet-review.jpg" alt="Tablet analysis and results" width="48%">
  <img src="docs/tablet-export.jpg" alt="Tablet report export dialog" width="48%">
</div>

## Testing and evaluation

| Scope | Observed result |
|---|---|
| Public Python baseline | **18/18 automated tests passed** |
| Private portable premium release | **63/63 automated tests passed** |
| Premium local HTTP smoke test | **100/100 requests succeeded** |
| Premium labelled synthetic evaluation | **28/30 correct (93.33% accuracy)** |
| Premium responsive layout check | **7 browser viewport sizes** |

The public suite is runnable directly from this repository. The premium results come from the separate private portable implementation. Its 30-case synthetic evaluation was authored within the project and is too small to establish production accuracy. Two cases were missed and no contradicted or unsupported labels were incorrectly approved on that particular set. [Full test evidence, confusion matrix, failure cases and limitations](docs/results.md).

## Industry applications

| Team | Example application |
|---|---|
| Customer service | Check AI responses against approved return, exchange and refund policies |
| HR and internal knowledge | Review chatbot answers on employee policy |
| SaaS and IT support | Verify stated service commitments and product details |
| AI quality and RAG teams | Evaluate whether generated claims have support in retrieved text |
| Compliance review | Flag potentially unsupported statements for qualified human review |

These are proposed uses for a pilot. No production customer deployment or measured business savings are claimed.

## Next steps

- Expand the evaluation with independent human labels and holdout data.
- Compare a semantic matcher with the rule-based baseline.
- Track false approvals, missed paraphrases, latency and reviewer effort.
- Pilot the review step on de-identified customer support drafts.

## Presentation and access

[Download the 10-slide manager presentation (PowerPoint)](docs/GroundedCheck-Manager.pptx) — business problem, actual UI, technical design, evaluation and pilot plan.

The [hosted premium demo](https://groundedcheck-fardin.fardin-awati-5331.chatgpt.site) is restricted to authorized access. Contact **Fardin Awati** for a guided live walkthrough, access or integration discussion.

**[Request premium demo or source access](mailto:fardinawati82@gmail.com?subject=GroundedCheck%20premium%20demo)**

The premium interface, extended engine and deployment files remain private and are not included in this repository. The public baseline is intentionally a smaller independent implementation for review and experimentation. Public GitHub content can be viewed, cloned or downloaded. Copyright © 2026 Fardin Awati. No open-source license is granted by this repository.

Development disclosure — Codex assisted implementation, UI development, documentation and testing. The project demonstrates a working approach to claim-level verification, evidence attribution, test design and limitations.
