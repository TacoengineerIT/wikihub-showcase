# Risks and Open Questions

## Risks

| Risk                      | Why it matters                                 | Mitigation                                           |
| ------------------------- | ---------------------------------------------- | ---------------------------------------------------- |
| Weak retrieval quality    | The model may answer from irrelevant notes     | preserve traceability and inspect retrieved passages |
| Missing source references | Answers become difficult to trust              | treat source metadata as a required field            |
| Over-engineering          | Delays the first usable version                | implement a minimal end-to-end path first            |
| Stale index entries       | Retrieved information may become outdated      | support incremental updates and deletion handling    |
| Unsupported claims        | The model may sound confident without evidence | require explicit missing-evidence responses          |

## Open questions

* Which note formats should be supported first?
* Is keyword retrieval sufficient for the first version?
* When should semantic retrieval be introduced?
* How should conflicting notes be displayed?
* Should the first interface be a command-line tool or a small web app?
* What level of local-model support is necessary?

## Decision rule

When uncertain, prefer the simpler design that preserves traceability.
