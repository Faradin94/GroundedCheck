# Test and evaluation report

[Project overview](../README.md) · [Architecture](architecture.md)

**30 December 2026** · Linux · Python 3.12.16

## Public repository

Run `python -m unittest -v` from the repository root. All **18 test methods passed**. The example test checks five cases with eight claims. Each case below shows the actual output in claim order. All matched the expected labels in [examples.json](../examples.json).

| Case | Actual verdicts | Supported share |
|---|---|---:|
| Return policy | Supported, supported, contradicted, unsupported | 50% |
| Support hours | Supported | 100% |
| Pickup fee | Unsupported | 0% |
| Subscription | Contradicted | 0% |
| Revenue | Contradicted | 0% |

[The tests](../test_groundedcheck.py) also cover a custom mixed reply, compound sentences, decimals, negation, conflicting passages, retained evidence, whitespace, reversed roles, conditions, different units, currency symbols, time bounds, blank input, missing arguments, JSON and text files.

**A useful negative control** is to swap the names in “Alex pays Tara.” The checker leaves the reversed claim unsupported even though all the words still appear in the reference.

## Premium portable edition

These figures describe the separate private Python application. The public tests reproduce the baseline only.

| Verification | Observed outcome |
|---|---|
| Regression suite | 63 passed, 0 failed on the Linux rerun |
| Local HTTP checks | 100 successful sequential requests. Median 1.70 ms and 95th percentile 4.37 ms on this machine |
| Application lifecycle | Health check, duplicate launch handling and shutdown passed |
| Reports | Text and JSON downloads passed the local smoke test |
| Browser workflow | Custom entry, TXT import, theme switching, filtering, evidence selection and report controls checked across release testing |
| Layout | Seven browser viewport sizes from 320 × 568 to 1920 × 1080. The gallery includes a 390 × 844 phone and a 768 × 900 tablet preview |

The HTTP timings exclude internet latency and browser rendering. No production capacity, physical-device, Windows execution or Docker runtime claim is made.

### How often did the verdict match the label?

The private evaluation used 30 synthetic claims, ten per class. The project team created both the rules and the labels. This is a small internal exercise without independent validation.

| Expected verdict | Predicted supported | Predicted contradicted | Predicted unsupported |
|---|---:|---:|---:|
| Supported | 9 | 0 | 1 |
| Contradicted | 0 | 9 | 1 |
| Unsupported | 0 | 0 | 10 |

**28 of 30 correct (93.33%)** · Macro F1 **0.9346** · False approvals **0 of 20** on this set.

| Case | Expected | Actual | Why it matters |
|---|---|---|---|
| “Office hours end at 6 pm” and “The office closes at 6 pm” | Supported | Unsupported | The matcher missed an equivalent phrase. |
| Online-only workshop versus in-person-only workshop | Contradicted | Unsupported | The conflict was implicit. |

A passing software test confirms expected behavior for a specific input. The 93.33% figure measures agreement with these 30 labels. The 50% shown in the example interface is the share of supported claims in one answer. Each number answers a different question.
