# Methodology

## Core principle

> Better implementation starts with better context.

wikiHub treats engineering research as a first-class part of software development.

The goal is not to generate more text.  
The goal is to produce a more reliable starting point for implementation.

## Why repository intelligence matters

A GitHub search result is not automatically a useful engineering source.

A repository may be:

* popular but irrelevant
* technically impressive but unsuitable for the target problem
* outdated
* incomplete
* poorly documented
* useful only for a narrow architectural pattern
* misleading when read without context

wikiHub is designed to reduce this noise.

## Research strategy

The workflow favors:

### Multiple search angles

Different queries reveal different parts of the solution space.

A narrow query can hide useful alternatives.  
A broad query can produce too much noise.

Using multiple angles creates a more balanced starting point.

### Signal-aware prioritization

Not every repository deserves equal attention.

The workflow evaluates candidates against quality signals before committing to deep reading. Sources that score below a minimum threshold are discarded.

### Selective deep reading

Reading everything is expensive and often counterproductive.

wikiHub focuses deeper inspection on the strongest sources rather than indiscriminately ingesting all available material.

### Incremental improvement

Repositories analyzed in previous sessions are cached globally.

On subsequent runs, the system checks for updates rather than re-reading from scratch. The workflow gets incrementally more efficient as the cache grows.

### Structured outputs

Unorganized research notes are difficult to reuse.

The final output is organized into sections that support:

* implementation planning
* architecture comparison
* risk identification
* open-question tracking
* next-step definition

### Explicit uncertainty

The workflow should not hide uncertainty behind confident wording.

Unknowns, assumptions, and trade-offs must remain visible.

## What wikiHub is not

wikiHub is not:

* a repository copier
* a substitute for engineering judgment
* an automatic guarantee of correct architecture
* a benchmark claiming universal performance
* an excuse to skip implementation validation

It is a research and context-engineering tool.
