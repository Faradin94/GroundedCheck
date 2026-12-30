[![GroundedCheck — Check every claim against its source. Premium synthetic evaluation, 28 of 30 classifications correct.](overview-card.svg)](#testing-and-evaluation)

![Python](https://img.shields.io/badge/Python-244C78?style=flat&logo=python&logoColor=white) ![unittest](https://img.shields.io/badge/unittest-00796B?style=flat) ![JavaScript](https://img.shields.io/badge/JavaScript-725319?style=flat&logo=javascript&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-5C4BA4?style=flat&logo=css&logoColor=white) ![HTML](https://img.shields.io/badge/HTML-AE4326?style=flat&logo=html5&logoColor=white)

**A 30-day return policy does not promise 30 days for exchanges.** GroundedCheck helps reviewers spot that difference before an AI-generated reply reaches a customer. It checks each claim against the supplied reference, explains its verdict and shows the relevant passage when available.

[Try the example](#see-it-in-action) · [Run the CLI](#quick-start) · [Architecture](#architecture-and-engineering-decisions) · [Compare editions](#public-assignment-vs-groundedcheck-premium) · [Gallery](#premium-product-gallery) · [Test results](#testing-and-evaluation) · [Presentation](#presentation-and-access)

[![GroundedCheck Premium on desktop reviewing four policy claims with two supported, one contradicted and one unsupported](docs/light.jpg)](docs/light.jpg)

*Premium desktop review. The [public Python checker](groundedcheck.py) runs the same example in your terminal without an API key.*

## The problem

A support agent reviewing a fluent draft has to find every promise, locate its source and decide which details need correction. A single score can hide an expensive mistake.

### What it does

GroundedCheck separates the draft into short claims. For each claim, a reviewer can **keep** a supported statement, **correct** a direct conflict or **investigate** missing evidence. The reviewer decides what to send.

## See it in action

> Customers may return items within 30 days. Refunds are processed within 5 business days. The exchange window is 14 days.

| AI-generated claim | Verdict | Review decision |
|---|---|---|
| Items can be returned within 30 days. | 🟢 Supported | Keep the 30-day return window. |
| Refunds are issued within 5 business days. | 🟢 Supported | Keep the five-business-day processing time. |
| The exchange window is 30 days. | 🔴 Contradicted | Correct the exchange window to 14 days. |
| Return shipping is free. | 🟠 Unsupported | Check the shipping policy before promising a free return. |

**2 of 4 claims supported · 50% grounded.** The score weights all claims equally. An unsupported claim may be true elsewhere. Here, the checker lacks enough evidence to approve it.

**After review** · Correct the exchange window and remove the shipping promise. The remaining three claims now match the reference.

> Items can be returned within 30 days. The exchange window is 14 days. Refunds are issued within 5 business days.

## Quick start

Use Python 3.10 or later. The public checker runs locally with the standard library. No package installation, model download or account is required.

```bash
git clone https://github.com/Faradin94/GroundedCheck.git
cd GroundedCheck
python groundedcheck.py
python -m unittest -v
```

The first command inside the repository runs [five examples](examples.json), starting with the policy above. Try a changed amount with JSON output.

```bash
python groundedcheck.py --reference "Revenue was ₹50 crore." --answer "Revenue was ₹100 crore." --json
```

The verdict is `contradicted`. The reason reads “The answer gives 100 where the reference gives 50.” The evidence preserves the source wording and currency.

For your own UTF-8 files, run `python groundedcheck.py --reference-file policy.txt --answer-file answer.txt --json`. On Windows, try `py -3` if `python` is unavailable. Supply both inputs together. The CLI exits with status 2 for input errors and 0 for a completed check, even if a claim needs correction. Inspect `claims[].verdict` when integrating with another tool.

## Architecture and engineering decisions

```mermaid
flowchart TD
    R["Reference passages"] --> M["Compare ordered tokens"]
    A["Answer claims"] --> M
    M --> D{"Evidence for each claim"}
    D -->|Match only| S["Supported"]
    D -->|Direct conflict only| C["Contradicted"]
    D -->|Neither or both| U["Unsupported"]
    S --> O["Report reasons, evidence and supported share"]
    C --> O
    U --> O
```

The public engine uses deterministic rules. No trained model is involved. A reviewer can trace each verdict through [five Python functions](docs/architecture.md) and inspect the original wording.

| Engineering choice | What it prevents | Trade-off |
|---|---|---|
| Compare one passage at a time | Combining “shipping is free” with “pickup is available” to approve free pickup | Evidence spread across sentences can be missed. |
| Preserve token order | Treating “Alex pays Tara” and “Tara pays Alex” as equivalent | Unfamiliar paraphrases often need review. |
| Normalize decimals and retain currency symbols | Treating ₹2.50 and ₹2.5 as different amounts | The checker cannot convert currencies or units. |
| Limit conflicts to narrow number changes and explicit negation | Treating every change in a conditional or bounded statement as a contradiction | Implicit conflicts can pass through to manual review. |
| Defer when evidence both matches and conflicts | Silently choosing one of two inconsistent passages | A human must decide which version applies. |

**A reproducible failure case.** With “Plan 1 is free” as the reference, the baseline calls “Plan 2 is free” a contradiction. The changed number identifies a different plan. Both could be free. A useful next test would separate identifiers from amounts before comparing numbers.

### Technology choices

| Component | Technology | Why it fits |
|---|---|---|
| Public CLI | Python, `argparse`, JSON | Run examples interactively or consume individual claims in a script. |
| Matching | Regular expressions, Unicode normalization, `Decimal` | Keep amounts comparable and rules inspectable. Two explicit return-policy rewrites handle the example paraphrases. |
| Regression testing | `unittest` and subprocess checks | Exercise both comparison logic and terminal behavior. |
| Premium review | HTML, CSS, JavaScript and a local Python HTTP service | Highlight evidence using source positions, filter verdicts and export reports. |

Each claim is compared with each passage. This works best on short excerpts. A large document collection would need a retrieval stage and separate checks for missing evidence. [Explore the design and Python usage example](docs/architecture.md).

## Public assignment vs. GroundedCheck Premium

| Component | Public assignment | Premium application |
|---|---|---|
| Interface | Python CLI | Responsive web interface with light and dark themes |
| Backend | Local Python process | Local Python HTTP service in the portable edition |
| Engine | Deterministic baseline | Extended deterministic grounding rules |
| Output | Text or JSON | Visual results and downloadable reports |
| Technologies | Python standard library | HTML, CSS, JavaScript and Python |
| Evidence review | Original source excerpts | Interactive selection and verdict filtering |
| User experience | Terminal workflow | Desktop, tablet and mobile layouts |
| Automated testing | 18/18 public tests passed | 63/63 portable edition tests passed |
| Availability | Public code, examples and tests | Private premium source and restricted demonstration |

**Handling review data.** The public checker runs offline. Use fictional or de-identified inputs for demonstrations. Shell history can retain pasted arguments, and premium reports include the reference and draft. Check exported files before sharing them.

## Premium product gallery

These screenshots show the running premium application. Select any image to inspect the full capture. Phone and tablet layouts use simulated browser viewports.

### Desktop · dark mode and evidence review

[![Dark desktop view of the claim checker with evidence review](docs/dark.jpg)](docs/dark.jpg)

### Mobile · custom input and claim evidence

<p align="center">
  <a href="docs/phone-entry.jpg"><img src="docs/phone-entry.jpg" alt="Enter a reference and a draft at a 390-pixel phone width" width="38%"></a>
  <a href="docs/phone-source.jpg"><img src="docs/phone-source.jpg" alt="Inspect a contradiction and its source on a phone" width="38%"></a>
</p>

### Tablet · analysis and report export

<p align="center">
  <a href="docs/tablet-review.jpg"><img src="docs/tablet-review.jpg" alt="Review claim results in the tablet layout" width="48%"></a>
  <a href="docs/tablet-export.jpg"><img src="docs/tablet-export.jpg" alt="Choose a report export in the tablet layout" width="48%"></a>
</p>

## Testing and evaluation

| Check | Result | Scope |
|---|---|---|
| Public regression suite | **18 passed · 0 failed** | [Runnable tests](test_groundedcheck.py) including five examples with eight claims, edge cases, input validation and CLI output |
| Premium regression suite | **63 passed · 0 failed** | Private portable edition on Linux |
| Premium HTTP smoke test | **100 succeeded · 0 failed** | Sequential local requests on one machine |
| Premium classification exercise | **28 correct · 2 missed** | 30 synthetic claims, ten per class |
| Premium layout review | **7 viewport sizes** | Browser simulations from 320 × 568 to 1920 × 1080 |

The private evaluation matched **93.33%** of the project’s own labels. It missed an equivalent office-hours phrase and an implicit conflict between online-only and in-person-only workshops. Both went to review. None of the 20 contradicted or unsupported examples were approved in this small set.

The public tests reproduce the baseline only. The premium figures come from the [separate test report and confusion matrix](docs/results.md). The synthetic sample cannot establish production accuracy or service capacity.

## Industry applications

| Team | Example review |
|---|---|
| Customer service | Correct a return or exchange promise before sending a reply. |
| HR and internal knowledge | Check employee policy answers against a supplied handbook excerpt. |
| SaaS and IT support | Verify a support commitment against a service agreement. |
| AI quality and RAG teams | Inspect whether a generated claim has evidence in retrieved passages. |
| Compliance review | Route a potentially unsupported assertion to a qualified reviewer. |

These are proposed pilot uses. Reviewers still need to confirm that a source is authoritative, complete and current.

## Next steps

- Collect independent human labels and reserve unseen policy examples for evaluation.
- Compare semantic matching with the current rules on the same claims.
- Track false approvals, missed paraphrases, latency and reviewer effort on de-identified drafts.

## Presentation and access

[**Download the 10-slide manager presentation**](docs/GroundedCheck-Manager.pptx) · [**Request a premium walkthrough or source access**](mailto:fardinawati82@gmail.com?subject=GroundedCheck%20premium%20demo)

The presentation covers the business problem, interface, technical design, evaluation and pilot plan. The hosted demonstration requires authorization. Contact Fardin Awati to discuss access or integration.

The premium interface, extended engine and deployment files remain private. Public files can be viewed, cloned or downloaded. This repository grants no open-source license.

Codex assisted with implementation, interface design, debugging, testing and documentation.

---

[Fardin Awati](https://github.com/Faradin94) · Applied AI engineering · India · [LinkedIn](https://www.linkedin.com/in/mr-fardin-a-47b167175) · [Discuss GroundedCheck](mailto:fardinawati82@gmail.com?subject=GroundedCheck%20walkthrough)

<sub>© 2026 Fardin Awati. Third-party materials retain their original licenses.</sub>
