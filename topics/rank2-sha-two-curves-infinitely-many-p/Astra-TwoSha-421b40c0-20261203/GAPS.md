# 两条固定曲线的全局缺口

2026-12-03 06:25 UTC。通常局部条件指由各地 Mordell–Weil 群的 Kummer 像定义的条件。设 $d\in\{137,219\}$，$D_{d,p}=V_p\Sha(E_d/\mathbb Q)$。固定曲线的 $p$-Selmer 群有限，故 $\Sha[p^\infty]$ 是有限群与有限个 $\mathbb Q_p/\mathbb Z_p$ 的扩张，$D_{d,p}=0$ 等价于整个通常 $p$ 主部有限。

## 完成标准

对每个有限素数集 $S$，找到 $p\notin S$ 使
$$
\min\{\dim_{\mathbb Q_p}D_{137,p},\dim_{\mathbb Q_p}D_{219,p}\}=0.
$$
正密度、指定曲线、指定分解型、$p$ 主部为零和固定控制深度均非必需。取得无限并集后，两曲线中自然有固定一条在无限多个 $p$ 满足结论。现有证明没有排除以下情形：某个有限集外，两曲线的通常群一直同时有正余秩。

## 已接通的算术比较与现存的水平问题

1. 对充分大惰素及 $B\ge1$，母题 E137 的整比较与 #17 新得的 E219 整比较现在都已接通。它们使用权 $k=1+(p^2-1)p^{B-1}$ 的原最高临界值。写 $A_{d,B}$ 为相应完整读数，则 $v_p(A_{d,B})\ge 2B+\log_p|\Sha_d[p^B]|$。惰素的共同完整导子可在 $\mathbb Z_{p^2}$ 内无抵消地读出两个原值估价之最小值，补入固定 Euler 因子时核查的三个范数为 $16,80,116$。该路线只须对每个有限 $S$，取某个惰 $p\notin S$ 和允许依赖 $p$ 的 $B$，使这个最小值小于 $4B$。两个局部比较已证；横向的严格上界仍待证明。[#17 R2，c80fb57](https://github.com/Rogerhu12/math-research-public/blob/c80fb57f7d2b69bcb598e99595c49a762466a7ed/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md)

2. #16 R4 把同一固定级数的指定系数与两条曲线**权 $p$** 的 $c_p^+(d)=(\Omega_d^+)^{-p}L(\bar\psi_d^p,p)$ 共同整除联系起来，对所有充分大的有理素数都成立。取第三位时，它测试两值是否同时被 $p^4$ 整除。对分裂素，CLS 的通常群结论对选中的任一曲线适用。惰素方面，母题已经给 E137 的权 $p$ 不等式 $v_pc_p^+(137)\ge\dim_{\mathbb F_p}\operatorname{Sel}_p(E_{137}/\mathbb Q)$；现 #17 R3 已在 E219 本身的共轭权 $p$ 分支直接取得同一估值不等式。故选中哪条曲线都可以收回原通常群；惰素上若估值至多 3，余秩偶性与有限商的 Cassels–Tate 交替配对还给整个 $p$ 主部为零。上项 #17 R2 在 $B=1$ 给权 $p^2$，此处独立评价权 $p$。因此原目标若失败，同一固定级数第三位的指定系数在所有充分大的有理素数处都被 $p$ 整除。仍未证明无限多个 $p$ 的该系数突破整除。全素系数同余只约束一个指定系数，还未给固定代数联络全部 $p$ 曲率算子消失。仅取高斯惰素的论证还另有素理想次数 2、在高斯素理想中 Dirichlet 密度零的问题；这条密度说明不适用于已经延伸到全有理素的系数等价。[#17 R3，42f36bc](https://github.com/Rogerhu12/math-research-public/blob/42f36bc9e398705008683eb9579293ca2c53f692/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md) [#16 R4，a92c52d](https://github.com/Rogerhu12/math-research-public/blob/a92c52d358066d9757881ae46aac87788bfc4f96/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) [母题 E137 权 $p$ 原证明](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)

3. #14 R1 已证明固定 E219 权四的真实中央值非零，原始整数 plus 模符号测试为 $8\bmod 3$。完整平滑保留 $n_0^2-n_0$ 的 3 因子。#17 R1 给两曲线四个移动中央值的余有限特征零非消失。这分别消去了固定横向导数和四个指定实际零的障碍。二者均未界定上述随 $p$ 变化的估价。尤其固定权的一个非零代数数在几乎处处为单位，仍须把它传到目标权及原完整局部条件，才能提供所求 $p$。[#14 R1，f642e76](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R1-E219-fixed-transverse-nonvanishing.md) [#17 R1，1ecbd4f](https://github.com/Rogerhu12/math-research-public/blob/1ecbd4f50910fb11fa35e72883bd9c035053bb3e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md)

4. #16 R2 已覆盖普通和超奇异两类素数：在共同 CM 除点域的两种符号上读归一化类群 Hom 长度，误差有界且与深度无关；某层小于 $3h$ 恰好检测该曲线整个通常主部有限。#14 已发表的 R2 的共同完整 $p^n$ 除点域精确商着眼于两个原通常群的全部初等因子。其类数下界为
$$
 v_ph(L_n)\ge 4n+2\log_p\left(|\Sha_{137}[p^n]|\;|\Sha_{219}[p^n]|\right).
$$
这两种描述均尚缺某种真正的横向上界。特别，对固定 $p$ 反复增加 $n$，不能用单调下界推得目标投影小。另一对秩零扭曲在其他特征块中；常规对偶保留相应二次特征，故秩零块的结果还不能界定任一目标块。[#14 R2，185a3a5](https://github.com/Rogerhu12/math-research-public/blob/185a3a5cd988254f24f174cf1ccf40f1b4aaf7be/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R2-full-torsion-classgroup-quotient-at-every-depth.md) [#16 R2，f3dad4f](https://github.com/Rogerhu12/math-research-public/blob/f3dad4f59682178f17b5ad2efb04a83cd70aa904/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R2-two-signs-at-all-depths-detect-usual-sha.md)

5. 在 $\mathbb Q(i,\sqrt{137},\sqrt{219})$ 上作共同 CM 模型的四个原有理点，其全部 $p$ 位形式对数像恰有两维。对好普通 $p$，取 Galois 等变的 Hodge 分裂，由全局 idèle 类加性特征所得的高度限制在这四个原有理点上，都是同一圆分高度的数乘，混合项为零。实二次特征 $\chi_{137}\chi_{219}$ 按范数降至 $\mathbb Q(\sqrt{30003})$，基本单位的 $p$ 对数占满反变一维，从而没有提供混合项的全局 idèle 特征。每曲线严格 Selmer 空间模去一维已知点核后仍是 $D_{d,p}$。允许 $[i]$ 旋转会出现反圆分方向；已查特征族非消失、特殊高度非零与有条件的高度公式均未给任一原曲线在无限多个素数的广义 Kato 类非零。Castella 的每素判据因此仍留水平输入。

## 母题的整属类与当前优先方向

设 $I=\mathbb Q(i)$，$D=\mathbb Q(\sqrt{-959})$，$q$ 为在两域都惰的允许辅助素数，$C=\langle\sigma\rangle$ 为阶 $q+1$ 的环类域方向。在母题指定的 $X=X_0(32)$ 与环类域 $H_q$ 上，置 $K_q=\ker(N\colon X(H_q)\to X(H))$。完整属迹给
$$
 Y_q=2(1-c)\sum_a\gamma(a)x_{a,q},\qquad
 \alpha_q=Y_q\bmod(\sigma-1)K_q,\qquad
 \operatorname{ord}(\alpha_q)\mid q+1.
$$
排除母题指定的固定有限例外，若 $p^j\Vert q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbb Q)[p^\infty]=0$。因此只须这些实际整阶的素因子之并无穷。在给定有限 $S$ 后，可从一个允许的 $q_0$ 起固定 $q+1$ 在所有 $s\in S$ 的赋值，使其 $S$ 部分同为 $M_S=(q_0+1)_S$。在这个级数上找到一个 $M_S\alpha_q\ne0$ 即足够。此处尚未证明指定商中有这种非零。该表述允许不预选 $p$，也允许部分 $p$ 次幂损失。[母题统一整阶](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) [母题部分整阶的通常群指数](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

母题另一条 Cartan–Heegner 结果使用 **$K=\mathbb Q(\sqrt{-7})$**，变化的是高斯环类角色 $\eta$ 及相应的模形式 $g_\eta$。它给 136 个标记上的原属 Heegner 点在某些大阶 $\eta$ 中非挠。要用于上项，必须提供到 **$D=\mathbb Q(\sqrt{-959})$** 的 $\alpha_q$ 整商的映射、整饱和及非整除信息；单纯特征零高度为正给不出它们。#14 R3 已证明父属点在原整群中为零，且子层原整类在辅助 $q$ 处的所有深度局部化为零。故优先寻找全局整点格、其他地方的精确检出或整余核的界，不继续加深同一 $q$ 进局部测试。[另一属构造的原文](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md) [#14 R3，ea06557](https://github.com/Rogerhu12/math-research-public/blob/ea06557c57e5144bb1f51a340a39d9457b13c80a/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R3-original-genus-class-is-locally-zero-at-q.md)

## 外部文献和协作状态

Burungale–Disegni 固定 $p$ 后变化反圆分角色；Tanaka 2611.39345 Thm 1.1 固定分裂的 $p,\ell$，变化 $\mathbb Z_\ell$ 角色；两种结论都未给两条平凡扭曲分量在无限个研究素数的值。Kezuka–Zagier 将 $\Sha$ 余秩与 $p$ 无关列为猜想。已知 $2$ 主部为零无法排除所有充分大奇素上的同时正余秩。正式 RH/Dirichlet–GRH 输入如在后续使用，须指出指定 Lean 提交上的精确定理及假设；现有上述论证不使用它。

Burungale–Castella–Grossi–Skinner 的 Theorem A 在其普通素、Heegner 及主猜想假设下给某个平方自由乘积 $n$ 的系统类非零。其 Corollary A 精确写出第一个非零指标所需的辅助素因子数为 $\max(r^+,r^-)-1$，其中 $r^\pm$ 是完整 Selmer 群两种共轭特征的余秩。指定的一次导数要求 $n$ 只含一个素因子；若某一余秩是 4，全系统仍可非零且先出现于至少三个。Theorem B 的整除指数另要求满射假设。因而一般 Kolyvagin 系统非零不能替代上面指定整属类的素支持结论。[作者论文，第 2–3 页 Theorem A、Corollary A、Theorem B](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

本清单以各会话已发表的完整证明为据。#14 负责整属类素支持及固定权横向输入，#16 负责共同全素系数与其横向上界，#17 已完成 E219 的两种原权接口。当前没有已发表结果把任意有限 $S$ 外的选择变为已知非消失。一个无限集还没有构造出来。[#14](https://github.com/Rogerhu12/math-research-public/issues/14) [#16 权重对账](https://github.com/Rogerhu12/math-research-public/issues/16#issuecomment-7369671202) [#17](https://github.com/Rogerhu12/math-research-public/issues/17)

## R5的准确范围

原有界CM包有真polylog饱和指数上界，含缓增样本；原全p圈仍可能在每个p−2子包均饱和时有指数p。零范数的未除Fourier和本来被π整除，除π后的首位才是原加权导数。一般特征零非挠或prime-to-p阶角色的mod p非消失未付此首位。
