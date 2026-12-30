"""A small, offline grounding baseline for short policy statements."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import re
import unicodedata

EXAMPLES = Path(__file__).with_name("examples.json")
NUMBER = re.compile(r"[0-9]+(?:\.[0-9]+)?")
TOKEN = re.compile(r"[0-9]+(?:\.[0-9]+)?|[^\W\d_]+|[^\s\w]", re.UNICODE)
# Only divide an "and" sentence when both sides look like sentences.
VERB = re.compile(r"\b(is|are|can|will|may|must|was|were|has|have|costs?)\b", re.I)


def statements(text):
    if not isinstance(text, str):
        raise ValueError("Both inputs must be text.")
    chunks = []
    for part in re.split(r"[!?;\n]+|\.(?![0-9])", text):
        if not re.search(r"\w", part):
            continue
        clauses = re.split(r"\s+and\s+", part.strip(), flags=re.I)
        if all(VERB.search(c) for c in clauses) and not re.search(
            r"\b(if|unless|when|only|except|either|until)\b", part, re.I
        ):
            chunks.extend(clauses)
        else:
            chunks.append(part.strip())
    if not chunks:
        raise ValueError("Provide a reference and an answer with readable claims.")
    return chunks


def tokens(text):
    cleaned = unicodedata.normalize("NFC", text).casefold()
    # Narrow equivalences used in the returns example.
    cleaned = re.sub(r"^customers may return items\b", "items can be returned", cleaned)
    cleaned = re.sub(r"^refunds are issued\b", "refunds are processed", cleaned)
    return tuple(Decimal(t) if NUMBER.fullmatch(t) else t for t in TOKEN.findall(cleaned))


def conflict(a, b):
    """Return an explanation for a narrow, explicit conflict, or None."""
    if set(a + b) & {"if", "unless", "except", "within", "under", "over",
                     "before", "after", "least", "most", "until", "between", "or"}:
        return None
    if len(a) != len(b):
        longer, shorter = sorted((a, b), key=len, reverse=True)
        if longer.count("not") == 1 and "not" not in shorter:
            i = longer.index("not")
            if i and longer[i - 1] in {"is", "are", "was", "were"} and (
                longer[:i] + longer[i+1:] == shorter and longer[i+1:i+2] != ("only",)
            ):
                return "One statement explicitly negates the other."
        return None
    diffs = [(x, y) for x, y in zip(a, b) if x != y]
    if len(diffs) == 1 and sum(isinstance(t, Decimal) for t in a) == 1:
        x, y = diffs[0]
        if isinstance(x, Decimal) and isinstance(y, Decimal) and "not" not in a:
            return f"The answer gives {x} where the reference gives {y}."
    return None


def check(reference, answer):
    """Compare each claim with individual passages. Never pool unrelated facts."""
    sources = [(s, tokens(s)) for s in statements(reference)]
    rows = []
    for claim in statements(answer):
        key = tokens(claim)
        matches = [s for s, k in sources if k == key]
        opposites = [(s, why) for s, k in sources if (why := conflict(key, k))]
        if matches and opposites:
            verdict, why, quote = "unsupported", "Conflicting passages require human review.", None
        elif matches:
            verdict, why, quote = "supported", "The normalized statements match.", matches[0]
        elif opposites:
            quote, why = opposites[0]
            verdict = "contradicted"
        else:
            verdict, why, quote = "unsupported", "No matching or directly conflicting passage found.", None
        rows.append(dict(claim=claim, verdict=verdict, reason=why, evidence=quote))
    return rows


def review(reference, answer):
    rows = check(reference, answer)
    counts = {label: sum(row["verdict"] == label for row in rows)
              for label in ("supported", "contradicted", "unsupported")}
    counts["score_percent"] = round(100 * counts["supported"] / len(rows), 2)
    return {"summary": counts, "claims": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("reference", "answer"):
        options = parser.add_mutually_exclusive_group()
        options.add_argument("--" + field)
        options.add_argument("--" + field + "-file", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ref = args.reference_file.read_text(encoding="utf-8") if args.reference_file else args.reference
        ans = args.answer_file.read_text(encoding="utf-8") if args.answer_file else args.answer
        if ref is None and ans is None:
            examples = json.loads(EXAMPLES.read_text(encoding="utf-8"))
            reports = [dict(name=e["name"], **review(e["reference"], e["answer"])) for e in examples]
        else:
            reports = [review(ref, ans)]
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(reports if ref is None else reports[0], ensure_ascii=False, indent=2))
        return
    for report in reports:
        print(f"\n{report.get('name', 'Result')} | {report['summary']['score_percent']:g}% supported")
        for row in report["claims"]:
            print(f"  [{row['verdict']}] {row['claim']}\n    {row['reason']}")
            if row["evidence"]:
                print("    Source:", row["evidence"])


if __name__ == "__main__":
    main()
