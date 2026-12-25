# Solving Kamat and Kola's AVD-total coloring problem for direct products of odd complete graphs

**Authors:** Haobo Ma, Wenlin Zhang

We resolve the exact-value problem of Kamat and Kola (arXiv:2612.35150v1, §4, p. 7) by constructing an adjacent vertex distinguishing total coloring of K_m × K_n with the minimum (m−1)(n−1)+2 colors for all odd m,n ≥ 3. For m,n ≥ 5, a matching cuts Hamilton cycles into even paths so that all vertices missing any given color lie in one row. The AIRR Research Group’s triangle case extends to K_m × H with 2m colors for odd m ≥ 3 and any nonempty 2-regular graph H. A singleton factor requires one color.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25617485](https://doi.org/10.5281/zenodo.25617485)
- Concept DOI: [https://doi.org/10.5281/zenodo.25617484](https://doi.org/10.5281/zenodo.25617484)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [avd-total-coloring-odd-complete-products](https://mathesis-omega-research.apps.chrono-ai.fun/papers/avd-total-coloring-odd-complete-products?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Solving Kamat and Kola's AVD-total coloring problem for direct products of odd complete graphs. Mathesis, version 1. https://doi.org/10.5281/zenodo.25617485

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f17cf29e20737656791268aa473e238b83a8d26d/D5/S3/Combinatorics/Graph/EdgeColouring/OddCompleteProduct.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/f17cf29e20737656791268aa473e238b83a8d26d/D5/S3/Combinatorics/Graph/EdgeColouring/OddCompleteProduct.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
