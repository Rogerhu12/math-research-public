# 有理数域上 Serre 一致性的证明

**主定理（已给出证明）。** 设 $E/\mathbb Q$ 是任意无复乘椭圆曲线。存在与 $E$ 无关的绝对常数 $C$，使得对每个素数 $p>C$ 都有

$$
\bar\rho_{E,p}(G_{\mathbb Q})=\mathrm{GL}_2(\mathbb F_p).
$$

这里可以取如下很大的常数。所有对数均为自然对数。

$$
s=2^{512000},\qquad k=2^{s^{50}},\qquad T_0=2^{k^3},\qquad C=10^5T_0.
$$

主定理只需下表前两行。后两行分别给出显式界，以及把 $C=37$ 化为有限问题所需的高度界。本文未判定 $37$ 是否可取。

| 证明文件 | 作用 |
| --- | --- |
| [整数根基不等式及其证明源文件](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md) | 第一部分给出指数 $11/10$ 的不等式，第二部分给出从 $\log c\ge T_0$ 起的严格下界。 |
| [非分裂 Cartan 正规化子情形的统一证明](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md) | 第 1 节归约像并建立局部同余，第 2 节证明带权插值不等式，第 3 节求和，第 4 节推出主定理。 |
| [显式常数](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md) | 量化上述估计，给出 $C=10^5T_0$。 |
| [统一高度上界及判定程序](results/R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven.md) | 对每个 $p>37$ 的异常曲线证明 $h(j)<T_0+8$，包括尚不能使用大素数估计的情形。 |

## 为什么可以对所有曲线同时取界

假设存在异常素数 $p\to\infty$，允许每次改变曲线。由 S. Le Fourn 与 P. Lemos（2020，[定理 1.1](https://arxiv.org/pdf/2002.02714#page=2)），$p>37$ 时其像包含于非分裂 Cartan 的正规化子。写

$$
j(E)=A/B,\quad (A,B)=1,\quad B>0,\quad T=A-1728B,\quad H=\log\max(|A|,B).
$$

由 S. Le Fourn（2013，[定理 4.2](https://arxiv.org/pdf/1212.4713#page=20)）对单个 Cartan 素数的估计及高度比较，$p\ll1+H$，故 $H\to\infty$。Tate 曲线的局部表示给出 $B=b^p$，包括 $B=1$ 的情形。非复乘保证 $AT\ne0$。

若 $A$ 和 $T$ 分别是立方与平方，根基的对数至多是 $H$ 的 $1/3+1/2$ 倍，再加上分母和常数项的贡献。实际的关键在于控制偏离这两种幂次的部分。对 $r=3,2$ 分别取 $N_3=A,N_2=T$，写

$$
W_r=\sum_{\substack{q\nmid6p,\ v_q(N_r)>0\\ r\nmid v_q(N_r)}}v_q(N_r)\log q .
$$

[统一证明](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md)对两个 $r$ 都给出 $W_r=o(H)$，误差对曲线一致。这里有三步。

1. 在计入 $W_r$ 的每个素数处，好约化模型与 $j=0$ 或 $1728$ 的复乘模型相合到深度 $v_q(N_r)/r$。惯性作用提供相应的自同构。在固定 Weil 配对的所有允许换基中，每个局部嵌入都能找到至少 $p-1$ 个相合标记。
2. 在带四阶点及 $p$ 扭基的曲线上对复乘标记点施加带权消失条件。在测试点取首个非零的除阶乘导数，用截面的极点次数控制这些导数的总阶数。这样无需假定所选截面在每个测试点非零。
3. 遍取一批辅助循环同源的核。每个分裂素数 $\ell$ 给出两条稳定直线，它们对应的商仍为同一复乘曲线。按剩余次数 $f$ 赋权 $f^{-1/2}$ 后，逐素得到因子 $1+2/\sqrt\ell-1/\ell$。乘积足以抵消插值估计中的对数损耗。使用两组互素的辅助次数可覆盖求和时暂时略去的素数。

于是有

$$
\log\operatorname{rad}(1728ABT)
\le \tfrac13\log|A|+\tfrac12\log|T|+\tfrac1p\log B
+\tfrac23 W_3+\tfrac12 W_2+\log(6p)
\le (5/6+o(1))H .
$$

将 $A-T-1728B=0$ 的三项除以公因数 $\gcd(|A|,1728)\le1728$，按符号移项，得到正的互素整数 $a+b=c$。此时 $\log c\ge H-\log1728$ 且 $\operatorname{rad}(abc)\le\operatorname{rad}(1728ABT)$。代入仓内[整数不等式](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md)的第一部分即得

$$
H-\log1728\le\log c\le(11/12+o(1))H+O(1),
$$

这与 $H\to\infty$ 矛盾。论证允许 $j$ 的分母、Cartan 所对应的二次域以及异常素数本身同时变化。

## 显式版本与证明范围

[显式版本](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md)在 $\log\log p\ge10^6$ 时给出 $p\le10^4H$ 及 $\log\operatorname{rad}(abc)\le(17/20)\log c$。当 $p>10^5T_0$ 时必有 $\log c>T_0$，与[有效整数不等式](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md)给出的严格下界 $(7/8)\log c$ 矛盾。此版本可单独使用有效整数不等式，无需知道经典版中的乘法常数。

整数部分采用 OpenAI 于 2026 年 12 月 11 日发布的两份 Lean 解答。[仓内目录](proofs/integer-abc/README.md)包含两份解答所用的全部 585 个上游非标准库证明模块、许可证、固定版本和[本题的两项特化](proofs/integer-abc/SerreIntegerBound.lean)。可直接查阅[经典版](proofs/integer-abc/OAI/NumberTheory/ABC/Main.lean)、[有效版](proofs/integer-abc/OAI/NumberTheory/ABC/Effective/Main.lean)和[阈值定义](proofs/integer-abc/OAI/NumberTheory/ABC/Effective/Statement.lean)。[独立核验记录](https://math.mit.edu/~drew/abc/)中的 ClassicalABC 和 EffectiveABC 对应这些上游解答。[本仓库的重编译任务](https://github.com/Rogerhu12/math-research-public/actions/runs/49054093233)仅针对整数部分。

椭圆曲线、插值和常数估计均为书面论证，尚未经外部同行评审。更强的两个问题见 [open.md](open.md)。此前研究见 [results.md](results.md)。
