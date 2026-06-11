# wikiHub

**Repository intelligence for AI-assisted software engineering.**

wikiHub is a private engineering project that turns an initial product idea into a structured, reusable knowledge pack for implementation.

Instead of relying on scattered browsing or feeding coding agents a random collection of repositories, wikiHub searches GitHub from multiple angles, evaluates the quality of available signals, inspects the strongest sources, and organizes the findings into a practical engineering context folder.

This repository is a sanitized public showcase.  
The private implementation is intentionally not included.

---

## Why I built it

AI-assisted development becomes less reliable when the starting context is weak.

A coding agent can generate a plausible plan from almost any prompt, but plausible is not the same as well-grounded. Repository search frequently introduces noise:

- popularity does not always imply relevance
- architecture decisions are distributed across many files
- implementation trade-offs are easy to miss
- low-quality sources can distort the final plan
- manual comparison is slow and inconsistent

wikiHub was designed to improve the research stage before implementation begins.

---

## What wikiHub does

At a high level, the workflow:

1. receives a software-product idea or engineering objective
2. expands the request into multiple repository-search angles
3. retrieves potentially relevant GitHub repositories
4. evaluates repository signal quality
5. prioritizes the strongest sources
6. extracts reusable engineering insights
7. organizes the findings into a structured context pack
8. prepares a cleaner starting point for AI-assisted implementation

The goal is not to copy repositories.

The goal is to understand the engineering landscape, identify useful patterns, document trade-offs, and reduce avoidable uncertainty before building.

---

## Pipeline overview

```mermaid
flowchart LR
    A[Product idea] --> B[Search-angle generation]
    B --> C[GitHub repository discovery]
    C --> D[Signal-quality evaluation]
    D --> E[Repository prioritization]
    E --> F[Selective deep reading]
    F --> G[Pattern and trade-off extraction]
    G --> H[Structured engineering pack]
    H --> I[AI-assisted implementation context]
```

---

## Example output structure

A generated engineering pack includes sections such as:

```text
WikiHubKnowEdge/
├── CLAUDE.md
├── knowledge-base.md
├── persona.md
├── scaffold/
│   ├── structure.md
│   ├── quickstart.md
│   └── config-template.md
└── repos/
    ├── 01-<repo-name>.md
    ├── 02-<repo-name>.md
    └── search-log.md
```

A fictional sanitized example is available in:

[`examples/sample-engineering-pack/`](examples/sample-engineering-pack/)

---

## What this showcase demonstrates

This public repository focuses on the engineering decisions behind the project:

* repository-intelligence workflow design
* context-engineering principles
* source-quality evaluation
* structured technical research
* selective deep reading
* documentation-first implementation planning
* reliability-oriented validation
* explicit privacy and redaction boundaries

The private source code, internal prompts, and proprietary heuristics remain private.

---

## Architecture

The project is organized around a staged workflow rather than a single unconstrained model call.

The architecture separates:

* input interpretation
* search-angle generation
* repository discovery
* signal evaluation
* source prioritization
* deep reading
* structured extraction
* context-pack generation
* validation

This separation makes the system easier to test, inspect, and improve.

Read the architecture overview:

[`docs/architecture.md`](docs/architecture.md)

---

## Engineering methodology

wikiHub is built around a simple principle:

> Better implementation starts with better context.

The project emphasizes:

* evidence over intuition
* selective depth over indiscriminate ingestion
* explicit trade-offs over vague recommendations
* structured outputs over unorganized notes
* validation over unchecked generation

Read the methodology:

[`docs/methodology.md`](docs/methodology.md)

---

## Verification approach

The private implementation is a Claude Code global command — a single-file agentic workflow with no traditional build system or compiled artifact.

The public validation script checks the integrity of this showcase repository itself:

| Check                      |      Result | Reproduction notes                        |
| -------------------------- | ----------: | ----------------------------------------- |
| Public-showcase validation | `available` | Run `python scripts/validate_showcase.py` |

Aggregate metrics from the private workflow (repository counts processed, cache hit rates, scoring accuracy) will be published only when they can be reproduced safely without exposing implementation details.

Further details:

[`docs/evaluation-results.md`](docs/evaluation-results.md)

---

## Sample engineering pack

The example included in this repository is intentionally fictional.

It demonstrates the shape of a wikiHub output without exposing:

* private repository analysis
* proprietary scoring logic
* private prompts
* internal datasets
* copied implementation details

Explore it here:

[`examples/sample-engineering-pack/`](examples/sample-engineering-pack/)

---

## Public documentation

| Document                                                 | Purpose                                     |
| -------------------------------------------------------- | ------------------------------------------- |
| [`Recruiter summary`](docs/recruiter-summary.md)         | One-page overview for hiring teams          |
| [`Architecture`](docs/architecture.md)                   | High-level system design                    |
| [`Methodology`](docs/methodology.md)                     | Research and context-engineering principles |
| [`Evaluation results`](docs/evaluation-results.md)       | Verified checks and reproducibility notes   |
| [`Example output`](docs/example-output.md)               | How to read the fictional sample pack       |
| [`Limitations`](docs/limitations.md)                     | Current boundaries and trade-offs           |
| [`Roadmap`](docs/roadmap.md)                             | Planned improvements                        |
| [`Privacy and redaction`](docs/privacy-and-redaction.md) | What is intentionally excluded              |

---

## Current status

wikiHub is an actively developed private project.

The public showcase is designed to document:

* the problem
* the workflow
* the engineering decisions
* the validation mindset
* the shape of the outputs

It is not intended to expose the complete implementation.

---

## About the author

Built by **Marco Antonio Carmine Abate**, an AI & Data Science student focused on agentic systems, LLM evaluation, context engineering, and practical AI-assisted workflows.

* GitHub: [TacoengineerIT](https://github.com/TacoengineerIT)
* LinkedIn: [Marco Antonio Carmine Abate](https://www.linkedin.com/in/taco-engineer-2a3b783b9)
* Email: [tacoanthropic@proton.me](mailto:tacoanthropic@proton.me)
