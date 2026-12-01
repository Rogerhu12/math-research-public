# R1737：完整首退出深度的两个 Miller 单位、射影分点塔最大 p 分裂商与两份 p^n 类群商

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

**状态：在 R1733 的同一整 j、p 处至多二次扭好超奇异范围，保留实际最大 Cartan 深度 n，构造两个模 p^n 独立、在唯一 p 位为 p^n 次幂的全局单位。它们实现原完整分点塔中的最大 p 处分裂商；该商还在同一 p^n 射影分点域上下降，给其两个反射定域各一份 Z/p^n 类群商。** 最大性只指这条原分点塔，不指全部 Hilbert 类域。本文没有把这些真实类群商当成矛盾，也不把高层单位范数除以 p 的幂降到 L_1。

## 1. 原范围与同一个最大 n：先付完整同余核

沿 R1724、R1733，设 E/Q 非 CM，p>37，原剩余像为完整非分裂 Cartan 正规化子，j(E)∈Z，且 E/Q_p 在至多二次扭后有好超奇异约化。保留原兼容挠点整基及 Weil 配对。记
$$
G=\rho_{E,p^\infty}(G_{\mathbf Q}),\qquad
K_j=1+p^jM_2(\mathbf Z_p),\qquad
L_j=\mathbf Q(E[p^j]),\qquad L_\infty=\bigcup_j L_j.
\tag{1737.1}
$$
令 n 为 R1724 的实际最大整 Cartan 层，故在同一个最优整基中 G mod p^n⊂N_n。这里不把 2026 年预印本的全局像分类作为前提。下节由原本位二次自扭和经典秩一晶体字符理论证明局部满像 (5)，不使用本节的全局核结论。该满像的模 p^j 像与 N_j 同阶；对 j≤n 结合全局包含，先得到
$$
\Gamma_j=\rho(G_{\mathbf Q})\bmod p^j=N_j
       =\rho(G_{\mathbf Q_p})\bmod p^j
       \quad(1\le j\le n).
\tag{1737.1a}
$$

现在只用首退出类证明完整核。R1724 §2 已在此最优基中构造非零
[c]∈H^1(Q,W)；在 G_{L_n} 上它准确是
pr_W((ρ(g)−I)/p^n mod p)。有
$$
H^1(N_n,W)=0.
\tag{1737.1b}
$$
为付此式，取 P=ker(N_n→N_1)，它是主 Cartan 同余群的有限商，且对 W 作用平凡。N_1 的阶素于 p；其 Teich Cartan 对 P 的共轭平凡，对 W 却无不变量。因此
Hom(P,W)^{N_1}=0；inflation–restriction 与有限群平均给 (1b)，包括 n=1 的 P=1 情形。故非零 [c] 在 G_{L_n} 上不可能为零。该限制的像是 W 的非零 N_1 子模，由不可约性等于 W。

令
$$
\mathcal L_n=
 \left\{\frac{g-I}{p^n}\bmod p:g\in G\cap K_n\right\}
 \subset M_2(\mathbf F_p).
\tag{1737.1c}
$$
它是 N_1 稳定的线性子空间，且上段证明 pr_W(\mathcal L_n)=W。共轭表示的分解为
M_2(F_p)=\bar C⊕W，其中 \bar C 是平凡角色与正规化子二次符号角色之和，W 是与它们不同的二维不可约型，重数为一。因为 p∤|N_1|，半单性使 W⊂\mathcal L_n。另一方面，下节实际局部群包含 1+p^nC′，且 C′ mod p=\bar C；故 \bar C⊂\mathcal L_n。于是 \mathcal L_n=M_2(F_p)。

对 k≥n 及 g=I+p^kX∈G∩K_k，
$$
g^p\equiv I+p^{k+1}X\pmod {p^{k+2}M_2(\mathbf Z_p)}.
\tag{1737.1d}
$$
p≥3、k≥1 保证所有更高项具有所需深度。由第 n 层满性归纳，每个 G∩K_k 都满射 K_k/K_{k+1}。逐级校正任一 K_n 元并使用 G 的闭性，得到 K_n⊂G。结合 (1a)，在原最优基中准确有
$$
G=\pi_n^{-1}(N_n),\qquad
\operatorname{Gal}(L_\infty/L_n)=K_n,\qquad
\operatorname{Gal}(L_{2n}/L_n)=K_n/K_{2n}
 \simeq M_2(\mathbf Z/p^n).
\tag{1737.2}
$$
N_n 是原固定 Cartan 代数 C_n 的单位群正规化子。这是本篇原范围的直接整群论证明：首退出负责 W，真实本位主单位负责 \bar C，两者共同给满核；仅有前一项并不足够。
下文置
$$
m=p^n,\qquad R_n=\mathbf Z/p^n,\qquad
\Sigma=\mathbf Z_p^\times I,\qquad
M_n=\mathbf Q(\mathbf P(E[p^n]))
    =L_\infty^{\,\Sigma K_n}.
\tag{1737.3}
$$
M_n 是全部 cyclic p^n 核线的射影分点域。M_1 是 R1724 的 M；L_n 始终是完整线性挠点域。由 (2)，
$$
[L_n:\mathbf Q]=2(p^2-1)p^{2n-2},\qquad
[M_n:\mathbf Q]=2(p+1)p^{n-1}.
\tag{1737.4}
$$

## 2. 真本位 Cartan 只在所需模 p^n 层对齐

R1724 §3 已从 Volkov 的 D_c^*(1;0) 原晶体得到真实二次未分歧自扭交织 J′：J′ 保持实际 T_pE、J′² 是非平方单位，且
C′=Z_p[J′]≅Z_{p²}。在未分歧二次域 F=Q_{p²} 上，原表示成为一维 F 值字符；T_pE 是 C′ 上的有限无挠秩一模，故自由秩一。这一步发生在实际 Tate 整格中。

先取好超奇异的二次扭 E_0。其上述一维字符在 F 上晶体，两个标号 Hodge–Tate 权为 0、1，至多交换两个嵌入（采用对偶约定时同时反号）。经典 Tate–Serre 的局部代数性及晶体字符分类因此给：在 local Artin 的单位群上，它是 F 的一个嵌入或其逆，即一个 Lubin–Tate 字符的惯性限制。可直接说明其中的“整个惯性”精度：按两个标号权选同权 Lubin–Tate 字符；两者之比是权全零的晶体字符，因而未分歧。因此不是仅在一个未指定的开主单位群上相等。本文亲读 Conrad Appendix B.3–B.4 的该经典定理完整证明；其原来源为 Serre 的 Tate 附录与 Fontaine 的晶体理论，不以 2026 年分类为前提。

Lubin–Tate 的 local reciprocity 在惯性上满射 O_F×。故 E_0 的整惯性像是 C′×。若原 E 与 E_0 相差二次扭，主单位像不变；可能的非平凡 tame 二次扭在剩余 C′×=F_{p²}× 上将 a 送到 a^{1+(p²−1)/2}。由于 p²−1 被 8 整除，该指数与 p²−1 互素，tame 像仍满。未歧二次扭在惯性上本就平凡。于是原 E 的惯性同样满 C′×。原未歧 Frobenius 对 C′ 作非平凡共轭，由 R1724 的自扭交织式可见；故整个本位像充满正规化子：
$$
\rho(G_{\mathbf Q_p})=N(C′).
\tag{1737.5}
$$
此式在原基中允许 C′ 不等于原全局选定的 Cartan。各层局部像共轭于完整 N_j；在 j≤n 时，全局像又已包含于 N_j，两者同阶，故
$$
\rho(G_{\mathbf Q})\bmod p^j=N_j
 =\rho(G_{\mathbf Q_p})\bmod p^j
 \quad(1\le j\le n).
\tag{1737.6}
$$
因此 L_j 及 M_j 在此范围各只有一个 p 位。尤其并未把 (5) 的整轴认作 n 以上的全局轴。

还需要比群的同阶更具体的代数比较。取 u∈C′×，其模 p 的射影阶大于 2。在 N_n 中，Cartan 外的元素平方为标量，故 u mod p^n 必在 C_n×。它模 p 不为标量，所以 1,u 是两边 rank-two étale 代数的 R_n 基。于是
$$
C′/p^nC′=C_n
\quad\text{作为 }M_2(R_n)\text{ 的实际子代数。}
\tag{1737.7}
$$
这是后面整模 p^n 投影所用的全部轴对齐，不需要 n 以上的等式。

固定 L_\infty 的原 p 位。其在 L_\infty/L_n 的真实分解群为
$$
D_n=N(C′)\cap K_n=1+p^nC′.
\tag{1737.8}
$$
正规化子另一分量模 p 不可能为一，故没有漏掉反射。相应在 L_\infty/M_n 中的分解群为
$$
D_n^{\rm proj}=N(C′)\cap\Sigma K_n=\Sigma(1+p^nC′).
\tag{1737.9}
$$
(9) 用的是局部满单位像，因而完整标量群确在原分解群内。

整数 j 另保证：E/L_n 在所有 q≠p 的位都有好约化。原有限潜在好惯性像的阶素于 p，包含 q=2,3 的野惯性；它在模 p 上被忠实检测，而在 G_{L_n} 上模 p 已为一。由 Néron–Ogg–Shafarevich 得此结论。故 L_\infty/L_n 离 p 处处未分歧。

## 3. 整 anti-Cartan 商及本位群的完整正常闭包

把原 C_n 写成 R_n[J]，其中
$$
J=\begin{pmatrix}0&\delta\\1&0\end{pmatrix},\qquad
\delta\in R_n^\times,\quad \bar\delta\text{ 非平方}.
$$
令
$$
W_n=\{A\in M_2(R_n):AJ=-JA\}
 =\left\{\begin{pmatrix}x&-\delta y\\y&-x\end{pmatrix}:x,y\in R_n\right\},
\qquad
\operatorname{pr}_{W_n}(A)=\frac{A-JAJ^{-1}}2 .
\tag{1737.10}
$$
这是原 N_n 共轭作用下的真正整 R_n 模。它是自由秩二，约化为 R1724 的 W；没有在 n>1 使用一个不存在的 p′ 群环投影。

对 K_n 定义
$$
\psi_n(g)
 =\operatorname{pr}_{W_n}\left(\frac{g-I}{p^n}\bmod p^n\right).
\tag{1737.11}
$$
两个 K_n 元相乘的交叉项有 p^{2n}，故 (11) 是加法群同态。由完整核 (2)，它满射 W_n。由 (7)，其核准确为
$$
\ker\psi_n=D_nK_{2n}.
\tag{1737.12}
$$
确实若 (g-I)/p^n mod p^n 属于 C_n，可在 C′ 中取同一提升 c′；乘去 1+p^nc′ 后余项属于 K_{2n}。反向包含立即。

为了得到全塔而非仅第 2n 层的最大性，设 H_n 为 D_n 在 K_n 中的闭正规包。由于 (11) 杀 D_n，先有 H_n⊂D_nK_{2n}。现在取 C′ 的 trace-zero 生成元 J′，使 J′²∈Z_p×；并置整 anti 补
$$
W′=\{A\in M_2(\mathbf Z_p):AJ′=-J′A\}.
$$
有 M_2(Z_p)=C′⊕W′，且由 (7) 此分解模 p^n 等于 (10)。对每个 k≥2n 及 A∈W′，
$$
[\,1+p^nJ′,\ 1+p^{k-n}A\,]
 \equiv 1+p^k[J′,A]
 \pmod{p^{k+1}M_2(\mathbf Z_p)}.
\tag{1737.13}
$$
第二因子属于 K_n，第一因子属于 D_n，故左边在 H_n∩K_k。交换子的更高项至少在 p^{k+n}，因此 n≥1 足以支付所写精度。而
$$
[J′,A]=2J′A
$$
是 W′ 的整自同构。D_n 自身包含每阶 Cartan 方向 1+p^kC′，所以 H_n∩K_k 满射 K_k/K_{k+1}，对所有 k≥2n 都成立。逐级逼近任一 K_{2n} 元，再用 H_n 的闭性，得到 K_{2n}⊂H_n。故
$$
\boxed{\ H_n=D_nK_{2n}=\ker\psi_n,\qquad
K_n/H_n\simeq W_n\simeq(\mathbf Z/p^n)^2.\ }
\tag{1737.14}
$$

定义
$$
\widetilde F_n=L_\infty^{H_n}.
\tag{1737.15}
$$
它包含 L_n，包含于 L_{2n}，次数为 p^{2n}。由于 H_n 正是原分解群的正常闭包，\widetilde F_n 是**原 L_\infty/L_n 内**使 p 位完全分裂的最大子扩张：任何满足完全分裂的子扩张必须杀掉分解群及其全部共轭。结合离 p 好约化，它处处未分歧。这个最大性没有假设待比较子扩张预先为阿贝尔；(14) 反而证明原塔内所有这样的子扩张都包含在这个有限阿贝尔扩张中。

## 4. 下降到同层射影域，不下降到首层

标量在 (11) 中为零，且 \Sigma∩K_n⊂D_n。因此 \psi_n 唯一延至 \Sigma K_n，并杀掉全部 \Sigma；其核为 \Sigma H_n。定义
$$
F_n=L_\infty^{\Sigma H_n}\subset M_{2n}.
\tag{1737.16}
$$
由实际群的交、生成关系，
$$
\begin{aligned}
\operatorname{Gal}(F_n/M_n)&\simeq W_n,\\
F_n\cap L_n&=M_n,\\
F_nL_n&=\widetilde F_n.
\end{aligned}
\tag{1737.17}
$$
例如 \langle\Sigma H_n,K_n\rangle=\Sigma K_n，且
(\Sigma H_n)∩K_n=H_n，后者使用 \Sigma∩K_n⊂H_n。因而从 F_n 到 L_n 的基变不损失 p^{2n} 次数。

(11) 的核在整个 G 中正规：投影分解模 p^n 由 N_n 保持，共轭作用准确为 (10) 的整作用。因此 F_n/Q 为 Galois，且 (17) 与 \operatorname{Gal}(M_n/Q) 的实际作用等变。

在射影基域上也必须单独检查非 p 位。q≠p 的潜在好惯性像有限且阶素于 p；它在 G_{M_n} 上的射影像属于 p 进主同余群，是 pro-p 群。因此该射影惯性严格为零。其可能保留的线性标量已由 \Sigma 杀掉。这样，包括坏 2、3 在内，F_n/M_n 离 p 未分歧；(9)、(14) 则付 p 完全分裂。并且 F_n 是原 L_\infty/M_n 中 p 完全分裂的最大子扩张。

记 M_n 的唯一 p 位为 \mathfrak p_n^{\rm proj}。类域论给出原实际等变满射
$$
\boxed{\quad
\operatorname{Cl}(M_n)/\langle[\mathfrak p_n^{\rm proj}]\rangle
 \twoheadrightarrow W_n\simeq(\mathbf Z/p^n)^2.
\quad}
\tag{1737.18}
$$
所以 p^{2n}∣h(M_n)，且原类群的 p-primary 部分至少有两个 Smith 长度不小于 n。这比只说 p²∣h(M_1) 保留更多整深度；但 M_n 随 n 变化，不能反推出 h(M_1) 的同一高指数。

## 5. 两个实际反射定域各保留一份 Z/p^n

置 r_n=(p+1)p^{n-1}。有
$$
\Delta_n=\operatorname{Gal}(M_n/\mathbf Q)
 \simeq (C_n^\times/R_n^\times)\rtimes\langle s\rangle
 \simeq D_{2r_n}.
\tag{1737.19}
$$
旋转群为循环群，反射按逆元作用；r_n 为偶数，故有两个反射共轭类。取各一代表 s_+、s_-，记
$$
F_{n,+}^{\rm refl}=M_n^{\langle s_+\rangle},\qquad
F_{n,-}^{\rm refl}=M_n^{\langle s_-\rangle}.
$$
两者次数均为 r_n。每个反射在 W_n 上都有一维 +1 和一维 −1 的整直和，因此 W_n^{s_\pm}≅Z/p^n。此断言不仅是模 p 的特征计算：2 可逆，两个幂等投影 (1±s)/2 给整自由直和，秩由模 p 锁定。

对二次扩张 M_n/F_{n,\pm}^{refl}，在 p-primary 类群上，范数 N 与扩理想 j 满足
$$
Nj=2,\qquad jN=1+s_\pm.
\tag{1737.20}
$$
这些理想恒等式允许该二次扩张分歧。因 2 可逆，它们给
Cl(F_{n,\pm}^{refl})[p^\infty]≅Cl(M_n)[p^\infty]^{s_\pm}。
取 (18) 的反射不变量仍为满射，于是
$$
\boxed{\quad
\operatorname{Cl}(F_{n,\pm}^{\rm refl})[p^\infty]
 \twoheadrightarrow\mathbf Z/p^n .
\quad}
\tag{1737.21}
$$
两个定域的唯一 p 位在这份商中也被杀掉，因为其扩理想是 \mathfrak p_n^{proj} 的一次或二次幂。特别 p^n 分别整除两个类数。

其中固定核线的反射类有真正的同源解释。C_n^\times/R_n^\times 在
\mathbf P^1(R_n) 上自由传递，核线稳定子是一个反射。取原任一 cyclic p^n 核 C，
$$
\mathbf Q(j(E/C))=F_{n,+}^{\rm refl}
\tag{1737.22}
$$
至于在 M_n 内的共轭。这里需要非 CM：两个不同 cyclic p^n 核若给同一个商 j，组合商曲线同构后得到 E 到同一曲线的两个同次数同源；非 CM 的 Hom 格秩一，同次数者只能相差 ±1，故核相同。因而 (22) 没有把核线域与较小的 j 值域混为一谈。另一反射类只按其实际定域使用，不另称 cyclic p^n 同源域。

## 6. 保留 m=p^n 的四个 Miller 值与其实际 m 次根

以下把 (15) 写成原曲线的两个单位根式。与整基相容选择 P_j,Q_j，并固定
$$
\zeta_m=e_m(P_n,Q_n),\qquad
\kappa_{\zeta_m}(u)(g)
 =\log_{\zeta_m}\frac{g\sqrt[m]u}{\sqrt[m]u}.
\tag{1737.23}
$$
对 R=P_n,Q_n，取
$$
f_R\in L_n(E)^\times,\qquad
\operatorname{div}(f_R)=m[R]-m[O].
$$
对 B=P_n,Q_n 选 T∈E[m](L_n)，使 T、B+T 均不在 \{O,R\}，并置
$$
u_R(B)=\frac{f_R(B+T)}{f_R(T)}.
\tag{1737.24}
$$
最多排除四个 T；m²>4，故总能选择。四个 T 可以不同。f_R 的整体常数在比值中消去。

为避免把只写 p 的下降文献未经说明推广到 m，本处直接构造根。令 D_R=[R]-[O]。因 [m]^*D_R 在 Pic^0 中对应 mR=0，可取
$$
g_R\in L_n(E)^\times,\qquad
\operatorname{div}(g_R)=[m]^*D_R,\qquad
f_R\circ[m]=c_Rg_R^m,\quad c_R\in L_n^\times .
$$
函数的 L_n 有理性由原有理除子及 Hilbert 90 得到。取实际 C=B_{2n}、T_m∈E[m²]，满足 mC=B、mT_m=T。则
$$
h_R(B)=\frac{g_R(C+T_m)}{g_R(T_m)}\in L_{2n}^\times,
\qquad h_R(B)^m=u_R(B).
\tag{1737.25}
$$
所有评价点避开相应零极，因为其 [m] 像已在 (24) 避开零极。

采用 R1733 与 Schaefer–Stoll §5 的同槽约定，Weil 配对的平移定义给
g_R(X+S)/g_R(X)=e_m(S,R)，S∈E[m]。对 g∈G_{L_n}，C、T_m 的变化均是 E[m] 中的点，T_m 的两次平移相消，故
$$
\kappa_{\zeta_m}u_R(B)(g)
 =\log_{\zeta_m}e_m(gC-C,R).
\tag{1737.26}
$$
此证明适用完整 m；改变 T 或所取 T_m 不改 Kummer 类。若用交换 Weil 配对两槽的约定，四式同时取逆即可，本文始终保持 (23) 的原向。

写 A(g)=(\rho(g)-I)/p^n mod p^n。由真实兼容挠点，(26) 逐坐标成为
$$
\begin{aligned}
\kappa_{\zeta_m}u_{Q_n}(P_n)&=A_{11},&
\kappa_{\zeta_m}u_{P_n}(P_n)&=-A_{21},\\
\kappa_{\zeta_m}u_{Q_n}(Q_n)&=A_{12},&
\kappa_{\zeta_m}u_{P_n}(Q_n)&=-A_{22}.
\end{aligned}
\tag{1737.27}
$$
令 \delta 的指数取任一整数提升，定义
$$
U_0=u_{Q_n}(P_n)u_{P_n}(Q_n),\qquad
U_1=u_{P_n}(P_n)^\delta u_{Q_n}(Q_n).
\tag{1737.28}
$$
若 \psi_n(g)=\left(\begin{smallmatrix}x&-\delta y\\y&-x\end{smallmatrix}\right)，则
$$
\kappa_{\zeta_m}(U_0)=2x,\qquad
\kappa_{\zeta_m}(U_1)=-2\delta y.
\tag{1737.29}
$$
完整核使 A 遍历全部 M_2(R_n)，故两类的阶都准确为 m，且所张的 Kummer 子群为 R_n²。这是整模 p^n 的独立性，不仅是两个 mod p 类非零。

## 7. 从实际 S-单位到两个全局单位，原类不变

每个 (24) 都是 L_n 的 \{\mathfrak p_n\}-单位。固定 q≠p 位，§2 已付 E/L_n 的好约化；E[m] 是有限 étale，(24) 中四个水平截面之间的避交在特殊纤维仍成立。f_R 在好模型上的垂直部分只能是整个几何不可约特殊纤维的整数倍，其在分子分母的评价相同。故二者在比中严格相消，所有非 p 赋值准确为零。此论证不只给“赋值被 m 整除”。

取原 Teich 标量 aI∈\Gamma_n，a²−1 为 p 单位，并选整数 b，满足 b(a²−1)≡1 mod m。标量对 A 的共轭平凡，对 \mu_m 的实际作用是 determinant=a²，所以在 L_n^\times/(L_n^\times)^m 中
$$
[\sigma_aU_i]=a^2[U_i].
$$
因此置
$$
\varepsilon_i=\left(\frac{\sigma_aU_i}{U_i}\right)^b
\quad(i=0,1)
\tag{1737.30}
$$
得到
$$
\varepsilon_i\in\mathcal O_{L_n}^\times,\qquad
[\varepsilon_i]=[U_i]
\quad\text{于 }L_n^\times/(L_n^\times)^m.
\tag{1737.31}
$$
非 p 位已为单位；唯一 p 位由 \sigma_a 固定，所以分子分母在该位的**整数赋值**也相同。这一步不选 p 素元，不从虚单位抽未付的全局 m 次根。对应的根由 (25) 及同一个 \sigma_a 运输，仍在 L_{2n}。

本位 G_{L_n,\mathfrak p_n} 的矩阵属于 1+p^nC′，由 (7) 它们的 (11) 投影严格为零。因此
$$
\boxed{\quad
\varepsilon_i\in(L_{n,\mathfrak p_n}^\times)^{p^n},\qquad
\widetilde F_n
 =L_n\bigl(\sqrt[p^n]{\varepsilon_0},
           \sqrt[p^n]{\varepsilon_1}\bigr),\qquad
[\widetilde F_n:L_n]=p^{2n}.
\quad}
\tag{1737.32}
$$
它们模 p^n 在真正的全局单位群中也独立：单位的域中 m 次根若存在，其每个有限赋值为零，因而仍是单位。故
$$
\langle[\varepsilon_0],[\varepsilon_1]\rangle
 \simeq(\mathbf Z/p^n)^2
 \subset\mathcal O_{L_n}^\times/
                 (\mathcal O_{L_n}^\times)^{p^n}.
\tag{1737.33}
$$
这个子模的 \Gamma_n 作用为原 W_n 的对偶再扭 \mu_m，即 Hom_{R_n}(W_n,\mu_m)。当 n>1，不据此宣称整个单位群的某一块只有秩二，也不使用含 p 群阶的中心幂等元。式 (32) 的局部“primary”指在原完成域中已是 p^n 次幂，比仅要求相应扩张未分歧更强。

## 8. 对原 O6 门的实际加强与边界

R1733 的首退出模 p 读数现在提升为 (29) 的整 p^n 读数，且同一个商同时具有四个已明确的来源：

- 原完整同余核 K_n/K_{2n} 的 anti-Cartan 投影；
- 原唯一 p 位分解群在分点塔内的完整正常闭包；
- (24)、(28)、(30) 的两个字面全局单位；
- 原同层 M_n 及其两个反射定域的真实类群商 (18)、(21)。

因此 n>1 的信息没有经范数丢失：两个单位仍各有 p^n 阶，而实际 cyclic p^n 同源域的类群已经被迫有 p^n 阶商。这里的“最大”经过 (13)–(14) 的逐层证明，只限原 L_\infty 内的 p 处分裂扩张；不说明全部 Hilbert p 类域都来自 E 的分点。

这些是加强的必要条件。若能在同一个 L_n 中证明原 Hom(W_n,\mu_{p^n}) 单位子模的某个指定类不在本位 p^n 次幂核，或排除 (21) 的原类群商，便能排除相应实际深度 n。本文尚未提供这样的独立不消失输入。R1735 的同源 Siegel/Kato 子格在首层恰与原退出读数相关，不能重复计为新的本位反证；高层更不能把 Norm_{L_n/L_1} 除以其 p 部分来替代 (32)。

非整 j 的 Tate 射线分支、p 处 e≥3 的其它真实局部型，都没有被本篇的普通类群结论覆盖。

## 来源与纸面核验范围

1. [R1724](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)：原最优层、anti-Cartan、真实本位二次自扭、潜在好有限惯性及反射类群规范。
2. [R1729](R1729-original-isogeny-field-inert-Frobenius-and-opposite-ideal-classes.md)：同一原 cyclic 核线与商 j 的忠实性；本篇将此几何论证保到 p^n。
3. [R1733](R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md)：原四个 Miller 方向、S-单位的垂直消去、中央 determinant 角色。本文另写完整 m=p^n 的函数根构造，未从只读 mod p 的式子反除 p。
4. M. Volkov，*Les représentations ℓ-adiques associées aux courbes elliptiques sur Q_p*，J. Reine Angew. Math. 535 (2001)，§2.2.1–2、Proposition 2.7；实际自扭与整交织已在 R1724 §3 写出。经典秩一晶体字符分类使用 Serre，*Abelian ℓ-adic Representations and Elliptic Curves*，Chapter III 的 Tate 附录；可读的完整证明见 B. Conrad，[Lifting global representations with local properties](https://virtualmath1.stanford.edu/~conrad/papers/locchar.pdf)，Appendix B.3–B.4，印刷页33–36。本文 §2 明确其从晶体字符到整个惯性像的使用，§1 另给所需全局满核的完整证明。
4a. 初版曾以 Bisatt–Furio–Lombardo 2026 预印本 Theorem 9.1 及 Lemma 2.20 支持 (2)、(5)。本修订把这两处替换为上文独立证明；不以该预印本或其 Furio 2026 依赖作为本篇结论的前提。
5. Schaefer–Stoll，*How to do a p-descent on an elliptic curve*，[作者长版本](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf)，§5 的配对槽与 good divisor 评价。本文 (25)–(27) 直接以 Weil 平移定义证明其 p^n 版本。
6. (1a)–(2)、(5)、(7)–(22)、(25)–(33) 为上文完整纸面证明。修订没有改任何 Miller、射影、反射类群或最大商的公式；没有运行新数学探针。