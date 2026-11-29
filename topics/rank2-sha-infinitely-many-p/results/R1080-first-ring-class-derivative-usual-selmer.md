# R1080：阶 p 的第一环类导数与 389a1 的通常全 Sha

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是条件定理。** 对下述原始兼容系统，真实第一环类导数非零即推出通常全 $\Sha(E/\mathbf Q)[p^\infty]=0$；尚未证明无穷多个 $p$ 的非零输入。原底类已经证明为零，不能重新用它作为非零入口。原系统的整端点来源见[两 split 证明 §8](../notes/2026-11-29-two-split-euler-system-residual-selmer.md)，底类消失见[共同 p 标记与完整 CM 轨](../notes/2026-11-29-common-p-marking-and-original-base-vanishing.md)。

固定 E 是 389a1，模型 y²+y=x³+x²−2x，有理秩二。取 K=Q(√−43)。沿用本课题双 split 证明 §1、端点 §8 及原底类消失证明的素数条件：p≥11，p≡3 mod4，在 K 中惰性，(389/p)=−1，E 在 p 普通且 a_p(E)≠±1 mod p，剩余像含 SL₂(F_p)，排除固定驯同余例外和 p|389²−1。K 类数一，389 在 K 中惰性。令 h=(p−1)/2，j=(p+1)/2，取 E 的普通 Hida 分支中特化 f 的权 k=p+1。两个 CM 因子均为 θ_ψ，权 l=m=j+1，ψ((α))=α^j。原两槽可选不同的驯整退化，固定一次全塔兼容的 Marannino 3.5/3.16 整同构。η((α))=(α/barα)^j，T=T(f)(−h)⊗η̂⁻¹，O=Z_(p²)（即 Q_p 的二次未分歧扩张的整数环），V=T/p=E[p]⊗F_(p²) 作为 G_K 模。只在 V 上用 c=c_E⊗1。原 η₁ 底类 κ₁ 的模 p 类 x₀ 已证为零。

## 1. 命题与最低辅助层

取 q 不除 389·43·p、在 K 分解为 𝔮 及其共轭，q≡1 mod p，且 E[p] 上算术 Frob_q 为非恒等的特征值 1 幺幂元。令 C_q/K 为 q 环类群 p-部分的唯一阶 p 子扩张。类数一且单位 ±1 已在有理对角内，故 split q 的局部环类 p-部分就是 F_q^× 的 p-部分。C_q 的两分解素都全分歧，c 在 G_q=Gal(C_q/K) 上取反演。即使 v_p(q−1)>1，本节只读实际阶 p 商。全塔原类经真实 corestriction 降到所选子扩张，未除其指数。

取 σ_q 生成 G_q，D_q=Σ_{a=0}^{p−1}aσ_q^a，N_q=Σ_aσ_q^a。以左 regular 群环记 Shapiro。原 κ_q 表示作 Z_q。由于 norm 在 mod p 为零，有真实下降

$$
D_q Z_q=N_q b_q\pmod p.
$$

其中 b_q 是 H¹(K,V) 的类。换 σ_q 只改非零比例。若 b_q≠0，则 E/Q 的 usual full Sha[p∞]=0。若已知 b_q⁻=(b_q−cb_q)/2≠0，只用一个额外的 split 素 t 就给 strict Selmer 维数≤1。若仅已知 b_q≠0，用两个额外的 split 素 t,u 得 strict 维数≤2，随后通常 p-parity 和 Cassels 配对给同一全 Sha 结论。本命题没有证明无穷 p 有这样的非零 b_q。

这里 b_q 真是第一增广系数。置 X=σ_q−1，则 k[G_q]=k[X]/X^p，N_q=X^(p−1)，XD_q=−N_q，其中 k=F_(p²)。使 aug Z_q≡0 mod p 后，逐余循环的值写为 XW。则 D_q Z_q=−N_q W，故 b_q=−aug W。因 H⁰(K,V)=0，两个 aug 为零的同调代表的差仅使此一阶系数改一个 coboundary。得到的类也可由 restriction 的单射作内在描述。

## 2. 必须保留的原范数以及辅助素选择

本节所用的是 Marannino Prop.3.22(i) 经 Thm.3.24 证明中明确的单位与 Frobenius 平移后所得的原系统；在全数域中先施这一正规化，再 corestrict。取一个定向 split 素 v=𝔩|ℓ，定义

    P_v(A)=1−a_ℓ(f)η(𝔩)A/ℓ^(k/2)+η(𝔩)^2 A²/ℓ,
    P̃_v(A)=P_v(A)+(1−ℓ)/ℓ
             +(ℓ−1)ψ(𝔩)ψ(bar𝔩)η(𝔩) A/ℓ^((l+m+2)/2).

原完整 norm 为 P̃_v(Fr_v⁻¹) 作用在下层 κ，而 P_v 与它仅模 ℓ−1 相同。后续只用彼此双向分裂的子塔，故 norm 的准确标量是 L_ℓ=P̃_v(1)。对 q，L_q≡0 mod p：η(𝔮)≡1，且 a_q(f)≡a_q(E)≡2、q≡1。不能把 L_q 在整个模 p² 余循环中换成 P_𝔮(1)。

额外测试素 i=t,u 均取 e_i=1，C_i 的阶 d_i=p²，i≡1 mod p²。用原双 split 证明 §2 的大像条件使 T(f)(−h) 的算术 Frobenius 模 p² 为

$$
A_1=\begin{pmatrix}1&1\\p&1+p\end{pmatrix},\qquad \eta(\mathfrak i)\equiv1\pmod{p^2}.
$$

可令 i 在所有此前选定的 C_j 中完全分裂。为令以前的 j 及其共轭亦在 C_i 中完全分裂，写 𝔧=(α_j)，同时令 i 分裂于 K(μ_(p²),(α_j/barα_j)^(1/p²)) 及其共轭的正规闭包。该域可解。于是 𝔧 的真实环类 ray 值 α_j/barα_j 在 F_i^× 的阶 p² 商上为 1。i 在 C_j 中分裂也使两处 degree-one 位的相应 Frobenius 均为恒等；这些条件与大像核 SL₂ 相容。不同 C_i 只在自己的 split 素 ramify，因此直积无交。

还可使任意两个已定非零的 V 值全局类在所选 𝔦 的 unipotent 余不变线上同时非零。确实，在含所需 Γ 表示的模 p² 系数域、全部有限可解控制域和 η 标量层的共同扩张中有 (−Id,1)，Sah 引理给有限像的 H¹(−,V)=0。非零类在共同核 G_F 上不消，其值的 k-线性张成是 V（残表示绝对不可约）。平移一个预定 Fr_{𝔦} 提升只排除各自一个真仿射子空间；p>2 时两个这类子空间不足覆盖联合值空间。在真正有限余循环域中应用 Chebotarev，可取 K 的 degree-one 素。此论证不要求两个类独立。对 i 的两个 K 位 w，F_w=T(Fr_w) 满足 v_p(det(F_w−1))=1 且 L_i/det(F_w−1)≡1 mod p。定向侧 P_v(1)/det(F_v−1)=η(𝔦)^2/i；共轭侧由上述选定精度相同。i≡1 mod p² 保证 P̃ 替换成本在此除 p 后仍消。

原文：Luca Marannino，*Diagonal cycles and anticyclotomic twists of modular forms at inert primes*，Research in the Mathematical Sciences 13, article 70 (2026)，[Prop.3.22、Thm.3.24 证明（P̃ 的最后一式）、Prop.3.29](https://link.springer.com/article/10.1007/s40687-026-00651-w)。源基底与端点的整定义用本课题双 split 证明 §1、§8。

## 3. 八个原层的同时余循环

对 J={q,t,u} 的每个子集 S，置 G_S=∏_{i∈S}G_i，R_S=(O/p²)[G_S]，C_S 为复合域。经 Shapiro 把原 κ_S 表为 Z_S∈Z¹(K,T/p²⊗R_S)。aug_i 对应 corestriction。在彼此双向分裂条件下准确实现标量 L_i。可选所有代表使

$$
\operatorname{aug}_i Z_S=L_iZ_{S\setminus\{i\}}\pmod{p^2}\qquad(i\in S). \tag{1}
$$

这是逐余循环的等式。

从底向上作。设较小 S 的代表已固定；每个面上的差是 ∂b_i。再取另一增广得到 aug_j b_i−aug_i b_j 为 0-余循环；共同面上 H⁰(K,T/p²⊗R_(S\{i,j}))=0，因为任一 C_U 可解且残表示在其绝对 Galois 群含 SL₂，再用系数滤过及 Shapiro。因此所有面上的 b_i 一致。用群环的 O/p² 线性截面 1（augmentation 为 1）容斥提升。准确地，非空 A⊂S 的共同限制 b_A∈T/p²⊗R_(S\A) 由任一 b_i (i∈A) 再对 A\{i} 增广得到，令 b=Σ_{A≠∅}(−1)^(|A|−1)·ι_A b_A，其中 ι_A 在所有缺少的坐标插入群环恒等元。逐个 aug_i 正好给 b_i，减 ∂b 即成 (1)。截面只作0-链提升，不要求其为 G_K 映射。由于 x₀=0，最初 κ₁ 的模 p² 代表可同时选为 Z_∅≡0 mod p：把其模 p 余边界的0-链提升再减边界即可。后面的归纳保留这个选择。

对每个 i 令 D_i=Σ_{a<d_i}aσ_i^a、N_i=Σ_{a<d_i}σ_i^a；这里 d_q=p，d_t=d_u=p²。以 D_S,N_S 记相应乘积，S=∅ 时作恒等。因每个 L_i≡0 mod p，式(1)及 (σ_i−1)D_i=d_i−N_i 给

$$
D_SZ_S=N_Sb_S\pmod p. \tag{2}
$$

全部坐标被 G_S 各生成元保持，故唯一地相同；N_S⊗V 与 V 的识别既无除法又与 G_K 相容，所以 b_S 是 V 值全局余循环。其同调类内在唯一：上层 D_Sκ_S 的下降经 restriction 识别，H⁰(C_S,V)=0 使 inflation-restriction 的 restriction 单射。所有 b_S 在 p、389、S 以外未分歧（原系统在其它好处整未分歧，且即使 C_S 确在这些地方不裂，其惯性在 C_S 域扩张中仍平凡）。43 的 K 位亦如此；T 在 K 的该处未分歧。原上层在自己的好辅助位也整未分歧：系数 T 惯性平凡，Marannino 3.29 的有理 H¹ 当地零，故任何这样的整原类为 torsion，惯性限制值在无挠的 Hom(I,T) 中只能为零。

## 4. 在 t,u 自己的地方，从未下降的真实模 p² 坐标取有限—奇异式

固定 i∈S，w|i。其余 j∈S\{i} 全在此完全分裂，故 R_(S\{i}) 是当地常值模。固定其中任一群基坐标，写

    Z=coord(D_(S\{i}) Z_S),      z=coord(D_(S\{i}) Z_(S\{i})).

这是实际的模 p² 当地余循环，系数分别为 T/p²⊗R_i 与 T/p²。式(1)逐项给 aug_i Z=L_i z。模 p 有 z=b_(S\{i})，D_iZ=N_i b_S。Z 对应的 C_i 上当地类未分歧，因为其它坐标在 w 都裂、Z 是实际原上层类的共轭线性组合。这里没有先取 b_(S\{i}) 的全球模 p² 提升。

取算术 Frobenius φ 在 G_(C_i,w) 中，tame 惯性 τ 映为 σ_i^ε，ε=±1。取上层未分歧的标准 Shapiro 代表 Z_ur(τ)=0，Z_ur(φ)=N_i y。（形式对应的 coset 代表可取 τ^a；i≡1 mod d_i，φ 在 coset 上恒等，差入上层惯性，故该公式成立。）写 Z=Z_ur+∂B。于是

    (F−1)aug B = L_i z(φ) − d_i y   (mod p²),      F=T(φ);
    b_S(τ) = −ε aug B                (mod p).                         (3)

第二式来自 D_i(σ_i^ε−1)≡−εN_i mod p。若 i=t,u，d_i=p² 且 det(F−1) 阶1，用整 adjugate 解 (3) 可得

    b_S(τ) = −ε (L_i/det(F−1)) adj(F−1) b_(S\{i})(φ)   (mod p).       (4)

此 adjugate 是 F−1 在 V 上秩一非零幺幂时，从 V/(F−1)V 到 V^(F=1) 的同构。两个共轭位的真实 local Tate 配对（用 E[p] 的 Weil 配对）先沿场 c 搬回定向 𝔦，再取 Brauer 不变量：其 invariant 在场同构下不变。Weil 值与选定 tame 原根同时随 c 取逆，不能再加一个额外符号。剩余的相对号仅是 ε_bar=−ε，且 L_i/det(F−1) 两处是同一剩余单位。因此任何有理 strict 类 y 的两处配对总和读 b_(S\{i})−c b_(S\{i}) 的 finite 坐标（在需要时下层在 i 处未分歧），再与 y 的 finite 坐标作非退化的一维配对。这里只用 V 上的 c；绝无假设高权 T 自共轭。

## 5. 两种符号与 usual full Sha

令 Sel₀ 是 E[p] 在 Q 上的通常 Selmer 群加 p 处局部类为零。令 Y=ker(Sel₀→H¹(Q_q,E[p]))。因 q 是好素、Fr_q 是单一非平凡幺幂块，有限局部空间一维，故 Y 在 Sel₀ 中余维至多一。y∈Y 在 K 的 𝔮 和 bar𝔮 两处全为零。先把测试空间定义在 F_p 上，再以 k 扩标量作配对，不改变维数；Chebotarev 选取仍可用一个真实 F_p 测试。

若 b_q⁻≠0 且 dim Sel₀≥2，取非零 y∈Y，用 §2 取 t 使 b_q⁻ 与 y 在 𝔱 的 finite 坐标均非零。(4) 对 b_{qt} 及全球 res_K y 给全局 Tate 配对非零：t,bar t 的和非零，q,bar q 与 p 因 y 当地为零，389 的 K 位有 H¹(K_389,V)=0（真乘法约化、最小判别估价1、p∤389²−1），余处均未分歧。与全局互反矛盾，故 dim Sel₀≤1。

若 b_q≠0 而 b_q⁻=0，设 dim Y≥2。取 t 使 b_q 的 finite 坐标在 𝔱 非零，仍与 q 双向分裂。(4) 对两共轭位给 b_{qt} 的非零相反 singular 坐标，因为 b_q=cb_q。故 v=(b_{qt}−c b_{qt})/2 是真的非零全局剩余类。取 0≠y∈Y，使 loc_t y=0（有理有限线一维）；在两处 K 位皆为零。按 §2 再取 u，与 q,t 双向分裂，使 v 与 y 的 finite 坐标在 𝔲 非零。对 b_{qtu},res_K y 用式(4)，u,bar u 总和非零，q,bar q,t,bar t,p 的所有交叉项均由 y=0 正确杀掉，389 如前。矛盾。因此 dim Y≤1，故 dim Sel₀≤2。在这一支未曾假设 b_q 自己在 q 是有限类。

通常 p 处 E(Q_p)/p 为一维，故两支统一给 dim Sel_p(E/Q)≤3。E(Q) rank二，下界为2，故 dim Sha[p]≤1。E 的全局根数 +1（w_389=−1）；Dokchitser–Dokchitser Annals 172 (2010), Theorem 1.4，给 Q 上 usual Sel_(p∞) 的 corank 为偶数。由于 E(Q)[p]=0，Kummer 长正合列给 usual Sel_(p∞)[p] 与 usual Sel_p 相同（局部按 Kummer 条件取像）。其 corank 介于2与3，只能是2。故 Sha[p∞] 是有限型对偶的余秩零群，因而有限。此后才用 Cassels 的自对偶交替配对：其 p-primary 退化核为最大可除部分，现在为零。有限的奇 p 群有非退化交替配对时各循环因子配成对，故 dim Sha[p] 是偶数，结合≤1 得 Sha[p]=0，进而 Sha[p∞]=0。若第一支已给 Sel₀≤1，则由通常 Kummer 列直接得同一结论。

这里先用 p-parity 得到有限性，随后才用 Cassels–Tate 配对，未预设全 Sha 有限。原典：Tim Dokchitser、Vladimir Dokchitser，*On the Birch–Swinnerton-Dyer quotients modulo squares*，Annals of Mathematics 172 (2010), 567–596，Theorem 1.4：[全文](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)。交替性及最大可除核见 Bjorn Poonen、Michael Stoll，*The Cassels–Tate pairing on polarized abelian varieties*，Annals of Mathematics 150 (1999), 1109–1149，§1：[全文](https://math.stanford.edu/~conrad/BSDseminar/refs/PoonenStoll.pdf)。

## 6. v_p(q−1)=1 时保留下来的实际当地项

再取 q≡1+pc mod p²，c≠0，及 v_p(det(F_w−1))=1；仅需一个定向 w|q。可给 T(f)(−h) 取 Frobenius 模 p² 为 [[1,1],[p,1+p(1+c)]]，其 determinant 为 1+pc，F−1 的 determinant 为 −p。有限角色 η(𝔮)≡1，作 1+p 倍标量修正不改 det(F−1) 模 p² 的首项（模 p 的 trace(F−1)=0）。这样的 q 同前由有限 Chebotarev 提供，先在相容的决定标量/圆分商取 determinant 1+pc，在分裂 K 的核中用满 SL₂ 调矩阵。此处不要求 q 同时在包含 μ_(p²) 的附加域裂。真正 p-primary 环类层在 q 处是全分歧阶 p，剩余域 F_q 未变。

取原 κ_q 在 (C_q)_w 的整未分歧值 y，即它在算术 Frobenius 的值模 (F−1)T。y 只在 T/(F−1)T 中定义；在上述 determinant 阶一时，该群是一个残余 k 线。把它投到 V/(F−1)V，得到同一条线的规范读数。由 §3 可取整/模 p² 的底余循环 Z_∅≡0 mod p；因此 L_q Z_∅(φ)≡0 mod p²，即使 L_q 只知 p 整除。把 §4 的 (3) 用于 S={q}、d_q=p 得

$$
b_q(\tau_w)=\varepsilon_w\frac{p}{\det(F_w-1)}\operatorname{adj}(F_w-1)y\pmod p. \tag{5}
$$

此式的 y 绝不依赖全局余循环同步规范：Shapiro 的一个局部 coboundary 在上层把 unram 代表的 Frobenius 值改变 (F−1)B；将其乘 adj(F−1) 后模 p 为0。改 Frobenius 提升之差是上层惯性，不改变未分歧类。固定 σ_q 的另一 tame 惯性规范只给相应单位。式(5) 的标量是单位，adj 是一维同构。故任何这种 q 的任一处有原上层真实 y≠0，即足以使 b_q≠0 并触发 §5。这项来自实际 d_q y；在初始 q 阶 p² 的旧公式里它会消失。

原底类及真实普通上层的非零必须分别证明。本稿未把旧单个 CM 轨道、不同有限角色的特征零 period 或单个普通系数认作式(5)中的 y，也没有证明这种 y 对无穷 p 非零。
