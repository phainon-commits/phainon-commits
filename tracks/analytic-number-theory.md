# Track IV · Constrained $\zeta$ & Analytic Number Theory / 轨四：约束 $\zeta$ 与解析数论

[English Portal](../README.md) · [中文总览](../README.zh.md) · [Evidence Tiers](../EVIDENCE_TIERS.md) · [Public Ledger](../LEDGER.md)

This track separates two distinct components: (1) the sealed **Constrained Zeta** formalization suite on `main`, and (2) the ongoing **Round 2 dyadic RH equivalence & zero-density** research program.

本轨道严格区分两部分内容：（1）`main` 分支上已完成云端封签的**约束 $\zeta$ 主核验套**；（2）持续推进中的**黎曼猜想第二轮二进等价链与零点密度研究**。

---

## 1. Constrained Zeta Kernel Verification Suite (`Tier 1`)

- **Public Verifier Repository**: [`constrained-zeta-lean-verify`](https://github.com/phainon-commits/constrained-zeta-lean-verify) (`main` branch)
- **Verified CI Run**: [Run #51885181180](https://github.com/phainon-commits/constrained-zeta-lean-verify/actions/runs/51885181180) (`fdd3899f`, 22m 12s, full evidence artifact uploaded)
- **Verified Scope**:
  - **223 `.lean` files** in Lean 4.33.1 (pinned Mathlib `0df444a3...`):
    - **53** core & benchmark modules (**2,116** audited declarations)
    - **156** `Analysis` modules (**2,083** audited declarations), covering Vol. 2 A1–A7 / B1–B6 asymptotics & finite certificates, Vol. 3 real unique extremum, and Vol. 9 sixteen elimination certificates
    - 13 regression files + `AuditAxioms.lean`
  - Strict whitelist axiom audit, negative-control unit tests, SHA-256 input/output observation (`observe.py`), and full `leanchecker` replay.

---

## 2. Round 2 Dyadic RH Equivalences & Unconditional Bounds (`Tier 1` equivalences / `Tier 3` research)

> **Explicit Status**: **There is NO unconditional proof of the Riemann Hypothesis.** Every Lean theorem below is either an **equivalence / conditional implication** (`W ↔ RH`, etc.) or an **unconditional sub-exponential / classical-order estimate**.

- **Public Verification Branch**: [`constrained-zeta-lean-verify` (`offline-dyadic-check-20261231`)](https://github.com/phainon-commits/constrained-zeta-lean-verify/tree/offline-dyadic-check-20261231)
- **Latest Verified CI**: [Run #53084869721](https://github.com/phainon-commits/constrained-zeta-lean-verify/actions/runs/53084869721) (`83155b27`) · >1,085 theorem declarations audited with zero warnings.
- **What Is Kernel-Verified (`Tier 1`)**:
  - Exact equivalences between `RiemannHypothesis` and integer dyadic criteria (`W_iff_RH`, `absolute_iff_RH`), squarefree quadratic forms (`energy_iff_RH`), sparse/moving arithmetic grids (`SparseWindows`, `MovingGrids`, `BoundedErrors`), and Möbius/Liouville weighted square budgets (`W_iff_mertens`, `W_iff_liouville`, `W_iff_square`).
  - Unconditional Korobov–Vinogradov-scale dyadic decay (`dyadic_power_rate`, `dyadic_cubic_integer_rate`), unconditional log-zero-free region, and unconditional $3/5$-exponent bounds for ordinary Möbius/Liouville partial sums (`FlatRate.both`).
- **What Remains Open (`Tier 3`)**:
  - Upgrading the forward unconditional estimate from sub-exponential decay to any fixed power saving (even $m = 2$).
  - **Zero-Density Sub-Track (`Tier 3` paper derivation)**: Independent offline derivation via cubic matrix traces, triple positive convolution, and additive energy savings breaking Huxley's $12/5$ barrier down to $7/3$ (and working drafts around $233/100$), currently paper-level with rational parameter checks (to be audited line-by-line and benchmarked against Guth–Maynard 2024's $30/13$ before any standalone publication).
