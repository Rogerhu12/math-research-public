# R1 — 固定 Bernoulli 原双塔在收敛函数域上的线性独立

**已证明的中间结果。** 接本会 open.md 固定 Bernoulli 乘子分母引理，补齐该文 §6 的 char0 非零性缺口（不补齐定量 jet 阶或净算术预算）。对原 R32/R33 的两条实际偶 meromorphic 行，令
\[
 f_d(\xi)=\sum_{k\ge1}c_{d,k}\xi^k,\quad
 w_k=\mathrm B_{2k}/(2k),\quad
 F_{j,d}(\xi)=\sum_{k\ge1}w_k^j c_{d,k}\xi^k,\quad d=137,219,\quad 1\le j\le r .
\]
这里 \(\xi=z^2\) 为原 invariant 偶参数；源及所有系数未改。则
\[
 \{1\}\cup\{F_{j,d}:1\le j\le r,\ d=137,219\}
\]
在 \(\mathbf C\{\xi\}[\xi^{-1}]\)（收敛 Laurent germ 的域）上线性独立。不声称代数独立。更精确地，任何含 F 的非平凡线性组合，其形式系数的 Gevrey 增长 limsup 恰由最高非零 j 决定，等于 2j（以 \(k\log k\) 归一）。因而 open.md 的真实新变换列 \(u^a,u^a F_{j,d}\) 对所有有限 L 均存在非零 greedy native minor。未取得其首次非零阶的随 L 统一上界或高度净矛盾；两个通常 Sha 目标仍开放。

## 1. 原极，而非模型极

由 93e06dda R33 §The two fixed meromorphic rows，原 \(f_{137}(z),f_{219}(z)\) 偶、在0正则，各自有非空简单极集，两个极集在同一椭圆曲线上互不相交：odd annihilator 分别为 (137)、(219)，真实有号余数已在该文落实。两行从同一 \(E\) 展开，没有用伴随秩零或秩一曲线。

在全 \(\xi\)-平面，偶 meromorphic 函数给出 meromorphic \(f_d(\xi)\)：离0的双覆盖 \(z\mapsto z^2\) 局部可逆，偶性消除选枝，0处原正则。非零简单极仍简单，两行极集仍互不相交（若 \(z_1^2=z_2^2\)，则 \(z_1=\pm z_2\)，用偶性即矛盾）。每个 d 令 \(R_d>0\) 为最近极的模，\(\mathcal P_d\) 为该有限非空最近极集。定义 \(A_{d,\lambda}=-\operatorname{Res}_{\xi=\lambda}f_d(\xi)d\xi/\lambda\ne0\)。取 \(R'_d>R_d\) 小于下一极距离，减去最近极的主部后作 Cauchy 估计，得到
\[
 c_{d,k}=\sum_{\lambda\in\mathcal P_d} A_{d,\lambda}\lambda^{-k}+O((R'_d)^{-k}),\qquad
 |c_{d,k}|\le C_d R_d^{-k}.
\]
若没有下一极，则任取有限 \(R'_d>R_d\)。后一界含全部有限小 k。并不需要两行的最近极距离相同，也不假设最近极方向独立于旋转对称。

## 2. 精确的移位渐近与一致尾

Euler 偶 ζ 公式（经典 Bernoulli 恒等式）给
\[
 w_k=(-1)^{k+1}\frac{2(2k-1)!\zeta(2k)}{(2\pi)^{2k}}\quad(k\ge1).
\]
故对每个固定整数 a≥0，当 k>a 时
\[
 \frac{w_{k-a}}{w_k}=(-1)^a(2\pi)^{2a}
 \frac{(2k-2a-1)!}{(2k-1)!}
 \frac{\zeta(2k-2a)}{\zeta(2k)}
 =(-1)^a\pi^{2a}k^{-2a}(1+O_a(k^{-1})).
\]
固定 j,d，取非零收敛 germ \(P(\xi)=\sum_{m\ge a}p_m\xi^m\)，\(p_a\ne0\)。令 \(b_k=[\xi^k](PF_{j,d})\)。我们证明对固定 P,j,d：
\[
 \frac{b_k}{w_k^j}
 =p_a\left(\frac{w_{k-a}}{w_k}\right)^j c_{d,k-a}
 +O_{P,j,d}\bigl(R_d^{-k} k^{-2j(a+1)}\bigr). \tag{1}
\]
要点是 P 可有无穷多系数；不能把逐固定移位的渐近无条件加到增长的 m。

取 \(S>0\) 使 \(|p_m|\le C S^{-m}\)（P 收敛）。对 \(a+1\le m\le k/2\)，阶乘商的 2m 个分母因子皆≥k；ζ 商绝对值≤ζ(2)。因此该部分在除以 \(w_k^j\) 后绝对值至多
\[
 C'R_d^{-k}\sum_{m\ge a+1}\left((R_d/S)(2\pi)^{2j}k^{-2j}\right)^m
 =O(R_d^{-k} k^{-2j(a+1)}).
\]
对 \(k/2<m\le k-1\)，阶乘商的分母至少含 k−1 个≥k 的因子，故≤\(k^{-(k-1)}\)。其余因子只增长至 \(C''^k\)，至多 k 项；于是这段≤\(R_d^{-k} k(C'')^k k^{-j(k-1)}\)，比任何固定负幂小。F 的零常数使 m=k 无项。两段合成 (1)。

由 §1、固定移位公式及 (1)，
\[
 \frac{b_k}{w_k^j}
 =k^{-2ja}\sum_{\lambda\in\mathcal P_d}
       p_a(-1)^{ja}\pi^{2ja}A_{d,\lambda}\lambda^a\lambda^{-k}
 +O(R_d^{-k}k^{-2ja-1}). \tag{2}
\]
特别是每个主指数上的振幅非零。该估计没有要求 P 的系数域或特定多项式移位。

## 3. 全部原层的严格不相消

设
\[
 T(\xi)=P_0(\xi)+\sum_{j,d}P_{j,d}(\xi)F_{j,d}(\xi),
\]
各 \(P\) 收敛，至少一个乘 F 的系数非零。令 \(j_*\) 为最大的这样的 j；在该层实际非零的两原行中，令 \(R=\min R_d\)。在达到 R 的那些行中，令 \(a=\min\operatorname{ord}_0P_{j_*,d}\)。由 (2)，对全部实际系数 \(t_k=[\xi^k]T\)，
\[
 R^k k^{2j_*a}\frac{t_k}{w_k^{j_*}}
 = \sum_{\lambda\in\mathcal P_*} B_\lambda (R/\lambda)^k+o(1). \tag{3}
\]
其中 \(\mathcal P_*\) 只取最高层、最近距离、最低移位这三重选择中仍活跃的实际极；它非空，且所有 \(B_\lambda\ne0\)。三重选择的其余情况逐项核对：在最高层而距离较远者按指数消失；距离相同而移位较高者按负幂消失；低层 j 的 (1) 界经 \(w_k^{j-j_*}\) 再除，阶乘衰减胜过任意固定指数及幂；\(P_0\) 的指数系数同样消失。两行真实极集不交确保没有重复的 λ 藉两行相消。

所有 \(R/\lambda\) 为互异单位复数。有限几何级数给出
\[
 \lim_{N\to\infty}\frac1N\sum_{k=1}^{N}
 \left|\sum_{\lambda\in\mathcal P_*}B_\lambda(R/\lambda)^k\right|^2
 =\sum_{\lambda\in\mathcal P_*}|B_\lambda|^2>0.
\]
故 (3) 右侧不趋零，且沿无穷子列绝对值有正下界。这排除 T=0。同时 (1) 给全部系数的相应上界；利用 \(\log|w_k|=2k\log k+O(k)\)，得到严格的增长阶
\[
 \boxed{\limsup_{k\to\infty}\frac{\log|t_k|}{k\log k}=2j_*}
\]
（零系数取 \(-\infty\)）。如果没有任何乘 F 的活跃系数，则非零 \(P_0\) 本身当然给非零 T。收敛 Laurent 系数的有限负幂可先乘一个公共 ξ 幂清除，不改变线性关系，也不改变以上 limsup。这证明域上独立。

## 4. 原 native greedy 矩阵实际非零

\(u=u(\xi)\) 是固定严格收敛坐标代换，在0解析可逆。因此非零多项式 \(P(u)\) 代入后仍是非零收敛 germ。上述定理直接适用于全部 \(u^a,u^aF_{j,d}\) 的任意常数线性关系，不需要在任何 p 处宣称 \(\xi\) 代换整。这些 \((2r+1)(L+1)\) 列在形式 u 级数空间中线性独立。有限维线性代数：若截断至任意 J 都不满列秩，则各截断核构成非零下降子空间族，维数最终稳定，交为非零，给出全级数的常数线性关系，矛盾。故某有限 J 上满秩，按 coefficient rows 的自然顺序 greedy 保留行得到非零实际行列式。其每个有限 jet 可在 K 中精确计算；逐行消元算法最终停止。

这正是 open.md §5 分母证书所覆盖的真实固定 B 矩阵，不是另选 generic 源或替换曲线。可以在任何已找到的非零 minor 上使用同一好 ordinary 位置的深度2/4分母节省。但是本证明没有对 J 随 L 的增长给出有效统一线性上界；(2) 的隐常数依赖实际多项式系数，不能直接据此 uniform 排除任意高阶消首，更没有产品公式所需的负净预算。本结果只支付固定 Bernoulli 变换的 char0 非零性，不是 G1 或 G2。

来源：93e06dda [R33](../../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md) 的两个实际简单极集；本会 [open.md](../open.md) 的固定 Bernoulli 乘子、全 native 分母控制。R33 的代数独立结论针对不同的 meromorphic Δ_b 逆塔，并未在此当作新 F 的独立性使用。其余证明用经典 Bernoulli/Euler 恒等式、Cauchy 估计及有限几何级数，无未公认外部黑盒。
