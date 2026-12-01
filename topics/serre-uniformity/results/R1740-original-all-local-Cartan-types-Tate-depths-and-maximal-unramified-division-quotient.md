# R1740：明确本位结构下的全部 Tate 深度与原分点塔精确未分歧商

**2026-12-01 后续完整支付。** [R1743](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md)已证明同一原曲线的精确地方深度及ν≥2主核；[R1750](R1750-original-finite-Honda-Baer-variation-and-depth-one-Cartan-kernel.md)以真实有限Honda三重Baer和补齐ν=1的全部Cartan第一层。因此下文(H)对全部原tame潜好超奇异类型已独立证明，不再是这些类型的外加条件。R1750还处理剩余像在Nns中指数ιg=1或3的完整实际范围：p位数为ιloc/ιg，原最大商公式不变。本篇正文仍以原全N范围陈述；不能把其中“一共有ι个p位”原样搬到ιg=3支。n=ν时指定第一退出本位非零，b=0仍为真实平凡商。


日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

**状态：已证明下列明确本位结构假设 (H) 下原完整分点塔内最大“处处未分歧且所有 p 位完全分裂”子扩张的精确群。保留本位指数 1 或 3、有限或无限 Cartan 深度，以及所有非 p 潜在乘法位。** 在 R1737 原“p 处至多二次扭后好超奇异”范围，(H) 已由经典晶体理论和完整整证明支付，所以本篇在该范围无需附加假设，并允许非整 j。其余类型的独立支付见上方R1743/R1750补充，不借新预印本分类。

整 j 时另给同一两个真实 Miller 单位的准确本位 Kummer 阶。最终指数可以为零；这种情形不产生类群矛盾。没有对高层单位范数除以 p 的幂。

## 1. 本位结构假设与全局满核的独立证明

设 p>37、E/Q 非 CM，且原剩余像等于完整非分裂 Cartan 正规化子 N_1。令 n≥1 是 R1724 的实际最大整 Cartan 层；在同一最优整基中，原闭群 G=ρ(G_Q) 满足 G mod p^n⊂N_n。置 K_j=1+p^jM_2(Z_p)。

**结构假设 (H)。** 固定一个原 p 位。要求其实际像 H=ρ(G_{Q_p}) 存在整 étale 二次代数 C′、整数
ν∈Z_{\ge1}∪{∞} 和 ι∈{1,3}，使
$$
H=
\begin{cases}
H_0K_\nu,&\nu<\infty,\\
H_0,&\nu=\infty,
\end{cases}
\qquad
H_0\subset N(C′),\qquad
[N(C′):H_0]=[N(C′/p):\bar H_0]=\iota.
\tag{1740.3}
$$
并要求 ι=3 时 p≡2 mod3。两个指数相等的含义是：H_0 是 \bar H_0 在 N(C′) 中的完整逆像，尤其 1+pC′⊂H_0。这里 C′、H_0 与 ν 都属于原 E 的实际局部表示，不得用一个抽象同型群或任意较浅层替换。有限 ν 自动是该实际局部像能放入整 Cartan 正规化子的最高层，因为完整 K_ν 的下一层核四维而 Cartan 核仅二维；无限情形则按字面保留。

R1737 修订 §2 已从 Volkov 的真实自扭整格及经典 Tate–Serre/Lubin–Tate 晶体字符理论证明：至多二次扭后好超奇异时，H=N(C′)，所以 (H) 成立且 ι=1、ν=∞。该证明不使用 BFL2026 或 Furio2026。缺陷 3、4、6 的(H)及精确ν已由后续R1743/R1750的实际有限Honda证明付清，见篇首；本篇以下按同一(H)继续论证，不使用新的Studnia预印本。

先有
$$
\nu\ge n.
\tag{1740.4}
$$
否则有限局部像已含 K_ν，其 mod p^{ν+1} 四维核将进入全局更深 Cartan 正规化子的二维核，矛盾。约定 ∞−n=∞。

现在独立证明全局完整逆像，去掉新预印本的全局分类依赖。H_0∩C′× 的剩余射影阶至少为 (p+1)/3>2。选其中 u，使其剩余射影阶大于二。它 mod p^n 在原 N_n 中不能位于 Cartan 外，故属于 C_n；1,u 同时是 C′/p^n 与 C_n 的基。因此两张代数在 M_2(Z/p^n) 中相等。于是 H_0 中的 1+pC′ mod p^n 已给原 N_n→N_1 的整个主核。结合原全局剩余像为 N_1，得到 Γ_n=N_n。

R1724 的同一个最大 n 给非零首退出类 [c]∈H^1(Q,W)。R1737 修订 (1b) 的完整有限群证明仍适用：主 Cartan 核上的 Teich Cartan 共轭平凡，W 上没有 Cartan 不变量，故 H^1(N_n,W)=0。因此 [c] 在 G_{L_n} 上投满 W。实际第 n 层矩阵核是 N_1 稳定子空间；半单性和型的区别给其包含整个 W。(H) 的 1+p^nC′ 又给两个 Cartan 方向，所以实际核是全部 M_2(F_p)。最后用
(I+p^kA)^p≡I+p^{k+1}A mod p^{k+2} 逐级满射，再以 G 闭性逼近，证明 K_n⊂G。故
$$
G=\pi_n^{-1}(N_n),\qquad
\operatorname{Gal}(L_\infty/L_n)=K_n.
\tag{1740.1}
$$
这是本篇在 (H) 下的完整群论证明，不另假设 BFL Theorem 9.1。它只需要真实 principal Cartan 满性，并不要求本位指数为一。

仍记
$$
L_j=\mathbf Q(E[p^j]),\quad L_\infty=\bigcup_jL_j,\quad
\Sigma=\mathbf Z_p^\times I,\quad
M_n=L_\infty^{\Sigma K_n}.
\tag{1740.2}
$$
由 (1)，完整中心 Σ 确在 G 中，Γ_j=N_j 对 j≤n 成立；M_n 是原射影 p^n 分点域。以下所有结论均沿 (H) 的同一实际数据。

## 2. 指数三时的标量、全部 p 位与共同轴

先证明完整中心仍在 H 中。因为 H_0 包含 1+pC′，
\Sigma∩(1+pM_2)⊂H_0；而
$$
[\Sigma H_0:H_0]=[\Sigma:\Sigma\cap H_0]
$$
同时整除 \iota 和 p−1。\iota=3 时 p≡2 mod3，故两数互素；其余情形显然。于是
$$
\Sigma\subset H_0\subset H.
\tag{1740.5}
$$
这是整 p 进标量的包含，不仅是 mod p 的中心角色。

由 (3)、(4)，H mod p^n 在 N_n 中的指数恰为 \iota。因此
$$
\#\{\mathfrak p\subset L_n:\mathfrak p\mid p\}
=\#\{\mathfrak p\subset M_n:\mathfrak p\mid p\}
=\iota.
\tag{1740.6}
$$
第二个等号使用 (5)，没有把三个位压成一个。由于 \Sigma 居中，所有共轭分解群 gHg^{-1} 都含 \Sigma，故每个标量分别固定 (6) 中的每个 p 位。

局部代数与原全局代数在所需层实际一致：
$$
C′/p^nC′=C_n\subset M_2(\mathbf Z/p^n).
\tag{1740.7}
$$
证明与 R1737 §2 相同，但要保局部指数三：H_0∩C′× 的剩余射影群阶至少为 (p+1)/3>2，故可取 u 的射影阶大于二。它在全局 N_n 中不能位于 Cartan 外，因为外分量的平方为标量。于是 u mod p^n 属于 C_n；1,u 的剩余线性独立性使其同时生成两边 rank-two étale 代数，得到 (7)。

在 L_\infty/L_n 中，所选 p 位的实际分解群为
$$
D=(H\cap K_n)=
\begin{cases}
(1+p^nC′)K_\nu,&\nu<\infty,\\
1+p^nC′,&\nu=\infty.
\end{cases}
\tag{1740.8}
$$
这里 ν≥n 保证乘积有意义；正规化子外分量不能 mod p 为一。其余 p 位由 G 共轭，且 gC′g^{-1} mod p^n 仍等于 C_n，因为 g mod p^n∈N_n。

## 3. 先只令所有 p 位完全分裂：精确剩下 W_d

沿原 Cartan 写法取 J²=\delta I，\bar\delta 非平方，并记
$$
W_c=
\left\{\begin{pmatrix}x&-\delta y\\y&-x\end{pmatrix}
:x,y\in\mathbf Z/p^c\right\}\simeq(\mathbf Z/p^c)^2
\quad(1\le c\le n),
$$
$$
\psi_c:K_n\longrightarrow W_c,\qquad
g\longmapsto\operatorname{pr}_{W_c}
       \left(\frac{g-I}{p^n}\bmod p^c\right).
\tag{1740.9}
$$
因 c≤n，交叉乘积项被 p^c 杀掉，所以这是满的加法同态。它的 G 共轭作用来自原 N_n；所有标量在其中为零。约定 W_0=0、\psi_0=0。

置
$$
d=\min\{n,\nu-n\}\in\{0,\ldots,n\}.
\tag{1740.10}
$$
所选 D 在 K_n 中的闭正规包准确为
$$
\mathcal H_d:=\ker\psi_d
 =(1+p^nC′)K_{n+d}
 =(1+p^nC′)K_{\min(2n,\nu)}.
\tag{1740.11}
$$
ν=∞ 时按 min(2n,∞)=2n 理解。

证明：R1737 (13)–(14) 已逐阶证明 1+p^nC′ 的闭正规包为
(1+p^nC′)K_{2n}。具体取 trace-zero J′∈C′、J′² 为单位，对 k≥2n 用
$$
[1+p^nJ′,1+p^{k-n}A]\equiv1+p^k(2J′A)
 \pmod {p^{k+1}},\quad AJ′=-J′A,
$$
得到整 anti 方向全部高层；Cartan 层本就在原分解群中。再加入实际 K_\nu，即得 (11)。ν=n 时 D=K_n，故 d=0、商准确为零。

核 (11) 在整个 G 中正规。所有 p 位的共轭分解群都被它杀掉；反之其中一个 p 位已经迫出 (11)。所以无需再对三个位作任意平均，原 L_\infty/L_n 内最大 p 处分裂子扩张的群恰是 W_d。

同样，\psi_d 延至 \Sigma K_n 并杀全部 \Sigma，核为 \Sigma\mathcal H_d。令
$$
\widetilde{\mathcal F}_d=L_\infty^{\mathcal H_d},\qquad
\mathcal F_d=L_\infty^{\Sigma\mathcal H_d}.
$$
则
$$
\operatorname{Gal}(\widetilde{\mathcal F}_d/L_n)
 \simeq\operatorname{Gal}(\mathcal F_d/M_n)\simeq W_d,
\quad
\mathcal F_dL_n=\widetilde{\mathcal F}_d,\quad
\mathcal F_d\cap L_n=M_n.
\tag{1740.12}
$$
两个最大性都只在原分点塔内；暂未要求非 p 位未分歧。

## 4. 非 p 潜在好位和所有真实 Tate 深度

设
$$
\mathcal T=\{q\ne p:v_q(j(E))<0\},\qquad
m_q=-v_q(j(E))>0,\qquad t_q=v_p(m_q).
\tag{1740.13}
$$
在 p 处 (H) 本身已经给出所用的局部像与深度；非 p 的所有潜在乘法位则由集合 T 全部列出。这里不以未证明的其余地方分类补充 (H)。

若 q≠p 且 q∉\mathcal T，原惯性像是有限 p′ 群。在 G_{L_n} 上它又落入 pro-p 的 K_n，故严格为一；E/L_n 在这些位好约化。在 G_{M_n} 上，其射影像落入 pro-p 的射影主同余群，亦严格为一；可能剩下的标量由 \Sigma 杀掉。这包括 q=2、3 的实际有限野惯性。

现在取 q∈\mathcal T。在真正 Tate 基中，原惯性表示为
$$
\rho(\sigma)=\epsilon_q(\sigma)
       \bigl(I+m_qt_p(\sigma)N_q\bigr),\qquad
N_q^2=0,\quad N_q\in M_2(\mathbf Z_p)\text{ primitive},
\tag{1740.14}
$$
其中 \epsilon_q 是原二次扭号，t_p 是满的 p-adic tame character。先限制到二次号的核；它的指数至多二，所以 t_p 的像仍为 Z_p。包括 q=2、3 的分歧二次扭，都不会付出一个 p 指数。

原全局层 (1) 迫
$$
t_q\ge n\quad(q\in\mathcal T).
\tag{1740.15}
$$
若 t_q=0，原 mod p 像含非平凡 p 元，违背剩余正规化子的 p′ 阶；若 0<t_q<n，则 (14) 的首非零层会在原 Cartan 代数中给出一个非零 nilpotent。非分裂 Cartan mod p 是域，不含这样的元素，仍矛盾。

在二次号核中，(14) 的整个 p 部分由 (15) 已经落入 K_n，故它正是 L_n 相应惯性的 p 部分，未因基变再丢一层。在 W_d 中其像为
$$
p^{t_q-n}\mathbf Z_p\,
       \operatorname{pr}_{W_d}(N_q).
\tag{1740.16}
$$
大于等于 p^d 的项按零理解。投影 \operatorname{pr}_{W_1}(\bar N_q) 必非零；否则 \bar N_q 会属于 C_1，与其非零 nilpotent 性矛盾。因此这是一个 primitive anti 方向，实际指数中的 m_q/p^{t_q} 只是单位。

必须同时杀掉 q 在 L_n 或 M_n 中的**全部**上位惯性。它们的完整 G 共轭轨，在 W_1 中张满原不可约二维模。由 Nakayama，整轨在 W_d 中张满 W_d。故 (16) 全部共轭所生成的 subgroup 准确为
$$
p^{\min(d,t_q-n)}W_d.
\tag{1740.17}
$$
这里用全局完整 N_n 的共轭，不以单一 Tate 方向冒充二维，也不把一个指定 q 上位已经处理当作所有上位都处理。

## 5. 原塔最大处处未分歧且 p 全裂商

定义
$$
\boxed{\quad
b=\min\left\{\,n,\ \nu-n,\
                    \min_{q\in\mathcal T}(t_q-n)\right\},
\quad \min\varnothing=\infty .
\quad}
\tag{1740.18}
$$
由 (4)、(15)，b 是 0≤b≤d 的整数。杀掉 (17) 的全部子群后，W_d 的精确商为 W_b。于是
$$
\widetilde{\mathcal F}_{\rm ur,p}=L_\infty^{\ker\psi_b},\qquad
\mathcal F_{\rm ur,p}=L_\infty^{\Sigma\ker\psi_b}
\tag{1740.19}
$$
分别是原 L_\infty/L_n 与 L_\infty/M_n 中最大处处未分歧、所有 p 位完全分裂的子扩张，并且
$$
\begin{aligned}
\operatorname{Gal}(\widetilde{\mathcal F}_{\rm ur,p}/L_n)
 &=W_b,\\
\operatorname{Gal}(\mathcal F_{\rm ur,p}/M_n)
 &=W_b,\\
\mathcal F_{\rm ur,p}L_n&=\widetilde{\mathcal F}_{\rm ur,p},
\qquad
\mathcal F_{\rm ur,p}\cap L_n=M_n.
\end{aligned}
\tag{1740.20}
$$
它们分别包含于 L_{n+b}、M_{n+b}。最大性依次来自 p 分解群的完整正常闭包以及所有非 p 惯性的完整共轭轨；没有把最大第 n+b 层商直接改称全塔最大。

令 \mathfrak p_1,\ldots,\mathfrak p_\iota 为 M_n 的全部 p 位。类域论给出
$$
\operatorname{Cl}(M_n)/
 \langle[\mathfrak p_1],\ldots,[\mathfrak p_\iota]\rangle
 \twoheadrightarrow W_b\simeq(\mathbf Z/p^b)^2.
\tag{1740.21}
$$
因此 b>0 时 p^{2b}∣h(M_n)，并有两个 Smith 长度至少 b。按照 R1737 §5 的两反射定域及原二次范数/扩理想恒等式，各自也有
$$
\operatorname{Cl}(M_n^{\langle s_\pm\rangle})[p^\infty]
 \twoheadrightarrow\mathbf Z/p^b .
\tag{1740.22}
$$
取反射不变量因 2 可逆而保持满射；p 位的扩理想是原 p 位的轨道和并带实际分歧指数，所以这些定域的全部 p 位也在此商中被杀掉。固定原 cyclic p^n 核的那个反射定域仍是
Q(j(E/C))；没有把另一类反射定域也命名为该同源域。

b=0 时，(19) 两扩张都只是基域，(21)–(22) 是平凡商。特别
$$
b=0\quad\Longleftrightarrow\quad
\nu=n\ \text{或存在 }q\in\mathcal T\text{ 使 }t_q=n.
\tag{1740.23}
$$
此式说明实际首全局退出可以已在某一真实局部位发生；它没有把这些分支排除。

## 6. 整 j：全部 p 位上的两个真单位与精确 Kummer 阶

本节假设 j(E)∈Z，所以 \mathcal T 为空、b=d。R1737 的 full m=p^n 构造仍可原样进行，但本篇暂不宣称它的本位值为零：

取 R=P_n,Q_n、B=P_n,Q_n，保持
$$
\operatorname{div}(f_R)=p^n[R]-p^n[O],\qquad
u_R(B)=f_R(B+T)/f_R(T).
$$
其实际 p^n 次根由 R1737 (25) 的 g_R 和 P_{2n},Q_{2n} 给出，且四个 Kummer 指数正是 A_{11},−A_{21},A_{12},−A_{22}，其中
A=(\rho-I)/p^n mod p^n。取同一
$$
U_0=u_{Q_n}(P_n)u_{P_n}(Q_n),\qquad
U_1=u_{P_n}(P_n)^\delta u_{Q_n}(Q_n).
\tag{1740.24}
$$
它们读 \psi_n 的 2x、−2\delta y，故在 L_n^\times/(L_n^\times)^{p^n} 中张满一个自由秩二子模。

离 p 的好模型保证二者为真实 S-单位。选原中央 Teich 标量 aI、a²−1 为 p 单位，取 c(a²−1)≡1 mod p^n，并置
$$
\varepsilon_i=(\sigma_aU_i/U_i)^c .
\tag{1740.25}
$$
(5)–(6) 保证 \sigma_a 分别固定所有 \iota 个 p 位，所以每个位上的整数赋值都相消；它不是只保持这些位的总和。因此
$$
\varepsilon_i\in\mathcal O_{L_n}^\times,\qquad
[\varepsilon_i]=[U_i],
\qquad
\mathscr E_n:=\langle[\varepsilon_0],[\varepsilon_1]\rangle
 \simeq(\mathbf Z/p^n)^2.
\tag{1740.26}
$$
中央作用在 \mu_{p^n} 上为 a²、在 anti 矩阵上平凡，故 (25) 的原类不变论证也保持整 p^n 精度。

现在计算实际本位阶。由 (7)、(8)，对每个 p 位
$$
\psi_n(D_{\mathfrak p})=p^dW_n .
\tag{1740.27}
$$
其 Cartan 部分为零，完整 K_\nu 则给恰好这个 subgroup。Kummer 两坐标与 W_n 的完美评价，准确给出
$$
\boxed{\quad
\ker\!\left(\mathscr E_n\longrightarrow
 L_{n,\mathfrak p}^\times/
 (L_{n,\mathfrak p}^\times)^{p^n}\right)
  =p^{\,n-d}\mathscr E_n,\qquad
\operatorname{im}\simeq(\mathbf Z/p^{\,n-d})^2 .
\quad}
\tag{1740.28}
$$
此式在所有 \iota 个 p 位分别成立，故同时局部化的核也相同。它特别保留两个端点：ν=n 时每个本位映射在这个子模上单射；ν≥2n 或 ν=∞ 时整个子模在本位为零。

等价地，若 d>0，
$$
\varepsilon_i\in
 (L_{n,\mathfrak p}^\times)^{p^d}\quad(\text{所有 }\mathfrak p\mid p),
\qquad
\widetilde{\mathcal F}_d
 =L_n\bigl(\sqrt[p^d]{\varepsilon_0},
           \sqrt[p^d]{\varepsilon_1}\bigr).
\tag{1740.29}
$$
根仍在 L_{n+d}，因为其 Kummer 指数为 \psi_n mod p^d=\psi_d。这里未对单位取高层范数。两个全局 mod p^d 类独立，而原 full p^n 类的剩余本位阶由 (28) 精确给出。

当 n=1，还可给完整单位块的结论。原 \Gamma_1=N_1 阶素于 p，R1733 §6 的 Dirichlet place 表示和根单位角色证明仍适用：V=W^*(1) 的真实整单位块 mod p 恰为二维，(26) 因而张满整个块。于是对每个 p 位，
$$
e_V\bigl(\mathcal O_{L_1}^\times/
                   (\mathcal O_{L_1}^\times)^p\bigr)
 \longrightarrow L_{1,\mathfrak p}^\times/
                   (L_{1,\mathfrak p}^\times)^p
\begin{cases}
\text{单射},&\nu=1,\\
\text{零映射},&\nu\ge2\text{ 或 }\nu=\infty.
\end{cases}
\tag{1740.30}
$$
没有遗漏指数三的三个位，也没有中间秩一的情形。本位非零端是实际局部首退出的同源读数，不是排除该端的新独立输入。

## 7. 非整 j 的根式：保留虚单位而不偷作全局单位

当 \mathcal T 非空，仍可取 (24)–(25) 的真实函数值。它们在 p 与 \mathcal T 之外为单位，且在所有 p 位的整数赋值为零；但 Tate 位上的赋值不再由好模型论证消去。

若 b>0，以同两个数的 p^b 次根读取 \psi_b，则
$$
\widetilde{\mathcal F}_{\rm ur,p}
 =L_n(\sqrt[p^b]{\varepsilon_0},
       \sqrt[p^b]{\varepsilon_1}).
\tag{1740.31}
$$
这里 \varepsilon_i 仅按真实 S-单位理解。由 (17)–(18)，其 Kummer 角色在每个非 p 惯性为零，所以
$$
v_{\mathfrak q}(\varepsilon_i)\in p^b\mathbf Z
\quad(\mathfrak q\nmid p),\qquad
\varepsilon_i\in(L_{n,\mathfrak p}^\times)^{p^b}
\quad(\mathfrak p\mid p).
\tag{1740.32}
$$
它们因此是实际 p^b 虚单位。将其除子写成 p^bD_i 后，D_i 未必主；本文不从 (32) 擅自抽一个全局函数消掉 D_i。普通类群商 (21) 正是在保留这些实际理想类后得到的。

## 8. 在已付范围或结构假设下可消费的分支

在 p 处至多二次扭后好超奇异的原范围，以下断言无附加结构假设；其余本位类型按 (H) 的明确条件理解。它们把相应 O6 分支分成可核的实际情况：

- 全局 Cartan 深度 n 与本位深度 ν 之间有正间隙，且所有 Tate 深度也严格大于 n：原同层射影域和两个反射域必有 (21)–(22) 的非平凡高阶类群商。
- ν=n：局部 p 像已提供完整首退出；整 j 时两个真实单位在 (28) 有完整本位阶。
- 某个 Tate 位 t_q=n：其 primitive nilpotent 的完整共轭轨已杀掉所有首 anti 商，不能再从这条分点塔宣称存在非平凡普通 p 分裂类群商。

分类中的 n、ν、m_q 都来自同一个原 E，而非可以单独调节的局部数据。证明同时付清了全部 p 位、全部 Tate 上位及原整 Γ 作用。下一要排除的是这些实际分支中的一个指定类群商或一个指定本位值；本篇没有把指数可整除、商可为零，或同源单位的局部非零当成主目标的完成。

## 来源与核验

- Bisatt–Furio–Lombardo，[arXiv:2603.04021v2](https://arxiv.org/html/2603.04021v2)，Theorem 5.1 是结构假设 (H) 的文献动机；已亲读其原文，但其对其余本位类型的完整分类在本文仅作为明确条件，未充作无条件前提。全局满核不使用该文 Theorem 9.1/Furio2026，而由 §1 独立证明；也不使用 Studnia 的新参数识别。
- R1737 修订 §1–2 的经典本位与整群论证明付清 e≤2 的无条件入口：Volkov 2001 的真实整自扭，Tate–Serre 的晶体字符分类，以及原最大层的非零首退出。可读的经典字符证明见 Conrad，[Appendix B.3–B.4](https://virtualmath1.stanford.edu/~conrad/papers/locchar.pdf)。
- [R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md) §5：原有限潜在好惯性与二次 Tate 号；本篇明确保全部 q 上位和整深度 t_q。
- [R1737](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md)：完整闭正规包、full p^n Miller 根、中央 determinant 方向及两反射的整范数/扩理想。
- [R1733](R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md) §6：原二维 V 单位块的真实整秩及根单位无贡献；本篇只在 n=1 使用该全块结论。
- 在 (H) 的明确范围内，(1)、(4)–(32) 均为上文逐项纸证。原 e≤2 范围的 (H) 已另有完整证明；其余类型的完整地方分类不在本稿无条件结论中。未运行新的数学探针。