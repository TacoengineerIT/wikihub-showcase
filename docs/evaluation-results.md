# Evaluation Results

## Verification policy

This showcase publishes only aggregate metrics that can be reproduced safely without exposing private implementation details.

Metrics are intentionally omitted when:

* the evidence is incomplete
* the result belongs to another project
* reproducing the metric would expose private implementation
* the claim cannot be validated from the current repository

## Implementation type note

wikiHub is implemented as a Claude Code global command — a single-file agentic workflow.

It has no traditional build system, compiled artifact, or standalone test suite. Conventional metrics such as test counts and lint status do not apply in the same way as they would for a Python package or web application.

## Verified checks

| Check                      |      Result | Reproduction notes                        |
| -------------------------- | ----------: | ----------------------------------------- |
| Public-showcase validation | `available` | Run `python scripts/validate_showcase.py` |

## What is evaluated

The engineering approach focuses on:

* workflow correctness
* structured output quality
* documentation consistency
* validation of public claims
* privacy boundaries
* resistance to accidental secret leakage

## Honest limitation

The public showcase does not expose the private implementation.

Its purpose is to document the project responsibly, not to simulate open-source completeness.

Aggregate workflow metrics — such as cache hit rates, average repository scores, or output consistency — will be added to this document when they can be captured and reproduced without exposing implementation details.
