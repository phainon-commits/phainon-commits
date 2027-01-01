# Track III · Infinite-Dimensional Two-Channel Hamiltonian KAM / 轨三：无穷维双通道哈密顿 KAM

[English Portal](../README.md) · [中文总览](../README.zh.md) · [Evidence Tiers](../EVIDENCE_TIERS.md) · [Public Ledger](../LEDGER.md)

This track develops an abstract infinite-dimensional two-channel Hamiltonian KAM framework on Hilbert space, combining a Lean-checked core library with a rapidly evolving mathematical monograph (`KAM-Return-v41`).

本轨道发展 Hilbert 空间上的无穷维双通道哈密顿 KAM 抽象理论，由 Lean 核心验证库与持续演进的数学专著（`KAM-Return-v41`）两部分构成。

---

## Public Repository & Current Verification Status

- **Repository**: [`kam-hilbert-lean`](https://github.com/phainon-commits/kam-hilbert-lean)
- **Lean Core Library (`Tier 1` for verified modules)**:
  - **Latest Verified CI**: [Lean proofs #53082916684](https://github.com/phainon-commits/kam-hilbert-lean/actions/runs/53082916684) (`main` · `a6f6738a`)
  - **Scale**: 281 Lean 4.33.1 modules (161 baseline `base/` + 120 extension `src/`, >12,795 audited declarations), verifying core Gram/spin identities, balanced-shell reduced flow (`Flow41`), physical secant bounds, mixed frequency windows, compensated action slices, and drift-to-stability lemmas.
- **Mathematical Monograph (`Tier 3` written proofs)**:
  - **Latest Verified Build**: [Mathematical monograph #53083236245](https://github.com/phainon-commits/kam-hilbert-lean/actions/runs/53083236245) (`main` · `d258120c`) — **371 pages, 112 chapters**, automated layout & typography checks passing.
  - **Key Theoretical Developments**:
    1. Doubly unbounded tangential and normal spectra with nonlocal coupling and feedback stability via bare-flow smooth covariance and local complex-time rotation tubes.
    2. Arbitrary finite-order polynomial stability and explicit Nekhoroshev-type super-polynomial stability times under three angular weight classes.
    3. Full-dimensional invariant product tori directly in original physical action coordinates with single/double-site unbounded quadratic coupling and cross-block angular interactions.

---

## Explicit Scope Boundary / 明确范围声明

- **Lean vs. Monograph**: The extended monograph chapters (doubly unbounded feedback, super-polynomial stability times, and full-dimensional physical-coordinate tori) are currently **written mathematical proofs (`Tier 3`)**; Lean CI verifies selected structural lemmas and core components rather than an end-to-end formalization of the entire 371-page monograph.
- **Model Hypotheses**: The infinite-dimensional results operate under strong weighted-analytic decay and complex-time rotation-tube regularity hypotheses; they do not claim to resolve open full-dimensional KAM problems for general classical PDEs in standard Sobolev spaces.
