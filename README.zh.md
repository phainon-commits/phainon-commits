# 数学研究与 Lean 4 形式化验证总索引

[English Portal](README.md) · [证据分级与核验口径](EVIDENCE_TIERS.md) · [公开仓库与 CI 证据账本](LEDGER.md) · [机器可读清单](manifest.json)

本仓库为 [`phainon-commits`](https://github.com/phainon-commits) 旗下数学论文、精确有理/区间算术证书与 Lean 4 形式化项目的**总目录与分层索引门户**。

为了避免“已完成全量内核重放的成果”与“尚在推进的纸面/算术研究”混为一谈，全部项目按学科划分为**五条独立轨道**，并统一标注 **[证据分级（Tier 1 / Tier 2 / Tier 3）](EVIDENCE_TIERS.md)**。

---

## 五大研究轨道

| 轨道 | 学科方向 | 核心公开仓库 | 最高证据等级 | 分轨道详细索引 |
|---|---|---|---|---|
| **轨一** | **凸几何**（Moser 虫问题与 Lebesgue 万有覆盖） | [`moser-worm-02457`](https://github.com/phainon-commits/moser-worm-02457) · [`moser-worm-five-lower`](https://github.com/phainon-commits/moser-worm-five-lower) · [`moser-worm-eleven-lower`](https://github.com/phainon-commits/moser-worm-eleven-lower) · [`lebesgue-universal-cover-499`](https://github.com/phainon-commits/lebesgue-universal-cover-499) | **Tier 1** | [tracks/convex-geometry.md](tracks/convex-geometry.md) |
| **轨二** | **KAM–Wiener 体系**（定量响应与最优 Fourier 恢复） | [`kam-wiener-trilogy`](https://github.com/phainon-commits/kam-wiener-trilogy) · [`kam-sharp-taylor-remainders`](https://github.com/phainon-commits/kam-sharp-taylor-remainders) · [`kam-optimal-fourier-recovery`](https://github.com/phainon-commits/kam-optimal-fourier-recovery) | **Tier 1** | [tracks/kam-wiener.md](tracks/kam-wiener.md) |
| **轨三** | **无穷维哈密顿 KAM**（双通道 Hilbert 动力学） | [`kam-hilbert-lean`](https://github.com/phainon-commits/kam-hilbert-lean) | **Tier 1（核心引理）/ Tier 3（专著）** | [tracks/kam-hilbert.md](tracks/kam-hilbert.md) |
| **轨四** | **解析数论**（约束 $\zeta$ 与二进 RH 等价链） | [`constrained-zeta-lean-verify`](https://github.com/phainon-commits/constrained-zeta-lean-verify) | **Tier 1（主验证套与等价链）** | [tracks/analytic-number-theory.md](tracks/analytic-number-theory.md) |
| **轨五** | **组合数学**（二元周期字与 Futurity 博弈） | [`futurity-block-optimality`](https://github.com/phainon-commits/futurity-block-optimality) | **Tier 1** | [tracks/combinatorics.md](tracks/combinatorics.md) |

---

## 核心已验证里程碑（`Tier 1`）

| 成果 | 验证范围与公理口径 | 公开仓库 | 云端绿灯 CI |
|---|---|---|---|
| **KAM–Wiener 三部曲（31 / 31 主命题）** | Lean 4.33.1 · **2,043 模块**、20,858 条声明、386 条论文定理映射 · 纯净内核（仅 `propext`, `Classical.choice`, `Quot.sound`，零 `native_decide`）· `LeanChecker` 全量重放 | [`kam-wiener-trilogy`](https://github.com/phainon-commits/kam-wiener-trilogy) | [Run #52112011913](https://github.com/phainon-commits/kam-wiener-trilogy/actions/runs/52112011913) |
| **Lebesgue 万有覆盖上界（$\Lambda < 0.84408099$）** | Lean 4.33.1 · 499 边有理凸多边形 · 48 模块 · 纯净内核（零 `native_decide`）· `leanchecker` 全量重放 | [`lebesgue-universal-cover-499`](https://github.com/phainon-commits/lebesgue-universal-cover-499) | [Run #51877368216](https://github.com/phainon-commits/lebesgue-universal-cover-499/actions/runs/51877368216) |
| **Moser 虫问题下界（$\alpha > 0.24080$）** | Lean 4.33.1 · 十一单位弧（允许反射）· 标准公理 + 73 处 `native_decide` · 完整内核重放 | [`moser-worm-eleven-lower`](https://github.com/phainon-commits/moser-worm-eleven-lower) | [Run #51515282136](https://github.com/phainon-commits/moser-worm-eleven-lower/actions/runs/51515282136) |
| **Moser 虫问题上界（$\alpha < 0.24550$）** | Lean 4.33.1 · 有理四边形覆盖 · 已获 Junhui Choi *Moser's Worm Problem* v2 ([Hexagon Math `2612.06126v2`](https://hexagonmath.org/pdf/2612.06126v2#page=11), §10 与参考文献 `[14]`) 正式引用 | [`moser-worm-02457`](https://github.com/phainon-commits/moser-worm-02457) | [Run #47329901383](https://github.com/phainon-commits/moser-worm-02457/actions/runs/47329901383) |
| **约束 $\zeta$ 全量内核核验套（223 个 `.lean` 文件）** | Lean 4.33.1 · 53 主库/基准模块（2,116 声明）+ 156 `Analysis` 模块（2,083 声明）· 全量公理白名单审计与 `leanchecker` 重放 | [`constrained-zeta-lean-verify`](https://github.com/phainon-commits/constrained-zeta-lean-verify) | [Run #51885181180](https://github.com/phainon-commits/constrained-zeta-lean-verify/actions/runs/51885181180) |
| **Futurity 周期字块最优性** | Lean 4.28.0 · 纯净内核、**零 Mathlib**、零 `native_decide` | [`futurity-block-optimality`](https://github.com/phainon-commits/futurity-block-optimality) | [Run #47109594954](https://github.com/phainon-commits/futurity-block-optimality/actions/runs/47109594954) |

---

## 目录分层结构

```text
phainon-commits/
├── README.md                     # 英文主页入口（GitHub 个人主页默认展示）
├── README.zh.md                  # 中文主页镜像
├── EVIDENCE_TIERS.md             # 证据分级定义、公理白名单与范围声明
├── LEDGER.md                     # 全部公开仓库、Commit、Release 与 CI 实测账本
├── manifest.json                 # 机器可读总清单（由 GitHub Actions 自动校验）
├── tracks/
│   ├── convex-geometry.md        # 轨一：凸几何（Moser & Lebesgue）
│   ├── kam-wiener.md             # 轨二：KAM-Wiener 三部曲与对数前沿
│   ├── kam-hilbert.md            # 轨三：无穷维双通道哈密顿 KAM
│   ├── analytic-number-theory.md # 轨四：约束 ζ 与黎曼猜想二进等价链
│   └── combinatorics.md          # 轨五：Futurity 周期字组合
└── scripts/
    └── check_index.py            # 自动校验断链、清单一致性与隐私隔离
```

> **核验边界说明**：表中所有结论均严格对应 [LEDGER.md](LEDGER.md) 所记录的具体 commit SHA 与 GitHub Actions 运行记录。尚在进行中的专著章节与精确算术拓展均单独标明等级，绝不与已通过 Lean 内核重放的定稿混为一谈。
