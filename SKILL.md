---
name: autonomous-research-loop
description: Run literature-grounded autonomous research as an iterative, auditable program that continues after individual hypotheses fail. Use when Codex must autonomously pursue a scientific objective, monitor long-running experiments, search literature before changing direction, use independent reviewers, apply stage-gated validation, prevent leakage or goal drift, and archive reproducible evidence across machine learning, medicine, engineering, or natural-science research.
---

# Autonomous Research Loop

Treat autonomous research as a continuing program containing a sequence of falsifiable candidates. Reject failed candidates quickly, but do not confuse candidate failure with program completion.

## Freeze the program contract

Before experimentation, record:

- scientific objective and decision to be supported;
- operational success criteria against a named baseline;
- immutable scientific and ethical constraints;
- allowed and forbidden data, labels, models, interventions, and evaluation access;
- development evidence versus independent confirmation evidence;
- compute, time, and experimental budgets;
- conditions for candidate rejection, program completion, and genuine blocking.

Create `research-loop/PROGRAM-CONTRACT.md` and `research-loop/STATE.json`. Read [program-contract-template.md](references/program-contract-template.md) when starting a program or changing its success criteria. Never silently relax the contract after seeing results.

## Distinguish two stopping decisions

**Stop a candidate** as soon as a preregistered failure condition becomes irreversible. Preserve partial evidence and release resources.

**Continue the program** by entering reflection and literature search. Pause the whole program only when:

1. the frozen success criteria are met on both development and independent confirmation evidence;
2. literature search and independent review find no remaining testable mechanism within the constraints; or
3. an external blocker cannot be solved without user action.

Never stop the program merely because one method underperforms. Never continue a failed candidate merely to complete a large grid.

## Execute each cycle

### 1. Resume from evidence

- Read `STATE.json`, the latest user instruction, candidate protocol, decisions, and job evidence.
- Inspect active PIDs, devices, logs, errors, completion markers, result files, and hashes.
- Reuse unchanged evidence by verified identity. Do not repeatedly audit settled provenance.
- Do not delete, overwrite, or relabel prior valid results.
- Say training has started only after observing the real process and compute usage.

### 2. Write a failure or knowledge memo

Before proposing a new mechanism, state:

- which hypothesis was tested;
- which observations falsified or supported it;
- whether the cause is scientific, statistical, or engineering;
- what the evidence does not establish;
- the cheapest analysis that can discriminate the remaining explanations.

Use labels or outcomes for post-hoc explanation only when permitted. Do not let confirmation-set information, downstream outcomes, or forbidden signals flow back into the selection rule.

### 3. Enforce the literature gate

Search literature **after every rejected candidate and before every route change**. This is mandatory, not an optional background task.

- Use an installed academic-search workflow when available; otherwise search the web.
- Prefer primary papers, official proceedings, standards, datasets, and authoritative documentation.
- Search the failed mechanism, adjacent successful mechanisms, known negative results, and domain-specific constraints.
- Include both foundational and recent work when the field permits.
- Record exact queries, search date, links or identifiers, borrowed mechanism, assumptions, limits, and difference from the proposed work.
- Mark an unsupported idea as a new hypothesis. Do not present it as established knowledge.
- If reliable literature cannot be accessed, do not invent support; record the access limitation.

Save the record as `cycles/<cycle-id>/LITERATURE.md`. A new candidate cannot be frozen without it.

### 4. Form one minimal candidate

- Change one principal mechanism at a time.
- Separate the scientific construct or quantity from the algorithm used to optimize or select it.
- Explain why the candidate should beat the baseline, when it should fail, and what result would falsify it.
- Prefer subtraction: remove components without a distinct causal or mathematical role.
- Avoid dataset-specific tuning unless the contract explicitly defines that scope.
- Do not optimize directly on independent confirmation evidence.

### 5. Require independent review

Before training, obtain two independent checks when agent tools are available:

1. **Method reviewer:** goal alignment, novelty, literature grounding, identifiability, leakage, and plausible positive mechanism.
2. **Execution reviewer:** data identity, split integrity, metrics, seeds, dependencies, runtime, stopping rules, and reproducibility.

Give reviewers the raw protocol and artifacts, not the desired verdict. Resolve substantive findings. Do not let reviewers repeatedly reopen unchanged, already frozen provenance. If independent agents are unavailable, perform an explicit adversarial review and record that limitation.

### 6. Preregister the candidate

Write `cycles/<cycle-id>/CANDIDATE-PROTOCOL.md` before accessing new outcomes. Include:

- formula or operational definition;
- inputs and forbidden inputs;
- baseline and paired comparison;
- datasets, splits, budgets, seeds, models, metrics, and compute limit;
- zero-training checks;
- staged pass and failure thresholds;
- expansion and stopping decisions;
- file identities or hashes for frozen inputs and code.

Hash the protocol when the environment supports it. Any later change creates a new cycle or an explicitly versioned amendment made before further outcomes are read.

### 7. Validate from cheap to expensive

Run stages in this order:

1. **Zero-training checks:** determinism, identity, leakage, distribution shift, degenerate behavior, metric validity, and analytical plausibility.
2. **Fast development screen:** smallest representative baseline comparison, usually one seed per distinct task or regime.
3. **Stability screen:** additional seeds only after the fast screen is non-negative and shows a meaningful signal.
4. **Independent confirmation:** freeze method and parameters, then evaluate untouched datasets, sites, cohorts, tasks, or conditions.
5. **Full study:** expand budgets, models, ablations, sensitivity analysis, and uncertainty only after confirmation.

If a failure boundary is crossed, terminate remaining work for that candidate and return to Step 2. Do not average away a preregistered catastrophic result.

### 8. Decide without outcome shopping

- Compare paired runs under identical training and evaluation conditions.
- Report all completed candidates, including negative results.
- Distinguish effect size, variability, and practical relevance from a single best number.
- Do not change metrics, seeds, budgets, or subsets after seeing outcomes unless starting a new declared cycle.
- Mark incomplete runs as incomplete; never use them as final results.

### 9. Archive and continue

Use [cycle-artifacts.md](references/cycle-artifacts.md) for the directory and decision schema. At minimum archive protocol, literature record, code, machine-readable results, human-readable report, reviewer decisions, logs, hashes, and the next action.

Update `STATE.json` atomically. Run:

```bash
python scripts/validate_research_cycle.py <research-loop-directory>
```

Continue immediately to the next recorded action unless the program is complete or genuinely blocked.

## Operate as an automatic loop

When the user asks for continuous or unattended progress:

- use a thread-attached heartbeat automation when available;
- make its prompt self-contained with the contract path, current evidence, immutable constraints, stage gates, and resume procedure;
- on each wake-up, read `STATE.json` rather than reconstructing the project from memory;
- report concise natural-language status: what finished, current evidence, whether training truly runs, why a candidate continues or stops, and the next action;
- keep monitoring and research logic separate from long-running server processes;
- never create duplicate automations for the same program.

An automation maintains continuity; it does not weaken experimental controls.

## Preserve rigor over apparent success

The objective is a defensible result, not a positive-looking table. Never fabricate support, tune on confirmation data, hide failures, or redefine success after observing results. Prefer a well-supported negative conclusion and a literature-grounded next hypothesis over an unjustified positive claim.
