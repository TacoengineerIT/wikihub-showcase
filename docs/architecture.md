# Architecture

## Design objective

wikiHub is designed as a staged repository-intelligence workflow.

The system avoids treating technical research as a single unconstrained model call. Instead, it separates discovery, evaluation, reading, extraction, and output generation into distinct phases.

This improves inspectability and makes it easier to reason about failure points.

## High-level architecture

```mermaid
flowchart TD
    A[Product idea or engineering goal]
    B[Input interpretation]
    C[Search-angle generation]
    D[Repository discovery]
    E[Signal-quality evaluation]
    F[Repository prioritization]
    G[Selective deep reading]
    H[Pattern extraction]
    I[Trade-off documentation]
    J[Structured context-pack generation]
    K[Validation layer]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    G --> I
    H --> J
    I --> J
    J --> K
```

## Main stages

### 1. Input interpretation

The workflow starts from a product idea, technical objective, or implementation question.

The initial request is translated into a more structured research objective before any search begins.

### 2. Search-angle generation

A single repository query is rarely enough.

The workflow expands the initial request into multiple search perspectives to reduce blind spots and improve recall. Different angles expose different parts of the solution space.

### 3. Repository discovery

Candidate GitHub repositories are retrieved and organized for comparison.

The purpose is not to collect the largest possible set of repositories. The purpose is to identify useful sources.

### 4. Signal-quality evaluation

Candidate repositories are evaluated across multiple dimensions.

The private scoring heuristics remain undisclosed. The general goal is to distinguish relevant engineering sources from noisy or misleading ones — accounting for factors such as recency, community engagement, documentation quality, and cross-citation across search angles.

### 5. Repository prioritization

The strongest sources are selected for deeper inspection.

This prevents the workflow from treating every repository as equally valuable. Repositories below a minimum quality threshold are discarded before deep reading begins.

### 6. Selective deep reading

Prioritized repositories are inspected more carefully to understand:

* architectural patterns
* reusable implementation ideas
* constraints
* trade-offs
* risks
* gaps

### 7. Structured extraction

The system converts observations into organized engineering notes rather than leaving them as scattered model output.

### 8. Context-pack generation

The final result is a reusable engineering knowledge pack (named `WikiHubKnowEdge/`) designed to support implementation planning and AI-assisted development.

The generated pack includes:

* a project-specific context file (`CLAUDE.md`)
* a synthesized knowledge base (`knowledge-base.md`)
* a calibrated engineering persona (`persona.md`)
* scaffold templates for immediate project start
* per-repository analysis files with scoring context
* a search log for traceability

### 9. Persistent cache

wikiHub maintains a persistent global cache of previously analyzed repositories.

On subsequent runs, already-analyzed repositories are checked for updates rather than re-read from scratch. This reduces redundant work and makes each search incrementally faster.

### 10. Conditional modules

Two additional intelligence modules activate based on project type:

* **Web-source intelligence** — activates for frontend and web projects, analyzing curated design and tooling references beyond GitHub
* **Video intelligence** — activates when video content or demo links are available, extracting architectural insights from demonstration material

### 11. Validation

The workflow includes a validation mindset:

* verify claims where possible
* separate evidence from inference
* preserve traceability
* avoid leaking private information
* reject unsupported metrics

## Design principle

The architecture is intentionally modular.

Each stage can be improved independently without redesigning the entire workflow.
