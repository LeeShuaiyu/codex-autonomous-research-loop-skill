# Cycle Artifacts and Decisions

## Directory layout

```text
research-loop/
├── PROGRAM-CONTRACT.md
├── STATE.json
├── PROGRAM-LEDGER.csv
└── cycles/
    └── cycle-001/
        ├── FAILURE-OR-KNOWLEDGE-MEMO.md
        ├── LITERATURE.md
        ├── CANDIDATE-PROTOCOL.md
        ├── METHOD-REVIEW.md
        ├── EXECUTION-REVIEW.md
        ├── RESULTS.csv
        ├── REPORT.md
        ├── DECISION.json
        ├── SHA256SUMS
        ├── code/
        └── evidence/
```

Keep machine-readable results separate from the narrative report. Store partial runs under `evidence/partial/` and label them as incomplete.

## Literature record

For each search family, record:

| Search date | Exact query | Source | Primary work | Mechanism | Assumptions and limits | Relation to candidate |
|---|---|---|---|---|---|---|

Include negative or contradictory work. A citation list without mechanism and applicability analysis does not satisfy the literature gate.

## Decision schema

Write `DECISION.json` after a stage finishes or an irreversible failure boundary is crossed:

```json
{
  "schema": "autonomous-research-loop-decision-v1",
  "cycle_id": "cycle-001",
  "status": "candidate_rejected",
  "stage": "fast_screen",
  "completed_units": 4,
  "planned_units": 8,
  "primary_results": [],
  "gate": {
    "definition": "Frozen threshold from CANDIDATE-PROTOCOL.md",
    "passed": false,
    "irreversible": true
  },
  "scientific_conclusion": "What the result supports",
  "unsupported_conclusions": ["What must not be inferred"],
  "next_action": "Write failure memo and run mandatory literature search",
  "evidence_paths": []
}
```

Allowed decision statuses include `candidate_rejected`, `advance_stability`, `advance_confirmation`, `candidate_confirmed`, `program_complete`, and `program_blocked`.

## Program ledger

Append one row per candidate:

```csv
cycle_id,candidate_name,protocol_sha256,development_status,confirmation_status,primary_effect,decision,decision_path
```

Never remove rejected candidates. The ledger prevents repeating failed mechanisms and makes outcome-dependent changes visible.

## Status reporting

Use natural language and include only high-signal facts:

1. what ran or was researched;
2. what evidence now exists;
3. whether the candidate passed or failed its frozen rule;
4. whether any process is actually running;
5. the next action in the loop.

Avoid internal labels unless immediately explained. Do not call setup checks, partial epochs, or file creation an experiment result.
