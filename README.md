# Mathematical Research & Formal Verification Index

[中文版索引 (Chinese)](README.zh.md) · [Evidence Tiers & Policy](EVIDENCE_TIERS.md) · [Public Evidence Ledger](LEDGER.md) · [Machine Manifest](manifest.json)

This repository serves as the **master index and layered portal** for mathematical manuscripts, exact rational/interval certificates, and Lean 4 formalizations maintained under [`phainon-commits`](https://github.com/phainon-commits).

To keep verified theorems strictly separated from works in progress, every project is organized into **five independent discipline tracks** and tagged with an explicit **[Evidence Tier](EVIDENCE_TIERS.md)** (`Tier 1` Lean kernel replay · `Tier 2` exact arithmetic certificate · `Tier 3` manuscript / active research).

---

## Research Tracks

| Track | Discipline | Flagship Public Repositories | Highest Tier | Layered Index |
|---|---|---|---|---|
| **I** | **Convex Geometry** (Moser's Worm & Lebesgue's Cover) | [`moser-worm-02457`](https://github.com/phainon-commits/moser-worm-02457) · [`moser-worm-five-lower`](https://github.com/phainon-commits/moser-worm-five-lower) · [`moser-worm-eleven-lower`](https://github.com/phainon-commits/moser-worm-eleven-lower) · [`lebesgue-universal-cover-499`](https://github.com/phainon-commits/lebesgue-universal-cover-499) | **Tier 1** | [tracks/convex-geometry.md](tracks/convex-geometry.md) |
| **II** | **KAM–Wiener Systems** (Quantitative Response & Optimal Recovery) | [`kam-wiener-trilogy`](https://github.com/phainon-commits/kam-wiener-trilogy) · [`kam-sharp-taylor-remainders`](https://github.com/phainon-commits/kam-sharp-taylor-remainders) · [`kam-optimal-fourier-recovery`](https://github.com/phainon-commits/kam-optimal-fourier-recovery) | **Tier 1** | [tracks/kam-wiener.md](tracks/kam-wiener.md) |
| **III** | **Infinite-Dimensional Hamiltonian KAM** (Two-Channel Hilbert Dynamics) | [`kam-hilbert-lean`](https://github.com/phainon-commits/kam-hilbert-lean) | **Tier 1 (core) / Tier 3 (monograph)** | [tracks/kam-hilbert.md](tracks/kam-hilbert.md) |
| **IV** | **Analytic Number Theory** (Constrained $\zeta$ & Dyadic RH Equivalences) | [`constrained-zeta-lean-verify`](https://github.com/phainon-commits/constrained-zeta-lean-verify) | **Tier 1 (verifier & equivalences)** | [tracks/analytic-number-theory.md](tracks/analytic-number-theory.md) |
| **V** | **Combinatorics** (Binary Periodic Words & Futurity Games) | [`futurity-block-optimality`](https://github.com/phainon-commits/futurity-block-optimality) | **Tier 1** | [tracks/combinatorics.md](tracks/combinatorics.md) |

---

## Selected Verified Milestones (`Tier 1`)

| Result | Scope & Axioms | Public Repository | Verified CI Run |
|---|---|---|---|
| **KAM–Wiener Trilogy (31 / 31 statements)** | Lean 4.33.1 · **2,043 modules**, 20,858 declarations, 386 mapped paper theorems · pure kernel (`propext`, `Classical.choice`, `Quot.sound`, zero `native_decide`) · full `LeanChecker` replay | [`kam-wiener-trilogy`](https://github.com/phainon-commits/kam-wiener-trilogy) | [Run #52112011913](https://github.com/phainon-commits/kam-wiener-trilogy/actions/runs/52112011913) |
| **Lebesgue Universal Cover ($\Lambda < 0.84408099$)** | Lean 4.33.1 · 499-sided rational convex polygon · 48 modules · pure kernel (zero `native_decide`) · full `leanchecker` replay | [`lebesgue-universal-cover-499`](https://github.com/phainon-commits/lebesgue-universal-cover-499) | [Run #51877368216](https://github.com/phainon-commits/lebesgue-universal-cover-499/actions/runs/51877368216) |
| **Moser's Worm Lower Bound ($\alpha > 0.24080$)** | Lean 4.33.1 · eleven unit arcs with reflections · standard axioms + 73 `native_decide` certificates · full replay | [`moser-worm-eleven-lower`](https://github.com/phainon-commits/moser-worm-eleven-lower) | [Run #51515282136](https://github.com/phainon-commits/moser-worm-eleven-lower/actions/runs/51515282136) |
| **Moser's Worm Upper Bound ($\alpha < 0.24550$)** | Lean 4.33.1 · rational quadrilateral cover · cited in Junhui Choi, *Moser's Worm Problem* v2 ([Hexagon Math `2612.06126v2`](https://hexagonmath.org/pdf/2612.06126v2#page=11), §10 & Ref. `[14]`) | [`moser-worm-02457`](https://github.com/phainon-commits/moser-worm-02457) | [Run #47329901383](https://github.com/phainon-commits/moser-worm-02457/actions/runs/47329901383) |
| **Constrained Zeta Kernel Suite (223 `.lean` files)** | Lean 4.33.1 · 53 core/benchmark modules (2,116 decls) + 156 `Analysis` modules (2,083 decls) · full axiom audit & `leanchecker` replay | [`constrained-zeta-lean-verify`](https://github.com/phainon-commits/constrained-zeta-lean-verify) | [Run #51885181180](https://github.com/phainon-commits/constrained-zeta-lean-verify/actions/runs/51885181180) |
| **Futurity Block Optimality** | Lean 4.28.0 · pure kernel, **zero Mathlib**, zero `native_decide` | [`futurity-block-optimality`](https://github.com/phainon-commits/futurity-block-optimality) | [Run #47109594954](https://github.com/phainon-commits/futurity-block-optimality/actions/runs/47109594954) |

---

## Repository Structure

```text
phainon-commits/
├── README.md                  # English portal (GitHub profile homepage)
├── README.zh.md               # Chinese mirror (中文总览)
├── EVIDENCE_TIERS.md          # Verification tier definitions, axiom & scope policy
├── LEDGER.md                  # Complete public repo, commit, release, and CI ledger
├── manifest.json              # Machine-readable catalog validated by GitHub Actions
├── tracks/
│   ├── convex-geometry.md     # Track I: Moser's Worm & Lebesgue's Universal Cover
│   ├── kam-wiener.md          # Track II: KAM-Wiener Trilogy & Logarithmic Frontiers
│   ├── kam-hilbert.md         # Track III: Infinite-Dimensional Two-Channel KAM
│   ├── analytic-number-theory.md # Track IV: Constrained Zeta & Dyadic RH Equivalences
│   └── combinatorics.md       # Track V: Futurity Block Optimality
└── scripts/
    └── check_index.py         # Automated link, manifest, and hygiene validator
```

> **Verification boundary**: Each linked theorem applies strictly to the exact commit SHA and GitHub Actions run recorded in [LEDGER.md](LEDGER.md). Ongoing manuscripts and arithmetic-certificate extensions are explicitly separated from Lean-verified milestones so that verification claims never blur across stages.
