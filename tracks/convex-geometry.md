# Track I · Convex Geometry / 轨一：凸几何

[English Portal](../README.md) · [中文总览](../README.zh.md) · [Evidence Tiers](../EVIDENCE_TIERS.md) · [Public Ledger](../LEDGER.md)

This track covers two classical planar covering problems under full planar isometries (translations, rotations, and reflections): **Moser's convex worm problem** and **Lebesgue's universal covering problem**.

本轨道涵盖两个经典平面刚体覆盖问题（允许平移、旋转与反射）：**Moser 凸虫问题** 与 **Lebesgue 万有覆盖问题**。

---

## 1. Moser's Convex Worm Problem / Moser 凸虫问题

| Milestone | Mathematical Statement | Tier | Public Repo | Verified CI |
|---|---|---|---|---|
| **Quadrilateral Upper Bound** | $\alpha < 0.24550$ (and $< 0.2457$) via explicit rational quadrilateral cover | **Tier 1** | [`moser-worm-02457`](https://github.com/phainon-commits/moser-worm-02457) | [Run #47329901383](https://github.com/phainon-commits/moser-worm-02457/actions/runs/47329901383) (`fc19d748`) |
| **Five-Worm Strict Lower Bound** | $\mu_4 < \mu_5$ via independent Lean 4.33.1 seal | **Tier 1** | [`moser-worm-five-lower`](https://github.com/phainon-commits/moser-worm-five-lower) | [Run #49518656365](https://github.com/phainon-commits/moser-worm-five-lower/actions/runs/49518656365) (`b1f68d71`) |
| **Eleven-Worm Strict Lower Bound** | $\alpha > 0.24080$ from eleven unit-length arcs (reflections allowed; standard axioms + 73 `native_decide`) | **Tier 1** | [`moser-worm-eleven-lower`](https://github.com/phainon-commits/moser-worm-eleven-lower) (`v1.0.0`) | [Run #51515282136](https://github.com/phainon-commits/moser-worm-eleven-lower/actions/runs/51515282136) (`0147c7c9`) |

- **External Citation**: Junhui Choi, *Moser's Worm Problem* (v2, 23 Dec 2026), [Hexagon Math `2612.06126v2`](https://hexagonmath.org/pdf/2612.06126v2#page=11), §10 & Ref. `[14]`, credits `moser-worm-02457` for prior formalization of the two-contact visitation order case split.

---

## 2. Lebesgue's Universal Covering Problem / Lebesgue 万有覆盖问题

Let $\Lambda$ be the infimum area of a planar convex set $K$ that covers an isometric copy (allowing reflection) of every planar set of diameter $\le 1$.

### Lean-Verified Milestone (`Tier 1`)
- **499-Sided Rational Convex Polygon**:
  $$\Lambda < 0.84408099$$
- **Repository**: [`lebesgue-universal-cover-499`](https://github.com/phainon-commits/lebesgue-universal-cover-499)
- **Verification**: Lean 4.33.1 · 48 modules · pure kernel (`[propext, Classical.choice, Quot.sound]`, **zero `native_decide`**) · full `leanchecker` replay ([Run #51877368216](https://github.com/phainon-commits/lebesgue-universal-cover-499/actions/runs/51877368216), `kernel-replay` · `d5b2ecbd`).

### Exact Arithmetic Extensions (`Tier 2` — Not Yet End-to-End Lean)
- **Two-Sided Refinement (2027-01-01)**:
  $$0.83885 < \frac{60445512758990871}{2^{56}} \le \Lambda < 0.84407416185983639547$$
  - **Upper bound**: 746-gon ($< 0.844074164715792$) and 30,764-gon ($< 0.8440741618598364$), checked by independent $2^{-320}$-grid interval arithmetic and $10^{-80}$-grid exact rational area enclosures.
  - **Lower bound**: 55-block branch-and-bound closure over 14D continuous pose space (building on Blanco Gómez's H8C-1 tree with 361,026 supplemental certificate leaves and dual-kernel uncached integer replay + 4,210,688-assignment Gray-code spot checks).
  - **Public branch verification**: [`verify-upper-255-20261230`](https://github.com/phainon-commits/lebesgue-universal-cover-499/actions/runs/52733183939) (`7f2f78dd`) and [`verify-bounds-20270101`](https://github.com/phainon-commits/lebesgue-universal-cover-499/actions/runs/53084354077) (`2b8c2c7d`).
  - **Geometric note**: Refining 746 edges to 30,764 edges saves only $\approx 2.86 \times 10^{-9}$; reaching $0.843$ requires a genuinely new placement/cutting architecture rather than denser polygonal approximation.
