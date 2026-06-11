# Signal Ranking

## Purpose

Demonstrate how candidate source categories can be compared.

This is a fictional simplified example.

It does not expose wikiHub's private scoring logic.

| Source category             | Relevance | Documentation quality | Architectural clarity | Priority           |
| --------------------------- | --------: | --------------------: | --------------------: | ------------------ |
| Local note-ingestion tools  |      High |                Medium |                  High | Review first       |
| Retrieval-focused examples  |      High |                  High |                Medium | Review first       |
| Full productivity platforms |    Medium |                Medium |                   Low | Review selectively |
| Generic chatbot demos       |       Low |                Medium |                Medium | Deprioritize       |
| Unmaintained experiments    |       Low |                   Low |                   Low | Exclude            |

## Decision

Prioritize small, inspectable implementations that clearly separate:

* ingestion
* indexing
* retrieval
* generation
* traceability
