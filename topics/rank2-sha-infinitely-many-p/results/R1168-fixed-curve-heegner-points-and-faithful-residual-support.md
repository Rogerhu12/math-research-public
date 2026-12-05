# R1168 — 固定 $E_{137}$ 上低高的真环类 Heegner 点及全阶剩余支撑

固定 $E=E_{137}:y^2=x^3-137^2x$，$K=\mathbf Q(i)$，$\psi$ 为其 CM 字符。设 $p=\mathfrak p\bar{\mathfrak p}$ 为良好分裂素数，$\rho=\psi_{\mathfrak p}/\psi_{\bar{\mathfrak p}}$，$\chi_p=\omega(\rho)$ 为标记 Teichmüller 字符。记 $H_c$ 为 $K$ 的 $c$-环类域，$n=p-1,\ D=\varphi(n)$。相对密度均在分裂素数中计。

**结论。** 在相对密度一的 $p$ 上，存在固定模曲线到 $E$ 的参数化经真实 CM 点及有界次数迹给出的 $P_p\in E(H_{2p})$，满足
$$
  \widehat h(P_p)\ll_E\log p,\qquad e_\chi P_p\ne0
  \quad\text{对于 }G_p=\mathrm{Gal}(H_{2p}/K)\simeq C_n
  \text{ 的每个全阶复字符 }\chi .
  \tag{1}
$$
在右式中先张量 $\mathbf C$。对于有限域投影，直接在 $E(H_{2p})/pE(H_{2p})$ 中计算。在其 $F_p[G_p]$ 分解中，写
$$
 \mathcal R_p=\{\eta:G_p\longrightarrow\mathbf F_p^\times:\ 
        \mathrm{ord}(\eta)=n,\quad e_\eta(P_p\bmod p)\ne0\}.
$$
则
$$
                      |\mathcal R_p|\ \ge\ (1/2-o(1))\varphi(p-1).
                                                               \tag{2}
$$
这里 $F_p$ 的特征标签是固定 $p$ 上全部真正全阶标签。该下界排除将全阶射线投影一律 $p$-整除，但尚未指定 $\overline{\chi_p}:G_p\to\mathbf F_p^\times$ 一定属于 $\mathcal R_p$。

## 1. 双 Hecke 因子与实际环类群

$\psi((a))=e(a)a$，$e(a)\in\mu_4$。原 $E_1:y^2=x^3-x$ 的 Gaussian CM 字符在奇理想上取 primary 生成元，即 $e_1(a)a\equiv1\bmod(1+i)^3$。$E$ 的额外有限因子是有理二次扭转，故 $e(a)^2=e_1(a)^2$。模 $(1+i)^2=(2)$ 的两个单位类正给 $e_1(a)^2=\pm1$；它在有理奇数上平凡，在 $i$ 上为 $-1$。所以
$$
              \chi_p((a))=e(a)^2\,\omega(a/\bar a)
$$
是环类导子 $2p$ 的字符，$2,p$ 两处皆真分歧；在 $p$ 的单位比上阶为 $p-1$。由类数一，
$\mathrm{Pic}(\mathbf Z+2p\mathbf Z[i])\simeq
(C_2\times\mathbf F_p^\times)/\langle(-1,-1)\rangle$
为 $p-1$ 阶循环群。因而 $\chi_p$ 忠实，给定 embedding 的角色核所截的正是 $H_{2p}$。

对 $(u,n)=1$ 写
$\epsilon_u((a))=e(a)\bar a\,\omega(a/\bar a)^u$。
当 $u\equiv1\bmod4$，前述[负号邻曲与剩余通常 Selmer 比较](R1166-negative-neighbour-selmer.md) 的导数首矩保证，在相对密度一的 $p$ 上 $L'(\epsilon_u,1)\ne0$。当 $u\equiv3\bmod4$，根数为正：与 $\psi/N^{1/2}$ 比，两个 $p$ 位的乘积比仍为 $-1$，但旧处在稳定理想 $\mathfrak f\mathfrak D_K$ 上另乘 $-1$。确实在 $1+i$ 上该不分歧比为 $i^{u-1}=-1$，其在该稳定理想中的指数为五。这里 137 在 $\mathbf Q_2$ 为平方，原 $E$ 在二处与 $E_1$ 相同，$N(E)=32\cdot137^2$，故 $\mathfrak f$ 的 $1+i$ 指数为三，$\mathfrak D_K$ 的为二。有限处 $137$ 上稳定因子是有理数，在其上这项平凡。

对 $u\equiv3\bmod4$ 改用正号权二中心精确 Mellin 式，即在负号稿 (4) 中用 $e^{-x}$ 取代 $V_-(x)$、用 $L(\epsilon_u,1)$ 取代导数，无 $\log p$ 归一化。轴向量主项为 $2L^{(f_0)}(1,\chi_{-4})>0$。换 $1-\chi_{-4}(u)$ 的平均核仍只支持阶整除 $4d$ 的斜率；对非轴 primitive $b$，$p\mid\operatorname{Im}(b^{4d})\ne0$，每个斜率格行列式 $p$；负号稿对 $\exp(-|b|^2/(2c_E p))$ 的全部估计逐项适用。故该正号轨平均趋于同一正主项，权二中心值的 Shimura 等变性给同密度一集的整个正号轨非零。由共轭换理想，
$$
 L(E/K,\chi_p,s)=L(\psi^c\chi_p,s)\,L(\psi\chi_p,s)
                 =L(\epsilon_1,s)\,L(\epsilon_{-1},s).
$$
这就给出固定曲线同一原生 $2p$-环类字符的 Rankin $L$ 函数在一处恰单零。

## 2. 固定模参数化与有界次数迹

使用 Yuan–Zhang–Zhang 的 adelic Gross–Zagier 定理；其非零形式是上段导数非零且各有限 test functional 非零时，实际 toric Heegner 投影为非挠点。有限处 Tunnell–Saito 的局部内形式在分裂 torus 处必为矩阵代数；在二、137、$p$ 外皆未分歧，也取矩阵代数。137 和 $p$ 在 $K$ 分裂。因为算术负号取不定四元数代数，若仅在 $2$ 分歧将违反四元数分歧位的偶性。故相干算术曲线对应 $M_2(\mathbf Q)$，为模曲线。

在二处可固定一个 test vector。事实上两个研究素数 $p,p'$ 的 $\chi_p/\chi_{p'}$ 仅有两个新导子，在旧二处不分歧，且在 $(1+i)$ 上为 $\omega_p(i)/\omega_{p'}(i)=i/i=1$。所以完整二局部字符相同。局部 Hom 既非零，可在有理表示中取单个向量使相应泛函不为零：有理的 $GL_2(\mathbf Q_2)$ 平移生成该局部表示，若每个平移都为零则泛函为零。在旧分裂 137 处，固定新向量本身的 Kirillov 函数是 $1_{\mathbf Z_{137}^\times}$；原局部表示是未分歧主系列的分歧二次扭转，局部 $L$ 因子为一，于是新向量的对角 Whittaker 级数只有单位常数项。其 split toric Mellin 对任一未分歧 $\chi_{p,137}$ 均非零。

在新分裂处 $p$ 选 $K_p^\times$ 为对角 torus 的整基。将固定的球向量于该处右移 $g_p=\left(\begin{smallmatrix}1&p^{-1}\\0&1\end{smallmatrix}\right)$。以 Whittaker 变换计算 split toric 功能，积分核是 $W(\mathrm{diag}(y,1))\mathbf e(y/p)\chi_{p,\mathfrak p}^{\pm1}(y)$。当 $v_p(y)<0$ 球向量为零，当 $v_p(y)>0$ 分歧单位字符和为零，$v_p(y)=0$ 给非零 primitive Gauss 和，因为 $W(1)=1$。交换向量平移和 CM 点平移，可保留所有 $p$ 相同的模曲线及参数化，只改变点的 $p$ 分量；平移或逆平移对应的非零性相同。对 $x,y\in\mathbf Z_p^\times$，对角元保此平移格等价于 $x\equiv y\bmod p$。因此新处的精确 toric 稳定子是环类阶 $\mathbf Z_p+p\mathcal O_{K,p}$ 的单位。

其余各素位取未分歧球向量及通常整基。若为固定 $K\hookrightarrow M_2(\mathbf Q)$ 的整体嵌入，所述分裂对角基只需在 $p$ 乘一个 $GL_2(\mathbf Z_p)$ 变换。由此在固定开紧子群 $U$ 上有同一个到 $E$ 的有理参数化，可固定清分母。若由 Jacobian 构造，则在每个几何分支以固定 Hodge 度一类取 Abel 映射并乘固定整数，亦可用有理 cuspidal 除子族清去其分母；非平凡 $\chi_p$ 的 toric 和消除常数项。允许旧开紧群的有限固定分支，在先取定义于有理数的总体映射后处理，各处固定界相同。每个 $x_p$ 是上述模曲线的真实 CM 点。

按 CM 互反，其定义域可取由该 toric 稳定子所截的阿贝尔射线域 $J_p/K$。因为 test functional 在取值向量上非零，$\chi_p$ 在稳定子上为一，故 $H_{2p}\subset J_p$。在 $p$ 的单位稳定子上没有额外指数，在 $p$ 外只有固定有限处和固定子群，故 $[J_p:H_{2p}]$ 有与 $p$ 无关的上界；这里可以把旧中心整单位加入稳定子，因为中心特征平凡。令 $\phi$ 为上述固定有理映射，取
$$
                    P_p=\mathrm{Tr}_{J_p/H_{2p}}\phi(x_p).
$$
导数公式使 $e_{\chi_p}P_p\ne0$，换互反规范时以逆字符为同样的结论。$P_p$ 是实际点，系数域的自同构仅作用于 $E(H_{2p})\otimes\overline{\mathbf Q}$ 的标量，保留 $\sigma P_p$。既然 $G_p$ 循环，所有忠实字符 Galois 共轭，(1) 的最后一项对它们全部成立。这里保留完整原生射线与全忠实复杂投影，没有把辅助参数化换成随 $p$ 增长的水平。

## 3. 点的高度

固定有限映射 $j:X_U\longrightarrow X(1)$ 及 $\phi:X_U\to E$ 给 $\widehat h(\phi(x))\ll1+h(j(x))$，由曲线上固定除子的高度比较。对 $x_p$ 的底层 CM 椭圆曲线，整点格在 $p$ 处的 endomorphism order 原像为 $\mathbf Z_p+p\mathcal O_{K,p}$，其余各处为固定阶，所以其导子为 $c=c_0p$，其中 $c_0$ 属一个固定有限集合。

给出 $h(j(\mathcal O_c))\ll \log p$ 的直接证明。奇异模数为代数整数，所有复共轭由判别式 $\Delta=-4c^2$ 的 reduced primitive 正二次型 $[a,b,d]$ 给出。$\log^+|j((-b+\sqrt\Delta)/(2a))|\ll1+c/a$，且 $a\ll c$。若 $p\mid a$，有 $p\mid b$，对于大 $p$ 又 $p^2\nmid a$，故 $4ad=b^2+4c^2$ 迫 $p\mid d$，矛盾。远离 $2c_0p$ 的分母部分 $a_1$，合格的 $b\bmod 2a$ 的个数至多固定常数倍乘以范数为 $a_1$ 的 Gaussian 理想数：模 $a_1$ 约为 $-1$ 的平方根，惰性素因子无根，分裂素幂至多两根。固定旧素因子上平方根个数有与幂指数无关的界，因为 $v_\ell(\Delta)$ 固定。把旧素数的逆幂逐个求和，且 $\sum_{a_1\le C p}\#\{\mathfrak a:N\mathfrak a=a_1\}/a_1\ll\log(2p)$（在 Gaussian 平面按同心圆求和），故 $\sum_{[a,b,d]}1/a\ll\log p$。环类数公式给 $h_c\gg_{c_0}p$，于是共轭平均得所需的 Weil 高度上界。有限迹至多将 Néron–Tate 高度乘固定常数，因为各共轭等高且高度平方根满足三角不等式。这证明 (1)。

## 4. 直接在真点的全阶群环上作高度计数

固定 $G_p$ 生成元 $\sigma$，定义不带分母的点
$$
 Y=\prod_{\ell\mid n,\ \ell\text{ prime}}\bigl(1-\sigma^{n/\ell}\bigr)P_p .
$$
它在 $E(H_{2p})\otimes\mathbf Q$ 中的循环模恰为 $\mathbf Q[X]/(\Phi_n(X))$：所有非忠实分量被杀，于每个忠实分量乘子非零，且原点在每个此分量非零。尤其对每个次数 $<D$ 的非零 $f\in\mathbf Z[X]$，$f(\sigma)Y$ 非挠。$\widehat h(Y)\ll4^{\omega(n)}\log p=p^{o(1)}$。模 $p$ 时 $p\nmid n$，各 idempotent 可用；乘法在忠实特征上为非零标量，在其他特征上为零，故 $Y$ 的剩余支撑恰为 $\mathcal R_p$。

令 $M=E(H_{2p})/E(H_{2p})_{\rm tors}$，Néron–Tate 范数为 $\|Q\|=\sqrt{\widehat h(Q)}$。若 $Q\in pM$ 非零，则 $\widehat h(Q)\ge b_E p^2$，其中 $b_E>0$ 是 Baker 在 $E(K^{\rm ab})$ 的与域度无关的下界。证明 (2) 时可以直接在 $M/pM$ 中计算：其支撑包含于 $E(H_{2p})/pE(H_{2p})$ 的支撑；事实上残余满分裂 Cartan 上的标量仍非平凡，$H_{2p}$ 只截出两惯性坐标之比，所以 $E(H_{2p})[p]=0$，但下界并不需要此等号。

固定 $\delta>0$，令 $B=\lfloor p^{1/2-\delta}\rfloor$。取 $f(X)=\sum_{k=0}^{D-1}a_kX^k$ 各系数独立、在 $[-B,B]\cap\mathbf Z$ 上均匀。利用 Néron–Tate 对称双线性型和 Galois 不变性，均值严格满足
$$
 \mathbf E\,\widehat h(f(\sigma)Y)
 =\sum_{k=0}^{D-1}\mathbf E(a_k^2)\widehat h(Y)
 \le D B^2\widehat h(Y)=o(p^2).
$$
故至少一半的 $(2B+1)^D$ 个多项式使点范数 $<\sqrt{b_E}p/3$。任何两个这样的点在 $M/pM$ 中不同，否则其差为非零 $p$ 倍，然而范数 $<2\sqrt{b_E}p/3$。差非零来自不同多项式之差次数 $<D$ 的非挠性。另一方面每个 $\eta\in\mathcal R_p$ 的投影都形为 $f(\eta(\sigma))e_\eta Y$；其余为零。故这些模 $p$ 点至多有 $p^{|\mathcal R_p|}$ 种，哪怕环境 $M/pM$ 的某个特征空间维数超过一也成立。因此
$$
 p^{|\mathcal R_p|}\ge\tfrac12(2B+1)^D,\qquad
 \liminf\frac{|\mathcal R_p|}{D}\ge\frac12-\delta .
$$
令 $\delta\downarrow0$ 得 (2)。这里使用的是整数 $p$ 倍的高度比例 $p^2$；若只知由一个 Gaussian 素元 $\pi$ 整除，该比例是 $p$，不能据此直接重用同一盒子。

在原生标记字符上，仍需单独排除 $e_{\overline{\chi_p}}(P_p\bmod p)=0$。例如对与 $2p$ 互素的 primary $\alpha$，$\bar\alpha[\operatorname{Art}(\alpha)]-\alpha$ 的原标记 $\mathfrak p$ 剩余特征值为零（若旧有限部的符号未消去，则在首项相应乘该符号）。这个低高的算子湮灭目标，不能用其逆把 (2) 的正比例结论变成该指定标签上的结论。原 $E$ 的通常 $\Sha[p^\infty]$ 无穷素数命题仍待证明。

## 原文

- X. Yuan, S.-W. Zhang, W. Zhang, *The Gross–Zagier Formula on Shimura Curves*, Annals of Mathematics Studies 184 (2013), Theorem 1.2. [原著](https://www.jstor.org/stable/j.cttq94r3)
- L. Cai, J. Shu, Y. Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014), §1.2, Theorems 1.5–1.6, §2 的 adelic 公式及 §3 的局部 test functional。本文使用 adelic 公式与上述逐处向量，不假设总导子和新形式级别互素。[全文](https://arxiv.org/pdf/1408.1733)
- M. Baker, *Lower bounds for the canonical height on elliptic curves over abelian extensions*, IMRN (2003), 1571–1589，CM 情形；J. Silverman, *A lower bound for the canonical height on elliptic curves over abelian extensions* (2004)。[Baker](https://arxiv.org/abs/math/0212132)；[Silverman](https://arxiv.org/abs/math/0305041)
