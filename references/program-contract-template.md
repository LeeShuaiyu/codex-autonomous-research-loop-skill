# Program Contract Template

Use this template once at program start. Amend it only with an explicit version and before reading outcomes affected by the change.

```markdown
# Research Program Contract

## Objective
- Scientific question:
- Intended contribution:
- Decision enabled by the study:

## Success Criteria
- Named baseline:
- Primary endpoint and minimum effect:
- Stability requirement:
- Independent confirmation requirement:
- Conditions that count as program completion:

## Immutable Constraints
- Allowed data and signals:
- Forbidden data and signals:
- Allowed models or instruments:
- Forbidden dependencies:
- Ethical, privacy, safety, or leakage constraints:
- Requirements shared across tasks, sites, or domains:

## Evidence Partition
- Development evidence:
- Independent confirmation evidence:
- Final holdout, if any:
- Information allowed for post-hoc diagnosis but forbidden for method tuning:

## Resource Contract
- Compute and elapsed-time budget:
- Maximum candidates per cycle:
- Fast-screen budget:
- Full-study budget:

## Decision Rules
- Candidate fast-screen pass:
- Candidate stability pass:
- Candidate rejection:
- Expansion rule:
- Program completion:
- Genuine blocking:

## Reproducibility
- Code identity:
- Data identity:
- Environment identity:
- Randomness policy:
- Result and log locations:
```

Initialize `STATE.json` as:

```json
{
  "schema": "autonomous-research-loop-state-v1",
  "program_status": "active",
  "cycle_id": "cycle-001",
  "candidate_status": "design",
  "objective": "A concise immutable objective",
  "contract_sha256": "SHA-256 of PROGRAM-CONTRACT.md when available",
  "latest_decision_path": null,
  "next_action": "Perform failure/knowledge review and mandatory literature search",
  "updated_at": "ISO-8601 timestamp"
}
```

Allowed `program_status` values: `active`, `complete`, `blocked`.

Allowed `candidate_status` values: `design`, `zero_check`, `screening`, `stability`, `confirmation`, `rejected`, `confirmed`.
