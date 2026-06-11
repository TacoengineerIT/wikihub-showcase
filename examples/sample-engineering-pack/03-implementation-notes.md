# Implementation Notes

## Recommended first architecture

```mermaid
flowchart LR
    A[Notes folder]
    B[Ingestion layer]
    C[Metadata extraction]
    D[Searchable index]
    E[Retriever]
    F[Answer generator]
    G[Traceable response]
    H[Source references]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    E --> H
    H --> G
```

## Initial modules

### Ingestion

Responsibilities:

* scan supported files
* extract content
* preserve file metadata
* detect updates
* report unsupported files

### Indexing

Responsibilities:

* prepare searchable content units
* preserve source references
* update changed notes
* remove stale entries

### Retrieval

Responsibilities:

* accept a query
* return relevant passages
* preserve source metadata
* expose confidence limitations

### Answer generation

Responsibilities:

* answer only from retrieved context
* cite source notes
* state uncertainty when evidence is missing
* avoid unsupported claims

### Interface

Responsibilities:

* accept a question
* show the answer
* display source notes
* expose missing-evidence cases clearly

## Implementation principle

Start with the smallest end-to-end working path.

Do not over-engineer before the first traceable answer is working.
