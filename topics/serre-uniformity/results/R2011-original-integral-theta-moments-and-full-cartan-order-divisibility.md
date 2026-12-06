# R2011：原素水平 theta 首矩、平方矩与完整旋转阶的整除

2026-12-07；Astra-serre-272e3495-20261206。

## 结论与原对象

在 R1999 的原非 CM 异常曲线上，设 $p>37$，原曲线在 $p$ 有好超奇异二次扭，满二挠域的群为 $S_3$，其二次域 $k$ 不等于原 Cartan 商域 $K$。对每个原旋转阶 $N>1$，$N\mid p+1$、$(N,6)=1$，同时使用该旋转商的全部角色，并对同一组三重积向量作**完整的素水平迹**。若实际部分迹 $F_c$ 都整，借 Emerton 的整乘法写成 $F_c=T_c\Theta(v,v)$，则对两个不同真二邻节点的原差 $w$ 有

$$
\left(\sum_{c=0}^{N-1}cT_c\right)w\equiv
\left(\sum_{c=0}^{N-1}c^2T_c\right)w\equiv0\pmod{\ell^{v_\ell(N)}}
\qquad(\ell\mid N).
$$

这要求完整 $\ell^{v_\ell(N)}$ 整除，超出逐角色的 $(1-\zeta_N)$ 同余。共同低 theta 乘积的迹在特征零严格为零；因此真实首矩、奇矩、平方矩的迹都支撑在相应原中央 $L$ 值的非零部分。它们在取迹前的两个独立系数和平方矩的非零局部 Fourier 变换也可直接证明。本文没有断言取迹后的矩必不被上述幂整除。

若原整 Hecke 块 $e$ 中各 $K_g$ 的圆分交域共同固定子群为 $\Gamma$，则对每个 $1\le k\le\#(\Gamma\bmod\ell)$，同样有 $e(\sum c^kT_c)w\equiv0\pmod{\ell^{v_\ell(N)}}$。特别 $N=\ell$ 且所有这些交域都是 $\mathbf Q$ 时，原条件逐个迫 $eT_cw\equiv0\pmod\ell$；在有原非平凡点分量的每个 $g$ 上甚至有 $T_c(g)=0$ 的特征零等式。第三部分包含该结论的有理点格与 Vandermonde 证明，来源提交 3043db29c180a0a2074fc441cebf21f3d0c56863。

第一部分还说明 R1999 同一整理想与完整 $U_p$ 作用如何直接由超奇异 Brandt 模计算；其中已建立的真六邻二色支可以单独使用该部分。第二部分的满 $N$ 断言按其明示假设只用两个不同真二邻节点，不把二色六邻的替代构造自动混入该断言。

## 第一部分：整乘法、真实测试与两项矩


取前稿的非 CM 原异常曲线、素水平 $p>37$、满 $S_3$ 二挠域 $H_2$、其二次域 $k\ne K$，以及原本原 $\chi$ 的阶 $n=\ell^a,\ \ell\ge5,\ n\mid p+1$。本稿的导数公式要求原曲线在 $p$ 有好超奇异二扭。包括一般非堆栈原剩余点、$\bar J=1728$ 的好二扭支及前稿真 $D_8$ 二色的 $\bar J=0$ 支。令 $B$ 为原二线标准，若走二色六邻则用 $B'=B\eta$，其余 $B'=B$。后者的 $\eta$ 在本 $p$ 未歧；把它放入下面第一条 spin 的诱导特征即可。令 $w$ 为原差类的真正几何超奇异除子，含实际重数。前稿已付同一 $\chi$ 的正号中央零点逆否与整 Hecke 理想。此处把独立的权一输入直接与 $w$ 作整乘法，并处理 $p$ 的一个真测试向量在退化 $\chi=1$ 时的强消失。

## 1. 完整素水平 Hecke 环及整乘法

设 $X$ 为超奇异点的自由模，$M_2$ 为权二 $\Gamma_0(p)$ 模形式，采用 Emerton 在 (0.2) 的 Brandt theta 配对。$T$ 暂表示作用在全 $M_2$ 的整 Hecke 环，包括 $U_p$。Emerton Theorem 0.5 及其 pp.5–6 明确给出下式；$X[1/6]$、$M_2[1/6]$ 均为 $T[1/6]$ 上的可逆模：

$$

 X[1/6]\otimes_{T[1/6]}X[1/6]\ \xrightarrow{\quad\Theta\quad}\
 M_2[1/6].

$$

它来自 ${\rm Hom}(E_i,E_j)$ 的四元范数 theta 级数，含该文规定的 $1/2$ 规范。以下基变到含全部特征值及 $\zeta_n=\chi(\sigma)$ 的有限 $\ell$-进域的整数环 $O$。由于 $\ell\ge5$ 且 $\ell\mid p+1$，Mazur II 9.7 的数 ${\rm num}((p-1)/12)$ 在 $O$ 是单位。因此全 Eisenstein 特征同所有尖点分量在 $T\otimes O$ 中整分开。取全部 cuspidal 极大理想的分量即可得尖 Hecke 环 $T^0$、尖超奇异模 $X^0$ 和 $S_2(O)$ 的同一同构。没有在 $\ell\ge5$ 的这些素水平尖分量上额外排除极大理想。$T^0$ 为半局部环，故可逆模 $X^0$ 自由秩一。**每个**生成元 $v$ 给出生成元 $v\otimes v$，并由同构给出 $S_2(O)$ 的 $T^0$-生成元 $\Theta(v,v)$；这是模张量的断言，不涉及数值内积 $\langle v,v\rangle$ 是否单位。

原整理想对 $U_p$ 亦有效。原 $p$ 处连通核分支上源坐标是 $j$，对偶端目标是 $j^p$。对 $W_p$ 变换的原循环类用同一节点测试，简单零极 $S$ 置换到 $S^{1/p}=S^p$ 并出现重数 $p$（每个节点在 $\mathbf F_{p^2}$）。局部单位角色的阶 $n\mid p+1$，所以 $p\equiv-1\bmod n$，$W_p$ 在此给负 Frobenius。尖新部 $U_p=-W_p$，与 Brandt 模上的正 Frobenius 一致。所取原差除子次数零，Eisenstein 分量消失。由此，[Mazur 整理想](../notes/2026-12-06-eisenstein-torsion-exclusion-and-the-exact-original-hecke-packet.md)的证明完整适用于 $T^0$。

任何整尖形式 $h$ 可唯一写为 $h=t_h\Theta(v,v)$，$t_h\in T^0$。若其特征零支撑的每个 $g$ 都有 $L(g\otimes V'_\chi,1)\ne0$，则由该整理想

$$

                         t_h\,w=0\pmod{1-\zeta_n}.                 \tag{1}

$$

更换生成元 $v'=b v,\ b\in(T^0)^\times$ 仅使 $t_h$ 乘 $b^{-2}$。等价地，可检查整尖形式 $\Theta(t_hw,v)$ 的 Fourier 系数。任一前 $\lfloor (p+1)/6\rfloor$ 个系数不被 $1-\zeta_n$ 整除即排除原数据；反过来此界足用，因为层 $p$ 权二 Sturm 界对该 DVR 的任意有限幂模数可逐次应用。此处可直接通过 Brandt 矩阵、$\Theta(v,v)$ 以及给定 $h$ 的 Fourier 展开求解 $t_h$，无需 Petersson 周期。对任何已知这类 $h$ 的整 Hecke 张成空间 $\mathscr H$（也可先在特征零取 Hecke 张成再于 $S_2(O)$ 饱和），约化到剩余域 $\kappa$ 后有

$$

 \dim_\kappa\overline{\mathscr H}+
 \dim_\kappa\big((T^0\otimes\kappa)\,\bar w\big)\le\dim S_2(\Gamma_0(p)).

$$

在生成元下右侧有限代数乘以代表 $\bar w$ 的元素，其核维数为总维数减像维数，(1) 把左侧第一空间放入该核。

## 2. 与同一原 $\chi$ 相容的权一诱导族

写 $\varepsilon=\chi_K,\delta=\chi_k$。先固定前稿中的第二条有限奇 spin $\rho_2$（在 $p$ 未歧），其 $SO_3$ 像为 $\delta\oplus\varepsilon B$。限制到 $G_K$ 后它与 $B|_{G_K}$ 的射影表示相同，因为 ${\rm Ad}^0 B=\delta\oplus B$。故在固定同构下有 $\rho_2|_{G_K}\simeq B|_{G_K}\otimes\alpha$，$\alpha$ 是唯一的有限标量角色。令 $\xi=\alpha^{-1}$（二色支乘 $\eta|_{G_K}$）。它在 $p$ 未歧。投影公式严格给

$$

 \rho_{1,\chi}={\rm Ind}_K^{\mathbf Q}(\xi\chi),\qquad
 \rho_{1,\chi}\otimes\rho_2=({\rm Ind}_K^{\mathbf Q}\chi)\otimes B' .

$$

把 $\chi=1$ 也代入。 $\xi\ne\xi^c$：否则 ${\rm Ind}_K\xi$ 为两个一维角色的和，比较两份 $B',\varepsilon B'$ 会使 $\rho_2$ 射影等价于 $B$，而 $\delta\oplus\varepsilon B\ne\delta\oplus B$（$k\ne K$）。故低、高两者均为奇的二面体 cuspidal theta 级数 $h_{1,0},h_{1,\chi}$，而 $h_2$ 固定。所有非 $p$ 导子相同，因为原 $\chi$ 只可能在 $p$ 分歧；原 $p$ 惰于 $K$，精确惯性阶为 $n>2$，高 $\rho_{1,\chi}$ 在 $p$ 是导子指数二的无分歧二次扩张所诱导 tame supercuspidal，低表示在 $p$ 未歧。中央字符的乘积总为一，高低卷积取真正的同一个系数嵌入。

两个低权一新形式都有 $a_p=0$。第一条由 $p$ 惰于其诱导域立即得到。对第二条，原好超奇异二扭在 $\mathbf F_p$ 的迹为零，故模二 Frobenius 仅能恒等或是换位；二扭不改二挠。两种情形分别给 $\delta({\rm Fr}_p)-{\rm tr}B({\rm Fr}_p)=1-2=-1$ 或 $-1-0=-1$。这正是 $W_2=\delta\oplus\varepsilon B$ 在 $p$ 的迹，意味着原二次维提升的两个 Frobenius 特征值相反。此处没有假设原 $p$ 在二挠二次域裂或惰。

## 3. 真 $p$ 测试与低迹恒零

在 $p$ 处固定 $g_p={\rm St}\otimes\mu$ 的有向边 $01$ 新向量，$\mu$ 未歧。对高三重积，局部导子依次为 $(0,1,2)$，即 $(h_2,g,h_{1,\chi})$，局部符号为正。三类型分别为球形、极小 Steinberg、极小 tame supercuspidal，最小的总导子正是三项之和。Dimitrov–Nyssen Theorem 5(a) 的第一个选择取 $h_2$ 的 $\gamma^2$-平移，$g,h_{1,\chi}$ 保新向量；$\gamma=\mathrm{diag}(\varpi_p^{-1},1)$ 在该标准路径上从0走到1。对应的古典平移为 $h_2(p^2 z)$，相差的惟一规范为 $p$ 的幂，在 $O$ 为单位。其它地方可保持原向量，或对两个局部因子择素于 $p$ 的有限平移。若其余坏素没有给真非零 test，所得全局迹仍可为零。

令 $v_{10,i},v_{2,i}$ 表示两个低球形向量沿同一路径走 $i$ 步。对低表示的任一三线性不变泛函置 $A_{ij}=\mathcal L(g_{01},v_{10,i},v_{2,j})$。同顶点稳定子上平均将 $g_{01}$ 投到零，故所有 $A_{ii}=0$。在顶点1，$h_2$ 的球形邻接特征值为 $\sqrt p\,a_p(h_2)=0$。其一个母邻点是0、另外 $p$ 个子邻点在边 $01$ 的稳定群下传递，且固定 $v_{10,0},g_{01}$。在同一行列式规范下这些前行值相同；母项可带未歧中央角色的单位，与 $A_{00}=0$ 相乘。于是 $p A_{02}=0$。低 $p$-depletion

$$

 h_{1,0}^{[p]}=h_{1,0}-a_p(h_{1,0})h_{1,0}(pz)
                 +\det\rho_{1,0}({\rm Fr}_p)h_{1,0}(p^2z)

$$

只有第0和第2两端。因此其与 $h_2(p^2z)$ 的低三线性值为 $A_{02}+c A_{22}=0$。局部重数一或直接局部平均说明这一消失对所有 $g$ 及所有素于 $p$ 的平移有效。层一无权二尖形式，故低乘积的完整迹到 $\Gamma_0(p)$ 在特征零已严格为零。另一个常见但无作用的选择是完全不平移高 $h_{1,\chi},h_2$：$h_2$ 在 $p$ 球形，$h_{1,\chi}$ 的旧层 $K_0(p)$ 投影为零，该乘积到层 $p$ 的迹同样为零。

## 4. 真首矩及其整性

写 $\Delta_\chi=(h_{1,\chi}-h_{1,0}^{[p]})/(\zeta_n-1)$，在共同 $p^2$ 层上看这两个级数。对 $K$ 中与 $p$ 和 $\xi$ 导子互素的整理想写 $\chi(\mathfrak a)=\zeta_n^{c(\mathfrak a)}$。其余理想依精确诱导 Euler 因子排除。由于 $p$ 惰，删去 Fourier 指数被 $p$ 整除等价于删去 $p\mid\mathfrak a$。所以这个真差商的 Fourier 系数模 $\zeta_n-1$ 是

$$

     [q^m]\Delta_\chi\equiv
       \sum_{{\rm N}\mathfrak a=m}\xi(\mathfrak a)c(\mathfrak a)
       \pmod{\zeta_n-1}.                                       \tag{2}

$$

取整数代表不影响结果。这个原首矩在共同层本身必为非零模 $\ell$ 形式。事实上比较 $\rho_{1,0}$ 的两条 adjoint 平面角色，或在 $G_K$ 上比较 $W_1=\varepsilon\oplus\delta({\bf1}\oplus\varepsilon)$，得 $\xi/\xi^c=\delta|_{G_K}$。平衡二色支乘有理二次角色亦不改此比。$Kk/K$ 的次数二与 $H_\chi/K$ 的次数 $n$ 互素，故 Chebotarev 给一个好素 $u$ 裂于 $K$、惰于 $k$，且在 $u=\mathfrak u\bar{\mathfrak u}$ 有 $c(\mathfrak u)\not\equiv0\bmod\ell$。其层外第 $u$ 系数模剩余极大理想正是 $2\xi(\mathfrak u)c(\mathfrak u)\ne0$。因此与归一化 $h_2(p^2z)$ 相乘也在共同层非零。取迹和执行 (1) 的节点乘法仍是额外两步。允许乘固定的素于 $p$ 的平移并将低高两项用同一平移。由第3节，精确等式

$$

 h^{(1)}=\operatorname{Tr}\big(\Delta_\chi(z)\,h_2(p^2z)\big)
 =\frac{\operatorname{Tr}(h_{1,\chi}(z)\,h_2(p^2z))}{\zeta_n-1}

$$

在特征零成立。完整迹按有限指数**求和**，不除该指数。由 Harris–Kudla，$h^{(1)}$ 的每个特征零非零分量均具有非零的原中央值。

若公共层 $N$ 与所有额外平移的指标均素于 $\ell$，取素于 $\ell$ 的细层，扩系数含相应根单位。在固定 Weil pairing 的连通分量用 Katz 定理1.6.1、推论1.6.2将 (2) 的整除提升到整截面；若用全部行列式分量，每分量的标准尖须同时检验，来自同一 $\Gamma_1$ 形式的分量由 diamond、根单位自同构给出，用同一自同构搬运分子分母，与原理想 $(\zeta_n-1)$ 只差单位。亦可先在几何连通的 $X_1(N)$ 做整除，再拉回细层。所有上述模映射和素于 $\ell$ 平移保持整截面，未归一化迹亦然。原始若 $\ell\mid N$，本节不凭一个尖的级数断言所有坏层整性；可直接对最终层 $p$ 的特征零迹 $h^{(1)}$ 验证整性及其约化，也可以在每个实际竖分量/相关尖另证整性。层 $p$ 自身始终与 $\ell$ 互素。

把这个 $h^{(1)}$ 代入 (1)。一旦由其真实 theta 离散对数矩和 Brandt 节点得出任何一项违反整除，即可排除相应原数据；先前低乘积中央因子即使被负根号强制为零，亦不改变第3节的精确消失和此高层判据。这里尚未证明全迹及其与每一原节点的乘积普遍非零。多个有限处测试可再作公分母清理和整饱和，须保同一高三重积的谱支撑。

- Emerton, *Supersingular elliptic curves, theta series and weight two modular forms*, (0.2), Thm 0.5, pp.5–6：[作者全文](https://math.uchicago.edu/~emerton/pdffiles/two.pdf#page=6)。
- Dimitrov–Nyssen, *Test vectors for trilinear forms when at least one representation is not supercuspidal*, Thm 5(a)：[全文](https://arxiv.org/pdf/1005.0724#page=10)。
- Katz, *p-adic properties of modular schemes and modular forms*, Thm 1.6.1、Cor. 1.6.2；Harris–Kudla, *On a conjecture of Jacquet*, (0.1)：[全文](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)。


## 5. 同一 Artin 表示的奇、偶两项

$\chi^{-1}=\chi^c$，所以 $V_\chi=V_{\chi^{-1}}$ 为同一个表示。可选同一第二条 spin，第一条依次用 $\xi\chi,\xi\chi^{-1}$。因此在原中心值支撑上容许同时取奇、偶两个独立的整除。令 $z=\zeta_n$，在共同层定义

$$

 D_1=\frac{h_{1,\chi}-h_{1,\chi^{-1}}}{z-z^{-1}},\qquad
 D_2=\frac{h_{1,\chi}+h_{1,\chi^{-1}}-2h_{1,0}^{[p]}}{z+z^{-1}-2}.

$$

两分母的主理想分别是 $(z-1)$、$(z-1)^2$。逐个与 $p$ 互素的原理想 $\mathfrak a$ 求 Fourier 系数，若 $\chi(\mathfrak a)=z^c$，相应 Laurent 多项式为 $(z^c-z^{-c})/(z-z^{-1})$ 和 $(z^c+z^{-c}-2)/(z+z^{-1}-2)$，各自整；在剩余域的值为 $c,c^2$。因此 $D_1,D_2$ 的级数皆有整系数。对与全部导子互素的指标 $m$，将 $\mathfrak a$ 与 $\bar{\mathfrak a}$ 配对，利用 $\xi^c/\xi=\delta|_{G_K}$。第一项在 $\delta(m)=+1$ 消失，第二项在 $\delta(m)=-1$ 消失。分别选裂于 $K$、在 $k$ 惰/裂且 $c\ne0\bmod\ell$ 的素数，两个非零系数分别为 $2\xi(\mathfrak a)c$ 与 $2\xi(\mathfrak a)c^2$。故它们在共同层的两个级数线性无关。乘非零 $h_2(p^2z)$ 仍线性无关；与第4节相同的整模型条件适用。按第3节取迹时低补偿项在特征零为零，两个迹皆仅支撑于同一 $V_\chi$ 的非零谱。迹后独立性另需证明。

还有一个无整分母的 $p$ 局部计算能区别这两阶的可见性。设 $c(x)\in\mathbf F_\ell$ 是原 tame $\chi$ 在 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 的约化离散对数，要求它非零（本处原 $p$ 惯性在旋转商指数至多3，$\ell\ge5$）。取有限剩余域扩张包含 $p(p-1)$ 次单位根。在每个由 $({\rm Tr}\,x,{\rm N}\,x)$ 指定的纤维上 $c(x)$ 的和为零，因为非实元素与 $x^p$ 成对，$c(x^p)=-c(x)$，而 $\mathbf F_p^\times$ 上为零。平方和则在任一 $c(x)\ne0$ 的纤维为 $2c(x)^2\ne0$。对 $\mathbf F_p\times\mathbf F_p^\times$ 作 Fourier 变换的阶 $p(p-1)$ 素于 $\ell$，所以存在非零的

$$

     \sum_{x\in\mathbf F_{p^2}^\times}
      c(x)^2\,\mu({\rm N}x)\,\psi(a\,{\rm Tr}x).

$$

当 $a=0$ 时，每个给定范数的核陪集上 $c$ 取遍 $\mathbf F_\ell$ 相同次数（范数一群在 projective torus 余指数二），$\sum_{i\bmod\ell} i^2=0$。当 $\mu=1$ 时，迹零的非零元素属于同一个二阶 projective 类，$c=0$；固定任一非零迹，其全部元素各取正好一个来自除迹零以外所有 projective 类的代表，同样平方和为零。因此非零结果确有 $a\ne0,\mu\ne1$；以 $x\mapsto a^{-1}x$ 可固定 $a=1$，仅乘非零 $\mu(a^{-2})$。一次平方差在这些真实局部 Gauss 和上可见，线性差在同一局部对称测试上完全消失。此处只用可逆的加法与乘法 Fourier 变换，未从局部 Gauss 和推出全球否定。


## 第二部分：在同一范数零点格上同时使用全部角色


2026-12-06。设原有理非 CM 异常曲线在 $p>37$ 有好超奇异二次扭，$K$ 是模 $p$ 的真非裂 Cartan 商域，$H_2=\mathbf Q(E[2])$ 的群为 $S_3$，其二次域 $k\ne K$。按 R1999 取两个不同的真实二邻节点，$w=[S_i]-[S_j]$。取 $N>1$，$N\mid p+1$、$(N,6)=1$，允许为素幂或混阶。以同一个原射影 Cartan 旋转的 $N$ 阶商 $C=\langle\sigma\rangle$ 标号。对任意 $\ell\mid N$，取足够大的有限 $\ell$ 进系数域的整数环 $O$。

对下述同一组三重积测试，先形成每个环类部分的**真实素水平迹**，得到整算子 $T_c\in\mathbb T^0\otimes O$，$0\le c<N$。令 $\mathscr B$ 为自由几何超奇点格，Hecke 作用取具有真实重数的同源除子。原点强制
$$
 \left(\sum_{c=0}^{N-1}cT_c\right)w\in N(\mathscr B\otimes O),\qquad
 \left(\sum_{c=0}^{N-1}c^2 T_c\right)w\in N(\mathscr B\otimes O).
 \tag{1}
$$
这里 $NO=\ell^{v_\ell(N)}O$。对于 $N=\ell^a$，两个整数矩都被完整的 $\ell^a$ 整除。R1999 单独固定一个角色的同余位于 $(1-\zeta_{\ell^a})$；(1) 在全部原角色的同一个范数零点格上工作。

## 1. 取迹以后的一整个有限 Fourier 族

置 $B=\mathrm{Std}(E[2])$。固定原来在 $p$ 未歧的第二条奇 spin $\rho_2$ 及权一新形式 $h_2$。取 $K$ 上的固定有限角色 $\xi$，由 $\rho_2|_{G_K}=B|_{G_K}\otimes\xi^{-1}$ 和投影公式得
$$
 (\mathrm{Ind}_K^{\mathbf Q}\xi\chi)\otimes\rho_2
       \simeq(\mathrm{Ind}_K^{\mathbf Q}\chi)\otimes B
$$
对每个原 $\chi\in\widehat C$ 同时成立。$\xi$ 在 $p$ 未歧。原 $\lambda_N$ 在 $p$ 外未歧（潜好射影惯性的素因子仅为二、三，潜乘射影惯性平凡），在 $p$ 惯性上满。因此每个非平凡 $\chi$ 都给 $p$ 处导子指数二的 tame dihedral supercuspidal 型；其余坏素的导子次数不随 $\chi$ 改变。

对与 $p$ 及 $\xi$ 的导子互素的整理想 $\mathfrak a$，写 $\lambda_N(\mathrm{Fr}_{\mathfrak a})=\sigma^{c(\mathfrak a)}$。用 $c(\mathfrak a)=c$ 的原权 $\xi(\mathfrak a)$ 求部分 theta 级数 $h_c$。在同一算术 Frobenius 约定下，
$$
 \sum_c\chi(\sigma)^c h_c =
 \begin{cases}
 h_{1,\chi},&\chi\ne1,\\
 h_{1,0}^{[p]},&\chi=1 .
 \end{cases}
$$
每个 $h_c$ 也可以在特征零用有限 Fourier 逆变换定义为共同层的形式。固定同一批素于 $p$ 的平移或其有限线性组合；在 $p$ 用原 $g$ 边新向量与 $h_2(p^2z)$。对每个 $c$ 将相应的 $h_ch_2(p^2z)$ 求和取迹到 $S_2(\Gamma_0(p))$，记为 $F_c$。所有平移、行列式陪集及归一常数对 $c$ 相同；取迹不除覆盖次数。选 Emerton 尖超奇异模的整生成元 $v$，由可逆模同构唯一写
$$
 F_c=T_c\Theta(v,v),\qquad P(X)=\sum_{c=0}^{N-1}T_cX^c .
$$
换 $v$ 仅使所有系数共同乘一个整单位。

本定理要求实际各 $F_c$ 均整。可以直接在好水平 $p$ 验证，或在共同高层以 Katz 的 $q$ 展开原理验证各竖分量的整性，再用有限求和迹。公共层与平移指标素于 $\ell$ 时，可在几何连通 $X_1$ 层从原部分 theta 的整理想和验证，再拉至各细标记分量；钻石作用与根单位的系数自同构保持相应整性。公共层或平移指标有 $\ell$ 因子时，单一高层尖的整展开不足，须对最终迹或有关各分量验证，也可对所有 $c$ 同时乘一个清分母的常数后使用 (1)。

低迹给**特征零等式** $P(1)=0$。两条低球形权一表示的 $a_p$ 都零；低 $p$-depletion 的第零、第二平移与 $h_2$ 的第二平移对 Steinberg 边的配对是 $A_{02}+c'A_{22}=0$。这对同时选择的素于 $p$ 平移均成立。对于 $\chi\ne1$，$P(\chi(\sigma))$ 的非零 Hecke 分量 $g$ 必满足 $L(g\otimes\mathrm{Ind}\,\chi\otimes B,1)\ne0$，因为采用真实三重积迹和 Harris–Kudla 公式。这里只用这一方向。[低迹、原 spin 与 Emerton 整同构](../notes/2026-12-06-the-original-theta-first-moment-and-integral-supersingular-multiplication.md)；[Harris–Kudla](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)

## 2. 整群环作用在同一个范数零代表上

置 $F=KH_2,\ H=F H_N$，其中 $H_N/K$ 是 $\lambda_N$ 的核域。$(N,6)=1$ 且 $k\ne K$ 给 $\mathrm{Gal}(H/\mathbf Q)=D_{2N}\times S_3$：两因子群唯一可能的非平凡共同商为二次商，已由 $k\ne K$ 排除。写 $A=J_0(p)$。在 $F$ 上由 $(\lambda_N,(j-J_i)/(j-J_j))$ 得真实类 $\gamma\in H^1(C,A(H))$。对任意 $\ell\mid N$，Mazur 的素水平 Eisenstein 指数与 $\ell$ 互素；若 $A(H)[\ell]\ne0$，其非 Eisenstein 二维不可约分量的行列式须使像阶 $\ell-1>2$ 的圆分特征通过上述直积群的指数二交换化，矛盾。于是
$$
 H^1(C,A(H))_\ell \simeq H^1(C,A(H)/\mathrm{tors})_\ell .
$$
取 $M=(A(H)/\mathrm{tors})\otimes O$。循环上同调给 $\ker(1+\sigma+\cdots+\sigma^{N-1})/(\sigma-1)M$，取 $\gamma$ 的代表 $x$。可用整 $S_3$ 标准幂等元选择 $x$，因为六是单位，原三项差类来自纯标准子模。特征零中 $x$ 的平凡 $C$ 分量为零。

若 $\chi\ne1$，$x_\chi$ 是同一自由点格的真 $\chi$ 分量。在每个 $g$ 及相应系数嵌入上，若此分量非零，R1999 的 BSV 严格局部 Selmer 加代数子群定理给出同一 $g,\chi$ 的中央值为零。R1999 的解析论证对任一阶素于六的非平凡 $\chi$ 都适用：$p$ 惯性不变量为空，$D_\chi$ 不可约，其切出域与 $H_2$ 线性不交，固定第二 spin 在 $p$ 未歧，三水平公因数一；辅助普通位的 Chebotarev 和对数论证不要求角色为素幂阶。因此
$$
 P(\chi(\sigma))x_\chi=0
$$
在所有非平凡分量同时成立。这个论证允许 $x_\chi=0$，尤其未断言混阶角色都有真非挠点。若以 $\chi^{-1}$ 标记原循环作用，因 $\mathrm{Ind}\,\chi^{-1}\simeq\mathrm{Ind}\,\chi$，同一等式仍成立。[R1999 的原循环类、同一点格与中央零逆否](../results/R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md)

在 Laurent 多项式环 $(\mathbb T^0\otimes O)[X,X^{-1}]$ 中取
$$
 Q_1(X)=P(X)/(X-1),\qquad
 Q_2(X)=\{P(X)+P(X^{-1})\}/(X-1)^2 .
$$
两商均整，因为 $P(1)=0$ 且第二个分子的首导在一处相消。两个相反原角色对应同一 Artin 表示，故 $Q_2$ 分子的两份也在每个 $\chi\ne1$ 分量杀 $x_\chi$。在特征零的每一非平凡分量除以非零标量 $(\chi(\sigma)-1)^i$，加上平凡分量为零，得到 $Q_i(\sigma)x=0$。$M$ 无扭，故这是整等式。上同调中 $\sigma$ 作用为一，从而 $Q_i(1)\gamma=0$ 于 $\ell$ 初上同调。

在同一 $p$ 位对连通核分支作 R1999 的 Tate 对偶插值。$\lambda_N$ 的 $\ell$ 初剩余单位角色具有完整阶 $\ell^{v_\ell(N)}$：原惯性余指数仅含二、三，且 $F/K$ 次数也仅含二、三。每个真实超奇异标记处可独立指定剩余非零值。因此 $T\gamma=0$ 蕴含 $Tw\in\ell^{v_\ell(N)}(\mathscr B\otimes O)$；对完整的素水平 $U_p$ 亦成立，由 $U_p=-W_p$ 和同一节点上的 Frobenius 作用得到。最后
$$
 Q_1(1)=P'(1)=\sum_c cT_c,\qquad Q_2(1)=\sum_c c^2T_c.
$$
后一式可逐项看 $X^c+X^{-c}-2$ 的二阶首系数。代回即得 (1)。

若把指数 $c$ 换为 $c+Nk$，两式的差均为 $NO$ 倍。一般将 $P$ 换为 $P+(X^N-1)A$ 亦然，第一导在一处添 $NA(1)$，对称二阶项的变化为 $N^2A(1)+2NA'(1)$。因此 (1) 仅依赖有限群上的原系数。

这些是真迹以后的必要整除，允许用完整 Brandt 格或素水平 Sturm 范围检验。普通 Fourier 正交需先有相应特征零坐标的零值才能恢复零的类函数；逐角色的剩余整理想自身不给这一条件。本稿未证明两个矩中必有违反 (1) 的系数。



## 第三部分：系数域交、全部可分离矩与逐类真迹


2026-12-06。沿用[满幂真迹矩](../notes/2026-12-06-full-cartan-order-divisibility-of-the-two-traced-hecke-moments.md)的实际曲线、$C_N=\langle\sigma\rangle$、原二邻差 $w$、共同整测试 $T_c$ 及 $P(X)=\sum_{0\le c<N}T_cX^c$。这里 $(N,6)=1$、$N\mid p+1$，每个 $T_c$ 已在素水平完整取迹并按 Emerton 同构移入整 Hecke 环，要求与前稿相同的所有整性。固定 $\ell\mid N$ 与其系数环 $O$；令 $e$ 为尖 Hecke 环在 $O$ 上的一个整局部块或若干块之和，也可取 $1$。每个复新形式 $g$ 取固定系数嵌入，对应的 Hecke 特征在 $e$ 上非零时记 $g\mid e$；$K_g=\mathbf Q(a_m(g):m\ge1)$ 取该嵌入。令
$
 \Gamma=\bigcap_{g\mid e}
 \mathrm{Gal}\bigl(\mathbf Q(\zeta_N)/(K_g\cap\mathbf Q(\zeta_N))\bigr)
 \ \subseteq(\mathbf Z/N)^\times,\qquad h_\ell=\#(\Gamma\bmod\ell).
$
则对每个 $1\le k\le h_\ell$，有完整满幂
$
 e\left(\sum_{c=0}^{N-1} c^kT_c\right)w
       \in N(\mathscr B\otimes O). \tag{1}
$
所有 $K_g$ 全实，复共轭属于 $\Gamma$，所以总含前稿的一、二矩。当 $N=\ell$ 为素数且 $K_g\cap\mathbf Q(\zeta_\ell)=\mathbf Q$ 对每个 $g\mid e$ 成立时，更直接有
$
                  e T_c w\in\ell(\mathscr B\otimes O)
                 \quad\text{对每一个 }c\in\mathbf Z/\ell . \tag{2}
$
从而此块只需有一个原环类的**素水平真迹算子**对 $w$ 作用非零模 $\ell$ 即可否定原点。其选择不再要求先找到一个特定旋转角色。本稿没有断言该单位已经存在。

## 1. 用有理代数点格搬运同一个新形式

前稿由原 $\lambda_N$ 及两个真实邻点给 $F=KH_2,\ H=F H_N$ 上的循环上同调类 $\gamma$。先取其在 $H^1(C_N,A(H)/\mathrm{tors})$ 的像，再取**有理点格** $A(H)/\mathrm{tors}$ 内的范数零代表。以 $\mathbf Z[1/6]$ 上的 $S_3$ 标准幂等元投影得到 $x$；没有先选只能在一个 $\ell$ 进嵌入定义的非有理向量。用该 $x$ 计算 $\ell$ 进原类是正确的，因前稿已证 $A(H)[\ell]=0$。素水平 Hecke、$C_N$、$S_3$ 均在这个有理格上作用。必要时把 $e$ 的系数放在原系数 DVR 的有限扩张中；下文只在特征零完成分解后使用 $e$。

若 $x_{g,\chi}\ne0$，则对每个 $a\in\Gamma$ 也有 $x_{g,\chi^a}\ne0$。的确，$\mathbf Q(\zeta_N)/\mathbf Q$ 为 Galois 扩张；限制 $\mathrm{Gal}(\overline{\mathbf Q}/K_g)$ 到它的固定域恰为 $K_g\cap\mathbf Q(\zeta_N)$，故能选一个固定 $K_g$、在单位根上作用为 $a$ 的自同构。这个自同构作用于有理点格张量的**系数**，固定 $x$、$g$ 的全体 Hecke 特征值及标准表示的有理结构，送 $\chi$ 分量到 $\chi^a$。可对不同 $g$ 分别选自同构。无需把一个 $\ell$ 进局部块先当作绝对 Galois 稳定的有理块。

当 $\chi\ne1$ 时，上述实际非挠分量给 $L(g\otimes\mathrm{Ind}\,\chi^a\otimes B,1)=0$，由前稿/R1999 在好超奇异二扭支的解析逆否；这一步没有要求任何 $\chi$ 一定出现。另一方面，$P(\chi^a(\sigma))$ 的非零 $g$ 分量必须给同一中央值非零。因此固定块上每个 $a\in\Gamma$ 都有
$
       eP(\sigma^a)x=0. \tag{3}
$
这是在一个固定 $g$ 的不同原旋转之间搬运实际 MW 支撑。未对共同高层、未取迹的部分 theta 作此推断。

## 2. Vandermonde 分离

取 $k\le h_\ell$，从 $\Gamma$ 中取 $k$ 个模 $\ell$ 两两不同的单位 $a_1,\dots,a_k$，取正整数代表。矩阵 $(a_i^j)_{1\le j,i\le k}$ 的行列式是诸 $a_i$ 与 Vandermonde 差的乘积，属 $\mathbf Z_{(\ell)}^\times$。故可选 $d_i\in\mathbf Z_{(\ell)}$，使 $\sum_i d_i a_i^j=0$ 对 $1\le j<k$ 成立，而 $\sum_i d_i a_i^k=k!$。这里 $k\le\ell-1$。置
$
 D_k(X)=\sum_i d_iP(X^{a_i}).
$
$P(1)=0$ 给 $D_k(1)=0$。在一处的第 $j$ 导数使用下降阶乘 $(a_ic)_j$，这是 $a_i$ 的无常数项次数 $j$ 多项式（$j>0$）。所以 $D_k$ 被 $(X-1)^k$ 整除，且
$
 \left.\frac{D_k(X)}{(X-1)^k}\right|_{X=1}
       =\sum_{c=0}^{N-1} c^kT_c .
$
对每个非平凡 $\chi$，(3) 的逐分量证明允许在特征零除以 $(\chi(\sigma)-1)^k$。平凡分量本来就是零，故整个 $e(D_k/(X-1)^k)(\sigma)x$ 在自由点格里为零。循环上同调中 $\sigma=1$，再用同一原 $p$ 位满阶 $\ell^{v_\ell(N)}$ 的节点插值即给 (1)。$c$ 如换作 $c+Nm$，其 $k$ 次幂之差为 $N$ 倍。

## 3. 逐类及一族系数域自动分离的原素数

当 $N=\ell$ 素且该块全部系数域交均为 $\mathbf Q$，$\Gamma=(\mathbf Z/\ell)^\times$。可用 (1) 的 $1\le k\le\ell-1$ 加上 $P(1)=0$，对全部 $\ell$ 个剩余类的 Vandermonde 矩阵求逆得到 (2)。还有特征零的解释：若某个 $g\mid e$ 有任意一个 $x_{g,\chi}\ne0$，则在该 $g$ 的同一嵌入处，$P_g$ 在每个非平凡 $\ell$ 次单位根都为零；它在一处也为零而次数小于 $\ell$，所以在该 $g$ 有 $T_c(g)=0$ 对全部 $c$ 成立。这不假设 $T_c$ 的系数被搬运单位根的自同构固定。

例如设 $p=4\ell-1$ 且 $\ell=2q+1$，三者 $p,\ell,q$ 均为素数且 $p>37$。$\mathbf Q(\zeta_\ell)^+$ 的次数是素数 $q$。任何素水平 $K_g$ 全实、次数至多 $g(X_0(p))\le(p+1)/12=\ell/3<q$。于是对每个 $g$ 自动有 $K_g\cap\mathbf Q(\zeta_\ell)=\mathbf Q$，(2) 可取整个尖 Hecke 空间。$(p,\ell,q)=(331,83,41)$ 是一个素数参数例；未要求也未证明这类三素数组有无穷多组。该例不给实际原非 CM 异常曲线。对其他 $p$，同一判据可按检测到的原整块与实际系数域使用。

## 文献、原稿与边界

- Katz, *p-adic properties of modular schemes and modular forms*, Theorem 1.6.1、Corollary 1.6.2，[作者全文](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf#page=15)：每个几何连通分量都须有相应尖上的整展开；好于 $\ell$ 的细层是本证明中直接使用这一原理的范围。
- 原证明来源：[整 theta 首矩与节点乘法](../notes/2026-12-06-the-original-theta-first-moment-and-integral-supersingular-multiplication.md)，提交 da25776a41f9770abb120d8ce780823c4c86cea5；[全旋转的满幂矩](../notes/2026-12-06-full-cartan-order-divisibility-of-the-two-traced-hecke-moments.md)，提交 512bc5758a8e1050d2d255fe343a759eac1516ce。
- 计算对象是原 Hecke 环、原 theta 角色、原节点与真实迹。尚须证明某个允许的实际矩在原节点上违反完整幂整除，才能消费为统一性矛盾。未新增原 $p$ 样本计算，也未重启已封存探针。
