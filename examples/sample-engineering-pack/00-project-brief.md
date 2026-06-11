# Project Brief

## Objective

Build a local-first personal knowledge assistant that helps a user search personal notes and receive traceable answers.

## Core requirements

* ingest Markdown and plain-text notes
* preserve source references
* retrieve relevant context
* generate grounded answers
* keep the initial architecture simple
* support incremental improvement
* avoid unnecessary infrastructure complexity

## Constraints

* privacy-conscious design
* local-first storage
* clear separation between retrieval and generation
* inspectable outputs
* manageable implementation scope

## Success criteria

A first working version should:

1. ingest a folder of notes
2. create a searchable index
3. retrieve relevant passages
4. generate an answer
5. display the source notes used
6. handle missing evidence honestly
