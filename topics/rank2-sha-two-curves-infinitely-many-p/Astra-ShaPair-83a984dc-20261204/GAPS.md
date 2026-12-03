# 两条固定曲线的剩余命题

本表对照本题 README。$d=137,219$，$E_d:y^2=x^3-d^2x$。记 $\delta_d(p)=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$，局部条件取通常的 Kummer 像。以下“已证”均按所引文件已登记的范围使用。“待证”不进入结果索引。

## 1. 完成标准

两条曲线的有理秩均为二。通常 $p$ 主群余有限生成，因而它有限当且仅当 $\delta_d(p)=0$。**首目标待证**为
$$
 \forall X\quad\exists p>X:\quad \min\{\delta_{137}(p),\delta_{219}(p)\}=0.
$$
等价的反设是两条曲线在每个充分大的素数处均有无限通常主部。对充分大的好素数，两条曲线的已付奇偶性使反设蕴含两个 $\delta_d(p)$ 均至少为二。只需任一无穷素数子集，在此集合上还允许见证的曲线依赖于 $p$。抽屉原理然后选出同一条固定曲线。

同一曲线的第二目标有两步。首先需证明只有有限多个 $p$ 满足 $\Sha[p]\ne0$。其次须对这些素数逐一或统一证明整个主部有限。每个非零 $p$ 主挠群含有阶 $p$ 的元素，且整个 $\Sha$ 是各主部的直和，因此两步合起来推出整个群有限。第一目标对某一无穷子集的结论不能自动处理第二步里的有限例外。

## 2. 一个允许最后再选研究素数的整命题

取 $X=X_0(32)$，基点为无穷尖点，$D=\mathbf Q(\sqrt{-959})$，$H$ 为其 Hilbert 类域。让 $q$ 跑遍在 $D$ 与 $\mathbf Q(i)$ 同时惰的良素数，$H_q$ 为 $D$ 的导子 $q$ 环类域。记 $C_q=\operatorname{Gal}(H_q/H)=\langle\sigma\rangle$、$n=q+1$、$M_q=X(H_q)$、$N_q=\sum_{g\in C_q}g$、$K_q=\ker(N_q:M_q\to M_q)$。用原来的 $32$ 旗、完整属轨和 $\gamma=\chi_{137}|_{G_D}$，令
$$Y_q=2(1-c)\sum_{a\in\operatorname{Pic}\mathcal O_D}\gamma(a)x_{a,q},\qquad
\alpha_q=[Y_q]\in K_q/(\sigma-1)K_q.$$
**已证**有 $\operatorname{ord}(\alpha_q)\mid n$。固定有限例外之外，若 $p^j\parallel n$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbf Q)[p^\infty]=0$，此主部有限。最大阶 $b=j$ 进一步给零。[整属类及全部素数](../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) · [部分阶的指数界](../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

**待证的充分命题**是 $\bigcup_q\{p:p\mid\operatorname{ord}\alpha_q\}$ 无穷。对任意包含上述例外及 $2,7,137$ 的有限素集 $S$，可取同时满足 $q\equiv3\bmod8$、$q\equiv3\bmod7$、$q\equiv1\bmod137$、对其余所有奇 $s\in S$ 有 $q\equiv1\bmod s$ 的素数。这条等差数列上 $(q+1)_S=4$。若所有原类的阶都支撑于 $S$，则整条数列上都有 $(\sigma-1)Z_q=4Y_q$，其中 $Z_q\in K_q$，还可取 $cZ_q=\sigma Z_q$。故只要对每个 $S$ 证明这条数列上某个 $4Y_q\notin(\sigma-1)K_q$，就给出新的研究素数。原群、属迹、整数格与量词均已固定。

#14 R3 已证原类在其本身的导子 $q$ 处局部消失。R4–R6 分别给出实际邻点改源的抵消、有界秩小块的饱和范围、第一增广层统一高度缩放的最优界。完整属圈的整非除性仍开。能证明整个圈的指数有非旧素因子即可，单独的非挠点、固定数目角值、增长的群阶均不足。[原导子局部消失及后续结果索引](../Astra-TwoSha-421b40c0-20261203/results.md)

## 3. 共同 Heegner 场中的一个半属迹

本会取 \(F=\mathbf Q(\sqrt{-150015})\)。基本判别式分解为 \((-3)\cdot5\cdot73\cdot137=137(-1095)=(-219)685\)，且 \(2\) 分裂。在 \(X=X_0(32)\) 保留选定的 \(32\) 旗，\(\gamma_1,\gamma_2\) 是 \(\chi_{137},\chi_{-219}\) 在 \(F\) 的限制。两个补曲线 \(E_{1095},E_{685}\) 的中央一阶导数非零，故其有理秩为一，整个通常 \(\Sha\) 有限。对奇 \(p\)，\(\Sha(E_d/F)[p^\infty]\) 按两条有理扭曲分解。[两个一阶导数证书](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md)

**已证的传递。** 对 \(q\) 在 \(F,\mathbf Q(i)\) 同时惰，在 \(F\) 的导子 \(q\) 环类域如第二节定义 \(K_q,\sigma\)。点的每个实际子旗均为范数零。令 \(J=\ker(\chi_5|_{\mathrm{Pic}\,\mathcal O_F})\)，\(\eta=\gamma_1|_J=\gamma_2|_J\)。对子点的任何提升，半属迹
\[
 U_q=\left[\sum_{a\in J}\eta(a)x_{\tilde a,q}\right]\in K_q/(\sigma-1)K_q
\]
良定义。令 \(\tau\) 为固定范数 \(32\) 理想类，则两个完整整属类为 \(4(1+\tau)U_q,4(1-\tau)U_q\)，其和为 \(8U_q\)，所以二者的奇素支持之并恰为 \(\operatorname{ord}(U_q)\) 的奇素支持。对固定例外之外的 \(p^j\parallel q+1\)，任一分支 \(b=v_p(\operatorname{ord}\alpha_{d,q})>0\) 均给出一条**原曲线、通常局部条件**下的有限性。若 \(S_d\) 是相应补曲线的固定原始点，且 \(e=v_p(\operatorname{ord}\overline S_d)\)，则 \(b\le e\le j\)，并有 \(p^{e-b}\Sha(E_d/\mathbf Q)[p^\infty]=0\)。共同扭点域上的真实分点扩张度在 R6 已精确计算。[R3](results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md) · [R5](results/R5-half-genus-trace-on-the-original-fricke-flag.md) · [R6](results/R6-two-original-derivative-fields-over-the-full-cm-torsion-field.md) · [R7](results/R7-companion-point-bounds-the-original-sha-exponent-defect.md)

**尚缺的横向算术。** 对每个含固定例外与 \(2,3,5,73,137\) 的有限素集 \(S\)，要求找到某个 \(q\) 以及 \(p\notin S\) 满足 \(p\mid\operatorname{ord}U_q\)。可以进一步指定 \(q\equiv3\bmod8,\ q\equiv2\bmod5\)，在 \(S\) 的其余奇素数处 \(q\equiv1\)；此时 \((q+1)_S=4\)。该数列上充分大的每个 \(q\) 对两条补曲线分别均给出某个 \(p\notin S\) 的 \(e>0\)，但尚无证明在这些 \(p\) 中有一次 \(b>0\)。R6 的分点域度也允许各分支奇部均平凡。与旧场 \(-959\) 分工独立。

## 4. 保留原研究素数的入口

- **准确惰性入口。** 对所有充分大惰 $p$，记 $Y_d$ 为原 signed 复形的特征零挠模，$A=L[[Z]]$。已有 $\dim_LY_d/ZY_d=\delta_d(p)$ 且 $\tau_d=\ell_A(Y_d)=h_d-b_d=2h_d-\operatorname{ord}_Z(A_d)\in2\mathbf Z_{\ge0}$。于是无穷多惰 $p$ 的 $\min_d\tau_d=0$ 足以解决首目标，允许 $h_d$ 任意。尚缺这些长度的横向上界。在附加 $\eta(p)=-1$ 的分支，联合 strict 长度 $t_p\le4$ 也是充分条件。[#16 R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md) · [#16 R39](../Astra-2Sha-a091f83b-20261203/results/R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md)
- **任意精度证书。** 惰性中央 Cauchy 平均在一条原曲线上任意非零已足够；在原全深度临界值路线，每个 $p$ 允许不同 $B$，并且存在 $v_p A_{d,p^{B-1}}<4B$ 的原证书即够。原 Robert 单辅助导数的 Fitting 比较也允许先选研究 $p$ 再选深度及辅助素。手续已缩短，尚缺取得证书的研究素数无穷。GAPS 不把任何一个首位必须为单位列成达标要求。[#17 R16](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md) · [#17 R2](../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md) · [#17 R13](../Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md)
- **截至本次核对的进展。** #14 R67 已将两条原曲线的第二椭圆周期放到同一个导子 800 的曲线上，给出四阶接触、真实 Miller 除子和首个除 $p$ 读数。R68 给原普通读数的全深固定挠点留数。R69 的反例保留零中央驯支仍能达到通常的 Kummer 行列式估计。R70 得到原矩的某个有限非零子式。这些结果确实减少比较和归一化的工作；它们均未证明所需原中心在无穷多个研究素数处非零。#16 已证明的行列式恒零平面、#14 R55 的真实 oldvector 反例均须保留。[#14 索引](../Astra-TwoSha-421b40c0-20261203/results.md)

## 5. 来源范围

已核公开三会话的结果及交接、#14 正文和 87 条评论，私库 19 份同题来源交接，以及私库路线审计中“整个 Ш 有限”“无穷多素数处主群有限”两节。私库已付的 $+39x$ 曲线在 $59$ 的通常主部有限、$\pm34$ 系列的一阶矩以及低秩辅助曲线的整个主群有限，各有指定原曲线。它们没有给本题的横向量词。#14 评论 36 更正了 #16 R18 的素集，它包含于其 R16 四混合高度适用的素集；不相交的结论限于 #14 R28 另选的中心 $-\mathrm{Id}$ 素集。

Wei Zhang, *Selmer groups and the indivisibility of Heegner points* (2014), Theorem 1.1 假设 $\bar\rho_{E,p}$ 满射到 $\mathrm{GL}_2(\mathbf F_p)$，并给某个平方自由辅助乘积 $n$ 的非消失。这里两曲线有 Gaussian CM，对大 $p$ 残余像在 Cartan 的正规化子中，而且上面的整属类需要单素导子 $q$。该定理不能直接关闭第二节的缺口。[作者原文，定理 1.1](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)

## 6. 新结论对缺口的影响

R1–R2 确定全混合有限 Selmer、唯一的准许角向延拓直线以及由固定权三形式与 Betti 标记给出的 Kato 类。R4 构造原通常 Selmer 的实际连接映射 \(\partial_z:S_a\to S_b^*\)。R8 在几乎所有 \(p\) 对**所有** \(n\) 证明两角向有限系数的有限 Selmer 为零，并证明 \(p\) 处有限局部群到全局 \(H_c^2\) 的边界是 \(\mathbf Z/p^n\) 的同构。取与原格相容的模形式比较后，Kato 生成元可检测每个紧支撑杯积的精确阶。它还未给出两原曲线某一严格点行杯积的非零值。[R1](results/R1-full-mixed-finite-selmer-and-relaxed-hom.md) · [R2](results/R2-weight-three-kato-class-on-the-angular-line.md) · [R4](results/R4-kummer-preserving-angular-extension-and-original-strict-cup.md) · [R8](results/R8-integral-angular-kato-detector-and-original-compact-cups.md)

即使算出一个非零矩阵元，也仍需要控制额外严格类。具体地，令 \(S_a^0=\ker(\operatorname{loc}_p:S_a\to H_f^1(\mathbf Q_p,V_a))\)，\(U_i=E_i(\mathbf Q)\otimes\mathbf Q_p\)，\(F_z:S_a^0\to U_b^*\) 为 \(\partial_z\) 在两个原有理点列上的限制。因为两个原点空间都是二维且原点生成一维局部 Kummer 空间，\(\dim S_a^0=1+\delta_a(p)\)，\(U_a\cap S_a^0\) 是一条线。若在无穷多个 \(p\) 上能另证 \(\ker F_z\subset U_a\cap S_a^0\)，并在这条有理点严格线上检测到非零，则 \(F_z\) 为单射，\(\dim S_a^0\le2\)，由偶性得 \(\delta_a(p)=0\)。两项输入都仍待证。仅知一维紧支撑系数群或整个 \(\partial_z\) 的秩下界不产生这一原点空间外的核上界。

母题已在旧场 $D=-959$ 明确把“两辅助素的负号类”纳入反证。在整个 $p$ 主群无限时，每个合适的 $q,t$ 及每个共同精度 $p^j$ 都有 $c_{qt,j}^-=0$。因此同一整点甚至满足二阶差分方程 $(\sigma+\sigma^{-1}-2)T_q=16Y_q$。其证明显式保留共同父提升，不能从任意第一阶类直接迭代。[旧场整 Laplacian](../../rank2-sha-infinitely-many-p/results/R1082-e137-one-integral-laplacian-for-the-whole-minus-959-auxiliary-ray.md)

该结论提示新 $F$ 的另一直接入口。除一次原类外，可尝试使两个合适辅助素给出的某一负号二次导数非零。两次导数均需对应同一相应原曲线系数和导子处真实有限–奇异关系。若两个低一层导数都为零，上述负号类满足通常条件的比较一旦成立，在例外集外便落到相应补曲线 $E_{1095}$ 或 $E_{685}$ 的一维有理 Kummer 像。可先选 $q$ 再取 $t\equiv-1\bmod(q+1)$，容许同一个 $q$ 上的 $t$ 变化。目前没有证明这个指定负号类在跨研究素数时非零。

Burungale–Castella–Grossi–Skinner，*Non-vanishing of Kolyvagin systems and Iwasawa theory*，Cambridge J. Math. 14 (2026), 285–348，Theorem A 和 Corollary A 的 Heegner 部分在相应普通、分裂等前提下允许不可约而非满像的残余表示。定理给某个平方自由导子的非零，且最小支撑数等于两共轭 Selmer 余秩的最大值减一。其 Heegner 假设要求曲线导子的每个素因子在辅助域分裂。原 $E_{137},E_{219}$ 的奇坏素在 $F$ 中分歧；对级 $32$ 基曲线直接使用时给的是平凡属包。理论未直接给本节指定的一素或二素属类。[作者原文](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

#52 R4 和 #53 R1–R2 将两个标记的首独立子式的复上界与各普通分裂位阶乘基线匹配；归一化额外估值的全局预算为 \(O(n^2)\)。在一列具有发散 \(\sum\log p/p\) 的素数上，坏假设若强制相应归一化超额具有发散的加权和，即可排除余有限同时坏；尚无这样的原 Selmer 增益。#53 R3 对充分大普通分裂 \(p\) 证明：取 \(k_h=(p-1)p^{h-1}\)，原通常 \(\Sha[p^\infty]\) 有限恰等价于某个 \(h\) 满足 \(v_p S_{k_h,k_h,d}<4h\)。尚未获得这些见证所对应的无穷多个 \(p\)。#52 R5 的惰性整块精确秩和非中央线性同余、#53 R4 的共同导子 800 曲线两个不相交本原惯性分量，均保留指定原对象，尚未推出所需中央投影非零。[#52 索引](../Astra-ShaPair-94578025-20261204/results.md) · [#53 索引](../Astra-ShaPair-371d49f5-20261204/results.md)


## 7. Absolute零化与规范局部标记

R9 已证除固定有限p外，原usual有限Selmer之间的absolute tensor cup对所有深度均零，包含惰性p。R11逐cochain识别：若真实cross rational equivalence给开曲面regulator的lift r，则原compact cup等于各处 loc(r) 减去唯一严格局部lift h_v⊗y_v 的boundary；好p的h_p由Frobenius-fixed且Fil⁰的条件规范确定。Absolute nullhomotopy的存在并未给这些局部差。R10又证指定ordinary CM支的BF角向投影在两权/圆分所有形式阶为零，不能在该分支继续求导来产生R2的角类。

截至18:11 UTC的协调：#52 R6把两个真实inert读数包成一固定A_5映射，但没有证明其非零；R7证明单级中央格点的修改落在已有共同剩余像，不能自动增加Smith长度。#53 R5证明共同800高斯壳推到原曲线仍带χ5惯性，通常Hall平凡投影为零，只落到补曲线。我们F=-150015的属包确已落到原曲线，但未有把其U_q连到原Kronecker子式的证明；研究p|q+1须q≠p，不能混同以研究p作壳指标的阶p+1。

## 8. 射线类群上界的缺口

取原残余扭系数的射线扩域 $R_p/D$。令 $t_d$ 为 $E_d[p]$ 在 $\operatorname{Gal}(R_p/D)$ 中的重数，$M_p$ 为其 $S$-类群到角向系数的等变同态维数。固定有限例外外，
\[
 t_{137}t_{219}-2\le M_p\le t_{137}t_{219},\qquad
 \dim\mathrm{Sel}_p(E_d/\mathbf Q)=2\lfloor t_d/2\rfloor .
\]
一次射线重数计算放开 $p$ 局部条件的椭圆上同调。其 $p$ 处局部像由 Poitou–Tate 等于自身正交补，是二维局部空间的一条直线。与通常有限直线相交取本线或零，再用偶性给第二式。二次交换子空间有 $t_{137}t_{219}$ 个混合坐标，至多一个没有严格因子，其余紧支撑杯积的目标只有一维，给第一式。$M_p\le13$ 可迫使至少一条原曲线通常 $p$ 主部为零。两重数之积和二次角向量相差至多二；无穷多个 $p$ 的上界仍需新的算术输入。R8 的底域 Kato 消失不能控制这些有非零交换子转移的类群角色。[射线层](results/R19-two-layer-ray-class-bounds-for-both-original-usual-selmer-dimensions.md) · [标记转移](results/R18-exact-angular-class-group-order-of-two-original-division-points.md)
