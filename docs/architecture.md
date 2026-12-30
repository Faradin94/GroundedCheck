# How GroundedCheck reviews an answer

[Back to the project](../README.md) · [Test results](results.md) · [PowerPoint](GroundedCheck-Manager.pptx)

## Public Python core

The public implementation takes a reference and an answer. It runs locally with the Python standard library. The five examples supply input text. Only the test suite reads the expected labels.

```mermaid
flowchart TD
    R[Reference] --> S[Preserve individual passages]
    A[AI answer] --> C[Extract short claims]
    S --> M[Compare ordered words and amounts]
    C --> M
    M --> V{Evidence for this claim?}
    V -->|Match only| P[Supported]
    V -->|Explicit conflict only| N[Contradicted]
    V -->|Neither or both| U[Unsupported]
    P --> O[Explain each verdict and count support]
    N --> O
    U --> O
```

| Function | Design choice | Why it matters |
|---|---|---|
| `statements` | Split on common sentence boundaries. Check for a verb on each side of “and”. | A list of products should stay together. One clause with a condition should keep that condition. |
| `tokens` | Compare ordered words, currency symbols and decimal values. Normalize two common returns phrases. | “Alex pays Tara” has the same words as “Tara pays Alex” but reverses the meaning. |
| `conflict` | Detect a single changed amount or an explicit negation in matching context. Skip common bounds. | A reply within three days may still comply with a five-day limit. |
| `check` | Keep passages separate. Defer when a match and a conflict coexist. | A free shipping offer does not establish that pickup is free. |
| `review` | Count supported claims and divide by the total. | A score gives each claim equal weight, so the highest-risk claim still needs inspection. |

The comparison cost scales with the number of claims times the number of passages, plus the work of comparing their tokens. This favors short policies. A large document collection would need a retrieval step and separate checks for retrieval errors.

## Try it in Python

```python
from groundedcheck import review

report = review("The exchange window is 14 days.",
                "The exchange window is 30 days. Return shipping is free.")
for row in report["claims"]:
    print(row["claim"], row["verdict"], row["reason"], row["evidence"])
```

The first row cites the 14-day passage. The second has no evidence, represented by Python's `None` or JSON's `null`. Invalid input raises `ValueError`. A completed CLI check exits with status 0 even when the answer needs revision. Input errors exit with status 2.

## Premium portable edition

The responsive HTML, CSS and JavaScript interface sends the reference and answer to a local Python HTTP service. The service validates the inputs, applies extended comparison rules, and returns the claims with source positions. The browser uses those positions to select evidence in the original text. Editing an input invalidates stale results. Report exports include both inputs and all claims, so reviewers should check the contents before sharing.

The premium service, extended engine and interface source are private. [Contact Fardin Awati](mailto:fardinawati82@gmail.com?subject=GroundedCheck%20walkthrough) for a demonstration or integration discussion.

## Limits and next experiment

A rule can mistake an entity number for a price or split a complex sentence incorrectly. An unfamiliar paraphrase may trigger a review even when it is true. The checker cannot establish the authority of a source, find missing policy clauses or verify real-world truth.

Before introducing a semantic model, collect independently labelled policy examples, hold out an evaluation set and measure false approvals separately. Compare a semantic matcher with this baseline on exactly the same claims. Require a traceable passage for every approved claim.
