# Architecture

## Pipeline

```mermaid
flowchart LR
  F[Feed adapters] --> C[Collector]
  C --> N[URL and text normalizer]
  N --> D[Deduplication and provenance]
  D --> H[Heuristic ranker]
  H --> L[LLM ranker]
  L --> T[Topic clusterer]
  T --> S[Evidence-bound synthesizer]
  S --> O[(Output records)]
  O --> M[Markdown / JSON / webhook adapters]
```

## Module contracts

- **Adapters** return `Article` records and isolate source failures.
- **Normalizer** removes tracking noise and produces stable fingerprints.
- **Deduplicator** merges equivalent stories while retaining every source.
- **Ranker** performs a cheap deterministic pass before optional model calls.
- **Synthesizer** must return claims, citations, confidence, and unresolved gaps.
- **Store** caches seen URLs and summaries with explicit retention windows.
- **Delivery** is opt-in; dry-run is the default.

## Run lifecycle

```mermaid
sequenceDiagram
  participant Scheduler
  participant Pipeline
  participant Store
  participant Model
  participant Delivery
  Scheduler->>Pipeline: start run
  Pipeline->>Store: load recent seen state
  Pipeline->>Pipeline: collect, normalize, deduplicate
  Pipeline->>Model: rank and synthesize bounded batches
  Model-->>Pipeline: structured claims and citations
  Pipeline->>Store: persist records and cache
  Pipeline->>Delivery: dry-run or explicitly enabled output
  Delivery-->>Pipeline: delivery result
```

## Failure and cost controls

- One source failing does not abort the run.
- Model calls are bounded by batch size and candidate limits.
- Cache summaries by normalized URL and model version.
- Never publish a claim without source provenance.
- If synthesis fails, emit a source-linked unsummarized record rather than inventing text.

## Deployment shape

```mermaid
flowchart TB
  Cron[Local cron or CI schedule] --> Worker[Stateless pipeline worker]
  Worker --> DB[(SQLite or PostgreSQL)]
  Worker --> Providers[RSS, APIs, model providers]
  Worker --> Out[Explicit delivery adapter]
  Secrets[Runtime secret store] -. injected at runtime .-> Worker
```

No destination, token, feed list, database file, or personal account is part of this repository.
