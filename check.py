# SPDX-License-Identifier: MIT
# Copyright (c) 2026 DASOMX Inc.
"""Load the public N-Triples export and run integrity checks and sample queries."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

import pyoxigraph as ox

ROOT = Path(__file__).resolve().parent
PREFIX = "PREFIX k: <https://example.org/k22/> PREFIX o: <https://example.org/kr22/r1/> "


def load():
    meta = json.loads((ROOT / "manifest.json").read_text())
    path = ROOT / meta["filename"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != meta["sha256"]:
        raise ValueError("Wrong release or incomplete download")
    store = ox.Store()
    with gzip.open(path, "rb") as data:
        store.bulk_load(data, format=ox.RdfFormat.N_TRIPLES)
    if len(store) != meta["triples"]:
        raise ValueError("Triple count mismatch")
    return store


def verify(store):
    checks = {
        "?s a k:Annex": 41,
        "?s a k:Statement": 56504,
        "?s a k:LearningElement": 91758,
        "?s a k:TaskDraft": 91758,
        "?s a k:StudyCard": 91758,
        "?s a k:Statement FILTER NOT EXISTS {?e k:ofStatement ?s}": 0,
        "?s a k:LearningElement FILTER NOT EXISTS {?q k:assesses ?s}": 0,
        "?s k:objective ?e ; k:reading ?x ; k:exercise ?q . ?e k:ofStatement ?x . ?q k:assesses ?e": 91758,
        "?s a k:Media ; k:forLesson ?l": 1802,
        "?s a k:LocalItem ; k:forLesson ?l": 1802,
        "?s k:relativePath ?path": 0,
        "?s a k:LocalItem ; k:prompt ?p": 0,
        "?s a k:LocalItem ; k:exampleAnswer ?a": 0,
        "?s o:proposed ?x ; k:statementPlan ?y": 0,
        "?s k:origin ?x ; k:destination ?x": 0,
        "?s a k:SimulatedLearner": 5,
    }
    for pattern, expected in checks.items():
        query = PREFIX + "SELECT (COUNT(*) AS ?n) WHERE {" + pattern + "}"
        value = int(next(store.query(query))[0].value)
        if value != expected:
            raise ValueError((pattern, expected, value))
    rows = {}
    for path in sorted((ROOT / "queries").glob("*.rq")):
        rows[path.name] = sum(1 for _ in store.query(path.read_text()))
        if not rows[path.name]:
            raise ValueError(path.name)
    print(json.dumps(dict(triples=len(store), checks=len(checks), rows=rows), indent=2))


if __name__ == "__main__":
    db = load()
    if len(sys.argv) == 1:
        verify(db)
    else:
        for row in db.query(Path(sys.argv[1]).read_text()):
            print("\t".join(x.value if x else "" for x in row))
