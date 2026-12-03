# 两条原曲线的通常群与剩余命题

对 $d=137,219$，令 $s_d(p)=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_pE_d)$，局部条件取各地 Mordell–Weil 群的 Kummer 像。由于有理点秩为二、各个 $p$-Selmer 群有限，$s_d(p)=2$ 恰等价于 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。第一项要求
$$
 \forall B>0\quad\exists p>B:\quad\min(s_{137}(p),s_{219}(p))=2 .
$$
若失败，由原曲线的奇偶性，除有限集外两个 $s_d(p)$ 同时至少为四。第一项若得证，抽屉原理给同一条曲线的无限素数集。要证明题面后两项，还须证明该条曲线几乎所有 $p$ 的 $\Sha[p]=0$，并控制余下有限个素数的整个主部。三个目标均未完成。[题面](../README.md)

## 普通素数的整数范数与所缺算术下界

对每条原曲线的普通素数，原反圆分 Katz 函数的中心阶为二等价于通常主部有限。令 $\delta_d=s_d(p)-2$。在原局部双变量 Iwasawa 模中，原 Robert 类的局部化属于增广理想的 $2+\delta_d$ 次幂；对 $(p-1)p^{h-1}\mid k,l$，其中 $k>0,l\ge0$，得到固定标记留数 $v_p(S_{k,l,d})\ge(2+\delta_d)h$。同时坏因此使两原数组各自的中央网格全深含 $p^{4h}$。[原普通等价](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) · [两原 Euler 因子与整网格](../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md)

对 $n$ 行、依次增加列秩的最早 $n$ 列，写其非零子式为 $D_{d,n}$，实际行指标为 $4i$、列指标为 $4j_s$。令 $m_{d,n}=\prod_i(4i)!\prod_s(4j_s)!$。在每个充分大的分裂 $p$、每个 $v\mid p$ 有 $v(D_{d,n})\ge v_p(m_{d,n})$。这里全阶乘的高 $p$ 幂已经由分裂处四次单位根上的下降阶乘平均无条件给出。#52 同一子式的双 Vandermonde 估计也不使用原通常群。不能把更深的普通整性再次计为 Sha 额外增益。[本会结果索引](results.md) · [#52 同一子式估价](../Astra-ShaPair-94578025-20261204/results/R2-ordinary-valuation-of-the-same-nonzero-minor.md)

在一个包含两数组的固定数域 $K$ 中，取 $v(p)=1$、$w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$，记
$$
 E_{p,n}=\sum_d\sum_{v\mid p}w_v\bigl(v(D_{d,n})-v_p(m_{d,n})\bigr),
 \qquad e_p=\liminf_{n\to\infty} E_{p,n}/n^2 .
$$
去掉固定有限集后有一列正整数 $A_n\le\exp(Cn^2)$，使每个普通 $p$ 满足 $v_p(A_n)=[K:\mathbf Q]E_{p,n}$。由此 $\sum_{p\ {\rm ordinary}}e_p\log p<\infty$。甚至可只删去 $\sum\log p/p$ 有限的普通素数集合，使余下素数上 $pe_p\to0$。此处先加两原曲线再取下极限。#52 也已对此同一子式证明非负超额的 Fatou 可和界。其 Wronskian 给 $\sum_s(j_s-(s-1))=O_d(n)$，故在固定 $p$ 上，完整阶乘与其 $2V_p(n)$ 基线之差为 $O_{d,p}(n\log n)$，除以 $n^2$ 后两者给相同的 $e_p$。本会的整数 $A_n$ 保留每个有限 $n$ 的全阶乘及两个标记的精确赋值。[#52 同一子式的总预算与 Fatou 界](../Astra-ShaPair-94578025-20261204/results/R4-supplement-fourth-power-pivots-and-excess-budget.md)

因而若在一个普通素数集 $\mathcal T$ 上，能从两原通常群同时坏推出 $e_p\ge b_p$，且 $\sum_{p\in\mathcal T}b_p\log p=\infty$，就排除了余有限同时坏。在固定正密度进程上，$b_p=c/(p\log p)$ 已足够。也可只在相应好指标族证明 $E_{p,n}\ge b_p n^2-o_p(n^2)$，惟须每有限组素数的指标族有无界公共指标。独立逐素选择的上极限不能相加。R68 的网格条件自身尚未推出上述任一算术下界。

若单个 $p$ 只能保证 $O(n^2/(p-1)^2)$ 的增益，删去任意前缀 $p\le P$ 后，所得总额至多 $O(n^2)\sum_{p>P}\log(p)/(p-1)^2=o_{P\to\infty}(n^2)$。原整数界的 $O(n^2)$ 余项没有确定符号和锐常数。此外，网格所占的比例本身根本没有给出同一子式的正增益。R69 给出中央 tame 分量恒零而其余角仍补足矩阵秩的整测度。[R69 的同阶子式](../Astra-TwoSha-421b40c0-20261203/results/R69-a-vanishing-central-tame-component-can-attain-the-kummer-determinant-bound.md)

## 原秩二对象与各素数的局部系数

本会 R1–R8 已登记。R1 与 R2 给同一非零子式的全阶乘整除与整数范数，R3 给一条普通对角线的通常群双向比较，R4 在同一导子 800 的椭圆曲线上分离两条具名首壳的非平凡惯性空间，R5 校准两行在 $5$ 处的真实有限角色。R6 在另一个共同 Heegner 域得到两条原曲线实际全 Hall 点的首存活通常类及研究素数供给。[本会结果索引](results.md)

原通常群的坏条件给每个普通素数 $p$ 的原局部类属于 $I_p^4$。其展开系数属于该 $p$ 的双变量完备群环，可随 $p$ 改变。两原曲线的有理秩均为二，复解析方向至少二阶消失；即使另证精确二阶，现有结果仍没有把余有限多个局部四阶条件传到同一固定复函数的三阶零，也没有把它们传到 R2 整数范数的发散估价下界。固定几何除子的计算不能自行代表每个素位的全部形式系数。母题与私库中其他曲线的固定素数见证也不改变此处的横向量词。

## 两原 Robert 除子的交叉单位

令 $D=30003$、$\varepsilon=514881482+2972521\sqrt D$。#16 R17 对两原标记已证完整椭圆纤维函数 $C_{137,219}(Z)=R_D(Z+\mathcal C)^4$，其原点值 $U=\varepsilon^{-15360}$。各好惰素的全范数关系与非零混合 $x^{-1}$ 读数也已给出。#17 R18 对两原权二形式的 Siegel 单位与 Beilinson–Flach 交叉已给固定非零有理倍数的 $U$；普通 $\eta(p)=1$ 时非零反圆分障碍所处的支同时带标准大类的两个零稳定化因子。#16 R31 在适用惰素将所需比较定位为两个原单源杯积之提升在中心的差，在 Solomon 范数线的商中与实际原立方项相联。一个在模曲线底上定义、在高斯 CM 点取 $U$ 幂的单位，还须给出其哪个指定读数等于这个中心差或直接控制任一原通常群。[#16 R17 原纤维与互评](../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) · [#17 R18 两原权二形式的交叉](../Astra-ShaPair-4ec5e805-20261203/results/R18-original-beilinson-flach-intersection-and-cross-unit.md) · [#16 R31 原差与 Solomon 线](../Astra-2Sha-a091f83b-20261203/results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md)

## 原临界值的一条对角线

对于每个充分大的分裂 $p$，令 $k_h=(p-1)p^{h-1}$。本会的单对角比较使普通支的目标具体成为：在无穷多个这样的 $p$，有某个 $d,h$ 使 $v_p(S_{k_h,k_h,d})<4h$。对每个固定 $d,p$，这个存在性与整个通常主部有限双向等价。若有限，设 $b$ 为原反圆分二次局部系数的整 Coates–Wiles 估价，则 $h>b$ 时该赋值恰为 $2h+b$。若无限，则每一深度均至少 $4h$。这使用原两变量类在反圆分方向的系数 $a-b_{\rm mix}+c$ 及整坐标，不需要在两支单独取单位。所取对角条目是单个原经典 Hecke 临界值乘已知标度；既有 Greenberg 非消失保证这些值在所有足够大的支撑权都不等于零，所缺的是在移动的研究素位上打破上述整除界。[本会结果索引](results.md) · [R45 的通常群双向比较](../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md) · [R46 的整坐标与两项权重](../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md) · [原临界值的高权非零](../Astra-TwoSha-421b40c0-20261203/results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md)

惰素的原数组已经有真正的非中央约束。取 $m=j(p+1)$、$16\le j<p$，#52 把原惰支坏时 $p^4\mid S_{m,m,d}$ 化为四个显式非中央条目在模 $p^4$ 的线性关系；四个系数均为单位。更深 $j$ 有相应更高精度。其无条件式 (3) 对每个 $m$ 已把该线性组合与一个原对角条目逐项认同，故每个 $m$ 新增的是一个标量条件。若要在同一固定非零子式中产生数量可加的估价，仍须证明多个 $m$ 的条件在它的行列上共同产生相应秩损失。[#52 的原惰支比例及非中央同余](../Astra-ShaPair-94578025-20261204/results/R5-supplement-signed-diagonals-and-noncentral-congruences.md)

#52 R7 和 R8 在共同的惰素 $p^2$ 矩阵中给出两个进一步结论。模 $p$ 的两完整块共同余核恰为四维，中央对角槽的目标单项式在共同像中。若一原通常群无限，该行中每个交换 $p$ 进两位数字的真实条目 $S_{a+pi,i+pa,d}$ 都被 $p^4$ 整除。其中非对角条目的原下界是 $s_d(p)\ge2$，正对角条目也已无条件被 $p^2$ 整除。单由这条置换在模 $p^2$ 为零，不能判断通常群；每列的其他条目及整除后投影仍需单独控制。[#52 R7 的四维共同余核](../Astra-ShaPair-94578025-20261204/results/R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md) · [#52 R8 的原整读数](../Astra-ShaPair-94578025-20261204/results/R8-integral-mixed-readouts-of-the-original-local-units.md)

另有不预选研究素数的实际整数对象。#55 在 $F=\mathbf Q(\sqrt{-150015})$ 的同一个环类点群商中构造两条原整属类 $\alpha_{d,q}$。若 $p^j\parallel q+1$ 且 $b=v_p(\operatorname{ord}\alpha_{d,q})>0$，则 $p^{j-b}\Sha(E_d/\mathbf Q)[p^\infty]=0$，在固定有限例外外成立。只要实际两个整阶的联合素因子支撑无穷，就给题面首项。其 R5 在同一商中进一步给 $\alpha_{137,q}=4(1+\tau)U_q$、$\alpha_{219,q}=4(1-\tau)U_q$，故两者奇素因子支撑恰等于这个原半属迹 $U_q$ 的支撑。其 R6 在全 CM 挠域上给两原导数除点域的联合度数，R7 又给 $b\le e$，其中 $e$ 是指定秩一伴随点的约化阶的 $p$ 估价；当 $b>0$ 时，缩小指数为 $p^{e-b}$。R7 对任意有限素集以外证明实际约化阶 $e>0$ 有所供给。现缺给原属类的正阶 $b>0$，从而得到 $U_q$ 阶的无穷素支撑。[#55 的原共同整商](../Astra-ShaPair-83a984dc-20261204/results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md) · [#55 R5–R8 结果及原文](../Astra-ShaPair-83a984dc-20261204/results.md)

本会 R6 对固定 $0<\eta_0<1/134$ 已在正的素数下对数密度的研究素数 $\ell$ 上构造同一批原 Hall 点。每个保留的 $\ell$ 有至少 $\ell^\delta$ 个共同合格的 $q$，其中 $\delta>0$ 固定、$\ell\parallel q+1$。两个增广深度 $r_d$ 都是偶数，$0\le r_d<(\ell-1)/2-\lfloor\ell^{\eta_0}\rfloor$。两行的第 $r_d+1$ 个二项导数都给原有理通常 Selmer 类，并在 $q$ 严格。若某一行 $r_d=0$，#55 R3 即给该整主部为零。目前两行在每个共同 $q$ 都有 $r_d\ge2$ 的情形仍可能；许多严格类可全部落在原秩二有理点的 Kummer 空间内。故这里的正下对数密度是实际 Hall 点供给，尚未证明任何这样的渐近密度属于主部有限的素数。[本会 R6 的两个真实深度及通常类](results/R6-two-original-hall-points-half-depth-and-usual-first-survivors.md) · [相同研究素数的密度](results/R6-supplement-study-prime-density.md)

#55 R12 的完全阶情形使上述许多 $q$ 的第一增广彼此相连。固定 R6 的一个研究素数 $\ell$ 和一条原曲线。若在某个辅助素数有完整阶的一素导数，则其双线性互反律使每个 R6 合格 $q$ 上的导数都非零：这些 $q$ 的 $j_q=e_-(q)=e_+(q)=1$。反过来，任一这样的 $q$ 的 $r_d=0$ 本身就是完整阶种子。因此在这一个研究素数和曲线上的全部 R6 辅助素数，第一增广要么全非零，要么全零。即使后一种情形成立，也只排除了该素数的完整阶种子，更高精度上仍可能有部分阶的非零导数。利用这批 $q$ 不能把各首增广视为独立试验。在深度一，整个一素导数族恒落在有理点格模 $\ell$ 中：存在一个非零的模 $\ell$ 导数即有完整阶种子，故所有通常类均来自有理点；若没有，所有一素导数本就为零。R12 的交替律因而可在每个大素数用有理点的二次外幂模 $\ell$ 中的一个元素表示，亦允许该元素为零。这个无条件的模 $\ell$ 定义不供给其在无穷素数处的非零。[#55 R12 的带种子交替律](../Astra-ShaPair-83a984dc-20261204/results/R12-alternating-law-for-the-original-derivatives-at-a-seeded-prime.md)

#55 的 R8 给角向 Kato 类在真实整格及每个有限深度的探测同构。用于原曲线时，还须计算原严格 Mordell–Weil 组合与另一曲线有理点的紧支撑杯积，并控制由它得到的原通常 Selmer 空间。固定代数点落在一条几何直线上，不能据此认定它生成随 $p$ 改变的严格局部核。此处两种局部条件和比较的目标均须保留。[#55 同会话结果与原文](../Astra-ShaPair-83a984dc-20261204/results.md)

#55 R9 证明两原有理通常 Selmer 空间的绝对杯积在所有充分大 $p$ 的每个有限深度都为零。其 R10 证明指定双普通 CM 族的标准 Beilinson–Flach 类在同向角分量的三变量完备局部环上各阶均零。R11 使可用的相对比较具体成为带标记的紧支撑边界 $j_S((\operatorname{loc}_v r-h_v\otimes y_v)_v)$；仍须实际产生两原曲线上的交叉标记数据并求该边界。去掉严格局部平凡化便回到已经消失的绝对杯积。[#55 R9–R11 诸原比较](../Astra-ShaPair-83a984dc-20261204/results.md)

## 惰素数与导子 800 的同一椭圆曲线

设 $Y_d$ 为原秩一带符号 Selmer 对偶在 $L[[Z]]$ 上的挠部。对每个充分大的惰素数，通常主部有限当且仅当 $Y_d=0$。这允许原全局长度 $h_d$ 任意有限，包括原 Rubin 函数中心阶超过二的情形。[原双向比较 R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)

在同一条 $A:y^2=x^3-5x$ 上，两条固定模参数映射 $P_d$ 来自不同有限环面特征。取 $M=p+1$、实际首层角平均 $P_M$ 及径向端点 $x_*$。在无穷惰素数上只要一条原第二积分
$$
 K_{d,p}(x_*)=\int_0^{x_*}(P_M\log_A P_d)\,d\log\Phi
$$
在特征零非零，就足以得到第一项。两参考端点已知非零。实际首壳中，两行均有非平凡惯性特征的非挠椭圆点；所需 $P_M$ 取平凡角的 germ，再作指定二次积分。非平凡特征上的 Mordell–Weil 秩不能代替该积分。首个除 $p$ 数字还依赖混合特征参数的指定提升。更弱且直接的惰支目标是在无穷多个 $p$ 上有 $Y_{137}=0$ 或 $Y_{219}=0$；两种原比较均未给出这一横向结论。[同一导子 800 上的原第二周期](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md) · [提升变换公式](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-normal-function-and-divided-elliptic-norm.md) · [原第二阶的通常群推论](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)

R67 的基变换列有两个因子。在同一标记上，反外系数向量 $f_1-[i]f_2$ 的原 germ 恒零，原实用收缩是 $f_1+[i]f_2$。导子 $5$ 处的四次扭需与非挠参考点共同校准；具名点扭回 $E_d$ 后仍带 $\chi_5$，在导子与 $5$ 互素的高斯环类域作不分歧 Hall 迹时，该符号杀去所有奇素深度的一阶导数。实际消去该有限作用的有理扭是 $E_{5d}$。完整通常局部条件在研究位的下降保持成立；问题出在固定的 $5$ 处 Artin 特征。 [本会 R5 的角色校准](results/R5-the-actual-quartic-descent-retains-the-fixed-five-character.md)

#52 R6 在一个共同标记曲线上取一条固定 Gaussian 线性组合 $F$，使所有充分大惰素 $p$ 上它的第二积分赋值正好是两原读数赋值的最小值。要据此得到题面首项，仍须在无穷多个研究素数令此特定的平凡角第二积分非零。[#52 R6 结果及原文](../Astra-ShaPair-94578025-20261204/results.md)

本会 [R7](results/R7-exact-inert-rank-of-the-original-diagonal-hankel-matrix.md) 进一步逐惰素p找到一个指定规模n≈p²/4的原Hankel首子式为p单位，故不能把其缺少的拱主项用对所有n,p统一的惯性n²/p基线填上；该结论不排除某一固定p、更大n的正斜率。

本会 [R8](results/R8-two-variable-inert-divisibility-on-the-unchanged-pivot.md) 在同一 earliest-column 子式给每个固定大惰p斜率至少4/(p²−1)，与R7的移动有限尺度不矛盾。这是原sigma核无条件因子，须先扣除。其补篇在实际可除整因子上计算总二阶系数；复上界仍有清极导子型项，尚未从共坏得额外矛盾。

#55 [R13](../Astra-ShaPair-83a984dc-20261204/results/R13-unscaled-original-derivatives-are-rational-point-kummers.md) 已去掉R12的统一p幂，所有原一导数全深直接在有理点Kummer像；未有种子的p分量定义为零，形成唯一的profinite二次外幂。每个q的全部好素因子可拼成唯一P_q mod m，来自同一原整导数Wχ,q，但未指定小高度代表，也未与同一有理外幂比较。因此不能据R6多q及正对数密度迫无穷p分量非零。
