# Alpha-Mining-Harness

**Controlled LLM Factor Evolution**

Alpha-Mining-Harness (AMH) is a research harness for evolving cross-sectional equity factors with LLM sub-agents, deterministic formula checks, population admission rules, and auditable candidate records.

This repository is my fork of [sun97956/Alpha-Mining-Harness](https://github.com/sun97956/Alpha-Mining-Harness). The upstream architecture and original system design belong to the upstream project and its contributors. This fork documents my work on the controlled evolution workflow, candidate-record organization, and reporting.

For the broader research history, see the main project repository: [Auto-Alpha](https://github.com/XinxuanXie/Auto-Alpha).

> **Publication status:** Some final-stage branches and artifacts were completed locally and may not yet be published in this fork. This README describes the system design; it should not be read as a claim that every local artifact is already available in the repository.

## Research Question

> Can LLM-driven factor evolution generate incremental predictive signals beyond traditional quantitative factors?

## Project Scope

| Area | Design |
|---|---|
| Initial population | Classic equity factors |
| Candidate generation | One LLM sub-agent assigned to each in-pool factor |
| Transformation families | Window, smoothing, normalization, neutralization, conditioning, synthesis, and related methods |
| Population control | Admission rules, correlation checks, and population cap |
| Audit trail | Population records and a ledger covering accepted and rejected candidates |

## How the System Works

```mermaid
flowchart LR
    A[Initial factor population] --> B[Assign one sub-agent per factor]
    B --> C[Propose mechanism and transformed formula]
    C --> D[Guardrails: operators, complexity, coverage]
    D --> E[Duplication and correlation checks]
    E -->|Does not pass| F[Reject and record in ledger]
    E -->|Passes| G[Admit to population]
    G --> H[Managed factor population]
    H --> B
```

### Candidate generation

Each in-pool factor is assigned to one LLM sub-agent. The sub-agent proposes a transformed formula and an economic rationale. Available transformation families include window-length changes, smoothing, normalization changes, neutralization, sign reversal, conditioning, ratio forms, weighted synthesis, product synthesis, conditional synthesis, and orthogonal synthesis.

Dual-parent hybridization is allowed, with a per-round limit on how often a factor may be selected as the second parent. This constraint is intended to limit concentration on a small number of parent factors.

### Admission and records

A candidate must pass formula guardrails, including an operator whitelist and complexity limit, and pass duplication and correlation checks against factors already in the pool.

Every candidate is recorded, including rejected candidates and rejection reasons. Population changes are recorded by category so that the evolution history can be reviewed from the ledger.

## Repository Structure

```text
Alpha-Mining-Harness/
├── README.md
├── SKILL.md
├── classic_library.md
├── classic_library/
├── engine.py
├── report.py
├── requirements.txt
├── .opencode/agent/
├── docs/
├── research/
└── tools/
    ├── check_formula.py
    ├── backtest/
    └── search/
```

## Getting Started

### Environment

Install the Python dependencies listed in `requirements.txt` in your own environment. Configure literature-search credentials locally through `.env`; never commit real API keys.

```bash
cp .env.example .env
```

### Local files

Place required local input files under `data/` as documented in the repository.

### Formula checking

Use the formula checker to validate a factor formula:

```bash
python3 tools/check_formula.py "<factor formula>"
```

## Attribution

- Upstream Alpha-Mining-Harness: [sun97956/Alpha-Mining-Harness](https://github.com/sun97956/Alpha-Mining-Harness)
- This fork: [XinxuanXie/Alpha-Mining-Harness](https://github.com/XinxuanXie/Alpha-Mining-Harness)
- Main AutoAlpha research repository: [XinxuanXie/Auto-Alpha](https://github.com/XinxuanXie/Auto-Alpha)
