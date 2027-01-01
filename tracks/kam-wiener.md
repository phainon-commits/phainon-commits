# Track II · KAM–Wiener Systems / 轨二：KAM–Wiener 定量响应与最优恢复

[English Portal](../README.md) · [中文总览](../README.zh.md) · [Evidence Tiers](../EVIDENCE_TIERS.md) · [Public Ledger](../LEDGER.md)

This track studies quantitative perturbation theory, sharp Taylor remainders, best polynomial approximation, and optimal Fourier recovery for invariant circles of the generalized standard map on weighted Wiener balls.

本轨道研究广义标准映射在加权 Wiener 球上不变圆的定量响应、泰勒余项锐界、最佳多项式逼近与有限 Fourier 前缀最优恢复。

---

## 1. Flagship Complete Three-Paper Edition (`Tier 1`)

- **Repository**: [`kam-wiener-trilogy`](https://github.com/phainon-commits/kam-wiener-trilogy)
- **Manuscripts**: 116-page combined volume (Papers I–III) + 8/8 reproducible finite arithmetic verification suites ([LaTeX & Arithmetic CI #52112011952](https://github.com/phainon-commits/kam-wiener-trilogy/actions/runs/52112011952)).
- **Lean 4.33.1 Formalization** ([Lean CI #52112011913](https://github.com/phainon-commits/kam-wiener-trilogy/actions/runs/52112011913), commit `79e00325`):
  - **Coverage**: **31 / 31** main theorem, proposition, lemma, and corollary environments proved across all three papers (Paper I: 12/12 · Paper II: 11/11 · Paper III: 8/8).
  - **Scale**: **2,043 Lean modules**, **20,858 declarations**, **16,411 theorem entries**, **386 distinct mapped paper references**.
  - **Axiom & Kernel Purity**: Strictly `[propext, Classical.choice, Quot.sound]` (**zero `native_decide`**, zero `sorry`, warnings treated as errors), with negative-control rejection tests and full `LeanChecker` replay of all **2,043 / 2,043** modules.

---

## 2. Standalone Timestamped Preprints (`Tier 2`)

Published prior to the full Lean formalization as independent citable packages:

- **Paper I**: [`kam-sharp-taylor-remainders`](https://github.com/phainon-commits/kam-sharp-taylor-remainders) (`v1.0.0`) · [CI #51760513523](https://github.com/phainon-commits/kam-sharp-taylor-remainders/actions/runs/51760513523) — *Sharp Taylor remainders and best polynomial approximation for invariant circles of the generalized standard map*.
- **Paper II**: [`kam-optimal-fourier-recovery`](https://github.com/phainon-commits/kam-optimal-fourier-recovery) (`v1.0.0`) · [CI #51762752347](https://github.com/phainon-commits/kam-optimal-fourier-recovery/actions/runs/51762752347) — *Optimal recovery of invariant circles from finitely many Fourier coefficients of the force*.

---

## 3. Ongoing Sequel: Logarithmic Frontiers & Exact Frequency-Counting Savings (`Tier 3`)

- **Scope**: Extended research monograph (checkpoints 118–197, >1,000 pages in draft form with companion numerical certificates) characterizing exact low-frequency counting prices $C, C_\delta$ and strict sparsity savings along paired jumps.
- **Separation Policy**: Kept strictly separate from the sealed `Tier 1` trilogy repository until distilled into a standalone, independently audited publication package.
