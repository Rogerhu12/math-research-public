# R1210 — 原 E17 双辅助素数的一元 theta-null 及每个新处分歧预算

固定 $K=\mathbb Q(\delta)$、$\delta=\sqrt{-3}$、
$E:y^2=x^3+17$。用 R290 的有限 Schwartz 函数、加性角色、极化和实 Néron 周期，以 R1185 的 $\varpi=\zeta_p-1$ 和二阶首项 $M_1$ 为准。以下取 $p$ 充分大，$q_1,q_2$ 不同、在 $K$ 惰性、$p\parallel q_i+1$，置 $Q=q_1q_2$。另限 $Q\equiv1\bmod C$，其中 $C$ 是一个只含 $2,3,17$ 的固定充分高次模数。可令每个 $q_i\equiv-1\bmod C$，再令 $q_i\equiv p-1\bmod p^2$，由 Dirichlet 此子族对每个充分大 $p$ 均非空。两处各取任一本原 $p$ 次反圆分角色，积记 $\xi$。可对 $\xi$ 取逆以符合 R290 的解析 CM type；二个活动指标同时变号，R1185 的混合首项相同。

**结论。** 在同一固定复模数 $\tau=\delta/3$ 的带 theta 结构椭圆曲线上，构造两个真正局部有限 Weil 模的唯一模 $p$ 不变直线，将它们同 R290 原旧向量相乘，再在原点求一次值 $b_Q$。有
$$
 v_\varpi\big(A_1(\xi)\big)=2+2v_\varpi(b_Q),\qquad
 b_Q\in\overline{\mathbb Z}_p .
 \tag{1}
$$
这里 $b_Q$ 的特征零提升使用下面的坐标本原实向量并除以固定偶 theta 常数。改变这些选择只乘单位，零值约定赋值 $+\infty$。特别地
$$
 M_1\ne0\quad\Longleftrightarrow\quad \overline b_Q\ne0 .
 \tag{2}
$$
每个 $q_i$ 的净除数恰为一位。式 (2) 的判据不涉及对 theta-null 再取导数。它仍要求在上述双素数族中实际有非零值；这里没有证明这种水平非零。

## 1. 原 Hermitian 类和新处的整格

把固定单位化 Hecke 角色作为 Yang 的 splitting，变化角色写成 $\widetilde\eta=\xi$，经 Hilbert 90 从范数一环面拉回。原 $2,3,17$ 处的有限环类角色均平凡：在惰性未分歧处有理 uniformizer 的值为一，在分歧 $3$ 处 uniformizer 的平方为有理数，且 $p$ 为奇数。在新 $q$ 处未扭原角色在有理 uniformizer 上为 $-1$。任一非平凡 tame 环类角色 $\nu$ 在 $\mathbb F_q^\times$ 平凡；令 $\Delta=\delta^2$，将其 Gauss 和按 $\operatorname{Tr}(z)$ 分组，非零迹纤维之和均为 $-\nu^{-1}(\delta)$，零迹纤维为 $(q-1)\nu^{-1}(\delta)$。故带非平凡剩余加性角色的总和为 $q\nu^{-1}(\delta)$。Tate 单位根再乘原 uniformizer 值和 $\nu(\delta)$，恰给 Yang (2.7) 的 $-1$。两处各翻一次；结合 R290 §2，原正 Hermitian 参数为
$$
 \alpha=17Q .
$$
在三个旧处 $Q=s_v^2$，且可令 $s_v$ 任意固定地接近一。极化变量相应按单位 $s_v$ 缩放，保持 R290 §§3–5 的有限陪集向量。具体地，改变 $\alpha$ 为 $\alpha s_v^2$ 等价于 Schrödinger 变量按 $s_v$ 作尺度变换，这是两个极化矩阵上、下三角元分别乘 $s_v^2,s_v^{-2}$ 的对角共轭。选 $s_v\equiv1$ 模保存这些有限陪集的开单位群即可。这只要求固定的 $C$，且可令 $68\mid C$。

在 $q$ 处 $v_q(\alpha)=1$。Yang 1998 Th. 0.4、1999 Prop. 1.2(3)、1.5 给 $q$ 维 Schrödinger 块，标准基为 ${\bf1}_{a/q+\mathbb Z_q}$；有限 Weil splitting 缺唯一二次角色，未分歧原 Hecke splitting 与之相差正是这条二次角色，故真实环面 $T=\mathbb F_{q^2}^1$ 的特征零表示为正则表示减平凡角色。表示矩阵保标准整格 $V=R^{\mathbb F_q}$，$R/\mathbb Z_p$ 为充分大有限未分歧整数环，可容纳 $q$ 次根、所需 Gauss 和及所有 $|T|_{p'}$ 次根。核是 $q^{-1/2}$ 乘单位根或符号；$\sqrt q$、四次根和所有这些单位按需在未分歧扩张内选取。对 $g=x+y\delta$，两个对角元都为 $x$，核中变量部分为常数乘 $x(a^2+b^2)-2ab$，故 $W(g)^t=W(g)$。$g=\pm1$ 亦然。正规化给幺正矩阵，遂有 $\overline {W(g)}=W(g^{-1})$。每一共同本征直线均稳定于逐坐标复共轭，可取实代数向量，按一个具有最小指定赋值的非零坐标除，即为本原实向量 $f_q$。在 $R'=R[\zeta_p]$ 即可计算每个本征线及其坐标比。

写 $T=H\times\langle\sigma\rangle,\ |\sigma|=p$。令 $V_0=|H|^{-1}\sum_{h\in H}W(h)V$，即平凡 $H$-分块。此处求和意指平均算子的像。普通双线性点积 $(x,y)=\sum_a x_a y_a$ 完美，幂等自伴，故在 $V_0$ 上仍完美。每个 $W(g)$ 自伴；$V_0$ 恰由所有 $p-1$ 个非平凡 $p$ 次角色各一次组成。令 $S=R[X]/(\Phi_p(X))$，$X$ 作用为 $W(\sigma)$。$S$ 是全分歧 DVR，$V_0$ 为无挠秩一 $S$-格，故自由。幂等一开始就在 $R$ 上，未除以 $p$。因此
$$
 (V_0\bmod p)^T=\ker(\sigma-1)=(\sigma-1)^{p-2}(V_0\bmod p)
 \tag{3}
$$
为唯一不变直线。任意本原特征零 $p$ 次本征向量的模 $\varpi$ 归约非零，位于 (3)，与角色及生成元的选择至多差标量。

**局部配对的精确赋值。** 在 $V_0\simeq S$ 中自伴与无挠性使双线性形式为 $\operatorname{Tr}_{S/R}(cxy)$，完美性给 $cS=\mathfrak D_{S/R}^{-1}$，故 $v_\varpi(c)=-(p-2)$。在 $S\otimes_R R'$ 中，$\zeta_p^u$ 这条本征格的本原生成元为
$$
 g_u(X)=\Phi_p(X)/(X-\zeta_p^u).
$$
这是首一多项式给出的本原元素，分式域中只有指定坐标非零，其值为 $\Phi'_p(\zeta_p^u)$，赋值 $p-2$。于是每个本原 $f_q$ 均满足
$$
 v_\varpi\left(\sum_a f_q(a)^2\right)=p-2 .
 \tag{4}
$$
取实保证此点积就是 Yang 平方范数中的坐标和。每个基陪集体积是一。本论证没有要求所选的全局 $p$ 位受复共轭固定。

## 2. 固定 CM 点、整性及首项

令 $d=68Q$，$\Theta_{d,r}(\tau)=\sum_{n\equiv r\bmod d}\exp(\pi i\tau n^2/d)$，$\vartheta_3(\tau)=\sum_m\exp(\pi i\tau m^2)$。取 R290(30) 的 $a_n=v_2(n) f_{17}(3n)$，记
$$
 B_Q=\sum_{n\in\mathbb Z}a_n
  f_{q_1}\big(n/(102q_2)\bmod q_1\big)
  f_{q_2}\big(n/(102q_1)\bmod q_2\big)
  \exp(\pi i\tau n^2/d),\qquad b_Q=B_Q/\vartheta_3(\tau).
 \tag{5}
$$
此处两分母在相应剩余域取逆。实际有理变量为 $n/(102Q)$，旧处的 $Q^{-1}$ 由 $Q\equiv1\bmod68$ 消去。无穷 Gaussian 指数为 $-\pi\,51Q\sqrt3(n/(102Q))^2$，等于 (5)。旧因子及新因子均实。固定复模数对应判别式 $-12$ 的 CM 曲线，$j=54000$，它与 $E_{\overline{\mathbb Q}}$ 二同源。

说明 (5) 的整性可以不用在两个不同水平间选择半权周期。对偶数 $d$，由 Poisson 求和及平移，
$\Theta_{d,r}(-1/\tau)$ 除以公共半权因子后是 $d^{-1/2}$ 倍有限 Fourier 变换，$\tau\mapsto\tau+1$ 给乘子 $\exp(\pi i r^2/d)$。所有矩阵及逆在 $p\nmid2d$ 处均整。分母的完整轨是三个偶 Jacobi 常数，彼此差八次根及公共半权因子，各在上半平面无零点；在无穷 cusp 它们有可逆 Laurent 级数（首系数为单位或 $2$）。向量的变换群有限：有限 Heisenberg 群的共轭作用经模 $2d$ 因子化，中心化子仅标量；两个 Weil 生成矩阵的行列式均为单位根，所以标量核有限。于是每个 $\Theta_{d,r}/\vartheta_3$ 的有限轨多项式之系数在上半平面全纯，仅在 cusp 允许极点，且有 $p$-整 Laurent 展开。它们为 $j$ 的多项式，用 $j=q^{-1}+744+\cdots$ 逐项消去极点可知系数 $p$-整。代入固定整 $j$，得所有坐标比均 $p$-整；(5) 的代数系数在所选处均整（固定旧坏处有限除外）。所以 $b_Q$ 整，其归约正是固定 theta-null 向量与 (3) 两个直线及原旧向量的配对。对初等变换律的几何解释见 Candelori 的 Th. 4.2.1 和 §4.3 的原点求值。

Yang 1997 Th. 1.11 中每个新处分歧因子是 $c_q(0)=(1+q^{-1})^{-1}$。Th. 2.6、2.15 和 R290 §7 的类数一体积分给
$$
 \frac{L(\bar\psi_{17}\xi,1)}{\Omega_{17}}
 =
 C_*\,\sqrt Q\,
 \prod_{q\mid Q}\frac{1+q^{-1}}{\sum_a f_q(a)^2}\; b_Q^2 .
 \tag{6}
$$
若用 R290 的相反 CM type 则对所有有限变动角色同时取逆，给相同判据。这里的固定常数完整写成
$$
 C_*=\frac{\pi\sqrt{102\sqrt3}}{153\sqrt3(3+\sqrt3)(17-\sqrt{17})}
       \frac{\vartheta_3(\delta/3)^2}{\Omega_{17}} .
 \tag{7}
$$
第一分式正是 R290(35) 的 $C_{17}^{(0)}$。此式特别保留了原 $\pi$ 因子，不把单独的 $\vartheta_3^2/\Omega_{17}$ 误称为代数数。它为非零代数数：其余固定因子代数，而 $\pi\vartheta_3(\tau)^2$ 是固定代数 Legendre 曲线的周期乘固定非零代数因子（经典完全椭圆积分），该曲线与 $E$ 同源，共格周期比代数。因而除固定有限多个 $p$ 外 $C_*$ 是单位。$\sqrt Q$ 来自新无穷 Gaussian 平方范数相对于 R290 的 $Q^{-1/2}$ 因子。每个新处的 $q+1$ 赋值 $p-1$，(4) 扣掉 $p-2$，得到 (1)。R1185 已支付原双导子首项，给 (2)。

## 3. 与两个单导子探针相接时的限制

原 $(++,\rho)$ 的两个一元因子分别用 Hermitian 系数 $17Q,17$。两个秩一探针的混合周期用 $17q_1,17q_2$。这是旧 $17$ 仍分歧，且每个活动辅助素都翻局部符号的结果。对应二元正定极化分别正比 $\operatorname{diag}(Q,1)$ 和 $\operatorname{diag}(q_1,q_2)$。它们不整等价：在前者中长度 $q_i<Q$ 的两个向量都必须位于第二坐标，不能组成基。即使在超奇处把坐标环换为完整椭圆曲线自同态环，缩短论证仍成立，因非零自同态的次数是正整数。另对新处任一固定直线 $L\subset E[q]$，(3) 的真 Weil 向量也不会是一个仅沿 $L$ 不变的同源拉回向量。否则由 $T$ 不变，$T$ 所共轭的 Heisenberg 平移都会按标量作用；其中有两条横截直线，其交换子为非平凡 $q$ 次根，在特征 $p\ne q$ 中矛盾。这两点界定直接的乘法/同源移项；不妨碍存在更深的加权 theta 恒等式。

### 原文

- [Yang, *Theta liftings and Hecke L-functions*, J. reine angew. Math. 485 (1997), Th. 1.11, 2.6, 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).
- [Yang, *Eigenfunctions of the Weil representation of unitary group of one variable*, Trans. AMS 350 (1998), Th. 0.4](https://people.math.wisc.edu/~tonghaiyang/lattice.pdf).
- [Yang, *Nonvanishing of central Hecke L-values and rank of certain elliptic curves*, Compositio 117 (1999), Prop. 1.2, 1.5 and Appendix](https://people.math.wisc.edu/~tonghaiyang/rank.pdf).
- [Candelori, *The transformation laws of algebraic theta functions*, Th. 4.2.1, §4.3](https://arxiv.org/abs/1609.04486).


---

## 附录：任意 p 深的整格与所有阶的统一归约

以下附录的公式编号在附录内独立使用，且只在两处深度均为一时接本篇 (2) 的通常 Sha 结论。

### 任意 $p$-深的原惰处 Weil 格及一位归一

沿用本轮原 E17 双辅助素数一元 theta-null 的记号。放宽 $p\parallel q+1$ 为 $n=p^{k}\parallel q+1$, $k\ge1$。$q\ne p$ 是好惰素，$T=\mathbb F_{q^2}^1=H\times P$，$P=\langle\sigma\rangle$ 为 $p$ 部，$R$ 为充分大的未分歧 $p$-进整数环。在原 Hecke splitting 下，$q$ 维整 Weil 块 $V=R^{\mathbb F_q}$ 的特征零字符和是正则表示减平凡角色，点积完美，$T$ 每个算子都自伴。以下不给约分解强加任何格假设。

**定理。** 令 $W=e_H V,\ e_H=|H|^{-1}\sum_{h\in H}h$，
$$
 F(X)=\frac{X^n-1}{X-1},\qquad A=R[X]/F(X).
$$
令 $X$ 作用为 $W(\sigma)$（下文也记作 $\sigma$）。则
$$
 W\simeq A\text{ 为自由秩一格},\qquad
 (\overline W)^T=(\sigma-1)^{n-2}\overline W
 \tag{1}
$$
且后者是一条线。设 $\zeta$ 为阶 $p^s$ 的根，$1\le s\le k$，$R_s=R[\zeta]$。该本征格中任一本原实向量 $f_{q,\zeta}$ 满足
$$
 v_{\zeta-1}\left(\sum_{a\bmod q}f_{q,\zeta}(a)^2\right)
 =k\varphi(p^s)-1 .
 \tag{2}
$$
所有这些本征向量在共同剩余域中给同一个 (1)。原 Yang 中心值公式的净因子 $(1+q^{-1})/\sum f_{q,\zeta}^2$ 因而具有恰好一个 $\zeta-1$ 的赋值。

**证明。** 有限 Heisenberg 表示的 $q^2$ 个对称正规化平移 $D(x,y)$，$(x,y)\in\mathbb F_q^2$，是 $\operatorname{End}_R V$ 的基。具体用 $D(x,y)f(t)=\mathbf e_q(y(t+x/2))f(t+x)$；每个固定移位 $x$ 的 $q$ 个对角系数是一张有限 Fourier 矩阵，在 $p\ne q$ 处可逆。Weil 的定义给 $W(g)D(v)W(g)^{-1}=D(gv)$，splitting 的标量在共轭中消去。非分裂 $P\subseteq\mathbb F_{q^2}^\times$ 在非零向量上自由，故对剩余域 $k_R$ 有
$$
 \operatorname{End}_{k_R}(\overline V)
 \simeq k_R\ \oplus\ k_R[P]^{(q^2-1)/n}
 \tag{3}
$$
作为共轭 $P$-模。特别地，$P$-不变元素模群范数像的一阶 Tate 商（即 $\widehat H^0$）维一。

任取 $\overline V|_P$ 的 Jordan 直和分解。每个非自由直和项的恒等投影，在上述 Tate 商中都非零，且各自独立。事实上在自身分块上，若恒等算子是 $\sum_{h\in P}h u h^{-1}$，则自然满射 $k_R[P]\otimes_{k_R}M\to M$，$h\otimes m\mapsto hm$，有等变截面 $m\mapsto\sum_h h\otimes u(h^{-1}m)$，从而 $M$ 投射，在局部环 $k_R[P]$ 上即自由。固定分块的左右投影与群范数可交换，因此独立性亦成立。(3) 只容一个非自由直和项。另一方面，$W=e_H V$ 是整直和项，秩恰 $n-1$；其归约中的每个非零 Jordan 块长度都小于 $n$，无一个可自由。因此它必是单个长 $n-1$ 的块。其他 $H$ 分块在 $P$ 上均自由。

在特征零 $F(\sigma)=0$，故亦在 $W$ 上为零。取上述单 Jordan 块的一个循环向量之整提升，由 Nakayama 给出的 $A\to W$ 满。两边均为无挠且 $R$-秩 $n-1$，所以是同构，并给 (1)。

环 $A$ 在分式域上是可分的乘积代数，未要求本身正规。自伴完美点积在其上为 $\operatorname{Tr}(cxy)$。其 trace 对偶格为 $F'(X)^{-1}A$：由 Lagrange 插值，$\operatorname{Tr}\big(G(X)/F'(X)\big)$ 是 $G\bmod F$ 的最高次系数；以 $1,X,\ldots,X^{n-2}$ 作基的这个乘积系数形式有反对角线一、该侧其余项为零，故完美。于是 $c=u/F'(X)$，$u\in A^\times$。在 $A\otimes R_s$ 上，指定本征线的本原生成元为首一多项式 $F(X)/(X-\zeta)$，无须相邻的其他根全部落在 $R_s$。在选定特征零分量其值 $F'(\zeta)=n\zeta^{-1}/(\zeta-1)$，其余分量为零。因此其自身点积为 $u(\zeta)F'(\zeta)$。本原生成元的任一单位倍保持相同赋值，得到 (2)。本原实坐标的存在与 q 级核的对称幺正性同前。

**双辅助素数的实际后果。** 仍限 $q_1q_2\equiv1\bmod C$ 以沿用原旧 Schwartz，允许各自 $p^{k_i}\parallel q_i+1$。选活跃角色阶 $p^{s_i}$，令 $s=\max s_i,\ \lambda_s=\zeta_{p^s}-1$。在前稿实际 CM 点 $\tau=\sqrt{-3}/3$ 形成同一归一化 $b_Q(\xi)$。原 Yang 公式逐处给
$$
 v_{\lambda_s}(A_1(\xi))
 =p^{s-s_1}+p^{s-s_2}+2v_{\lambda_s}(b_Q(\xi)).
 \tag{4}
$$
对固定 $(p,q_1,q_2)$，所有非平凡本原的阶、斜率选择在各 $q_i$ 的归约都落在 (1)，因此 $\overline b_Q(\xi)$ 是否为零与这些选择全部无关。只要其中一份达到 (4) 的局部下界，同一对素数的两处阶 $p$ 角色就达到二位下界；当二处 $k_i=1$ 直接接 R1185 的 usual Sha 结论。更高 $k_i$ 的形式 (4) 不需要挪用 R1183 的局部 Selmer 比较。对任何给定阶仍需实际的 CM 求值非零；上式只去掉了找对具体角色的自由度。

局部原文沿用 [Yang 1998, Th. 0.4](https://people.math.wisc.edu/~tonghaiyang/lattice.pdf)、[Yang 1999, Prop. 1.2、1.5](https://people.math.wisc.edu/~tonghaiyang/rank.pdf)，中心值归一沿用 [Yang 1997, Th. 1.11、2.6](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf)。
