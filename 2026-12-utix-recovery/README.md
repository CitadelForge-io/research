# UTIX recovery feasibility - CF-R-2026-001

Independent research by Citadel Forge into whether the 451.32137 ETH held by the legacy UTIX
crowdsale contract
[`0xc9d7bd1fad7d5621dda20335818e9575ae07ea03`](https://etherscan.io/address/0xc9d7bd1fad7d5621dda20335818e9575ae07ea03)
can be released. State is pinned to Ethereum mainnet block 26565900.

**Result: no executable recovery path was found.** Five independent conditions block every
identified release path, and owner cooperation alone does not remove them. Mathematical
impossibility is not claimed: the value-path and unbounded models remain inconclusive.

Report: [citadelforge-utix-recovery-research-v1.2.pdf](citadelforge-utix-recovery-research-v1.2.pdf) (70 pages).
Summary on the site: https://citadelforge.io/research/2026-12-utix-recovery

Research: sledgeghost | Review: cipherthorn

## Scope

Read-only analysis of publicly deployed bytecode and historical chain state. Every execution
claim refers to a local mainnet fork; no mainnet transaction was sent. This is not a bug bounty
submission and makes no claim. Citadel Forge is not affiliated with UTIX or Immunefi.

## Versions

| Version | Date | SHA-256 | Note |
|---|---|---|---|
| v1.1 | 2026-12-10 | `3591088934f64653b1a594129b67eed69ee8f185d1737704150def3f575aee4a` | Sent to the UTIX team before publication; Immunefi was notified on 2026-12-09 |
| v1.2 | 2026-12-23 | `ba96db15d8b44505901581141c6aba1b4422d948a7d23f70b018b6f8ad94e551` | Published version (this folder) |

Changes from v1.1 to v1.2: the publication date, set after the outreach window closed without
a reply, and a provenance note for in-house analysis components. The analysis and its
conclusions are unchanged. The full change log is on the last page of the report.

Check the file: `sha256sum -c SHA256SUMS`

## Cite

Citadel Forge. *UTIX Recovery Feasibility & Lock Analysis*. Independent research report
CF-R-2026-001, v1.2, 2026-12-23. https://github.com/CitadelForge-io/research/tree/main/2026-12-utix-recovery

Questions and factual corrections: ping@citadelforge.io
