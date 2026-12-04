# 两条原曲线的通常群与剩余命题

对 $d=137,219$，令 $s_d(p)=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_pE_d)$，局部条件取各地 Mordell–Weil 群的 Kummer 像。由于有理点秩为二、各个 $p$-Selmer 群有限，$s_d(p)=2$ 恰等价于 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。第一项要求
$$
 \forall B>0\quad\exists p>B:\quad\min(s_{137}(p),s_{219}(p))=2 .
$$
若失败，由原曲线的奇偶性，除有限集外两个 $s_d(p)$ 同时至少为四。第一项若得证，抽屉原理给同一条曲线的无限素数集。要证明题面后两项，还须证明该条曲线几乎所有 $p$ 的 $\Sha[p]=0$，并控制余下有限个素数的整个主部。三个目标均未完成。[题面](../README.md)


## 当前原通常接口（R23–R26后）

R23已把真angular BF非零付到R16同一强辅助族。R24在固定外测惰素以central类与两原轨道配对、除reference，精确读出原 $J_{137}^{\#}\otimes J_{219}^{\#}$；另一个分歧angular首项可读全部原residual usual Selmer张量，但其扩张在辅助处不能满射原finite条件。这两个读数尚无同一全局保阶比较。R25证明直接对角Rankin在原3处测试恒零，相对3修正又被原2标记杀掉；R26证明另一 $(2,2,0)$ split三重对角候选的整个CM族恒零。正在核保留两原全部测试的Shimizu四角色构造及它的整归一化。

R27已为两原曲线预先固定同一对权一形式g,h，两个权二f相差χ30003；研究素数集合的密度可任意逼近1/2。真正已带原usual上界的独立入口仍是Castella定义6.1.2的指定 $(2,1,1)$ 类：原已知非挠点保证 $\mathrm{res}_p\ne0$，所以定理6.3.1把其非零与原usual维数二双向等价。已知两点的严格对数组合给非零向量，但没有认定指定类的比例常数非零。另一个入口是#52 R39：每个有限素集外已有足够的原惰辅助和全奇模数 $n_q$；仍需一个实际完整模符号循环 $C_q\ne0\bmod n_q$。R40/R41的已付一次Witt除法不等于这个非零。所有这些条件仍须证明在无穷研究素数发生。

以下保留此前逐路线的准确对象及未闭预算，不重做已登记结论。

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

本会 R1–R10 已登记。R1 与 R2 给同一非零子式的全阶乘整除与整数范数，R3 给一条普通对角线的通常群双向比较，R4 在同一导子 800 的椭圆曲线上分离两条具名首壳的非平凡惯性空间，R5 校准两行在 $5$ 处的真实有限角色。R6 在另一个共同 Heegner 域得到两条原曲线实际全 Hall 点的首存活通常类及研究素数供给。R7 计算原始单对角 Hankel 矩阵在每个大惰素的确切稳定剩余秩。R8 在 R1 原子式的两侧同时扣除无条件惰素阶乘因子，其在固定惰素上的每 $n^2$ 估价趋于 $4/(p^2-1)$，并给所有惰素相加后的精确二阶常数。因此这一份可和的惰素收益要归入无条件比较。[本会结果索引](results.md)

原通常群的坏条件给每个普通素数 $p$ 的原局部类属于 $I_p^4$。其展开系数属于该 $p$ 的双变量完备群环，可随 $p$ 改变。两原曲线的复解析秩恰为二；现有结果没有把余有限多个局部四阶条件传到同一固定复函数的三阶零，也没有把它们传到 R2 整数范数的发散估价下界。固定几何除子的计算不能自行代表每个素位的全部形式系数。母题与私库中其他曲线的固定素数见证也不改变此处的横向量词。

本会 R9 给出固定第三椭圆曲线 $C$、非挠有理点 $D$ 和同一条纯角向对应 $\Gamma$，满足 $\Gamma_*D=2([P]-[O])\boxtimes([Q]-[O])$，其中 $P,Q$ 分别是两条原曲线上的指定有理点。对 $\ell=7,11$，同一对应的有理 étale Abel–Jacobi 类在四维表示 $V_\ell(C)\otimes(V_\ell(E_{137})\otimes V_\ell(E_{219}))_{\rm angular}(-1)$ 的 Bloch–Kato 有限 Selmer 中非零。在 $(\ell,q)=(7,167),(11,263)$，用相反 Frobenius 图与指定 tame 生成元作局部有限到奇异比较，所得类同 $D$ 的配对非零。全局互反律要求任何实现这个第三曲线奇异值的全局类在另一处有非 Kummer 分量。尚缺两条原曲线在研究位的带标记比较，亦未判定 $\Gamma_*D$ 的阶。[本会 R9 固定对应](results/R9-a-fixed-pure-angular-genus-three-correspondence.md) · [两有限 Selmer 实现](results/R9-supplement-finite-local-conditions-for-the-angular-class.md) · [两个带标记局部配对](results/R9-supplement-the-marked-local-finite-singular-comparison.md)

## 两原 Robert 除子的交叉单位

令 $D=30003$、$\varepsilon=514881482+2972521\sqrt D$。#16 R17 对两原标记已证完整椭圆纤维函数 $C_{137,219}(Z)=R_D(Z+\mathcal C)^4$，其原点值 $U=\varepsilon^{-15360}$。各好惰素的全范数关系与非零混合 $x^{-1}$ 读数也已给出。#17 R18 对两原权二形式的 Siegel 单位与 Beilinson–Flach 交叉已给固定非零有理倍数的 $U$；普通 $\eta(p)=1$ 时非零反圆分障碍所处的支同时带标准大类的两个零稳定化因子。#16 R31 在适用惰素将所需比较定位为两个原单源杯积之提升在中心的差，在 Solomon 范数线的商中与实际原立方项相联。一个在模曲线底上定义、在高斯 CM 点取 $U$ 幂的单位，还须给出其哪个指定读数等于这个中心差或直接控制任一原通常群。[#16 R17 原纤维与互评](../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) · [#17 R18 两原权二形式的交叉](../Astra-ShaPair-4ec5e805-20261203/results/R18-original-beilinson-flach-intersection-and-cross-unit.md) · [#16 R31 原差与 Solomon 线](../Astra-2Sha-a091f83b-20261203/results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md)

## 原临界值的一条对角线

对于每个充分大的分裂 $p$，令 $k_h=(p-1)p^{h-1}$。本会的单对角比较使普通支的目标具体成为：在无穷多个这样的 $p$，有某个 $d,h$ 使 $v_p(S_{k_h,k_h,d})<4h$。对每个固定 $d,p$，这个存在性与整个通常主部有限双向等价。若有限，设 $b$ 为原反圆分二次局部系数的整 Coates–Wiles 估价，则 $h>b$ 时该赋值恰为 $2h+b$。若无限，则每一深度均至少 $4h$。这使用原两变量类在反圆分方向的系数 $a-b_{\rm mix}+c$ 及整坐标，不需要在两支单独取单位。所取对角条目是单个原经典 Hecke 临界值乘已知标度；既有 Greenberg 非消失保证这些值在所有足够大的支撑权都不等于零，所缺的是在移动的研究素位上打破上述整除界。[本会结果索引](results.md) · [R45 的通常群双向比较](../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md) · [R46 的整坐标与两项权重](../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md) · [原临界值的高权非零](../Astra-TwoSha-421b40c0-20261203/results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md)

惰素的原数组已经有真正的非中央约束。取 $m=j(p+1)$、$16\le j<p$，#52 把原惰支坏时 $p^4\mid S_{m,m,d}$ 化为四个显式非中央条目在模 $p^4$ 的线性关系；四个系数均为单位。更深 $j$ 有相应更高精度。其无条件式 (3) 对每个 $m$ 已把该线性组合与一个原对角条目逐项认同，故每个 $m$ 新增的是一个标量条件。若要在同一固定非零子式中产生数量可加的估价，仍须证明多个 $m$ 的条件在它的行列上共同产生相应秩损失。[#52 的原惰支比例及非中央同余](../Astra-ShaPair-94578025-20261204/results/R5-supplement-signed-diagonals-and-noncentral-congruences.md)

#52 R7 和 R8 在共同的惰素 $p^2$ 矩阵中给出两个进一步结论。模 $p$ 的两完整块共同余核恰为四维，中央对角槽的目标单项式在共同像中。若一原通常群无限，该行中每个交换 $p$ 进两位数字的真实条目 $S_{a+pi,i+pa,d}$ 都被 $p^4$ 整除。其中非对角条目的原下界是 $s_d(p)\ge2$，正对角条目也已无条件被 $p^2$ 整除。R10 又用两源的真实整列组合证明首 Bockstein 满射，故整个联合窗口的四个非单位 Smith 因子都恰为 $p$，共同整余核为 $(\mathcal O/p)^4$。它在所有充分大惰素成立，未给任何一个固定单曲线子式的额外亏秩。[#52 R7 的四维共同余核](../Astra-ShaPair-94578025-20261204/results/R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md) · [#52 R8 的原整读数](../Astra-ShaPair-94578025-20261204/results/R8-integral-mixed-readouts-of-the-original-local-units.md) · [#52 R10 的真实整余核](../Astra-ShaPair-94578025-20261204/results/R10-the-exact-first-bockstein-of-the-original-joint-inert-block.md)

另有不预选研究素数的实际整数对象。#55 在 $F=\mathbf Q(\sqrt{-150015})$ 的同一个环类点群商中构造两条原整属类 $\alpha_{d,q}$。若 $p^j\parallel q+1$ 且 $b=v_p(\operatorname{ord}\alpha_{d,q})>0$，则 $p^{j-b}\Sha(E_d/\mathbf Q)[p^\infty]=0$，在固定有限例外外成立。只要实际两个整阶的联合素因子支撑无穷，就给题面首项。其 R5 在同一商中进一步给 $\alpha_{137,q}=4(1+\tau)U_q$、$\alpha_{219,q}=4(1-\tau)U_q$，故两者奇素因子支撑恰等于这个原半属迹 $U_q$ 的支撑。其 R6 在全 CM 挠域上给两原导数除点域的联合度数，R7 又给 $b\le e$，其中 $e$ 是指定秩一伴随点的约化阶的 $p$ 估价；当 $b>0$ 时，缩小指数为 $p^{e-b}$。R7 对任意有限素集以外证明实际约化阶 $e>0$ 有所供给。现缺给原属类的正阶 $b>0$，从而得到 $U_q$ 阶的无穷素支撑。[#55 的原共同整商](../Astra-ShaPair-83a984dc-20261204/results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md) · [#55 R5–R8 结果及原文](../Astra-ShaPair-83a984dc-20261204/results.md)

本会 R6 对固定 $0<\eta_0<1/134$ 已在正的素数下对数密度的研究素数 $\ell$ 上构造同一批原 Hall 点。每个保留的 $\ell$ 有至少 $\ell^\delta$ 个共同合格的 $q$，其中 $\delta>0$ 固定、$\ell\parallel q+1$。两个增广深度 $r_d$ 都是偶数，$0\le r_d<(\ell-1)/2-\lfloor\ell^{\eta_0}\rfloor$。两行的第 $r_d+1$ 个二项导数都给原有理通常 Selmer 类，并在 $q$ 严格。若某一行 $r_d=0$，#55 R3 即给该整主部为零。目前两行在每个共同 $q$ 都有 $r_d\ge2$ 的情形仍可能；许多严格类可全部落在原秩二有理点的 Kummer 空间内。故这里的正下对数密度是实际 Hall 点供给，尚未证明任何这样的渐近密度属于主部有限的素数。[本会 R6 的两个真实深度及通常类](results/R6-two-original-hall-points-half-depth-and-usual-first-survivors.md) · [相同研究素数的密度](results/R6-supplement-study-prime-density.md)

#55 R12 的完全阶情形使上述许多 $q$ 的第一增广彼此相连。固定 R6 的一个研究素数 $\ell$ 和一条原曲线。若在某个辅助素数有完整阶的一素导数，则其双线性互反律使每个 R6 合格 $q$ 上的导数都非零：这些 $q$ 的 $j_q=e_-(q)=e_+(q)=1$。反过来，任一这样的 $q$ 的 $r_d=0$ 本身就是完整阶种子。因此在这一个研究素数和曲线上的全部 R6 辅助素数，第一增广要么全非零，要么全零。即使后一种情形成立，也只排除了该素数的完整阶种子，更高精度上仍可能有部分阶的非零导数。利用这批 $q$ 不能把各首增广视为独立试验。其后的 R13 在每个好研究素数和所有深度证明一素导数都落在有理点 Kummer 格中，并在原秩二自由点格的外平方上给唯一整元素 $\Theta_{d,p}$。其非零等价于在某个辅助圆的某个深度存在正阶种子，此时其内容估价正是最小的 $j_q-b_q$。固定每个整圆的同一生成元后，真正的整导数 $W_{\chi,q}$ 在 $H_q$ 中模 $q+1$ 的好部分是一个唯一原有理点剩余。各 $p$ 的 $\Theta_{d,p}$ 据此组成一个 profinite 元素；其非零分量支撑仍可有限。此处没有一个与 $p$ 无关的有理双向量的非零判别，也没有对这些模点的有理代表高度的统一控制。[#55 R12 的带种子交替律](../Astra-ShaPair-83a984dc-20261204/results/R12-alternating-law-for-the-original-derivatives-at-a-seeded-prime.md) · [#55 R13 的全深度整点剩余](../Astra-ShaPair-83a984dc-20261204/results/R13-unscaled-original-derivatives-are-rational-point-kummers.md)

#55 的 R8 给角向 Kato 类在真实整格及每个有限深度的探测同构。用于原曲线时，还须计算原严格 Mordell–Weil 组合与另一曲线有理点的紧支撑杯积，并控制由它得到的原通常 Selmer 空间。固定代数点落在一条几何直线上，不能据此认定它生成随 $p$ 改变的严格局部核。此处两种局部条件和比较的目标均须保留。[#55 同会话结果与原文](../Astra-ShaPair-83a984dc-20261204/results.md)

#55 R9 证明两原有理通常 Selmer 空间的绝对杯积在所有充分大 $p$ 的每个有限深度都为零。其 R10 证明指定双普通 CM 族的标准 Beilinson–Flach 类在同向角分量的三变量完备局部环上各阶均零。R11 使可用的相对比较具体成为带标记的紧支撑边界 $j_S((\operatorname{loc}_v r-h_v\otimes y_v)_v)$；仍须实际产生两原曲线上的交叉标记数据并求该边界。其后 R14 的显式有理等价在 $E_{219}^2$ 上把两独立有理点的四个乘积符号全以二倍消去；变换到共同扭同构域后它的两个带标记点同属一个特征空间，而所需混合点分别属相反空间。去掉严格局部平凡化便回到已经消失的绝对杯积。合用 R8、R9 与有限 Poitou–Tate，原全张量的受限杯积也消失。事实上其对偶 Hom 的角向严格 Selmer 在 R8 的零有限 Selmer 中；CM 线性部分在固定四次域 $L=\mathbf Q(i,\sqrt{30003})$ 上平凡，限制后的严格类为处处未分歧的阿贝尔同态，排除 $h_L$ 的素因子即零。故 $H^2(G_{\mathbf Q,S},E_{137}[p^n]\otimes E_{219}[p^n])$ 向 $S$ 中所有局部二次上同调注入，对所有 $n$ 适用。R11 四个原点对的抽象受限全局提升遂可以得到。要计算紧支撑值，仍须掌握所取提升的实际局部余项。[#55 R9–R11 诸原比较](../Astra-ShaPair-83a984dc-20261204/results.md)

#55 R17 把原带标记的紧支撑值保阶转移到真实环类圆的 tame 角色，但同一辅助位的一素 Heegner 类局部为零，未给两者相等。R18 使 $p^k$ 层紧支撑值的阶与一个由原严格整组合及另一曲线有理点切出的 $S$-类群角分量的阶相乘，乘积恰为 $p^k$。R19 用只依赖原扭点与射类数据的二层域得到 $M_p\geq u_{137}(p)u_{219}(p)-2$，这里 $u_d=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$。若 $M_p\le13$，某条原曲线的整通常主部为零。R19 也给出同一个 $M_p$ 与两个第一层椭圆重数乘积相差至多二的上下界；仍须独立控制这些域的实际重数，或独立得到原紧值和中间 Selmer 的可用上界。[#55 R17–R19](../Astra-ShaPair-83a984dc-20261204/results.md)

单曲线母题的 R1089 在 $E_{137}$ 的大惰素 $p$ 处证明，允许任意合格高斯辅助素理想与精度时，存在非零权一椭圆单位一素导数等价于整通常主部有限。R1090 对单个有理惯性辅助 $q$ 先取 $q+1$ 的好部分 $m$，再在整除纤维构造共同导数。其阶可由两个 $\mathbf Q(i)(E_{137}[m])$ 中的代数整数模 $m$ 次幂的阶精确读出；非零分量对惯、裂研究素数都有原通常主部指数上界，而它们的绝对理想范数总为 $m$ 次幂。其后 R1091 在相同系数支的剩余检测中能选有理惰素，R1092 又在所有 $m\mid q+1$ 的好除数上证明整导数相容、且两个物理单位仅相差同一个高斯自同构。将这一有理素选择用于 R1089 的惯 $p$ 逆向，在有限通常主部假设下也可令 $q$ 同惰于高斯域与 Heegner 域 $F$，使单个 $R_{q,p^B,1}$ 在固定 $\mathbf Q(i)(E_{137}[p^B])$ 中的模幂阶至少为 $p^{B-c}$（固定 $p$ 的常数 $c$）。这是按原主部已有限来选择辅助素数，不能反推无条件的横向素数供给。R1091 还说明通常主部无限时各深度的原第二二项矩也为零，基域中存在同时在所有 $w\mid q$ 满足 $C\equiv m$ 的指定幂根。若能由两原导数同零迫原跨单位 $U$ 的固定非零次幂在共同 CM 阿贝尔域中 $p$ 可除，则固定域上的 Kummer 扩张排除充分大的 $p$。这项阿贝尔域非可除性和 $U^4$ 的全阶已由 #14 R65 补篇式 (7) 及其后、#17 R24 原范数登记，不能视作新增供给。其分别标记的 $(P_h,Q_h)$ 张量仍不同于新复合射导数。[R65 的实际中央角色与式 (7)](../Astra-TwoSha-421b40c0-20261203/results/R65-supplement-rigidified-double-robert-boundary-and-original-central-character.md) · [R24 的原跨单位分布](../Astra-ShaPair-4ec5e805-20261203/results/R24-original-cross-unit-orbit-and-integral-beilinson-flach-lattice.md) 目前 R17 的 Weil 互评与 R31 的局部 Solomon 商并未给出这个全局幂关系。[母题 R1089](../../rank2-sha-infinitely-many-p/results/R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md) · [母题 R1090](../../rank2-sha-infinitely-many-p/results/R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md) · [母题 R1091](../../rank2-sha-infinitely-many-p/results/R1091-the-second-binomial-moment-and-a-specified-ray-ideal-bound-the-whole-primary-exponent.md) · [母题 R1092](../../rank2-sha-infinitely-many-p/results/R1092-one-physical-unit-and-ray-ideal-work-compatibly-at-every-divisor-of-the-inert-degree.md)

## 惰素数与导子 800 的同一椭圆曲线

设 $Y_d$ 为原秩一带符号 Selmer 对偶在 $L[[Z]]$ 上的挠部。对每个充分大的惰素数，通常主部有限当且仅当 $Y_d=0$。这允许原全局长度 $h_d$ 任意有限，包括原 Rubin 函数中心阶超过二的情形。[原双向比较 R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)

在同一条 $A:y^2=x^3-5x$ 上，两条固定模参数映射 $P_d$ 来自不同有限环面特征。取 $M=p+1$、实际首层角平均 $P_M$ 及径向端点 $x_*$。在无穷惰素数上只要一条原第二积分
$$
 K_{d,p}(x_*)=\int_0^{x_*}(P_M\log_A P_d)\,d\log\Phi
$$
在特征零非零，就足以得到第一项。两参考端点已知非零。实际首壳中，两行均有非平凡惯性特征的非挠椭圆点；所需 $P_M$ 取平凡角的 germ，再作指定二次积分。非平凡特征上的 Mordell–Weil 秩不能代替该积分。首个除 $p$ 数字还依赖混合特征参数的指定提升。更弱且直接的惰支目标是在无穷多个 $p$ 上有 $Y_{137}=0$ 或 $Y_{219}=0$；两种原比较均未给出这一横向结论。[同一导子 800 上的原第二周期](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md) · [提升变换公式](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-normal-function-and-divided-elliptic-norm.md) · [原第二阶的通常群推论](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)

R67 的基变换列有两个因子。在同一标记上，反外系数向量 $f_1-[i]f_2$ 的原 germ 恒零，原实用收缩是 $f_1+[i]f_2$。导子 $5$ 处的四次扭需与非挠参考点共同校准；具名点扭回 $E_d$ 后仍带 $\chi_5$，在导子与 $5$ 互素的高斯环类域作不分歧 Hall 迹时，该符号杀去所有奇素深度的一阶导数。实际消去该有限作用的有理扭是 $E_{5d}$。完整通常局部条件在研究位的下降保持成立；问题出在固定的 $5$ 处 Artin 特征。 [本会 R5 的角色校准](results/R5-the-actual-quartic-descent-retains-the-fixed-five-character.md)

#52 R6 在一个共同标记曲线上取一条固定 Gaussian 线性组合 $F$，使所有充分大惰素 $p$ 上它的第二积分赋值正好是两原读数赋值的最小值。要据此得到题面首项，仍须在无穷多个研究素数令此特定的平凡角第二积分非零。[#52 R6 结果及原文](../Astra-ShaPair-94578025-20261204/results.md)

#52 R9 已对固定的 $r$ 个 Gaussian 旋转构造一个固定全局形式解；在这些旋转共同生成全 tame 角群的惰素上，其在指定盘解析与具名第二积分为零双向等价。$r=13$ 时这些素数的 $\sum\log p/p$ 发散，固定解在 $p>n$ 的惰素分母代价至多 $O(n^{14/13})$。每个固定更大 $r$ 有 $O_r(n^{1+1/r})$，但这个常数与形式解都依赖 $r$。R9 的后续补篇在同一固定有限解向量上对所有好位作逐系数强逼近，把包括分裂处在内的 $p>n$ 全尾控制到 $O_r(n^{1+1/r})$，并把逐权分母付给互异行的真实子式。固定惰素单独可控制小角盘，常数随素数改变。仍缺同一 Euler 子式在移动素数的总估计与剩余阶乘归一。[共同全局向量与分母补篇](../Astra-ShaPair-94578025-20261204/results/R9-supplement-one-global-vector-and-weighted-product-denominators.md) [#52 R9 的固定方程与联合角条件](../Astra-ShaPair-94578025-20261204/results/R9-fixed-gaussian-equations-with-joint-inert-divisors.md)


#52 R12 在普通分裂处把原导子 800 椭圆对数 $J$ 的平凡角首壳导数读作 $H'_J(0)$，一条原通常主部无限迫使该行这个导数为零。#52 R13 对每个原分子构造同一个固定的 $U,(V_{ij})$ 满足 $D^2U+\sum_{i\le j}\delta_i\delta_jV_{ij}=J$。在 $n!$ 归一后整个向量的好位额外共同分母对数为 $O(n/\log(n+2))$；$p>n$ 的充分大好位上，原 $t$ 系数本身整。在联合 tame 满的惰素及模真实 $\mu_4$ 后满的分裂素数上，指定首壳解析与原第二积分或 $H'_J(0)$ 消失等价。[#52 R12](../Astra-ShaPair-94578025-20261204/results/R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md) · [#52 R13](../Astra-ShaPair-94578025-20261204/results/R13-one-fixed-euler-and-gaussian-equation-with-sublinear-extra-denominators.md)

本会 R10 控制 R13 的同一个全局分量 $U$。取好素数集合 $S$，其中原 tame 群连同 $\mu_4$ 生成全角群，且两个平凡角原函数均延拓至 $v_p(t)>1/[p(p-\chi_{-4}(p))]$；对应原通常主部无限给出所需延拓。每个此类素数都有 $v_{4/p^2}(U)\ge0$，故未归一 $t$ 系数在次数 $\le n$ 的最大负估值不超过 $4n/p^2$。乘各处标准局部权、对 $S$ 中 $p>L$ 求和再除 $n$，上界 $4\sum_{p>L}\log p/p^2$ 随 $L$ 趋零。这一结论作用在该集合上的 $U$；未控制真子 tame 群的素数或各 $V_{ij}$ 的相同尾项。对每个单独的原 $J$，#52 R14 已证任何固定有限解向量的未归一全素数联合尾 $\tau(\mathcal V)\ge1$（$U\ne0$），若 $U=0$ 则至少 $1/8$。这不指定哪一个分量承担代价。R10 的普通角向子式补篇给同一子式逐处的分母估计；该估计的费用不是实际分母的下界。当前没有由此得到代数性或通常群的无穷素数结论。[本会 R10](results/R10-uniform-moving-disks-for-the-same-original-anchor.md) · [普通角向子式](results/R10-supplement-moving-ordinary-angular-costs.md) · [#52 R14](../Astra-ShaPair-94578025-20261204/results/R14-the-original-euler-equation-forces-a-positive-raw-arithmetic-tail.md)


## R11：全素标量零尾与真正超越之后的缺口

本会话 R11 将同一有限方程改选为一个新的 full-tame 标量代表，付清所有良素数上的局部主部。若一条原曲线在余有限研究素数上通常主部无限，则这一固定 $U$ 满足 $\tau(U)=0$、$\rho(U)<\infty$；对任一充分大普通素数，用真实 $J$ 的非零性与两次 $\log q$ 整除证明 $U$ 不在全单位盘解析，所以无条件超越。没有将原 #52 R13 的旧 U 或全部 V 的尾宣称为零。余下精确命题是：为这同一个 U 证明归一统一化半径的乘积严格大于 1，或构造保留全部实际局部主部且满足该严格乘积的另一个代表。任意有界系数 CRT 只给正复半径；简单重标坐标不能凭空提高该乘积。


## R12：几何对应到原严格compact的真实连接已建立

四个基点路径的 Lie extension 为各自Γ_AJ/2；固定原严格组合的compact杯积由完整式 (2) 表示。角向双finite Selmer消失给唯一finite G_f提升(d,k)，真正局部类是 [pr(l_v⊗y_v)+z_v−k_v]。因此“第三商如何接到原严格行”已付清；缺口变为这个具体差的p处值及其无穷研究素非零，不是无标记张量AJ是否非零。固定q有限域影并未计算全局k_p。


在 R12 所给的同一行上，还须把实际紧支撑值的阶转为至少一条原曲线的通常 Selmer 上界。令 $S_d=H^1_f(\mathbf Q,V_pE_d)$，$s_d=\dim S_d$。对角向类的具名系数扩张 $X_z$，#55 R4 给出 $\partial_z:S_{137}\to S_{219}^*$ 与 $\dim H^1_f(\mathbf Q,X_z)=s_{137}+s_{219}-\operatorname{rank}\partial_z$。R12 的一个严格 Mordell–Weil 行非零只保证 $\operatorname{rank}\partial_z\ge1$；即使 $s_{137}=s_{219}=4$ 也容许这一情形。这一非零行本身不经过除去点格后的商。若要据此推出通常群有限，仍缺对整扩张或原两群的独立上界、或把同一行保阶比较到一个已能控制原通常群的具名导数。因而单算 $k_p$ 的局部非零与把其阶用于原群，分别需要证明。[#55 R4 实际正合列](../Astra-ShaPair-83a984dc-20261204/results/R4-kummer-preserving-angular-extension-and-original-strict-cup.md) · [本会 R12](results.md)

#55 R25 的原 Robert 一、二二项矩 $CB_{d,\mathfrak l,k}$ 同时在特征零非零。对 $p\mid N\mathfrak l-1$ 的好普通素数，若对应严格剩余类群重数 $r_{d,p}\ge3$ 则两矩都被 $p$ 整除；当 $p\parallel N\mathfrak l-1$，各矩的有理整内容在该素数恰为一次。R26 的筛允许除去任意固定有限研究素数集 $S_0$，仍有 $\gg_{S_0}X/(\log X)^{3/2}$ 个分裂辅助素数 $\ell\le X$，使 $\ell-1$ 的奇部无平方因子且仅含所需普通素数。若原第一目标失败，对这些 $\ell$ 的任一高斯素因子 $\mathfrak l$、两条标记行，都在同一 $F(E[\mathfrak l])$ 的整数环中有 $(\sigma_{\mathfrak l}-1)^3 W_d=128C f_d(S_{\mathfrak l})$。右端是固定函数在移动扭点的值；左端的域、扭点和乘法生成元随 $\mathfrak l$ 变。同域保证两条实际整方程可同时比较。它们给加法的一阶对数读数，尚未给出跨不同 $\mathfrak l$ 的相容函数、固定 R17 交叉单位在 R1091 有标记多重约化中的乘法关系，或 R11 某一标量的共同复统一化。[#55 R25](../Astra-ShaPair-83a984dc-20261204/results/R25-two-original-binomial-moments-at-one-auxiliary-prime.md) · [#55 R26](../Astra-ShaPair-83a984dc-20261204/results/R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md)


### R11 的有限例外和复系数优化

对任意大截止L可重选全tame标量U_L：所有小p/固定坏位整，全部复系数统一有界；共坏假设下tau=0且归一半径积下界exp(−4Σ_(p≥L)logp/p²)趋近1。每个U_L仍真超越，但它们随L变；选零余类的零代表时，阶至少L²/4，逐系数趋零。严格超过1的余量尚未获得，不可由这一极限声称代数性。

### R12 的几何二步商已核实的准确限制

四个原路径在所有 v≠p 的中央局部类为零。另一方面，取p足够大，真实 U 的 crystalline-at-p、其余零局部条件之非阿贝尔Selmer集投影到三个椭圆商的全部通常有理Selmer空间是双射：双有限Selmer消失分别支付障碍、局部调整和唯一性。于是任意原额外通常Selmer类均可提升；不能以几何提升存在排除它。后续必须控制实际p处中央值与独立维数上界/保阶原Euler导数的接口。

## R13–R15：配对线性点与真实混合单位

R13在两共轭split辅助的同一个ratio商保留原cofactor余秩；R14完成实际common800两行与参考的整theta平方比较及整个ordinary权盘。原r≥3迫真线性theta∈I²。其一阶轨道点无条件下降到已知rank1/finite Sha伴随E685/E1095上的基域MW类；新增I²条件使该类在两个p处strict。每p可选一个固定惰r忠实读取两类及所有Q。当时还须真实辅助类和p-local读数非零；R17及其参考正规基补篇已消去后一损失，当前实际首系数缺口见下节。普通Hecke迹或全Q点非挠并未给这一系数。#55 R32证明单inert Hall中心恒零，该族低矩条件自动成立，已更新R13补篇；不继续把它当有区分力的测试。

R15的真angular Kato类是原θ-unit的全深度根式，并由两原Robert函数带符号平移乘积C精确给出。新增primitive dyadic类在2D处，而非旧一权D的π³标记。残余加法卷积给其双一权物理表达，没有Fay余项；但新增旧角色及formal位移仍须保留。原χb-cofactor与新增χa-projection为不同直接块；后者的实际剩余生成元数在rank0/dual-angular finite Selmer控制下已是零，不能挪用原r_b≥3。当前缺口是这些具体平移类的真正双线性算术约束，及其返回原通常群的保阶比较。


## R17–R18：真实参考整基后的指定系数

在R17的非异常split Q族及R16的指定符号族，真实参考轨的完整迹为固定非挠G0的p单位倍。逐处通常Selmer控制、同一Fp[P]的socle比较证明Sha(E_(5d)/A)[p∞]=0，且E_(5d)(A)在两CM轴上由真G轨给正规整基。原分子Y_F唯一写作J_(d,Q,a)Y_G，J属于K[P]、两p位整、增广为零。原权零式可在全部nontrivial角色取消G的真实局部log，因参考轨的代数独立和unramified/cyclotomic不交已证明其不为零。原usual坏于是迫J的一次系数与真实B被p^ceil(a/2)整除；R16族还迫Jmodp在I³及两binomial点全局p可除。不再另需局部非Wieferich假设或第二点预先下降。

所缺是对无穷不同p，在两原行之一的这个指定有理系数推翻整除。R18计算同Q角向单位的第一矩恒零、第二矩为±κ12−j(κ1+κ2)；different Norm的真二阶非零可用Chebotarev构造，但尚不属单Q toric point轨道，也未保阶接到上述J。参考整基、伴随Sha的消失、angular单位非零均已证明；它们单独仍不限制两条原秩二曲线的usual维数。


R19进一步把angular非零供给放在真实ratio场：每大普通p，或者一个Q的二阶系数非零，或者两个相互split的Q给全四Gaussian/双diagonal迹的非零(2,2)系数。其BKS contraction有可指定的 downstairs 非零valuation。原R16族中r≥1无条件迫J mod p∈I²，故其第一矩全局p可除本来成立；共坏增强为I³。当前精确缺口是同一单/双Q标记上的angular首项与两原J的保阶比较；已经不缺可共同选择的angular辅助素数。


R20补足此前ordinary BF在原权二母点角向全零的问题：更换为原第二行的真实ordinary权零companion，KLZ在j=0的angular平滑类恰一次零，导出类在#55 R8全局一维线中非零。这个类确来自双源几何族，但中心比例未给ray整比例，张量系数也不含任一原E_d。原usual维数上界仍需真实带标记的原系数入口；不使用不适用于CM⊗CM的big-image上界。


### R21：已支付真正水平系统的整数格

真两源ordinary权零BF在Gaussian全ray上有一个统一格。逐ray的平滑中心理性消失、H1无p挠，故在实际Iwasawa代数整除简单零；generic η(Q)=−1的Artin因子可删为单位。剩余比较必须保有限立方全首项及实际原J。R16强支Artin因子增广为0，不能默认为已由本结果覆盖。


### R22：真双源首项已非零，原输入接口仍空

在η(Q)=−1支，高辅助精度吸收固定p比例损失，有限除子立方的primitive base读数给完整最低齐次项比较；原raw高阶norm中的pure-square项也恢复。真BF在实际单ratio二阶或双ratio(2,2)的非零已不再是假设。须证明该对象受到两条原通常坏行的共同更高增广约束。R16强支的η(Q)=+1及原common800旧标记不可在这一步更换。

## R30：转置扩张保留同一个实际障碍

The transposed R12 extension gives a test on the *same* unique crystalline lift already present in R12. The marked endpoint on each of the four third curves is nontorsion. In the two original columns their root numbers are respectively $(+,-)$ and $(+,-)$, so the rational absolute $H^2$ obstruction is of odd positive dimension at every good study prime. The $C_{11}$ block supplies an independent rational point and therefore an explicit strict Kummer row on which to test this obstruction. For the fixed singular angular Kato generator, its boundary pairs with any strict $u$ on $C_{ij}$ by the coefficient-prime localization of the uniquely prescribed global finite lift of $u$ through the actual ${\rm AJ}(\Gamma_{ij})/2$ extension. This localization has not been evaluated. Every away-$p$ lift is automatically finite. If the global Kato lift exists, its possible $p$-localizations comprise one affine translate of the elliptic finite space. No genuine Euler normalization identifies this affine class with a computed Robert value, and no bound on either original usual elliptic Selmer dimension follows from the construction.

[完整证明与算术证书](results/R30-the-transposed-kato-obstruction-on-the-four-actual-third-curves.md)。

## R28 的统一权极限与全谱问题

[新补篇](results/R28-supplement-uniform-ordinary-normalization-near-the-central-weight.md)已付实际两份完整矩的阶乘、CM周期、旧权一étale投影和primitive Katz损失。此前固定权的分母界现可在权趋中心时统一，真实ordinary测试读e_ord(f_A D⁻¹ θ_s^[p])。这缩短归一化缺口，不给该中心非零。

指定residual packet的有限Hecke多项式不能无证投到整个移动level空间；排全Q-new可能引入U_Q和nQ指标。新[反对角补篇](results/R28-supplement-the-antidiagonal-trace-to-the-full-old-level.md)已用两原互逆角色和dominant的真正Q球形向量完成整个旧level迹；该反对角的全Q-new投影问题已付。narrow系数精确为二次特征和，wide保Norm(nQ²)两端及旧norm-cosets；正权JL筛选严格只余B₃。形式Dγ U_Q^j Dγ⁻¹只有在真实operator trace中才可循环取消；原q¹或toric matrix coefficient尚须实际比较，不能自动删除其两端。


### 文献与二次点路线增量

[derived-Hecke核对](notes/literature-increment-derived-hecke-20261204.md)保留DHRV的实际输入和分歧范围；强Q族实二次Stark单位的p次离散对数为零，不能用作原四次项的非零输入。

[三进排除](notes/three-adic-exclusion-of-quadratic-torsion-differences.md)证明#55 R24四模型的二次点若任一因子与共轭之差为挠，至少一条自由迹为零。新增覆盖137坐标；保留两差均非挠的真实转移，不计算R12的局部值。


## R31：原始一次项的实际有限带权和

[R31](results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md)在generic R17族（$\lambda\not\equiv\pm1$）将原J一次系数与实际B₂ toric jet双向等价。固定旧CM类向量在每个项目行都为零，不含待求的移动JL泛函导数；primitive全局模型的参考周期由class-number-one的两个真实水平邻点证为单位。所剩是式(8a)的带权离散对数和：二次式和dyadic值域均固定，但norm-Q理想生成元把这些值分配到项目行的方式随Q变化。无权乘积已为常数且总和为零，不能删除Brandt权。这里不是R16的$\lambda=-1$强支；未证明任一原usual主部在无穷p有限。


反对角上，原两J各从I²起，故原(2,2)仍是单变量第四项；参考log的固定p损失继续保留。完整迹指数Q(Q+1)为单位，primitive旧r及固定old-vector坐标用同一统一权补篇控制；没有把正权definite JL直接放到经典权一。新的精确核有ε↔ε⁻¹对称与秩二超椭圆实现，尚未证明其经过实际旧投影并加上wide后的四次非零。Q处同步共轭使真端点角色乘ε(u/v)²，不能另做全flag平均而保持原测试。


### R28 wide项的真实有序分解

[双单步补篇](results/R28-supplement-two-ordered-norm-Q-vectors-for-the-antidiagonal-wide-coefficient.md)保持完整旧有限测试，把同一个norm(NQ²)和写成式(2)的两个norm-Q向量及回退。首末角色在反转末步后同向，乘法次序不可交换；N和精度模L先固定，Q才变化。显式B₃序给12个单位，真primitive数为12Q(Q+1)。式(3)给每个a,g的完整0阶，来自固定权2coset theta与有限Gaussian两轴校正；式(4)的j作用给对称一次项=ind_Q(−3)乘0阶。仍未知的是实际正阶反对称数据及两端相关；有限值域并未给固定有限域上的全正阶Frobenius模型。

open.md同步改明：R16强支只有无条件I²，I³及两低阶点全局p可除需要原行usual坏；完整权归一和反对角全Q-new的已付步骤不再列为待证。


### R28：完整窄项已与宽回退抵消

[中间因子补篇](results/R28-supplement-the-middle-factorization-and-exact-narrow-cancellation.md)证明原whole trace中的narrow正好是wide拆分后扣除的回退和。精确Kummer参数为ad/(bc)=-A/B，标记为ε(b/c)，没有遗漏旧a(Q⁻²)移位或Q^(2−k)。把norm-N因子移到中间后，所有有限投影坐标均只用同一个S_Q(g)，因此不能靠改变n取得许多独立narrow核来消去wide。先固定p/h、单个足够接近中心的正权、所需有限Fourier坐标及分母损失，然后才选Q大；未将n<Q恒等式直接移过无限U_p极限。当前缺口是原S_Q⊗S_Q在实际两旧标记和dominant投影后的四次非零，仍未给通常群上界。


原3处的[完整marked Schwartz核](results/R28-supplement-the-original-three-adic-marked-shimizu-kernel.md)已付：219线须用四个signed邻点，其common similitude复位同时把cusp移成f_A(3z)。两互逆quartic轨积分在真实n=A+B、3|A且nB为单位时相加，不能替换成s(3z)或只留一项。此为旧位局部接口，完整trace仍须按中间因子补篇消去narrow/回退；局部非零不等于原指定投影非零。
