import argparse
import json
from pathlib import Path


def evaluate(cases, documents):
    outcomes = []
    for case in cases:
        answer = case["response"]
        ids = {c["document_id"] for c in (answer.get("reference") or {}).get("chunks", [])}
        unknown = ids - documents.keys()
        allowed = {key for key, doc in documents.items()
                   if doc["model"] == case["model"] and doc["version"] == case["version"]}
        actual = answer.get("handoff", False)
        passed = (actual and not ids) if case["needs_handoff"] else bool(ids and ids <= allowed and not actual)
        outcomes.append({"case_id": case["id"], "passed": passed,
                         "out_of_scope": sorted(ids - allowed), "unknown": sorted(unknown)})
    return outcomes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, nargs="?")
    args = parser.parse_args()
    if args.input:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        rows = evaluate(data["cases"], data["documents"])
    else:
        docs = {"old": {"model": "A", "version": 1}, "new": {"model": "A", "version": 2},
                "other": {"model": "B", "version": 2}}
        base = {"model": "A", "version": 2, "needs_handoff": False}
        cases = [dict(base,id=doc,response={"reference":{"chunks":[{"document_id":doc}]}}) for doc in docs]
        cases.append(dict(base,id="no-answer",needs_handoff=True,response={"handoff":True}))
        rows = evaluate(cases, docs)
        assert [r["passed"] for r in rows] == [False, True, False, True]
    print(json.dumps(rows, indent=2))
    return 0 if not args.input or all(r["passed"] for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
