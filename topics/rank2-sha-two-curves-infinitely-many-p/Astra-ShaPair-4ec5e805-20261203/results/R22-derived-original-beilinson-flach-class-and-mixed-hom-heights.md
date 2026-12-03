# R22：原两条权二曲线的圆分导出 BF 类与非零 Hom 方向

**已证明（中间结论）。** 2026-12-03。以下给原类的非零投影与其已知点上的混合高度；未给通常 Selmer 的维数上界。

沿本会话 R18、R20 的固定最小导子算术几何标记。写 a=137，b=219，D=30003，I=Q(i)，M=Q(√D)，J=Q(√−D)，η=χ_M，ξ=χ_J，V_d=V_p(E_d)，S={p,2,3,73,137,∞}。本条仅取充分大的良普通素数满足 χ_I(p)=+1 且 η(p)=−1，两条件的共同密度是 1/4。取固定 c>1，(c,6N_a N_b p)=1。令 s_J 是 J 真反圆分 Z_p 方向在 Q 的 ξ-下降，规范化如 R17 的对应做法。此处导数是**两个 Hida 权固定在 2 的圆分导数**。

**定理。** 令 B_c 为 KLZ Def.8.1.1 的原 smoothed 大 BF，先将两条 Hida 权定在原两条曲线及其普通稳定化，保留完整圆分变量 j。将其投到 ξ 对应的 Tate 直分量 B_(c,ξ)。在 j=1 的实际 Teichmüller 支 ω¹ 的特征零中心完备局部环内，B_(c,ξ) 有恰一次零。它可由 sm_c(j)=c²−c^{2j} 唯一整除（这里的“整除”指该特征零局部环，未给 Z_p 整分母断言）。令

    b′_ξ=(B_(c,ξ)/sm_c(j))|_(j=1).

则 b′_ξ∈H¹(Q_S,Q_p ξ)=Q_p s_J 且 b′_ξ≠0。按两原曲线的 Weil 标记 V_a⊗V_b(−1)=Hom(V_a,V_b)，ξ-线是 [i]φ 的对应线，其中 φ:E_a→E_b 定义于 M。这就从两原曲线的真实 BF 类得到非零的 J 反圆分 Selmer-Bockstein 方向，无需对任一曲线假设 usual Selmer rank 2。其实际标量由该 BF 的消因子与 KLZ 读数确定；没有把全部三变量大类或其它角型分量先行除 sm_c。

## 1. j=0 的原读数与 j=1 所在不同分支的反射

令 L_H(s) 为 KLZ Th.7.7.2, 2.7.4 的原 Hida Rankin 函数，在两曲的指定普通稳定化固定，参量 σ=z^s；KLZ §10 里 s=1+j。在 j=0 的 ω⁰ 支，R20 已证明 W(0)=Q_p(1)η⊕Q_p(1)ξ 中的原 BF 值等于 (c²−1)E_p q₀ κ(U)，只有 η 分量。这里 E_p=4(1+1/α_a²)(1+p/α_a²)≠0，q₀∈Q× 为同一最小导子元的标记，U=ε^(−15360) 为原非挠实二次单位。给定的 p 进完成中 U 是单位且非根单位，故 log_p U≠0。

I 在 p 分裂，V_a⊗V_b 的同向 CM 坐标是 (++,--)，异向坐标是 (+−,−+)；两条 Tate 线在异向坐标上的投影分别是半和与半差，在每条局部线上皆非零。KLZ 取其中 −+。在 j=0，Th.8.2.8 的无分歧校正是

    (1−1/(α_aβ_b))/(1−α_aβ_b/p)=(1+1/p)/2 ≠0,

因 α_aβ_b=−p。其后的线性读数是 Bloch–Kato log，作用于上述局部单位的 η-线正比 log_p U。两角型坐标均不能入该读数。在 k=k'=0 的固定权上，Ohta 的 D_cris 微分泛函 η_a⊗ω_b 非零，可直接用 KLZ Prop.10.1.1 或 Th.10.2.2 证明内的该命题特殊化。分母 E(f)=1−β_a/(pα_a)、E*(f)=1−β_a/α_a 均非零（α_a²≠1 由 Weil；α_a 为单位而 p 不是）。KLZ (10.2.1) 右端其余因子 ±λ_N(a)^−1(c²−1) 亦非零。于是 L_H(1)≠0。

须用实际函数方程跨过两个**不同的圆分 tame component**。在 j=0，σ=z，在 j=1，σ=z²。不能在同一 Z_p 圆盘直接延拓这两个中心。用 Dasgupta *Factorization of p-adic Rankin L-series* Th.9.4，对象直接取有序原本原新形式 f=f_a、g=f_b，辅助 Dirichlet 角色 ψ_aux=1（不是把 g 换作 f 再施 η），p∤N_aN_b，实际经典权 k=ℓ=2，两中心特征均为 1。因此该定理给

    L_prim(z²)=ε̃(f_a,f_b,1,z)L_prim(z).

ε̃ 是 Aσ(B) 形式的处处非零函数，不交换 f 和 g 的顺序。Dasgupta (39) 以 Hida 的同一 imprimitive 排序定义 primitive L_p，是 S(f_a)L_H(s)/P(s) 乘一个非零而与 s 无关的 level 常数。细核如下：两文的 Rankin Dirichlet 级数均是删 N 的中心特征 L 值乘两 Fourier 系数乘积的和，并且同用 lcm(N_a,N_b)。Dasgupta (38) 的 Petersson 在共同 level N，KLZ Th.2.7.4 在 N_a，二者之比为固定群指数。两文的 Γ 因子、原 p Euler 四因子及 S(f_a)=E(f_a)E*(f_a) 相同。两独立 Hida 权利于检查相同插值数据的稠密性，无需在 k=ℓ 的固定权用不存在的复临界点决定 L_H。固定两原新形式下，任一 ℓ|N，至少一曲加性，所以非平凡的 N-smooth Fourier 乘积项全零；由 R18 的完整张量分解只有 dyadic 原因子，P(s)=1+2^(1−s)。P(1)=2，P(2)=3/2。于是准确的非零传递为

    L_H(2)=[P(2)/P(1)] ε̃(f_a,f_b,1,z)L_H(1) ≠0.

这一步利用 Th.9.4 在所有 tame 分支上的 σ↦z³/σ；没把同一单位的 log 预设成另一个权的 regulator。

## 2. j=1 的整体特征空间与原平滑类的一次零

在 j=1 的 tame ω¹ 支定 γ=1+p，令 X=γ^{j−1}−1，A=Q_p[[X]]。固定两曲后在全部圆分层面可先分解

    V_a⊗V_b ⊗ χ_cyc^(−j)
      = (角型二之二级表示) ⊕ χ_cyc^(1−j)η ⊕ χ_cyc^(1−j)ξ .

这只在固定两权后作，对整个 X 支真实成立。χ_cyc^(1−j) 在中心为1。H¹(Q_S,Q_pη)=0，而 H¹(Q_S,Q_pξ)=Q_p s_J。证明可直接用二次域 p-分歧的加法类域论。对 S 内 ℓ≠p，局部单位群在张量 Q_p 后没有非零连续加法商，故只需会在 p 分歧的加法角色。忽略有限类数，加法角色由上方 p 处的主单位字符给出，须消去全域单位。在 M 和 J 中的 p 都惰，单个未分歧二次完成的主单位反不变部分各为一维。在 M 中 ε 的非零局部 log 已占满该方向；在 J 中只有有限全局单位，没有关系。J 的独一反不变角色正是 s_J，在 p 的 Galois 局部限制非零且在主单位上非零。特别 loc_p 在 H¹(Q_S,Q_pξ) 上单射。η、ξ 的全局 H⁰ 都零。对 A/X^n 递推长正合列可见 η 变形的全局 H¹ 整个为零；无需 η 的 H² 先为零。因此 KLZ 局部 −+ 读数在这个整形式支只可能来自 ξ 分量，另外的角型分量仍是 (++),(--)。

j=1 这同一 Th.8.2.8 的无分歧局部校正改为

    (1−p/(α_aβ_b))/(1−α_aβ_b/p²)=2/(1+1/p) ≠0,

其后因 j>k'=0 改作 Bloch–Kato exp*。局部线是非平凡未分歧二次 Q_pξ，H¹ 是一维，H_f¹=0（未分歧普遍权零且 Frobenius=−1），exp* 是到其 de Rham Fil⁰ 一维线的同构。这也可以由局部 Tate 对偶及对偶单位 Kummer 的 log 同构直接得出。

(10.2.1) 在 j=1 的 smoothing c²−c^(2j) 恒为零，无论 c 如何选。由该非零局部因子、η 分量消失以及 ξ 的 loc_p 单射可知 B_(c,ξ)(1)=0。对 0→A(χ_cyc^(1−j)ξ) →[X] A(χ_cyc^(1−j)ξ)→Q_pξ→0，用全局 H⁰(Q_pξ)=0 及 H¹ 正合，B_(c,ξ) 有唯一 X 商。若按每个有限阶 A/X^n 定义，则在 X^n 上 B/X 的唯一相容商用 H⁰(Q_pξ)=0 得到，同样有形式逆极限。对 p 进整单位 c>1，记 l_c=log_p〈c〉/log_p γ≠0。此支上

    sm_c(X)=c²[1−(1+X)^(2 l_c)]=−2c²l_c X+O(X²).

故可唯一除 sm_c 得到真正的全局派生类。用 KLZ (10.2.1) 的 A 线性将显式互反律也除相同 sm_c；该支上 (−1)^(1+j) 固定为 +1。再特殊化 j=1 得对应的非零权二 Rankin 值 λ_N(a)^−1 L_H(2)。由上述非零校正和 exp* 同构，所除类 b′_ξ 的局部 ξ 读数必非零，故 b′_ξ=λ_p s_J 且 λ_p∈Q_p×（固定 Q_p 系数的 Galois 标记）。具体的 λ_p 可以由 R20 的 q₀、两处 PR 因子、Ohta 读数和函数方程标记确定，此处没有声称它是 p 单位。这同时证明恰一次零。除法只对 ξ 分量进行；未用不知道的角型 cohomology 可除性。

## 3. 实际的椭圆系数箭头与范围

借 Weil pairing V_a^∨=V_a(−1)，j=1 目标就是 Hom(V_a,V_b)。用固定 [i]φ 标记 ξ，得实际导出类 λ_p [i]φ·s_J。这个一阶同态类在 G_J 上以 [i]φ 识别两个椭圆因子后，正给 J 反圆分 twist 的一阶扩张。更明白地，用 Shapiro 模型 Ind_J^Q(V_a|_J Θ_J(t))；中心为 V_a⊕V_b，选择另一权符号只让连结反号。对 J 上先标记 [i]φ，它保持 p 处的 ordinary formal-group 直线；Θ_J 未分歧于 p 以外并在 p 处保留该子模。故这个特定模型的 ordinary Selmer-Bockstein 的交叉系数，按 λ_p 缩放后恰由上述派生 BF 的 ξ-投影给出。这里在 J 惰的 p 处只用真的 Shapiro Galois 变形，未宣称有穿过母点的 J-CM ordinary Hida 族。若取与同一 s_J 的母点 u=κ(U) 杯积，所得是 λ_p s_J∪κ(U)，在本研究支的选定 p 处有非零读数（R17 的 J 对偶版本，由 J 惰处反向单位的局部 Artin 对数）。这是原大 BF 的两个不同 tame 分支上的实际读数。

直接由上述构造能获得的是这条特定 Hom 类和它在 ordinary 变形中的方向。其在四个已知独立 MW 点的具体 mixed 高度，可另由原有代数群积分和此 J 处的 trace 给出；单有非零 Hom 类不推出任一通常 Sha[p∞] 有限。

## 4. 在本支真正作用于四个原 Mordell–Weil 点

沿 #16 R16 的原四个有理点 P₁,P₂∈E_a(Q)、Q̃₁,Q̃₂∈E_b(Q)（每对独立）。用 φ 的逆映到 E_a 后得 Q₁,Q₂∈E_a(M)^−，设 R_j=[i]Q_j∈E_a(J)^−。在 Q_p 的所选代数闭包中记 t₀ 为 √D 的像，K=Q_p(t₀) 是未分歧二次。I 在 p 分裂，B=IM 在 p 有两处，完备域都为 K。以 c 表示共轭 i、固定 M，以 s 表示固定 i、共轭 M；p 的分解群是 {1,s}。故 s(t₀)=−t₀，ξ(c)=ξ(s)=−1。

定义 B 的 idèle 类群上原 R16 角色的这个归一化：在两个 p 处（代表 g=1,c）的主单位部分取

    x ↦ ξ(g) Tr_{K/Q_p}(log_p(x)/t₀).

各嵌入按原固定嵌入和 g 识别。展开 trace 后就是 (1/t₀)Σ_{g∈Gal(B/Q)} ξ(g)log_p(gx)。它消去全域单位（CM 域 B，单位除去其复共轭所得为根单位）。如 R16 §The global character，取每个有限素 q 的一个 P_q 使 q^h=(P_q)，h=h(B)，加入未分歧项 −h^(−1)ord_q(x)Σ ξ(g)log_p(gP_q)/t₀，即得到真正 idèle 类加法角色。在 J 上，p 唯一，ramified 单位的反不变对数空间为一维，有限类群无加法角色，故此 B 的角色是 J 上 s_J 经 norm 拉回的某个共同 Q_p× 倍。亦可从 (1,s) 两嵌入的反迹与 (c,cs) 两嵌入的反迹逐项看出范数回拉关系。本归一化是 Q_p 值，因分子在 K 的 s-反线中，t₀ 同为 s-反。

用这个角色、两个良普通 p 处都取单位根补线，记普通高度为 h。Nekovář 2006 Th.11.3.9 的五个条件及 <Bockstein,PT>=±h 的符号按 #16 R19 的检验逐项保留：x=y=V_a|_J 的 Weil 对偶，形式群线自正交，J 处良普通且对角 unit-Frob α_a² 的复绝对值 p，故 F^−、V_a 及对偶无局部不变量；其余有限处 potential good purity 同样排除不变量。这里 ramified 反圆分 Z_p 局部延伸有非零斜率。unit-root splitting、crystalline ordinary-height 比较与 Coleman–Gross 对应同该文。由范数基变换，J 上的普通 Bockstein 高度在这些固定点与 B 上所计算的 h 相差非零**共同**标量，含 [B:J]=2；[i]φ 的标记也给共同符号。

推广 #16 R16 的式(1)–(4)只需恢复 trace 及固定代数系数。先在一个 K 完成中以 K 值 plain logarithm 作计算，第三类微分积分和 de Rham 分解皆在 K；普通 CM 的单位根补线仍为 [i]^* 的非 Hodge 特征线。对任意同一 P=P_i、Q=Q_j，R16 取的动除子 R 是有理点。因此 s 固定 A_[i]P、把 B_Q 送到 −B_Q（作 divisor 的精确等式），把 A_[i]Q 送到 −A_[i]Q、固定 B_P。带 plain log 的 K 值局部高度在这两对上都被 s 变号。它们除 t₀ 后都是 Q_p 元素，故在单个指定 p 处实际 Tr 读数为 2/t₀ 乘这个 plain 局部值。在另一个 p 处，c 的 divisor 符号与 ξ(c)=−1 相消，也贡献同样的 2/t₀。相同结论适用于 R16 式(2) 的两个有序对。对单个完成用 R16 式(1) 的局部对称性，完全一样消去 a_P ℓ_Q−a_Q ℓ_P；这个公式先按 K 值来作，随后乘 1/t₀。剩下所有远离 p 的有理交数×对数项都来自上述同一全局角色，因而也只多 1/t₀；对于这固定有限组除子在充分大 p 处有良且支撑互不相交。于是 R16(3),(4) 的固定半阿贝尔群 G、四个固定代数列 b′_V、四个独立的代数余切形式不变，右边恰乘同一 t₀^(−1)。例如其(4)变为

    2 h([i](2P_i),2Q_j)
       = (4/t₀)·(θ_[i]P_i(z_Q_j) − θ_[i]Q_j(z_P_i)
                      + iθ_P_i(z_Q_j) − iθ_Q_j(z_P_i)),

其中 z_V=log_G b′_V，点列的远素修正全沿用 R16(3) 的代数根选择。所有四个原形式在固定的 G⁴ 上线性独立，且四个 b′_V 的元组在 G⁴ 稠密生成代数群，已在 #16 R16 证明，均与 p 的分裂型无关。AST 对有限扩域 K 的代数点、Qbar 定义的余切形式同样适用。因此这四个高度在嵌入的 Qbar 上线性独立，乘 1/t₀ 或统一 λ_p∈Q_p× 保持这种独立。故读 §2 所得的实际导出 BF 作为 §3 的 ordinary Bockstein 方向时，它对两组原有理点给四个 Qbar-线性独立的混合高度。选取 [i]φ 的方向反向只同时改变公共比例。

这个断言并不把 2×2 高度矩阵的行列式判为非零；嵌入的 Qbar 上四元线性独立不能排除某个 Q_p 系数的二次关系。我们也没有由 known MW 子空间的交叉配对推出任一 usual Selmer 维数上界。

**原始文献。** [KLZ, *Rankin–Eisenstein classes and explicit reciprocity laws*, Cambridge J. Math. 5 (2017), Ths.2.7.4,7.7.2,8.1.3,8.2.8,10.2.2 与(10.2.1)](https://intlpress.com/site/pub/files/_fulltext/journals/cjm/2017/0005/0001/CJM-2017-0005-0001-a001.pdf)。[S. Dasgupta, *Factorization of p-adic Rankin L-series*, Invent. Math. 205 (2016), §3.6(38),(39), Th.9.4 及其证明(69)–(75)](https://sites.math.duke.edu/~dasgupta/papers/Factorization.pdf)。R20 的 q₀ 通过两原未改动的新向量计算，不能用旧水平 137-depletion 的 q 代换。


**本题内可直接复用的出处。** [本会话R18](R18-original-beilinson-flach-intersection-and-cross-unit.md)、[R20](R20-the-original-opposite-weight-beilinson-flach-lift.md)；[另一会话原四混合高度R16](../../Astra-2Sha-a091f83b-20261203/results/R16-four-independent-mixed-cm-heights-on-the-original-mordell-weil-groups.md)（blob `5462db6df45913ce4d448d2caf5ae7c85024ffdc`）。本条保留其原除子 A_U=(U)−(−U)、B_U=τ_R A_U 及固定半阿贝尔群，新增的是 p 在 M、J 惰的 trace 计算。
