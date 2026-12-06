# Evidence Newsroom

A provider-neutral daily intelligence pipeline: collect → normalize → deduplicate → rank → synthesize → deliver.

The core idea is evidence-aware selection: keep source provenance, merge near-duplicates, expose uncertainty, and make delivery pluggable. This repository is a clean starter implementation, not a copy of any private deployment.

## Contract

```text
Article(url, title, source, published_at, text)
  -> normalized article
  -> duplicate cluster with provenance
  -> scored candidate
  -> synthesis with citations and confidence
  -> Markdown / JSON / webhook delivery
```

No tokens, destinations, databases, personal channels, or private feed lists are included. Configure providers through environment variables or a local ignored file.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full pipeline, contracts, deployment shape, and failure controls.

## Safety defaults

- Dry-run delivery is the default.
- Every generated claim must retain source URLs.
- Network failures are isolated per source.
- Delivery adapters are explicit and replaceable.

MIT licensed.
