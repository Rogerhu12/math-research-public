## 2026-12-03 23:23 更新：有限位分母已付

R69整性补充证明原raw数组在所有良素处整（包括inert），固定坏位的n阶minor代价O(n²)。因此剩余不是其他良素分母失控，而是需要**同一个已证非零的原子式**同时满足足够强的复上界，以及由两原usual无限推出的超出Kummer基线的额外除性。R70矩形满行秩与连续方子式上界仍不能互换。

## 当前全局缺口（2026-12-03 23:00 台北）

令 $\delta_{d,p}=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$。题目的完整量词是对每个有限素数集 $S$，存在 $p\notin S$ 使 $\min(\delta_{137,p},\delta_{219,p})=0$。两条新路线各自移去了一项原有依赖。

1. **惰素数。** #16 R42 证明原通常有限恰当 $\tau_{d,p}=2h_d-\operatorname{ord}_Z A_d=0$，允许 $h_d$ 任意。#17 R16 与本会 R67 主文及二次原函数补充把一个充分条件化为同一固定权二椭圆映射的指定二次积分 $K_{*,d,p}\ne0$。原分子的一次 Heegner 投影为挠点，参考的一次积分非零，原平方比较中的分母与周期已付。原强首位又是指定混合特征标架内的除 $p$ 椭圆范数；同一特殊纤维的其他提升可改变此位。所缺是无穷惰 $p$ 上至少一个原 $K_*\ne0$ 或较弱的 $\min_d\tau_{d,p}=0$。#16 R50 在 $p\equiv7\bmod20$ 找到不随 $p$ 更换闭点的整对偶基，解决局部测试向量选择，尚须两原源至少一条在所需阶的配对非零。#17 R27–R31 的真有限线、两点相对边界及 Solomon 分解保留各自的端点和 Tate 角色。
2. **分裂素数。** 在两符号相反的普通支，#16 R45/R46 证明某个 $h$ 有原 $C_h\ne0$ 等价于至少一个通常主部有限。#16 R51 将原纯首位降到阶 $p$ 点的三项固定函数迹。本会 R68 随后将全深度纯项和混合项都化到 $\sqrt d\,\mathbf Q(i)$ 中只用固定 tame 标点的数组 $S_{k,l,d}$，消除了移动分点域和 Igusa 周期。在 $k>0,\ l\ge0,\ (p-1)p^{h-1}\mid k,l$ 上，原两个 Euler 因子与整局部类给 $v_{\bar\pi}(S_{k,l,d})\ge(2+\delta_{d,p})h$。两条同时坏迫两行所有指定项均含 $p^{4h}$。故在无穷 $p$ 的任一行找到违例即足够；更弱地，精确七项组合给某一深度 $C_h\ne0$ 即足够，$h$ 可随 $p$ 变。
3. **跨素数。** 两条充分路线都还允许除有限多个外两原通常群同时有正余秩。惰素二次积分需要指定原点、角平均和 $W_2$ 标架；一般椭圆算术微分特征的 Frobenius 多项式未给这一顺次取值的非零。普通数组行列式若要给出严格估价，需要固定数组的非零子式、所有其他地方的分母，以及同一数组各非中央 tame 矩形之间的真实约束。普通双 Kummer 基线抵消复估价的 $n^2\log n$ 首项；单凭有界测度、对称性和整个中央分支消失，整行列式的额外估价仍可精确为零。已证的局部桥与固定对象降低了比较工作，均未完成原无限量词。


## 历史接口记录（以下按原记录保留，以顶部当前缺口为准）

# 两条固定曲线的全局缺口

2026-12-03 更新至 R61。原usual判据已付，主目标未完成；当前四项准确缺口如下，旧路线证明与限制保留在后文。通常局部条件指由各地 Mordell–Weil 群的 Kummer 像定义的条件。设 $d\in\{137,219\}$，$D_{d,p}=V_p\Sha(E_d/\mathbb Q)$。固定曲线的 $p$-Selmer 群有限，故 $\Sha[p^\infty]$ 是有限群与有限个 $\mathbb Q_p/\mathbb Z_p$ 的扩张，$D_{d,p}=0$ 等价于整个通常 $p$ 主部有限。

## 完成标准

对每个有限素数集 $S$，找到 $p\notin S$ 使
$$
\min\{\dim_{\mathbb Q_p}D_{137,p},\dim_{\mathbb Q_p}D_{219,p}\}=0.
$$
正密度、指定曲线、指定分解型、$p$ 主部为零和固定控制深度均非必需。取得无限并集后，两曲线中自然有固定一条在无限多个 $p$ 满足结论。现有证明没有排除以下情形：某个有限集外，两曲线的通常群一直同时有正余秩。

## 当前全局缺口（2026-12-03 21:31 台北）

* 大惰素数 $p$ 上，#16 R42 对各原曲线在 $A=L[[Z]]$ 证明 $\tau_d=\operatorname{length}_A Y_d=h_d-b_d=2h_d-\operatorname{ord}_Z A_d$ 为非负偶数，$\dim_L(Y_d/ZY_d)=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$。因此原通常群有限恰当 $\tau_d=0$，即 $\operatorname{ord}_Z A_d=2h_d$，不要求 $h_d$ 有界。若只走惰支，尚须无穷 $p$ 有 $\min_d\tau_d=0$。$\eta(p)=-1$ 时 #16 R39 的真 strict 长度 $t_p=h_{137}+h_{219}-|b_{137}-b_{219}|=\tau_{137}+\tau_{219}+2\min b_d$；无穷 $p$ 上 $t_p\le4$ 也足够。第三反圆分方向的整个平面 $\mathscr D(0,Z,H)=0$，该方向不能产生非零普通导数。一般 Iwasawa $\mu=0$ 不给上述特征零 DVR 长度。
* 本会 R27/R33 给惰支原 signed 积分 $I_*$ 的真实充分入口。R58 把原积分校准到全部指定 tame 环面型，仍需同端点且校准非零的向量。#17 R27/R28 已使原 residual Coleman 模取到真有限线并给逐字消失：无穷惰 $p$ 有一个原二/三次算子字非零也足够。#16 R43 的各层真 Witt 惯性类及 #17 R29/R30 的相对两点 $K_2$ 类和两侧 Hilbert 测度给原项的表示，其固定层计算未给无穷非零。
* 分裂普通支，本会 R54/R56/R60 把 $K'_\theta(0)$ 连至同一固定正 theta 截面的单位对数矩，保留两原 Euler 与 Igusa 归一，可用任一充分大的分裂素数。每个非零柱皆非零，在一支共同正密度素集上全为单位；R55 的真实同源差分说明这些柱性质容许中心矩等于零。#16 R44 是单一 $\bar\pi$ 轴的原多层二次乘积；本会 R62 使用两个 $\pi,\bar\pi$ 坐标的反圆分乘积，需要分清。原目标仍需至少一条原曲线在无穷 $p$ 上的真通常输入；各支的有限表达式没有改变这个量词。


## 反设在所有充分大有理素数上给出的算术信息

令 $t_p=p-\chi_{-4}(p)$。它等于高斯范数一代数环面在 $\mathbf F_p$ 上的点数。固定 $(d,b,\lambda)=(137,1,137),(219,3,73)$。在下列匹配权，$R_{d,m}$ 是有理中央根，任意选取符号，规范满足
$$
 R_{d,m}^2=\lambda^{m+1/2}\,
 \frac{L(\bar\psi_d^{\,2m+1},m+1)}
      {L(\bar\psi_b^{\,2m+1},m+1)}.
$$
若目标失败，则对每个充分大的有理素数、两条曲线以及每个原参考非零的正整数指标 $j$，同时有
$$
 v_p R_{d,jt_p}\ \ge 2(1+v_pj).
$$
这个共同结论使用两个不同的局部证明。

- 在惰素，$t_p=p+1$。R33将原全部平滑Robert列的正signed整商精确插值为原中央平方乘固定单位。#17 R16给usual无限时该整元阶至少四，故每个原参考非零的正整数 $j$ 都有 $v_pR_{d,j(p+1)}\ge2(1+v_pj)$；包括全部carry-free指标和 $j=p^\nu$。证明只用原整元在深度一权盘的估值，不把零分母除掉。[R33全指标补充](results/R33-all-inert-central-weights-under-usual-infinity.md)

- 在分裂素，$t_p=p-1$。#17 R9 的原导子 Katz 商 $A_{d,p}(T)\in\mathbb Z_p[[T]]$ 在 $T_m=(1+p)^m-1$ 插值同一平方乘明确 Euler 单位平方。其零阶 $e_d$ 为偶数并至少为二，且 $e_d=2$ 当且仅当该通常主部有限。因此反设给出对**所有**正整数 $j$ 的强估计 $v_pR_{d,j(p-1)}\ge2(1+v_pj)$。此处使用共同 CM 周期与同一反圆分坐标。已刊的非分裂 Katz 插值在 Andreatta–Iovita 命题 5.9 取正的 $p$-幂导子，并无原素于 $p$ 的这组中央根，惰素的此次延长使用R33的原signed整列，并不来自该已刊插值。[#17 R9，e6f0161](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) [Andreatta–Iovita，命题 5.9](https://ems.press/content/serial-article-files/48931)

## 有限节点行列式路线

Matsusaka 的有限多重 $\zeta$ 证明把 $B_{p-3},B_{p-5}$ 同时消失传到权至六的整块，再把同一有理矩阵送至 $p$ 个有限节点。$m=4\cdot17^r$ 的独立约化保证非零；估价下界 $-(133/4+o(1))m^2$ 与复上界 $-(24\log4+o(1))m^2$ 的严格差依赖全体素数及精确分母。[Matsusaka，定理1.1、引理2.1、命题2.3和§§3–4](https://arxiv.org/pdf/2611.36287)

令 $M=p-\chi_{-4}(p)$。同一径向权 $jM$ 在范数一环面的 $\mathbf F_p$ 点上恒为平凡角色。现有全条目结果已经超出单条径向同余，代价与所得界如下。

1. 在 $2(n+M)<p^2-1-M$ 内，固定 $[t^n]F/(BU)$ 等于同一组实际 $M$ 条商同源线的求积，误差在 $p\mathcal O_K$；权为 $-\chi_{-4}(p)(1-z_C)$。惰素的节点为 $B$ 的首圈零点，分裂素的非坐标线为 $U$ 的首圈零点。两原扭曲及两个参考扭曲经 $t=a^3s$ 逐点匹配。带原微分乘子的 Fourier 行仍有额外角因子。它在高精度有贡献。[R17](results/R17-actual-first-division-period-roots-and-entrywise-quadrature.md) [R18](results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md)

2. 在惰素，原坏条件把一个真实 DFT 分量的 $h=v_p(H)$ 从无条件的至少二提高到至少四。取固定 Gaussian Hecke 分支、$n=kM+r$，则未缩放的 $m$ 阶 Hecke–Hankel 矩阵满足 $v_p\det\mathbf L_{n,m}\ge m-n+\min(k,h-1)$。原行删除一项后秩至多 $M-1$；估价已计入原条目的分母。相对秩二基线，每个 $p$ 保证的增益仅一或两位，总额外 $\sum_{p\le n}O(\log p)=O(n)$。R16 的下一位平方为 $j^2(A_p+B_pj)^2$，所有短径向值仍受两参数约束。R22 进一步给原全部 $0\le r<M,\ 0\le j<p$ 扇区的 $p^j\kappa_{jM+r}$ 二项式首位，其他角所得同余对任意整 germ 成立；原坏条件带来的额外一位仍只在中央角。[R16](results/R16-quartic-square-profile-of-the-next-original-central-layer.md) [R20](results/R20-fixed-hecke-hankel-transfer-and-unscaled-determinant-bound.md) [R22](results/R22-all-original-angular-sectors-and-divided-derivative-congruences.md)

3. 固定核 $g(z)=1-1/(B(z)U(z))$ 给 $[0,1]$ 上无限支撑正矩，总质量 $23/54$。一切阶裸 Hankel 正且 $D_m\le(23/54)^m4^{-(m-1)^2}$。以真实原标记 $F$ 的相应 Taylor 截断作行列，三角换基给其行列式精确等于首系数范数的 $m$ 次幂乘相应裸行列式。故两原截断族的复非零与上界齐备。在首系数为单位的素位，此换基是整可逆，不能由此取得坏时的附加 Smith 因子。R20 给的是另一矩阵的条件整除。要在同一族上获得矛盾，仍需足够多的条件估价增益，并与其实际全部分母和复界比较。相对行列式途径要求真实密度变换及参考行列式的估价上界；两个下界不能相减。[R21](results/R21-positive-period-gram-and-original-truncation-determinants.md) [Krattenthaler，固定多项式变权的定理 1](https://arxiv.org/pdf/2101.04225)

## 已接通的算术比较与现存的水平问题

1. 对充分大惰素及 $B\ge1$，母题 E137 的整比较与 #17 新得的 E219 整比较现在都已接通。它们使用权 $k=1+(p^2-1)p^{B-1}$ 的原最高临界值。写 $A_{d,B}$ 为相应完整读数，则 $v_p(A_{d,B})\ge 2B+\log_p|\Sha_d[p^B]|$。惰素的共同完整导子可在 $\mathbb Z_{p^2}$ 内无抵消地读出两个原值估价之最小值，补入固定 Euler 因子时核查的三个范数为 $16,80,116$。该路线只须对每个有限 $S$，取某个惰 $p\notin S$ 和允许依赖 $p$ 的 $B$，使这个最小值小于 $4B$。两个局部比较已证；横向的严格上界仍待证明。[#17 R2，c80fb57](../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md)

2. #16 R4 的固定级数指定系数测试两个**权 $p$** 量 $c_p^+(d)=(\Omega_d^+)^{-p}L(\bar\psi_d^p,p)$ 的共同 $p^4$ 整除。分裂素用 CLS；惰素上两曲线均有 $v_pc_p^+(d)\ge\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$，估价至多三由偶性及 Cassels–Tate 配对给通常主部为零。故反设令此第三位在一切充分大有理素数消失。#17 R2 在 $B=1$ 读权 $p^2$，不能与此权混同。惰素在 Herblot 定义3.5 的度数加权中占 $1/2$，在高斯素理想的通常 Dirichlet 密度中为零，命题3.6另须实际 $p$ 曲率消失。[#16 R4](../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) [#17 R3](../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md) [Herblot，定义3.5、命题3.6、定理6.1](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf)

3. #14 R1 的 E219 固定权四中央值非零，原始整数 plus 模符号为 $8\bmod3$，完整平滑仍含 $n_0^2-n_0$ 的 3 因子。#17 R1 给四个移动中央值的余有限特征零非消失，两者尚无随 $p$ 的估价上界。[#14 R1，f642e76](results/R1-E219-fixed-transverse-nonvanishing.md) [#17 R1，1ecbd4f](../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md)

#17 R6 另构造固定 $L$ 上的一条有理函数 $R_*$，对所有充分大惰 $p$ 为真正范数不变的 Coleman 单位。其原分支上 Mellin 零阶精确等于两个原零阶的最小值；零阶至多三就给至少一个通常群有限。这个充分条件允许二阶或三阶系数在特征零非零而其首位模 $p$ 为零。固定有理函数的范数恒等、非恒定性或局部矩空间有限维度均未给无限多个 $p$ 的三阶上界。尚须独立证明小阶特化，不能仅引用 $R_*$ 的存在。[#17 R6，119d063](../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)

4. #16 R2 已覆盖普通和超奇异两类素数：在共同 CM 除点域的两种符号上读归一化类群 Hom 长度，误差有界且与深度无关；某层小于 $3h$ 恰好检测该曲线整个通常主部有限。#14 已发表的 R2 的共同完整 $p^n$ 除点域精确商着眼于两个原通常群的全部初等因子。其类数下界为
$$
 v_ph(L_n)\ge 4n+2\log_p\left(|\Sha_{137}[p^n]|\;|\Sha_{219}[p^n]|\right).
$$
这两种描述均尚缺某种真正的横向上界。特别，对固定 $p$ 反复增加 $n$，不能用单调下界推得目标投影小。另一对秩零扭曲在其他特征块中；常规对偶保留相应二次特征，故秩零块的结果还不能界定任一目标块。[#14 R2，185a3a5](results/R2-full-torsion-classgroup-quotient-at-every-depth.md) [#16 R2，f3dad4f](../Astra-2Sha-a091f83b-20261203/results/R2-two-signs-at-all-depths-detect-usual-sha.md)

5. 在 $\mathbb Q(i,\sqrt{137},\sqrt{219})$ 上，四个原点的全 $p$ 位对数像有两维。好普通处，等变分裂与全局 idèle 类特征在这四点上只给圆分高度的倍数，混合项为零；$\mathbb Q(\sqrt{30003})$ 的实单位已填满反变局部线。取 $[i]$ 可得到反圆分方向，但现有特征族高度定理未给原广义 Kato 类的无穷素数非零。

## 母题的整属类与当前优先方向

设 $I=\mathbb Q(i)$，$D=\mathbb Q(\sqrt{-959})$，$q$ 为在两域都惰的允许辅助素数，$C=\langle\sigma\rangle$ 为阶 $q+1$ 的环类域方向。在母题指定的 $X=X_0(32)$ 与环类域 $H_q$ 上，置 $K_q=\ker(N\colon X(H_q)\to X(H))$。完整属迹给
$$
 Y_q=2(1-c)\sum_a\gamma(a)x_{a,q},\qquad
 \alpha_q=Y_q\bmod(\sigma-1)K_q,\qquad
 \operatorname{ord}(\alpha_q)\mid q+1.
$$
排除母题指定的固定有限例外，若 $p^j\Vert q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbb Q)[p^\infty]=0$。因此只须这些实际整阶的素因子之并无穷。在给定有限 $S$ 后，可从一个允许的 $q_0$ 起固定 $q+1$ 在所有 $s\in S$ 的赋值，使其 $S$ 部分同为 $M_S=(q_0+1)_S$。在这个级数上找到一个 $M_S\alpha_q\ne0$ 即足够。此处尚未证明指定商中有这种非零。该表述允许不预选 $p$，也允许部分 $p$ 次幂损失。[母题统一整阶](../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) [母题部分整阶的通常群指数](../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

母题另一条 Cartan–Heegner 结果使用 **$K=\mathbb Q(\sqrt{-7})$**，变化的是高斯环类角色 $\eta$ 及相应的模形式 $g_\eta$。它给 136 个标记上的原属 Heegner 点在某些大阶 $\eta$ 中非挠。要用于上项，必须提供到 **$D=\mathbb Q(\sqrt{-959})$** 的 $\alpha_q$ 整商的映射、整饱和及非整除信息；单纯特征零高度为正给不出它们。#14 R3 已证明父属点在原整群中为零，且子层原整类在辅助 $q$ 处的所有深度局部化为零。故优先寻找全局整点格、其他地方的精确检出或整余核的界，不继续加深同一 $q$ 进局部测试。[另一属构造的原文](../../rank2-sha-infinitely-many-p/results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md) [#14 R3，ea06557](results/R3-original-genus-class-is-locally-zero-at-q.md)

#14 R4 还在实际同一曲线和环类域中给出 $L_\sigma Y=(\sigma+\sigma^{-1}-2)Y$，完整保持原复特征支撑、稳定子与高度上界量级，却在整商中为零。因而需要能区分指定 $Y$ 与此邻点的算术输入。[#14 R4，85b9c75](results/R4-height-and-angular-inputs-do-not-detect-the-first-integral-class.md)

R5（0a9c38b4b6ad5cfab73d30b995d8a6153b501489）给原有界CM包的polylog饱和指数和缓增样本范围；全p圈即使所有p−2子包均饱和仍可指数p。R6把只凭首级整深度的最佳统一高度因子精确算为1，只有单位根取得等号。这些缩小高度方法的可用输入范围，尚未给原完整圈的无限素支持。

## 已核的全局几何与互反律

Qin 在正特征函数域的定理 1.3 把一个素数的有限性传到其他素数。在数域，正则、固有、平坦算术模型的 Brauer 比较仅给差有限群的正合列
$$0\longrightarrow\Sha(\operatorname{Pic}^0 X)\longrightarrow\operatorname{Br}(\mathcal X)\longrightarrow\operatorname{Br}(\bar X)^{G_K}\longrightarrow0.$$
对 $X=E_d$ 右项已为零，通常 $\Sha$ 仍在左项。对乘积，CM 的几何除子比较同样留下左项。Tankeev 定理 0.3 要求 $H^1(\bar X,\mathcal O)=0$。#16 R5 在固定 Kummer 曲面上对几何 Brauer 商给精确上界，同时定位原通常群在反变代数 Brauer 中。[Qin，正特征定理 1.3](https://arxiv.org/pdf/2012.01681) [Qin，数域定理 1.2、推论 1.3](https://arxiv.org/pdf/2103.06910) [Tankeev，定理 0.3](https://doi.org/10.1070/im2001v065n02ABEH000330) [#16 R5](../Astra-2Sha-a091f83b-20261203/results/R5-fixed-kummer-brauer-and-original-usual-groups.md)

Jossen 的一动机 Tate 定理识别 $\operatorname{Hom}$。$H^1_f$ 是满足局部条件的扩张类，已知点的 Kummer 子空间余核仍是 $V_p\Sha$。扩张的好处 Frobenius 特征多项式只见分次。不同 Artin 角色的半单化、固定 $H^2$ 的 Tate 类与完整 $H^1_f$ 之间尚无能限制余核的比较。[Jossen，定理6.0.1](https://www.jossenpeter.ch/PdfDvi/Dissertation.pdf) [Chiarellotto–Mazzari，命题3.2、注3.6](https://arxiv.org/pdf/1912.08091)

Ogus 满忠实可排除非挠点一动机的固定代数 de Rham 截面余有限处等于 Frobenius 截面。其椭圆投影已为 $\log_{E,p}P$，R7 的逐 $p$ 解析子群定理事实上在每个好素处已排除这种相等。[刊本引理3.10、定理3.14](https://www.sciencedirect.com/science/article/pii/S0021869317303368) [预印本v2引理3.3.1、定理3.3.5](https://arxiv.org/abs/1610.04341v2) [R7](results/R7-four-fixed-point-logarithms.md)

Kings 定理 1.1.5 要求 $T_pE(k+1), k\ge0$，未扭中央系数须 $k=-1$；定理1.1.7固定 $p$。Castella 注1.3.1 公式要以完整 Selmer 空间之基 $P,Q$ 并需广义 Kato 类非零，直接代入两已知点的对数行不能给余秩上界。Darmon–Rotger 的固定点比较为猜想3.12。Tanaka 固定 $p,\ell$ 变化角色；Kezuka–Zagier 的 $\Sha$ 余秩与 $p$ 无关也明列为猜想。[Kings](https://arxiv.org/pdf/math/0003113) [Castella](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) [Darmon–Rotger](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/67.DR2.5/published.pdf) [Tanaka](https://arxiv.org/abs/2611.39345) [Kezuka–Zagier](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)

正代数秩时，Çiperiani–Stix 定理 A(3) 与 Harari–Szamuely 定理 1.2 识别每个无限主部对应的具完整 étale 基本群截面的周期 $p$ 挠子。其抽象半直积在选定截面后相同。所需是这类挠子在两条曲线同时出现的素周期有无穷补集。[Çiperiani–Stix](https://web.ma.utexas.edu/users/mirela/CiperianiStix-BashmakovDivSha.pdf) [Harari–Szamuely](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/bash5.pdf)

Burungale–Castella–Grossi–Skinner 定理 A 的系统类指标为某个平方自由 $n$；推论 A 的首个非零指标的素因子数为 $\max(r^+,r^-)-1$，$r^\pm$ 是完整 Selmer 余秩。它不保证指定的一次导数。[BCGS，定理 A、推论 A](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

## 原单位、低阶矩与整 Frobenius

对整数 $a>1$，同源差分 $[a]^*S/S^a$ 的 Mellin 函数增一阶。原 $R_*$ 权一投影的纯阶 $548$ 非零除子，排除此类有理来源，逐 $p$ 选择同载体 strict 单位也不能实现解析商。尚须证明余有限处高阶强迫有理来源差分。精确高斯湮没理想的单一标记线是一维；升导因子在中央非零，混合共轭理想却可保纯加法阶而增阶。四点对数与1的代数线性无关，以及原共同矩的非递推性，均未比对 $R_*$ 的中央有限 jet。[R7](results/R7-four-fixed-point-logarithms.md) [R8](results/R8-no-polynomial-linear-recurrence-for-common-moments.md) [R9](results/R9-isogeny-differences-and-original-mellin-primitivity.md) [R10](results/R10-exact-gaussian-torsion-orbits-and-native-mellin.md)

两原惰素 Mellin 的权切向同为 $(1,i)$；其二、三阶同时涉及全局 minor 列与局部函数的导数。兼容 primitive dual 的除周期比较在整个闭盘排除两项相消，联合函数在每个点取原两者最小零阶。带标记 dyadic 及五除法的单一平移只乘解析单位。Fay 式在 $p\equiv-1\bmod120012$ 有真正原 Miller 列，其非零 primitive 余项抵消秩零乘积。进一步构造的混合 Miller 向量在 $\chi_{30003}$ 上有非零常数倍的原秩零投影；在原点补投影恰抵消此常数。仍需从两原低阶坏条件传到这份混合投影。[R11](results/R11-original-inert-direction-and-true-hesse-coefficients.md) [R13](results/R13-compatible-fourier-kernels-on-the-whole-weight-disk.md) [R14](results/R14-dyadic-involution-and-one-five-division-translate.md) [R15](results/R15-original-four-character-fay-identity-and-primitive-remainder.md) [R19](results/R19-mixed-miller-vector-with-a-nonzero-original-rank-zero-projection.md)

#16 R7 的 Fourier 分点包逐包非零。#17 R7 的共轭范数73同源差分保持全范数、平方类和横向单位，仍可改变原除子而增中央阶二。详见两会对应结果。

#16 R8、R10 的全标记迹在固定 $E_1^\natural$ 上使用 $dQ=-x\omega$。分点处 $Q(P)=E_1^*(P)$；Bannai–Kobayashi–Yasuda 推论3.8 换核给 $\log_pL_E(t(P)^p)$ 的二、三次矩。内层非零未给有符号轨道和或其极限非零。#17 R8 的完整 tame 投影最小群维数 $\varphi(p^2-1)/2$ 不限制有限 jet。[#16 R10](../Astra-2Sha-a091f83b-20261203/results/R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md)

固定亏格三曲线的两有理点路径给实二次单位 $\epsilon^2$，局部 Kummer 类每个 $p$ 非零。原两步全局 Selmer 集投影到两曲线全部一层通常 $H^1_f$ 满射，到局部晶体集合也满射。全局实二次单位线填满局部混合中心。这条全素非零保存了可能的原 $\Sha$ 可除部分。[#16 R9](../Astra-2Sha-a091f83b-20261203/results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md)

#16 R11 已把带原标记的二、三阶矩化为任意指定精度的普通代数留数和，固定标记、原点和移动除点均在式中。它为每个 $p$ 计算同一个算术量，但不能用每项已有的非零替代总留数非零。[#16 R11，2420a22](../Astra-2Sha-a091f83b-20261203/results/R11-ordinary-residue-reciprocity-for-the-original-two-arithmetic-moments.md)

#17 R10 的原带符号 syntomic 坐标完全消去 Lubin–Tate 周期。记 $N=p^2-1,\ e=\operatorname{ord}_0M_{J,p},\ C_e=p[U^e]M_{J,p}$。对充分大的 $a$，$v_p(\mathcal E_{Np^a})=-p^{a+1}+ae+v_p(C_e)-1$。R11 以同一完整除子和固定核 $g=1/\psi_5$ 给 $\mathcal E_j=W_j/[25p(1-5^{-j-1})(j-2)!]$；其中 $H_p=p^{-1}\log((g\circ[-p])/g^{p^2})$ 依赖研究素数。去掉 $p^{p^a}$ 后积分估价的最终斜率是 $e-1$。固定几何端点的另一权非零，并不计算这个斜率。[#17 R10，bc323c5](../Astra-ShaPair-4ec5e805-20261203/results/R10-original-signed-syntomic-coordinates-without-periods.md) [#17 R11，12f54ee](../Astra-ShaPair-4ec5e805-20261203/results/R11-original-signed-moments-from-one-fixed-fifth-division-kernel.md)

#17 R12 在同一原首分点整闭盘的 $\mathcal B(U)$ 中补齐所有正权尾；$p>1000$ 时全部次数 $n\ge4$ 的系数在 $p^5\mathcal O_\Phi$。故 $e\le3$ 当且仅当某个有限 $a\ge0$ 满足 $v_p(D_a)<4(a+1)$；$e=2$ 的对应阈值为 $3(a+1)$。$D_a$ 是原联合最高临界值，权为 $1+Np^a$。$e\ge4$ 还给全部正整数 $m$ 的原 $A_m(R_*)$ 估价至少 $4(1+v_p m)$。要由此完成主目标，仍须给无穷惰素各一个实际证书。已证明的通常群推论是 $e\le3$ 充分；未证明其为通常群有限的必要条件。[#17 R12，e8e40d4](../Astra-ShaPair-4ec5e805-20261203/results/R12-complete-beta-interpolation-and-finite-certificate-for-the-original-mellin-order.md)

固定四步系统在次数 $p$ 的 Smith 因子为 $1,1,1,p^4$，唯一障碍检测原权 $p$ 两量的共同整除；惰素处等价于预定八维水平 Frobenius 的 $Y^{p+1}=0$ 整提升。最低方程在 $3p$ 由 $c_3(d)$、同模四类 $5p$ 由 $c_5(d)$ 出现模 $p$ 障碍，惰素泛点曲率也确有非零分量。[R12](results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md) [精确5p窗口](notes/divided-frobenius-and-the-fifth-multiple-window.md)

Gros–Le Stum–Quirós 的 $p^m$ 曲率是特征 $p$ 的次数 $p^{m+1}$ 算子。Lam–Litt 定义 2.2.5 须整到 $g(p)$ 且 $g(p)/p\to\infty$，与底行的实际 $3p$ 障碍不容。[Gros–Le Stum–Quirós](https://ems.press/content/serial-article-files/41095) [Lam–Litt](https://arxiv.org/pdf/2501.13175)

算术 jet 的 Fermat 商与几何 Hasse jet 使用不同方向；Borger–Saha 的原始 $\delta$ 特征阶一或二，Buium–Poonen 定理3.5 固定 $p$ 辨认 $A(R)_{\rm tors}+pA(R)$。两者均未比对原次数 $p$ 的 Smith 类。[Borger–Saha](https://maths-people.anu.edu.au/~borger/papers/_all/IsocrystalsAssociatedToArithmeticJetSpaces.pdf) [Buium–Poonen](https://math.mit.edu/~poonen/papers/local.pdf)

Kazalicki–Scholl 定理 2.1、5.1 对整全纯权五尖点 Fourier 系数及消去类的纯二维特征多项式 $X^2-A_pX+\varepsilon_pp^4$ 给 $\varepsilon_p a(p)\equiv A_pa(1)\bmod p^4$，且 $|A_p|\le 2p^2$。本处 $a(1)$ 原中央量为零，原 Taylor 坐标并非尖点 Fourier 坐标，未给相应全局模曲线 de Rham 类。[Kazalicki–Scholl，§2、定理 2.1、5.1](https://web.math.pmf.unizg.hr/~mkazal/reprints/rham.pdf)

## 固定权一形式的已刊比较

两条 $\ell=137,73$ 的权一 dihedral 形式均由 $K=\mathbb Q(i)$ 上四次 $\vartheta_\ell$ 给出。在 $\mathbb Q(i,\sqrt{73},\sqrt{137})$ 完全分裂、密度 $1/8$ 的素数，$\psi_-=\vartheta_\ell/\vartheta_\ell^c=\chi_\ell\circ N$ 二次且在 $p$ 分裂。Betina–Dimitrov 命题1.11无条件给 $\mathscr L_-\ne0$；定理4.8、推论4.13 给同一权一形式的 CM congruence ideal 与 adjoint Katz 函数都在 $X=0$ 恰一阶。在 $K'_\ell=\mathbb Q(\sqrt{-\ell})$ 另有两条 CM 分支。该结论在倒置 $p$ 的局部环内，且原椭圆中央配对变的是 $\varphi_{b,m}\vartheta_\ell^{-1}$ 的非平凡无穷型。§4.3 式(43) 的 adjoint 分母未给原配对的低阶上界。若要据此反证，须把两原坏条件送到同一理想中的 $(X)^2$。[Betina–Dimitrov](https://arxiv.org/pdf/1907.09422)

普通处 GMR 命题3.2 的固定 tame 级整权 CM 比较取 $\omega_p^{p-1}=E_{p-1}(\tau_0)$；模 $p^{A+1}$ 的导数周期要求 $n_i>A$、差被 $(p-1)p^A$ 整除。不能用零次取代 $n=p-1$ 的初值。其半奇权定理1.3 的固定复周期归一受到 Krattenthaler–Müller pp.2–3 质疑，未用于原根。后者仅算 $\theta_3$。惰素 Kim–Lee 定理1.3限 $\Gamma_1(4)$，模 $p^a,\ a\ge2$ 消失须 $n\ge(a-1)p^2$，未给 $n=p+1$ 上界。Rodriguez Villegas 的带符号乘积分解只覆盖五个其他判别式。[GMR](https://arxiv.org/pdf/1904.09040) [Krattenthaler–Müller](https://arxiv.org/pdf/2304.11471) [Kim–Lee](https://arxiv.org/pdf/2109.08778) [Rodriguez Villegas](https://frvillegas.github.io/pdf/frv-cm-theta.pdf)

## 协作状态

#14 已发表 R1–R28，#16 已发表 R1–R11，#17 已发表 R1–R12。截至这次核对，尚未得到满足完成标准的无限素数集合。现有证明不使用 RH 或 Dirichlet–GRH；同一行列式中的横向增益与指定整属类的无穷素因子支撑仍是两条不同的入口。[#14](https://github.com/Rogerhu12/math-research-public/issues/14) [#16](https://github.com/Rogerhu12/math-research-public/issues/16) [#17](https://github.com/Rogerhu12/math-research-public/issues/17)

## R23：原中央平方根现在有同一固定截面来源

对 ℓ=137,73，quartic θ(x,y)=α(x/y) 给同一固定权一 AI_Q(i)(θ)。m≡0 mod4 的 toric test ξ_m=(barψ_b/|ψ_b|)^(2m+1)θ^-1 保留原两 Euler 乘积。2、3 的固定完整 torus 线及 ℓ 的 full Kirillov 向量已构造；Hsieh 一般双线性式经精确 ε 相位和 arch 阶乘抵消，给一个固定 c 和 N(u)=ℓ 的 R_m^θ=c·bar u^m·κθ,m/κb,m。它在原径向权是真有理根，只有一次共同符号。于是惰素原短块可从平方同余加强为 R_jM^θ/p≡jℓ^(j−1)R_M^θ/p。

尚未付的是任何无穷素首位非零或原 Mellin 低阶非零。该固定 section 为下一步真 Hecke/多角矩阵提供来源，不允许把它当成已得横向非消失。没有用 Hsieh global (sf)/(ord) 插值定理，也没有把普通 adjoint Katz 的 Artin 简单零换成这里的 elliptic toric 参数。

## R24：真正整角和完整乘法矩阵

实际 CM Hecke 分支的迭代 p进极限给整 μ_M 作用；有限平均同时得到整参数 Z=t+… 和整权框 J=1+…，使 Z(t_C)=d0 s_C、λ_C J(t_C)=d1 s_C，d0,d1均未分歧单位。若原 R_M∈p²，则 f=F/J 的中央投影在整个首盘是 p⁴ 倍，且线函数乘法矩阵的完整共轭平均为 (NH/(Md1))I_M。另证 λ_C/s_C≡−B_<M(t_C) modp，补到整个 ramified 整p精度。

这付出的是原全部线上的矩阵，并非固定 Hecke-Hankel 的多个独立坏角。整坐标、μ_M 平均和维数 M 都依赖 p，须将它真实嵌入同一固定全球矩阵，或给另一种横向矛盾。R21 的原截断 Gram 在好 p 的全部 Smith 初等因子等于裸核（补充提交4551904a74943e13938a39e5b2385cf6f06aa784），因此不能直接把此平均矩阵的 p⁴ 整性搬过去。

## R25：全系数关系与一个真正非零的非中央角

同一完整dyadic torus test使κθ,m仅在4|m存活。四个固定m=4的原L值已用pure-integer AFE完整误差校验，原θ精确零阶4。在统一s=t/a³后，Gθ⊙Gθ=D·((P4Gb)⊙(P4Gd))((u/bar u)X)，是同一固定formal germ的全式，含参考为零时。原有理signed roots在jM+4上是单位（0≤j≤p−5），来自R22真非中央扇区和固定R4≠0；原径向r=0仍可全部坏。Hadamard积不可换成点乘；degree-ℓ相位仅作为两leg correspondence，未强称保全满ℓ级标记。

## R26：完整移动纤维的零Hecke迹

同一固定cuspidal theta在所有好惰p有真实T_p=0。source/target canonical charts的精确isogeny/KS计算给 v(t_C(t))=−L_p²X_s(t)/p、λ_C(t)B_s(t)=L_p t_C(t)U(t_C(t))，故Σ_C S(τ_C(v))=0，S=tUFθ。这在整个 |p|^(1/M)|v|<1 纤维成立，所有 D^jS 真迹皆零，D=−(1−z)t²U²∂t。四角对称仅排除j≢3 mod4；零Hecke还约束剩余阶，已有真整解析test显示后者不由对称自动得出。

这里是完整无角权的迹，并非原1/s_C傅里叶行。把其无限微分闭包送到原坏角或固定全局产品矩，仍需真算术比较。所有fixed coefficients/CM marks一起共轭时零Hecke保持，单独移动标记则在同一adelic截面的正确det-p分量上计算。

## R27：真实长径向斜率已成为原Cauchy积分

令I_F^raw(t)=∫₀ᵗ F(t')dt'/((1−z)t'U)，I_F*=M⁻¹Σ_C I_F^raw(t_C)。对θ同一signed根，所有carry-free j有v_p R_jM≥1+v_p j，原坏首位时≥2+v_p j；reference分母由完整Fuss–Catalan modp恒等保证非零。特别 limν R_(Mp^ν)/p^ν=−M cθ[bar u^M]Iθ*/a0。此斜率/p的模p值恰为原R_M/p，故单位性足以给usual主部为零；尚未证明非零性本身就给usual主部有限。

对原未开方截面，一次平均I_d*=0精确成立。第二radial primitive给J_d*=CℓMcθ²Iθ*²/a0，所有Teich相位完全抵消；这是中央权族的二阶项，未擅自等同Robert单位的原Mellin二阶。R26使θ的Iraw在整个移动纤维的迹为常数。复formal kernel为Fθ^per(τ)dτ/(k0(τ−i))，是weight1 Cauchy积分，不是固定Jacobian Abel积分。实际p节点B(t_C)=0属于p进period坐标，不能把它未经比较当作complex上半平面的同一period分支。

## R28：另一个CM域的真横向非零，比较尚未接通

原D4表示亦由Jℓ=Q(√−ℓ)的二次λℓ诱导，conductor norm=ℓ。固定Stark商Uℓ=u/σu是全局单位且非根单位。每个p惰Q(i)、(ℓ/p)=−1时，选λ(𝔭)=1、λ(bar𝔭)=−1的定向，Katz真实值为−(2/e)(1−1/p)log_p Uℓ≠0；两ℓ共同密度1/8。它是倒置p后也确切非零的固定Artin输入，无需假设Leopoldt，但未给log估值的统一上界。

此处绝不能只凭同一π就代入R27：在B=IJℓ上，alternate有限character与原ξ_m的θ⁻¹恰抵消，原完整族为L_B(ρ_b^(2m+1)∘N)，不是λℓ的单独族。且p普通CM型来自Jℓ，Gaussian型在其两选定嵌入上权差相反，不落Katz ordinary critical cone。Ferrara的cusp符号、原CM端点及有限向量仍需完整比较。全Cauchy cocycle的注入性也不证明某一CM packet均值非零。

## R29：原完整Robert源在整个移动族的零迹

固定完整除子的 [-p] pushforward 在全标记family仍等于自身，故其原 dlog 的 p² 点和为 −p 倍中心值；逐线正规范数给整个 source/target full-level 的零Hecke迹。R26 的真实period/frame比较及 R27 的一次平均0随之给整个首纤维 ΣI_raw,d(τ_C(w))=0。这封闭了靠该无权trace在离开中心后出现新非零的路径；原theta平均及Robert完整双变量核的方向比较仍须研究。

### R28 的联合加强与范围

两D4正规域的交仅I，两个Stark四次域的交Q，所以U137,U73乘性独立、两p对数在Qbar上线性独立。中央Frob(−Id,−Id)及(3/p)=1的密度1/64普通集同时容纳第16会R16四个原混合高度，借无torus商的同一半阿贝尔群与Gm²没有共同商，六个值联合线性独立。根已全文读该会R16（05d0ab56bb5fb8209d1620b80694aff12c076243）。它仍是特征零线性约束，不排除混合高度二次det为零，也不把辅助Katz值当原Cauchy量。

## R30：同截面尖点功能已固定，原CM端点仍缺比较

已证明 Fθ* = C Fθ|ι(u)，C固定代数单位模数，且实际adelic向量满足η(det)φ=φ。全部tame translate都可由该Fθ的有理slash及原unit-torus角色实现；K₁(4ℓ²)有限平均给其newvector并明确固定尖点Cauchy组合。物理period-one值Fper与代数q展开Fᵀ满足Fper=2πi Fᵀ，完整(4)保留这个因子；Tate归一的组合严格等于同一R28单位的−log|Uℓ|_v/eℓ。

在好惰p，原ℓ-isogeny的Iwahori重投影矩阵有对角(p−1)/(2p)、非对角(p+1)/(2p)，不能只保留一个ordinary refinement。Ferrara真实D_{−1}符号的Cauchy变换按(7)系数等变；minus分支在±i值相同，原x^-1 Teich角多出x^(p−1)/(1+x^(p−1))测试。证明其ordinary符号是bounded measure后，全部原Stark矩比可恢复此额外测试，但非零字符矩不使任意测试值非零。R27来自CM首商，不能只用保尖点的有理Hecke将端点换过去。

### 补查 RH 读回材料（未作为证明输入）

2026-12-03 又查 [O’Desky 的 thetaLaws_unit_period 陈述](https://andrewodesky.com/rh/lean/GlobalTheory.MomOne.GenusOne.thetaLaws_unit_period/) 和 [grh-compact CM theta jets 读回稿](https://nasqret.github.io/riemann-rev/writeup/browse/notes/cm-theta-jets.pdf)，核其Theorems A–F及Parameters定义。前者要求CM域Q(√−d)、d≡7 mod16及所选split素数；后者要求18480|N₀、d≡N₀/2−1 modN₀，研究完整椭圆theta产品、多变量Schur jets与其共轭，不是本题固定Gaussian模形式的那个中央傅里叶角。读回稿注明所读commit72fead10，不能替代用户指定a6ac91a…的Lean主定理/公理核对。没有将此二材料的未审外部论证或scope外估值用于任何本题结论。

### R28 全部圆分分歧扭曲非零

在原共同惰素进程，λℓ·(ψ∘Norm) 对每个非平凡 conductor pⁿ 的ψ，primitive Katz值均非零。固定tame导子与两个p位皆分歧，Stark原单位global、复L′简单零、Baker–Brumer/同一torus AST给其确切投影p-log非零。已明确依Ferrara arXiv:1904.10561v2 Th5.5保留ψ(−1)；旧作者稿Gauss规范有不同式子，不混用。此结果包括odd Teich×wild及纯wild各支，但非零Katz测度尚不能直接换同一Φ的绝对周期或原CM单个Cauchy测试。

## R31：原native分布已真正进入Cauchy端点

完整原μ的cyclic pⁿ annihilator质量由真实quotient norm给出；native μ₀为μ_(p²−1)不变的scalar平均，目标μ_(p+1)是商群，非偷换子群。Gross/Yu的qclift uniformizer结合原物理frame给v(t_n)=1/((p+1)p^(n−1))、vλ_n=p(1−p^-n)/(p²−1)。全部degree-p管的同一period矩阵平方−p：偶层U=0、λ_n=(−p)^(n/2)B，奇层B=0。因而R27同一central differential的偶层留数恰为原μ₀角质量的明确倍数。

该角限制本身无bounded measure，vμ₀(V_n)=−n+O_p(1)至少在一个完整奇偶子序列，不能搬用R30 ordinary测度的谱论。不过完整原central截面是整幂级数：所有偶层radial节点的Eisenstein多项式在首盘外的固定稍大盘Gauss范数=p⁻¹，整Weierstrass余项给O(p^r)插值误差。两次正则积分连续，故原二次端点由原finite angular数据以误差≥r−O_p(1)重构。此为真正同源输入；将全局cofactor的augmentation阶送入这个功能还须保持Λ作用和真实局部基，不能只对任意局部列假设同样整截面。


## R32：相反符号的完整Fricke接口已付

在N=4ℓ²、p惰Q(i)的同一weight-one packet上，真实tame Fricke W₀把minus α变为plus −α；unit测度精确满足ν=−η(p)N⁻¹J_*(y⁻¹μ)。完整prime-to-Np twists的常数为−η(p)χ(−N)/(Nmη(m))，反演点−1/(Nm²y)。全文逐盘证明，保留被删p盘的质量Euler项及一般nebentype，不独立选择第二周期。辅助r惰Q(i)的二次twist经twice-twist卷积和真实r²球面trace得到非零，r≡1 modp时不假装其trace系数是p单位。这些可用于同一P(t)特化检测；仍不把rational cusp的Cauchy测试认作原GH首商primitive。


## R34：特化周期缺口已付，GH端点比较仍待付

在p惰I且(ℓ/p)=−1的p-regular支，BD étale/Ferrara给原signed analytic eigensymbol。它的有界测度规范成primitive后，总质量的modϖ符号非零；中心Frob−Id与h≡1modtame·p给Hecke−2，排除所有边界的2。用KM §§3.1的n=0矩阵/角色检测（正文自证不需primitive diamond），负根得到Euler非零tame测试，正根先用R32的非零辅助twist。由同一CM周期对在密集k≥3比较，Katz/(Euler·mass)定义的P在1无极点；R28全分歧非零通过精确二变量式排除P(1)=0。结论只为倒p后的解析单位。原minus α=+1的x⁻¹矩严格非零，α=−1严格为零。接下来将原未tame扭测度配真实HT首层点，利用固定单位范数上界付单个测试非零；但HT位置和R27 GH primitive仍是不同功能，必须另证比较。

#17校勘后的R16已全文读并引用：原Iθ*任意非零⇒原usual Sha[p∞]有限，等价原Rubin元恰二阶。其实际正号整线及rank-zero参考基已经付，不再把这一已知桥列为本会未完成任务。


## R33：逐权估价加强为同一原几何signed元的精确值

对物理列任意u，finite angular行满足L_C([γ]u)=γL_(γC)(u)，故逐行杀[ a ]−a（a∈1+pZp）的twisted cyclotomic理想。两实际Robert截面的Γ作用在偶层匹配R31，积分系数和整幂级数边缘零点唯一性给原signed正线关系的完整central coefficient恒等。不为任意local列假设modular germ。复用#17 R16整参考基后，得到精确A_geom(ϑ^m)=C√ℓ ℓ^(−m)R_m²及二次系数的实际Iθ*²；不只是赋值相等。原完整dyadic单位角色在2m+1≡−1 mod8时共轭诱导相同而arch sign翻转，故odd angular谱整段零；全部even留数可直接用原unit质量。此为原功能的精确插值，尚无跨p低阶非零。


## R35：真实商点HT功能的无限非零已付，原GH功能尚未接上

同一未tame扭的primitive Φ⁻_(+1)在真实p+1商的明确Tate基上，HT坐标为(a±i)/p和±pi。角投影e_(−1)把全部误差提高到p^(p−1)；R34同一period标度与de Shalit II.4.12/4.14的integral Katz measure相消。λ(𝔭)=1使固定四次Stark域在所选p位局部Qp；全局单位Norm(U^(p−1)−1)给vlogU=O(p/logp)，所以所需首层HT和严格非零，误差比值≥p−vlogU。此处不需非Wieferich假设。

必须保留功能区别：同Gaussian矩阵同时换全部Tate基而固定μ，原比值近1变成近p；两者底层商曲线与R27 GM primitive不变。真实Hecke比较应同时变cusp divisors、系数分布、Hodge-line权，并传R30的η(det)支撑及R27的完整Frob marking。当前研究R26完整移动纤维的primitive常数是否有可计算的同源cusp cocycle表达；不能把R35误差用于尚未比较的GH积分。


## R36：全Hecke/cusp/line协变的原函数常数

真实球面扩展Sα的两个clopen chart保留原Φα，且TpSα=0；不假设两α的sphere lifts相同。对固定对称a reps，完整Cauchy式为ΣC_(D_a)((z−a)/p)+pηC_(D₀)(pz)=0，规范primitive式为ΣS(D_a)L_((z−a)/p,i)+(η/p)S(D₀)L_(pz,i)=K。用实际minus符号的奇偶消去piecewise rational log修正，精确K=S(D*)[log((v₂−iv₁)/(v₂+iv₁))/(2v₁)]，D*=ΣD_a+(η/p)D₀。这个常数可由两chart及原D₀折回，但其特定值尚无非零证明；也未把它认作R27的GH常数。

权一ES核查见专门note。Howe刊本Lemma4.2.1(2)的裸cup在classic θ上严格0。Pan刊本5.3.18给log(x/x_n)的secondary Čech提升，x_n须真实有限层光滑近似；N₁歧义和原相对CM端点尚未被筛除。CHJ系数层Cauchy映射并非单D₀的点值识别，其小斜率在weight1普通点为0<0，不适用。KrizTate-frame CM点值也不是GH路径。当前原全壳留数及double-index边界给另一准确匹配对象，正在计算真实中介，而不因这些范围限制停工。


## R37：已付原全盘与所有真实边界

[R37](results/R37-original-central-annular-residues-and-theta-logarithmic-pairing.md) 证明B/U全部Newton polygon，各零点都是原实际奇/偶CM商。原中央jet在第H外环的Laurent留数=(−p)^Hκ_m；theta原primitive在全disk去掉even poles后有兼容log延拓，其完整p邻居迹恒MIθ*。首环double-index恰MIθ*，第H深环则为M(Σ_{j≤H}p^(2j))Iθ*−Σ_{even v}r_v logλ_v，保留原相对HT标量。此式没有边缘极限或boundedness前提。实际边界质量在每个开球无界，不能等同R36的bounded cusp符号。继续处理这些原深边界校正与全局次级类；R38的Δ-unit精确换框和全部校正非零正独立核查。


## R38：原Gaussian单位已给全部有限壳校正非零

[R38](results/R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md) 在同一实际CM商取U_C=λ_C¹²(1−z(t_C))；改B̃=B(1−z)^(1/12)不改原I及首环MIθ*。深环O_H=M(Σ_{j≤H}p^(2j))Iθ*−(1/12)Σ_{h≤H}L_{2h}。每L_{2h}=Σr_C logU_C非零，全部层Qbar线性独立，证明保留真实r_C并以整组单位的BB处理所有跨角色相消。由此O_0,...,O_H的span至少H维；任意Iθ*=0仍允许该边界式。缺口是原外边界的另一个严格全球关系，不是有限壳或单一角色非消失。现继续原weight2/secondary比较；[文献范围](notes/gaussian-cm-double-indices-and-stark-periods.md)已排除直接套RM稳定子、adjoint取值或不存在的单一Robba外端。


## R39：一类真实边界已进入固定全球Hecke模

[R39](results/R39-exact-weight-two-hecke-boundaries-for-the-original-primitive.md) 保留同一I，给⟨I,BFθ⟩_{D_H}=−T_{p^{2H}}(Fθ²)(E0)。所有这些值及Σr_C²位于一个固定有限生成Z模，故充分大p均整；在固定p有Hecke偶递推。此BFθ测试全盘解析，无odd节点留数，因此边界没有MIθ*项。R38的logB̃有全部odd极点，其边界span无界，尚无将这两个功能等同的依据。正在审R40原角Volkenborn除极和全盘差分H模块；它能精确保留Iθ*，但global落点仍须完整证明。


## R40：原端点已变成唯一全盘解析反差分的常数

[R40](results/R40-unique-whole-disk-angular-antiderivative-and-original-slope.md) 已证明完整 marked 角平均在每个闭盘的 log 极精确抵消，唯一 W_γ 满足 δ_γ W_γ=logγ·Fθ⁰、W_γ(0)=−I*，并保留实际源共轭的 moving Hecke 迹。对全盘零 Hecke 迹空间 H，δ 为单射，cokernel 恰 ev₀；所有有限阶商为同一 Jordan 块。于是 I*=0 等价 δ²Z=(logγ)²Fθ⁰ 的全盘解析可解性。这个具体可解性与原 usual 无限相容，尚未证明其在无穷 p 不可能。有限维固定代数 germ 空间不能容纳 W；绝对 Čech 类还受真实 smooth coboundary 歧义。下一条全球研究是固定 α 而非随 p 的 γ：其固定特征零差分解具有真正 p-adic 整条 Hecke 迹约束，但各 p 商点均离开原 formal center，不能未经比较把该迹当一个 Qbar[[t]] 算子。


## R40 形式平方：已付全部阶的原接口

[补充](results/R40-supplement-full-formal-square-of-the-original-angular-antiderivatives.md) 不只给 I*² 的二次项：A_geom(Z)/(C√ℓ)=cθ²(1+Z)^λ Rθ(Z)² 完整成立。证明把任何全盘 analytic G 的 Laurent 原函数限制在第一环带稍大的盘，得到 uniformly bounded 的余项；每次 δ 除法再用同一估计。故 ord A≥2r 恰等 Fθ⁰∈δʳH。形式平方已是同一原 Rubin 元，缺口是从真实全局输入排除第二阶解析可解，而非还缺插值同一性。


## R41：原跨 theta 乘积已成为真 p-new 微分

[R41](results/R41-p-new-crossed-theta-differential-and-middle-residue.md) 付清两 degeneracy traces、actual中环唯一分支和非零Hadamard留数。单中环的二级原积分项可被其余p条分支抵消，全文明确总量 Ma₀I*。全局 p-new 权二微分在 p 为 Steinberg，而原 E_d 在 p 未分歧；不能把此 class 的非零当 usual 群判据。R40 W 在同一对应上的替换只得到局部解析微分，尚非全局代数。


## R42：实际Pan型相对lift已付但绝对点值不能跳过

[R42](results/R42-singular-weight-isogeny-lift-and-discriminant-hecke-defect.md) 保持源塔/全arrow而构造真正geometric Cartan本征的奇异权局部提升，非只给广义权。其全cyclic Hecke defect精确为原Δ单位的even校正，u⁺像为零。有限点值能由smooth零cochain任意改变，故这不是无选择的绝对Čech功能；需要真正全局相对类或校正边界。Serre导数给同一固定weight3空间，却尚有带log的完整导数项，不能删掉。


## R44：同一固定特征零差分解的真实全Hecke约束

[R44](results/R44-fixed-gaussian-difference-equation-and-original-moving-hecke-trace.md) 的Hα未依p作角投影。每个好惰p均有原全moving迹公式，因此两坏反设确实约束同一固定germ；其目标fiber点离开formal center，值是p进无限延拓和，尚非Qbar[[t]]的局部Hecke算子。primitive tame时全极均值变成单极值，使坏条件增加全纯半径；非primitive时只有全极均值零。即使无坏条件，Hα已亚纯延拓至首偶壳，故不能把去极增益直接搬给允许亚纯uniformization的André准则。真正缺的是系数算术大小或另一个同源全局算子比较。


## R43：固定有限角输入已获得真实无穷素数供应

[R43](results/R43-thirteen-fixed-gaussian-isogenies-with-tame-primitive-primes.md) 无条件证明某个固定α的tame满阶惰素集合有发散Σlogp/p，且有限13并集在每大dyadic区间至少cx/log²x。证明使用已发表B–V/下界线性筛，本文付固定进程、weighted余项、Gaussian范数小子群界和所有量词。它精确适用R44的首奇壳去极，但不能把正tame结论升级成wild满生成。固定有限组在另一正密度Chebotarev集合全为m次幂；同一γ的简单超越差分反例也说明unit半径不意味着算术A-analytic。


## R46：同一固定germ的超越端已付

R46对所有常数c证明Hα+c/B超越，且保留实际固定Gaussian算子和原theta。若能从两曲线的usual无限反设证明其一满足有效全球代数化条件，即产生矛盾。目前R43只给部分素数的全纯半径增益，R44给全Hecke迹；真正系数算术大小仍未付。


## R45：真正Hida导数已消除even校正，原p²模式仍待评价

R45校正测试含原log B̃与真Hida权导数除F。其在外环的额外log t项有确切系数1/(p−1)，原odd极点项不变。Q_H+(p−1)Q_(H−1)−pQ_(H−2)=M²p^(2H−1)I*；这是同一原斜率的有限边界恢复式。所有Q_H的p进收敛及三维线性span均兼容I*=0和非零，需要原global relative boundary的真实评价，不能删去even poles或Coleman branch常数。


## R47：真实算术tail已逐位定位

p>n的原Hα分母与原κ_m在每个有限place的精确差值相等，无坐标变换损耗。该处residue order≤n，通常并非全群p±1；usual中央整除不直接控制它。另一方面，forcing在对角X中有无限有理q-difference秩，故不能把p-line trace零当Di Vizio所需的有限秩full curvature零。待证仍是同一原分子的全球消除上界或不同的有效全球接口。


R47二次补充已将同一s、多固定Gaussian角的共同分母用真实lcm相加，gcd有power saving。它仍是对τ=0的必要条件，不是bad反设已经给τ=0，也没有把原κ_s的复大小误当全Weil高度。


R47复补充已付统一的archimedean半径>1；它不补有限位product或zero-tail。b³的复增益不能脱离3位的反向缩放比较。


## R49：普通split的同一原signed根已完整识别

原ST测度、全weight signed平方和整下降都已付。普通目标是同一个原始函数的log单位矩Kθ′(0)非零，不是任意theta测度或未定period倍数。下一比较保持原Igusa框、Katz共同period、finite Euler和tame向量，不能由正权处参考unit断言该导数非零。


R50完整普通迹已付；它的全p-root正则化不逐项赋值于log极。只拿两条水平分支会删去一个经四阶估价可证非零的补偿项，因此不能借此构造固定中心代数Hecke矛盾。


## R48：固定空间双jet并未等同两权解析

同一Jacobi函数确同时给原κ_m的全对角与alternate CM族的轴；选对称continuation可保原对角。原I*从m=(p+1)p^ν及参考的指数分母读出，辅助Hida轴从s→0读出；空间指数发生器本身不证明两种读数相等。真中心Euler保留后，正整数序列可有相同全部Taylor jets，但未得到裸family的全连续插值。


## R52：原普通导数的一支真实CM族实现

完整证明见[R52](results/R52-original-ordinary-logarithmic-slope-as-one-holomorphic-cm-tangent.md)。原Kθ′由同一原点的单个holomorphic CM族导数给出，全部tame projector、Howe det因子及Euler translates已固定。另一支为零源自固定L(E_d,1)=0，不能反向令活支导数非零。该化归没有付清第1项跨p非消失；尚不能将Hida权变化当作固定空间theta变量的导数。


## R51：真实相对端点而非裸全局微分

[R51](results/R51-oriented-two-step-primitive-and-even-tangent-values.md)给逐首步的原两步恒等式与具体relative divisor。无bad假设时同源切向已消掉R38独立log，而代数切向保留它；这两种读数不能互换。裸ω的even极点在Gauss边界聚集，不能直接沿其亚纯延拓至固定尖点。要计算常数pM I*，须对真正消极的全trace或其他带原标点的全局构造另证比较。


## R53：不能省去原系数的阶乘分母

[R53](results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md)证明原κ_m在充分大4倍指标非零，并分别控制large-prime正估价和small-prime负估价。后者确实使真实Weil高度块超二次；前者仅给3n²log n/32+O(n²)上界。因此R47有限角的任意固定二次常数不能靠增大有限输入自动压倒此界。仍需usual反设到非central分子抵消的实际传递；残余角色不匹配另文核查。


## R54：固定正theta线已实现，原权导数非零仍待证

[R54](results/R54-fixed-positive-gaussian-theta-section-and-original-ordinary-derivative.md)将原普通signed导数精确写成同一固定非零正theta截面的单位对数矩，全部原tame test、Igusa和Euler因素已付。正在研究该固定线的真实theta群与全层柱质量。即使逐层质量或有限log和非零，也必须另控极限的精确消失；正线次数、Ψ非零、空间Taylor非零均不直接提供这个控制。


R53残余补充进一步表明：对任意固定B>2，p>Bn仍保R47全部二次主质量，但其0<m≤n支持指标与两原曲线的p残余惯性连projective也不匹配。半M例外是随p分歧的cyclotomic二次扭。不能把原central整除借‘同一残余类’直接送到此主质量；这不否定另行证明的非残余传递。


R51椭圆商补充已给同一原两步relative divisor在两原E上的固定非挠像，并能固定任意有限多个独立像。它们都满足同一个惰Hecke差分式，故这个式子并不选择原weight-one Cauchy primitive。原ω与Φ_d*ω_d之间的带基点/切向比较仍须证明；非零椭圆log不能单独代入原usual判据。


## R55：同一表示和全部Hecke方程不足以选中原非零读数

[R55](results/R55-genuine-tame-theta-vector-with-zero-gaussian-central-readings.md)给真实F′=(Uβ−1)Fθ，非零、κ′₄非零、完整惰Hecke方程和固定α解复超越都保留，而所有好惰I*′、好split K′_{F′}(0)均零。故需要原tame投影/augmentation定标，或同一functional在某个正确投影向量上的非零输入。反例只针对此不充分推断，未否定原曲线目标。


## R56：全层质量非零尚不等于其原对数矩非零

[R56](results/R56-fixed-theta-group-transfer-of-every-original-ordinary-cylinder.md)给每个非零残基的实际代数theta群值及每层有限log和非零，原K′仍是这些和的p-adic极限。其v(error)≥n仅说明bad时每个非零截断可有v≥n。另第一digit E_{p,1}有明确点导数公式和所选位p²条件；换到另一Gaussian位时G/H会互换，需保Gauss因子，不能把两位都当同一connected判据。真实所有共轭/乘积公式估价正在核。


R56整刚化补充证明固定共同正密度上两原theta测度所有非零残基全深同时为p单位，全部允许p的unit柱在固定统一深度后也为单位。此结论没有对weighted log sum施加非抵消；将其与原usual二维cofactors比较仍须逐项原对象映射。


## R58：原向量定标已付，但仍须同一functional的非零见证

[R58](results/R58-complete-tame-torus-type-and-calibrated-original-readings.md)对完整tame torus type给a(V)及两原读数的精确比例，R55差分向量的增广恰零。可以寻找随p变化的正确Πtype向量作为见证；必须读Gaussian CM primitive或原ordinary Mellin，固定cusp的HT functional仍含不同相对标点。quaternion分支稠密本身不支付这个nonzero input。


## R57：dyadic型已精确，但两类微分读数尚未认同

[R57](results/R57-minimal-dyadic-type-level-eight-unit-and-original-relative-divisor.md)补正原theta K(4)与目标E K(8)之间的实际type障碍。原flat系数积分和两非零椭圆log现在作用于同一带标记signed divisor；u_T的代数gauge满足(d−½dlogU)(u_T I)=u_T dI。普通d(u_T I)还含I du_T，不能删去。原even壳无限极点乘unit仍保留，仍需真实全局/相对边界比较。原137固定经典weight2空间的Tp可逆不能用于未证明属于该空间的原primitive。


### R55正theta补充：单位柱与有限非零测试本身仍不充分

[补充](results/R55-supplement-original-section-two-isogeny-difference.md)在同一原几何上给非零正线截面s♭，保R56 Euler和全部柱性质，同时每个好p的unit log矩为零。新degree和theta pairing标签均重算，未套原s的零除子。故跨p论证还必须用原s独有的算术信息，不能只用非零截面、正度、全部有限log和非零或全深单位柱。


## R60：原first digit的共轭不能全部套central bad

[R60](results/R60-all-ordinary-gaussian-rays-and-the-opposite-place-fourier-transform.md)付全部ordinary标记相位和完整opposite Gauss。原usual无限只使j=1及其对置j=p−2的矩估价从≥1升至≥2；按全部嵌入平均仅增加2/φ(p−1)。其余矩分别是u_{p−j}或u_{j+1}的modp读数。某个共轭unit严格证明E非零，但不证明原central位v(E)<2，更不直接证明原K′非零。全局预算另文给出；Gauss归一化会同时改变arch与finite两侧。

### 21:13同行更新

已全文读#16至R44及#17至R30的HANDOFF、全部新评论。#16R39整个第三ac平面D(0,Z,H)=0，不能再要求该方向非零；其原strict t≤4是另一充分入口但无无限上界。#16R42允许任意h的usual⇔原signed torsion Y=0，τ=2h−ordA；不能将μ=0代作此长度界。#17R28真degree2/3单源字非零仍充分；R29/R30保完整K2/Hilbert moving边界。原文已交专职代理逐篇对接。


### R60范数补充：现有product-formula缺口已量化

[完整预算](results/R60-supplement-global-norm-budget-for-the-original-theta-digit.md)已付真实全部arch均值及非p分母，不再将它们列为未知。原方向平均≤3/2+o1，因此至少1/4−o1的变角色共轭v<2；这并不选中原central角色。所有原bad条件的平均额外贡献只是2/φ(p−1)，不能压过3/4量级缺口。固定Gauss归一化同时移动finite和arch预算，无增益。


## R59：原乘法投影确实非零，仍有两项精确relative差

[R59](results/R59-fixed-nonzero-elliptic-projection-of-the-original-theta-section.md)已不再用任意另一个weight2测试：α=KS(FθH)真的由原Fθ乘固定holomorphic Eisenstein得来，eΦα=cΦ*ω非零，H(o)非零。原ω=Wα，W=(k_bTH)^−1，故 pM(I*+c logP)=R_Z((W−1)eΦα)+R_Z(W(1−eΦ)α)。右侧两项有同一原基点、t切向与log分支，原even极点没有删去。要证I*非零仍须控制这个确切和；仅eΦα非零或整壳其他读数非零不够。


### R61：even cone椭圆log非零的准确范围

R61已证明原每个even cone的加权椭圆log非零以及跨层独立；权是R37的原残数，并非任造系数。其最高角色来自随深度增长的原CM商点。原first-odd中央均值I*仍是另一个相对读数；even-pole非零没有给出原outer-boundary的值或它与其余项的非抵消。


### R61补充：全sphere非零仍须中央比较

全sphere的全部tame角已付，不再只知每cone。证明给每个固定p的充分深阈值，未给随p统一深度。真实augmentation-zero V=Fγ−F仍有全部深even-shell非零与独立，而其I*_V=0；要回传原F必须检测R58的规范a商，不能以任一非零shell替代。


### R62：真实ordinary乘积的首位入口

R62将原Kθ首导数是否为单位等价于原CRT两坐标Robert二次乘积是否局部非p幂，保留full twist、整Coleman格及真实反圆分方向。它还证明首位满足时通常整个p主部为零。目标允许Kθ′有正估价，故全精度入口继续保留；首位条件不是必要条件，无穷成立尚未证明。


### R62全h与同行R45/R46

原反圆分乘积已有任意p^h精度，首次检测深度恰2v_pKθ′+1，因而无需限制首位unit。#16R45已登记pure/mixed精确桥及反圆分ν^-非零与usual有限的零集比较；R46在ordinary异符号密度1/4支将两项合成同一固定有理f的全hétale/Igusa C_h，彼此不抵消。仍须证明在无穷研究p上存在检测深度，不能从固定f非恒定直接得到该频率。


### R63：原全Hasse读数与原中心须区分

显式Hasse水平列已消去base的预先GM曲率，原primitive的relative曲率仍非零且两行残数列rank2。这些是全曲线其他超奇点的真实值；它们不评价原固定O的中央平均。接下来的R64必须在同一O读取Cartier系数，保留原归一化和特征零任意精度可能性。


### R64：原中心首位的完整固定坐标式

现在原κ_(p+1)在原O准确等于Cartier(F b_< dt/(d h²))的中央值之p次幂，原I*/p的符号与node单位亦已付。h为实际Hasse，b_<来自原B的p整低jet，并可用规范Bezout多项式与一个固定两cusp log表达。须证明这些原中心值在无穷p至少一行非零，或转向允许其首位为零的更深原读数；全曲线曲率rank2不自动给这个评价。


### R64 补充：实际相对 Frobenius 周期 jet 与固定 Cartier 输出

实际相对 Frobenius 已识别，含对偶行列式、原点归一矩阵、Hodge 列的 p 除法和双 Cartier 的半线性。输出极点界固定，但该输出仍依赖 p；不能据此调用固定绝对 motive 的 Chebotarev 非零。


### R64 补充：全局 divided Frobenius 伴列与原中央 Wronskian

全局 B_Fr 的实际晶体来源、Hodge 源列除 p、Hasse 另一列、Kedlaya 分母损失的统一整性及 O(p) 固定极界已证明。所得中央公式仍是同一 p 依赖乘子的指定取值；须证明对无穷 p 至少一行非零。


### R59 补充：固定椭圆投影在原中央 Cartier 泛函内的精确分解

原 κ 的两个 Cartier 余项已精确写出；固定非挠椭圆值没有单独幸存的 mod p 常数。高阶消失的投影使两项均正则，但 KS^-1(eα)/H 可在内点有极点，不能误用 R58 的 a(V) 把其非零当原中央非零。


### R65：两原 first-tame Robert 单位格与指定 ordinary 角色

原 j=1 是真实 finite-tame 单位格中的一条指定角色线；两 usual 无限时这两线的全局指数各至少 p³。已证平均上界与许多其他 primitive 角色不排除 j=1 同时落在例外集，仍须保留指定角色的全球约束。


### R66：同一固定 coherent 上同调上的两原中央矩阵项

原 κ 两行已落在同一有限维固定 coherent 空间及两个固定 covectors，但 A_p 乘子来自实际相对 Frobenius 且随 p 变。其 Hasse moving 零处 Kummer 惯性随 p 增长，不能把同一 rank-one map gauge 成固定开集上的可逆 absolute Frobenius。


### R66 补充：实际 projective Frobenius 的 tautological 比值和全上同调推前

固定曲面与 tautological ratio 已真实构造，且推前恒等式对整个 H² 成立；但所用归一 divided Frobenius 图 Γ_p 仍随 p 变，沿其 multiplier 的 Kummer 惯性为 p+1。需把原标点两矩阵项接到可用的非消失输入。


### R67：同一相邻临界因子的两实际椭圆周期恢复原中央比

R67 给实际对应原中央 numerator 的 torsion Heegner projection 和非挠参考，不再用任意椭圆投影。但外部 CM 系数 tensor 的非挠还须在同一标记中分离两个 p-adic coefficient embeddings；原中央读数将在伴稿由指定二阶 primitive 精确读回。


### R67补充：原惰性斜率与挠 Heegner 投影处第二原函数

原来的 usual 有限性判据已精确等价于这个 K* 非零的充分输入；尚未证明 K* 在无穷多个惰素数非零。不能用参考 Heegner 点非挠替代分子的第二原函数值非零。


### R68：全深原普通迹的固定挠点留数下降

留数数组在固定代数域且输入支持固定，但下标随 p,h 增长。尚无上界排除每行七项同时含 p^(3h)，不能从固定有理函数或留数本身非零推出原外加权迹非零。


### R68补充：原双 Euler 因子与完整二维除性网格

这是原 Katz/Robert 代数矩的精确固定留数实现及更强全网格必要条件。两 usual 无限时每项 p^(4h) 仍未被统一上界或同一中央角的非零关系排除；非中央角的递推项不能擅自用原除性控制。


### R67补充：固定法函数与原惰性读数的椭圆范数

原下一位已实现为实际 elliptic norm 的 divided tangent，但其 degree-p 输入依赖原相对 Frobenius 坐标到模 p²。保持整个 special fiber 而改变 lift 能任意改变该下一位，故裸 rank-two Dieudonné module 不足。无穷非零仍待证明。


### R67补充：两原第二周期在同一导子800椭圆曲线上

相同辅助 elliptic target 不消除 χ137 与 χ219 的不同有限投影。两个指定第二读数同时为零尚未排除；共同 A 的一条任意非挠 Heegner 点不能代替这两个指定 torsion 投影的第二值。


### R65补充：双 Robert 刚化边界与原中心角色

交叉 U⁴ 在 ordered tensor 中的非 p 除性不能移到实际 CH0 或 usual Tate cup；后两者在文内分别证明为零。原单中央角色仍含 O 的读数，双中央投影消掉其常数；没有由全局相对边界得到两原指数之和上界。


### R67补充：固定 Gaussian 差分提升及其真实算术代价

改用真实椭圆 J 后去掉旧 theta forcing 的 factorial 障碍，但 δ 逆的大素分母仍可被原 numerator 消去。R43 的 tame 满阶 primes 不落入 degree≤n<p 的这些 resonances，故其解析延拓改进尚不能控制该大素尾。多个固定 Gaussian 差分也不共享一个非零原函数。


### R70：真实 Kronecker 核、Gaussian 对称及有限非零矩阵

实际指定矩形 Gram 非零与连续方子式的小复上界是两项不同结论。原中央网格高除性仍未传到整矩阵额外 Smith 因子；R69反构表明需真跨角关系。新实际sigma核提供该研究对象，但没有完成无穷非消失。

### 2026-12-03 23:24 R67四阶接触与实际Miller除子

原首层M个节点的像分成M/4个点，各计四次；其和为零，实际elliptic Miller函数及analytic unit精确恢复原Phi。K的单位修正尚需保留；此结果本身不提供K无穷非零。

### 2026-12-03 23:24 R67原Miller第二读数的首个除p位

支付真实Galois下降、mu_M平均坐标与全部高指标分母后，原Miller表达的unit与t/Z修正均在p³。K*/p²=−x* j_M/p=x*²[Z^(2M)]J modp。该同一digit对无穷p非零仍未证，未用特殊纤维近似替代W2 lift。

### 2026-12-03 23:25 R67共同800曲线上的原四阶接触

同一A:y²=x³−5x上的两原numerator均可使用实际四阶Miller构造及p³ unit消去。各原character及测试向量不变，仍没有强迫两个指定第二读数至少一个非零的关系。

### 2026-12-03 23:25 R68固定有理权及Euler坐标

原七项测试可用固定有理数t_n,b_n表达，先在整I²类上控制误差再除q²。原需无穷p非零的指定测试仍未证明；新参考消除参数中的p-adic周期，并不提供其所有其他素位分母的额外界。
