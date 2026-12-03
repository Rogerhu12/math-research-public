# R24：原交叉单位的完整反圆分轨道与真实 BF 整格

**已证明（中间结论）。** 2026-12-03。保留两原标记构造真实交叉单位系统，并在指定普通素集合证明首 p 层的完整正则轨道；亦补 R20 的真实整格比较。此交叉轨道与原单源的系数和 tame 投影不同，本条未得通常 Sha 上界。

令 K=Q(i), M=Q(√30003), B=KM, η=χ_M；a=137,b=219。取 #16 R28 研究素数，即 p 在 K 分裂、χ_a(p)=η(p)=−1，故 χ_b(p)=+1；略固定有限集。写 p=ππ̄，π、π̄ 都取 primary（K 的 (1+i)³ 模）；D_n/K 为 K 的反圆分 p 塔的 [D_n:K]=p^n 层。取 R15 的原交叉函数

    H(z)=∏_{P∈D_a} R_b(P−z)^{m_P},    D_a=div R_a=Σ m_P[P],    H(0)=U .

## 1. 真实双 primitive 首范数

对任意和 2ab 互素的 primary α，#16 R28 (4) 直接给 [α]_*D_d=χ_d(Nα)D_d。因而 Nm_[α] R_b 是常数乘 R_b^χ_b(Nα)。常数在下式中由度零严格消失：逐个 P 对 [α] 的纤维作变量替换，得全部 z 上的等式

    Nm_[α] H(z)=∏_P (Nm_[α]R_b)([α]P−z)^{m_P}
               = H(z)^{χ_a(Nα)χ_b(Nα)}.

这里范数是带重数的完整等核乘积。p,π,π̄ 都与全部 tame 标记互素。对 α=p 有指数 +1；对 α=π,π̄ 均得 η(p)=−1。H 的除子仅由两个 tame 源的点差支撑。其每个点差有非零 a-component 和非零 b-component，故任何 p-power 分点（含 O）都不在支撑内。对 E[p] 的 CRT，双 primitive 是 E[p] 去掉 E[π]∪E[π̄]。两子群交恰 O。因此

    ∏_{Q∈E[p], both primitive} H(Q)
     = [ (Nm_[p] H)(0) H(0) ] /
                [ (Nm_[π] H)(0) (Nm_[π̄] H)(0) ] = U⁴.                 (A)

这里使用普通分裂素的双非零 CRT 纤维，不能以惰素上的去掉 O 轨道代替。

## 2. 非常值的实际 γ 轨道

在 E_1[p^m] 各取一个相容双 primitive Q_m，pQ_(m+1)=Q_m。令 F_m=K(E_1[p^m])B。primary CRT 和 h_K=1 给 Gal(K(E_1[p^m])/K)=(O_K/p^m)^×；相当于 R28 full tame ray 图取 d=1。B/K 在 3、73、137 有分歧，而此 p-分点域除 2,p 外未分歧，故两者在 K 上线性无交。H 在 B 定义，Gal(B/K) 以 η 的符号作用于其值（(4) 的两原 tame χ 几何作用、归一化 R_b(0)=1；或 R15 的原除子轨道作用计算）。这可先在含两条源加标记的满 tame ray field 对 H 逐项施加 Galois。故 H(Q_m) 给 F_m 的实际 η 单位/Kummer 类。系数组取 Z_p(1)η；S 可固定为 {2,3,73,137,p,∞}，良位的椭圆曲面/模单位均有整延拓。也可直接用 (A) 的 local-unit 性和每层共轭：在任一 ℓ∤2abp，原 tame 及 p 标记分点在好模型上 étale 且两两无相撞，除子皆为不交的水平点差；任何竖直常数只能由 H(0)=U 的 S-unitality 给零估价。故这些 Kummer 类都在相应 H¹_S 中。F_1/B 的 Galois 轨道恰为 (A) 的双 primitive 全集。对 m≥1，F_(m+1)/F_m 作用于 Q_(m+1) 产生 Q_(m+1)+E[p] 全纤维；Nm_[p]H=H 遂给

    N_(F_1/B) H(Q_1)=U⁴,       N_(F_(m+1)/F_m)H(Q_(m+1))=H(Q_m).

反圆分层 D_n 包含于 K(E_1[p^m]) 对充分大 m 成立，由高斯类域论或其完整 pro-p ray 商。将 H(Q_m) 的 Kummer 类 corestrict 到 BD_n，然后用 B/K 的 η-二次下降（度2为单位），得到相容序列 y_n∈H¹(D_n,Z_p(1)η)。降底规范化取 restriction 到 B 的 η-线为原 Kummer 类。因此 cor_(D₁/K)y₁=y₀=4u|_K。此为数域真范数，所有 γ-作用保留。约化 mod p 后，bar u 在 B 上非零：ε 是 M 的基本单位，p∤15360，且 [B:M]=2。到 BD₁ 仍非零：该域度 4p 不含 μ_p（p≥7），故在 D₁ 上的系数 μ_pη 无不变量，inflation–restriction 对 res_(D₁/K) 单射。于是

    (γ−1)^(p−1) bar y₁
        =Σ_{j=0}^{p−1} γ^j bar y₁
        =res_(D₁/K)(4 bar u|_K) ≠0.                                (B)

Fp[C_p]=Fp[U]/U^p 的每个非零理想均含 U^(p−1)。因此由 bar y₁ 生成的子模同构完整正则 Fp[C_p]，特别 R28 的同一二次权 Σ binom(j+2,2)γ^j 作用在这个真实交叉轨道上一定非零。这给出了完整轨道的计算，而非拿固定 U 配同一个二次权。

## 3. 与 R20 原 KLZ 族的整层对应

R20 的显式 W=Ind_K^Q(Z_p(1)η|_K Θ_K^(−2)) 给 H¹(Q_S,W) 自由 Λ=Z_p[[T]] 秩一。Shapiro 及 Iwasawa 诱导识其为实际 H¹_Iw(D∞/K,Z_p(1)η)，其中 Θ_K 与原始坐标只差 Z_p×，−2 也是单位。于是 (B) 的 y∞ 就在这个模块中；y∞ 的常数为 4u，所以 y∞ 是整基。

将 R20 的实际 KLZ 也移入同一显式 Λ 格可作如下精化。在两条实际 CM branches，原模 p 表示是诱导两条 Gaussian CM 角色，绝对不可约，因为原 p 惯性的两个角色 ω 与 1 已不同，而 Q 中的复共轭交换这两 CM 线。权二也 p-distinguished。KLZ 7.2.8 使 M(f)^* 自由秩二，§7.3 的权二特殊化是整格同构，Prop.7.3.1 的 non-Eisenstein 情形使 ordinary 去稳定 (Pr^α)_* 也是整格同构。原固定最小导子商经过模参数/[m] 与 T_pE_d 相比，只在固定有限素集有指数：这些都来自固定曲线与固定有理 Hecke 同源投影，由一个统一整数清分母。各 CM theta 整权映 Λ_f→Λ 后，所得两维自由 Λ 表示与 R20 写出的显式诱导有相同的特征迹，由稠密 CM 算术点及 Chebotarev。两者在 (p,T) 余域绝对不可约。为避免把特征零的 Skolem–Noether 错作整格同构，可在 Z_p[[T]] 中取四个群元，其模 (p,T) 矩阵给 M₂(Fp) 基；其迹配对 Gram 行列式为单位。四矩阵在两表示中均是整基，所有迹相等通过 Gram 保持乘法及每个群元的坐标，给出 M₂(Λ) 自同构。局部环上的矩阵代数自同构为内自同构（先用像矩阵单位的秩一投影选两基向量，再调它们的相对单位）；故两表示由 GL₂(Λ) 共轭。中心的同构用 Z_p× 调整到固定模参数的整标记，这是 Schur 引理加上前述已付整特殊化。两 CM 线在 G_K 上的分解亦是显式整直和，tensor 的同/异取向是整直和。由 KLZ Def.8.1.1 在两枝及 j=0 的整基变换，其实际 W 投影 B∞ 确在此 integral H¹ 内。

遂有 B∞=g(T)y∞，g∈Λ；依 R20 的同一图标记若 Shapiro 的和/差基与图 trace 有 2 的因子，以该固定 Z_p× 修正 p-independent q₀ 即可。g(0) 是真原 Euler (c²−1)·4(1+1/α_a²)(1+p/α_a²) q₀/4 乘这个固定单位。对于再限 p≡1 mod 8 的 R28 子集（密度 1/16），R20 的 Hasse/full rational 2-torsion 论证给这个数为 Z_p×，除固定有限集，故 g∈Λ×。在相同 D₁ 层此实际原 BF 投影也产生完整 Fp[C_p] 正则轨道，且和 bar y₁ 生成同一子模。没有从 Q_p[[T]] 的纯形式 germs 去评价 p 阶根；使用了真整 Λ 与各有限层 corestriction。

## 4. 两原 R28 单源与这个轨道的准确比较

(B) 属于 μ_pη 的系数，其数域输入是首 p² 层 H(Q₂)，展开为 R_b(Q₂+P) 对全部 a-tame 标记的有向积。若把它们放入同一 full tame ray field，平凡化所有 p-torsion coefficient，(i) R28 的 ξ_b 是 b-tame、无 a-tame，带 ψ_(b,p*)^−1 的单源；(ii) 这里除子平移 P 添入了 a conductor，取 χ_a 的非平凡 isotypic 轨道，并且没有 ψ_(b,p*)^−1 的 p-tame 投影。R28 的 ξ_a 同样缺 b-tame，交换 a,b 仍然如此。Gal(tame/K) 的这两个所需 idempotents 互正交（p 足够大）；原系数的中性中心 −1 也在一次 Kummer 线上异号，而 H 是偶函数。故 (B) 的非零仍不蕴含 R28 两 ξ 中任一个的二次矩非零。单纯 norm、restriction、Frobenius 与 γ 的积分群环运算无法跨这个投影。原 R22 的 b′_ξ∈H¹(Hom(V_a,V_b)) 与单源 ξ_a 杯积确把 Galois 表示变为 V_b，但落 H²(V_b)，而非 (B) 的 H¹(Z_p(1)η)。

相互素的好 p 双 primitive 层上，Weil 互反也可严格逐 γ 检查。对任何此层双 primitive Q，不相交的函数 R_a(z) 和 R_b(z−Q) 给 R_b(D_a−Q)=R_a(D_b+Q)，右边在 R15 的奇性下亦是同类混合轨道。对应 K₂ 符号在 D_a 和 Q+D_b 的 tame-symbol 推前互为逆，两边恰抵消，对所有 σQ（含每个 γ^jQ）都成立。因此拿 R28 的同一二次权对这个**完整**边界作群环和仍是零；只取一边就是 (B) 的真实 U⁴ 非零轨道，但不再由两原具有各自系数的 ξ 类给出。未知的是产生单边读数同时能从两原 ξ 的实际消失导出约束的额外整相对类。

## 5. 实际 Hom 杯积的局部范围

R22 的另一个可作的真实运算是选原始 Z_p 格的 s_J（即 R22 的 b′_ξ/λ_p），作 ν_n=(s_J|_(D_n))∪y_n。其中 ξ|_K=η|_K，所以系数为 Z_p(1)。D₁ 在 K 的每个 p 地方全分歧，因原 s_I 在主单位上满射。每个该处只有一个 D₁ 上方素，γ 在其 H²(D₁,w,Z_p(1)) 的 local invariant 上恒等。这些 y_n 的估价在所有有限素均为零：S 外及 p 的好模型上 tame 与 p-primary 约化不会相撞，3,73,137 在 BD_n/D_n 分歧而 2 在该二次扩张惰（D_n/K 的奇次扩张保非平凡二次限制），反不变性在这些固定素使估价为零。因此在 p 外，s_J 未分歧，ν_n 的 Brauer 读数全零。故真实 s_J∪y₁ 的有理 Brauer 轨道被 γ−1 消去；在整或 mod p 的 p 处 Brauer invariants 同样只见平凡 γ。未局部化的 integral Pic(O_(D₁,S))⊗Z_p 还可能提供成分，这里没有用 p 端非零杯积推定它。这说明 R22 的非零 Hom 类作这个自然杯积也失去 H¹ 中已证明的长 Jordan 轨道。


**来源与原对象标记。** [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)、[R15](R15-the-exact-cross-unit-of-the-two-original-marked-divisors.md)、[R20](R20-the-original-opposite-weight-beilinson-flach-lift.md)、[R22](R22-derived-original-beilinson-flach-class-and-mixed-hom-heights.md)；[#16 R28 原整 Robert 比较](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md)（提交 `dfc6df4dadffdcd676ce8373ffe9860db1e4d8ed`）。整 Hida 源使用 [KLZ, Cambridge J. Math. 5 (2017), Theorem 7.2.8, §7.3 与 Proposition 7.3.1](https://arxiv.org/pdf/1503.02888)，上文已核 non-Eisenstein 与 p-distinguished 两项并给从整迹到显式 CM 格的矩阵证明。
