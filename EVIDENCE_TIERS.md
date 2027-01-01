# Evidence Tiers & Verification Policy / 证据分级与核验口径

[English Portal](README.md) · [中文总览](README.zh.md) · [Public Evidence Ledger](LEDGER.md)

Every project listed in this index is assigned an explicit **Evidence Tier**. A verification stamp on one stage never transfers automatically to an unverified extension, subsequent manuscript chapter, or stronger conjecture.

本索引中的每个项目均标注明确的**证据分级**。某一阶段的内核重放通过，绝不自动代表后续扩充章节、数值加强版或上位猜想同样完成了形式化验证。

---

## Tier Definitions / 分级定义

### Tier 1 — End-to-End Lean 4 Kernel Replay（端到端 Lean 4 内核重放）
- **Criteria**:
  1. Target theorems compile cleanly from source in a pinned Lean 4 toolchain (e.g., `lean4:v4.33.1` or `lean4:v4.28.0`) on GitHub Actions.
  2. Zero `sorry`, zero `admit`, and zero custom axioms.
  3. Transitive axiom audit restricts dependencies to Lean's standard axioms (`propext`, `Classical.choice`, `Quot.sound`), with any use of `Lean.ofReduceBool` / `native_decide` explicitly disclosed.
  4. Independent kernel replay (`leanchecker` / `LeanChecker.lean`) succeeds across the complete declared module inventory.
- **Note**: Kernel checking certifies logical validity of the compiled Lean statements in the pinned environment; checking that the formalized definitions and hypotheses match the mathematical text of an accompanying manuscript remains a separate human-review step.

### Tier 2 — Exact Rational / Interval Arithmetic Certificate（精确有理 / 区间算术证书）
- **Criteria**:
  1. Combines a written mathematical reduction with deterministic integer, rational, or outward-rounded interval verification scripts.
  2. All certificate tables and scripts are hash-pinned (SHA-256) and include negative controls (mutation/rejection tests).
  3. Not yet translated end-to-end into Lean 4.

### Tier 3 — Written Manuscript / Active Research Checkpoint（纸面推导 / 进行中研究断点）
- **Criteria**:
  1. Written mathematical proofs, research monographs, or active exploration checkpoints, optionally supported by partial Lean lemmas (`Tier 1 (partial)`) or numerical diagnostics.
  2. Main theorems or full-book integrations are not yet end-to-end kernel-checked.
  3. Open bottlenecks and unproved hypotheses are stated explicitly.

---

## Transparency & Scope Rules / 透明度与范围规则

1. **Commit-Level Binding**: Verification badges and CI run links apply solely to the recorded commit SHA and branch listed in [LEDGER.md](LEDGER.md).
2. **Public Scope Only**: This index links exclusively to public repositories, public CI artifacts, and public preprints/citations. Private working archives and local filesystem paths are intentionally omitted.
3. **No Premature Claims**: In particular, in Track IV (Analytic Number Theory), all Lean-verified equivalences (`W_iff_RH`, quadratic/dyadic/Möbius/Liouville criteria) and unconditional Korobov–Vinogradov sub-exponential bounds are **not** an unconditional proof of the Riemann Hypothesis.
4. **AI-Assisted Workflow Disclosure**: Manuscripts, proof search, certificate generation, and Lean formalization in this portfolio make extensive use of AI research assistants alongside independent deterministic verifiers (Lean 4 kernel, `leanchecker`, exact integer/interval checkers, and automated negative-control suites). Mathematical claims stand strictly on their checkable proofs, certificates, and reproducible CI logs.
