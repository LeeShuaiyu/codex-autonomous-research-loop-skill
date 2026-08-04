#!/usr/bin/env python3
"""Validate the minimum evidence structure of an autonomous research loop."""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from pathlib import Path


PROGRAM_STATUSES = {"active", "complete", "blocked"}
CANDIDATE_STATUSES = {
    "design",
    "zero_check",
    "screening",
    "stability",
    "confirmation",
    "rejected",
    "confirmed",
}
FINAL_CANDIDATE_STATUSES = {"rejected", "confirmed"}
STATE_FIELDS = {
    "schema",
    "program_status",
    "cycle_id",
    "candidate_status",
    "objective",
    "contract_sha256",
    "latest_decision_path",
    "next_action",
    "updated_at",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def require_file(path: Path, errors: list[str]) -> None:
    if not path.is_file() or path.stat().st_size == 0:
        errors.append(f"missing or empty file: {path}")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    contract = root / "PROGRAM-CONTRACT.md"
    state_path = root / "STATE.json"
    require_file(contract, errors)
    require_file(state_path, errors)
    if errors:
        return errors

    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return [f"invalid STATE.json: {error}"]

    missing = STATE_FIELDS - set(state)
    if missing:
        errors.append(f"STATE.json lacks fields: {sorted(missing)}")
    if state.get("schema") != "autonomous-research-loop-state-v1":
        errors.append("STATE.json schema differs")
    if state.get("program_status") not in PROGRAM_STATUSES:
        errors.append("invalid program_status")
    if state.get("candidate_status") not in CANDIDATE_STATUSES:
        errors.append("invalid candidate_status")
    if not str(state.get("objective", "")).strip():
        errors.append("objective is empty")
    if not str(state.get("next_action", "")).strip():
        errors.append("next_action is empty")
    expected_hash = state.get("contract_sha256")
    if expected_hash and expected_hash != sha256_file(contract):
        errors.append("PROGRAM-CONTRACT.md hash differs from STATE.json")

    cycle_id = str(state.get("cycle_id", ""))
    if not cycle_id or Path(cycle_id).name != cycle_id:
        errors.append("invalid cycle_id")
        return errors
    cycle = root / "cycles" / cycle_id
    for name in (
        "FAILURE-OR-KNOWLEDGE-MEMO.md",
        "LITERATURE.md",
        "CANDIDATE-PROTOCOL.md",
    ):
        require_file(cycle / name, errors)

    if state.get("candidate_status") in FINAL_CANDIDATE_STATUSES:
        for name in ("RESULTS.csv", "REPORT.md", "DECISION.json"):
            require_file(cycle / name, errors)
        decision_path = state.get("latest_decision_path")
        if not decision_path:
            errors.append("final candidate lacks latest_decision_path")
        else:
            decision = root / str(decision_path)
            require_file(decision, errors)
            if decision.is_file():
                try:
                    payload = json.loads(decision.read_text(encoding="utf-8"))
                    if payload.get("cycle_id") != cycle_id:
                        errors.append("DECISION.json cycle_id differs")
                    if not str(payload.get("next_action", "")).strip():
                        errors.append("DECISION.json next_action is empty")
                except (OSError, json.JSONDecodeError) as error:
                    errors.append(f"invalid DECISION.json: {error}")
    return errors


def self_test() -> int:
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        cycle = root / "cycles" / "cycle-001"
        cycle.mkdir(parents=True)
        contract = root / "PROGRAM-CONTRACT.md"
        contract.write_text("# Contract\n", encoding="utf-8")
        for name in (
            "FAILURE-OR-KNOWLEDGE-MEMO.md",
            "LITERATURE.md",
            "CANDIDATE-PROTOCOL.md",
            "REPORT.md",
        ):
            (cycle / name).write_text(f"# {name}\n", encoding="utf-8")
        (cycle / "RESULTS.csv").write_text("metric,value\nscore,1\n", encoding="utf-8")
        decision = {
            "schema": "autonomous-research-loop-decision-v1",
            "cycle_id": "cycle-001",
            "status": "candidate_rejected",
            "next_action": "Search literature",
        }
        (cycle / "DECISION.json").write_text(json.dumps(decision), encoding="utf-8")
        state = {
            "schema": "autonomous-research-loop-state-v1",
            "program_status": "active",
            "cycle_id": "cycle-001",
            "candidate_status": "rejected",
            "objective": "Test objective",
            "contract_sha256": sha256_file(contract),
            "latest_decision_path": "cycles/cycle-001/DECISION.json",
            "next_action": "Search literature",
            "updated_at": "2026-01-01T00:00:00Z",
        }
        (root / "STATE.json").write_text(json.dumps(state), encoding="utf-8")
        errors = validate(root)
        if errors:
            print("SELF-TEST FAIL")
            print("\n".join(errors))
            return 1
    print("SELF-TEST PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path, nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.root is None:
        parser.error("root is required unless --self-test is used")
    errors = validate(args.root.resolve())
    if errors:
        print("FAIL")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
