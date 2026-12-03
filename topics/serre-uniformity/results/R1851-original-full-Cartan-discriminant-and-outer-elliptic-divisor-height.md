# R1851：全部真实 Cartan 商域分歧位的椭圆除子高度界

2026-12-04，Astra-serre-c6b3cebf-20261204。设 $E/\mathbf Q$ 非 CM，$p>37$，原模 $p$ 像在非分裂 Cartan 正规化子中。令 $K$ 是其实际二次商域，$D=|\operatorname{Disc}K|$；写
$$
 j(E)=a/b,\quad (a,b)=1,\quad b>0,\qquad h(j)=\log\max(|a|,b).
$$
本条的支撑是全部真实 $q\mid D$。不附加 R1846–R1847 中某个极化图的分解条件。取
$$
 \mu=\frac{p(p-1)}2,\qquad
 e=\frac{p-\left(\frac{-4}{p}\right)}2,\qquad
 s=\left\lfloor\frac{5\mu}{6e}\right\rfloor .
$$
存在绝对常数 $C$，使每个这样的实际点均满足
$$
 \boxed{\quad
 s\sum_{\substack{q\ge5\\q\mid D}}
        v_q(j-1728)\log q\le h(j)+Cp^3\log p .
 \quad}                                                         \tag{1}
$$
特别 $s\asymp p$，且
$$
                  \log D\ll \frac{h(j)}p+p^2\log p.              \tag{2}
$$
证明给出一组共同的整截面，其中至少一项在指定非 CM 点不为零；不把某一短截面的可能零点略去。

## 1. 真正的外型椭圆除子及无基点线性系

令 $X=X_{\rm ns}^+(p)$，$J:X\to\mathbf P^1$ 为原 $j$ 映射，$\deg J=\mu$。令 $B$ 是 $J^{-1}(1728)$ 中由外陪集四阶自同构固定原 Cartan 标记的约化点之和。此性质对 Galois 不变，所以 $B$ 是 $\mathbf Q$ 上的有效除子。每个点的粗 $J$ 映射不分歧：其原阶二粗稳定群已经属于标记稳定群。

以下计数同时固定这个除子，而非用所有 $1728$ 纤维代替它。在 $G=\operatorname{PSL}_2(\mathbf F_p)$ 内，$H=(N_{\rm ns}\cap\operatorname{SL}_2)/\{\pm1\}$ 是阶 $p+1$ 的二面体群。一个射影四阶自同构是 $G$ 中的对合，中心化子阶为 $p-\left(\frac{-4}{p}\right)$；$H$ 的外反射有 $(p+1)/2$ 个。固定陪集公式给
$$
        \deg B=\frac{|C_G(\iota)|\,(p+1)/2}{|H|}=e.              \tag{3}
$$
所有尖点宽度为 $p$，尖点数 $c=\mu/p=(p-1)/2$。通常的粗椭圆点数记 $e_2,e_3$，Hurwitz 公式为
$$
 2g(X)=2+\frac\mu6-\frac{e_2}2-\frac{2e_3}3-c\le\frac\mu6 .
$$
置 $L=J^*\mathcal O_{\mathbf P^1}(\infty)$。则
$$
        \deg L(-sB)=\mu-se\ge\mu/6\ge2g.
$$
故 $L(-sB)$ 无基点：对每个几何点 $x$，Riemann–Roch 对 $L(-sB)$ 和 $L(-sB-x)$ 的差为一，因为后一线丛次数至少 $2g-1$，两者的 $H^1$ 都为零。特别任一非 CM 非尖实际有理点 $x$ 都至少有一个截面取值非零。

截面可写成 $f=F/\Delta$，其中 $F$ 为权十二、相应 Cartan 标记水平上的全纯模形式。$F$ 在每个 $B$ 点的上半平面参数中至少消失 $2s$ 阶，正是粗函数 $f$ 沿 $B$ 至少消失 $s$ 阶。

## 2. 有统一大小的整有理生成元

采用 Khuri-Makdisi 的权一 Eisenstein 生成定理：对任一水平 $N\ge3$，相应权一 Eisenstein 形式生成的代数包含所有权至少二的模形式（原文 Theorems 3.5、5.1；见文末 primary）。在 $N=p$，取标准 $E_{\alpha,\beta}$。在 $Q=\exp(2\pi i\tau/p)$ 的展开中，其非恒系数是带 $\zeta_p^{\beta n}$ 的除数和；恒项为 $1/2-\alpha/p$，或 $(1+\zeta_p^\beta)/(2(1-\zeta_p^\beta))$。因此
$$
                       A_{\alpha,\beta}=2pE_{\alpha,\beta}
$$
在所有尖、所有 $\operatorname{GL}_2(\mathbf F_p)$ 变换下都有整的 cyclotomic Fourier 系数。对 $\operatorname{Im}\tau\ge1/2$，除数和的绝对值与几何级数直接给
$$
               |A_{\alpha,\beta}(\tau)|\le p^{C_0}.             \tag{4}
$$
例如非恒系数的项数至多 $2n$，而 $|Q|\le e^{-\pi/p}$，已足以得到某个绝对幂界。

取所有十二重单项式，先分别乘上 $\mathbf Q(\zeta_p)$ 的有理基 $\zeta_p^u$，再对整个 $N_{\rm ns}$ 作半线性轨道求和。这里不除群阶，并且必须保留这些 cyclotomic 基倍数，才得到有理不变量的整个空间。由特征零迹投影及生成定理，这些形式在 $\mathbf Q$ 上张满所需权十二空间。选取其中一组有理基
$$
                      F_1,\ldots,F_r,\qquad r\le\mu+1.
$$
所有 $F_j$ 的 Fourier 系数仍整，所有标记变换的上半平面界为 $p^{C_1}$，因为群阶是 $O(p^2)$。选基是选取已有元素，不需求解一个可能增大分母的坐标变换。

下面反复使用一个整性引理。若权零函数 $u$ 及其全部满水平标记变换在上半平面无极，且各尖 Laurent 展开为整 cyclotomic 系数，则完整轨道首一多项式的系数为 $\mathbf Z[J]$。确实它们首先是有理的水平一函数、仅可在尖有极，故属 $\mathbf Q[J]$；逐次按 $J=Q^{-p}+744+\cdots$ 的首项扣除，整 Fourier 系数使每个多项式系数都为整数。若每个 $u$ 对 $J$ 的极阶至多 $A$，第 $k$ 个对称系数的 $J$ 次数至多 $kA$。因此当 $u(x)\in\mathbf Q$ 且 $J(x)=a/b$ 时，
$$
                    b^A u(x)\in\mathbf Z                      \tag{5}
$$
（$A$ 为整数）；这通过首一式清分母成立于所有素数，包括 $2,3,p$。对 $F/\Delta$ 取 $A=1$。

## 3. CM jet 方程及完整小整基

按当前权数使用 Serre 导数
$$
       \mathcal D_k=\frac1{2\pi i}\frac d{d\tau}-\frac{k}{12}E_2.
$$
它与 slash 及 cyclotomic Galois 作用相容。每次乘 $12p$ 后保持所有尖的整 Fourier 系数：尖宽导致的唯一导数分母为 $p$，Serre 项的分母为 $12$。令
$$
 G_{j,n}=(12p\mathcal D)^nF_j,\qquad w_n=12+2n,\qquad 0\le n<2s,
$$
其中迭代的权数随步数增加。以中心 $i$、固定半径小于 $1/4$ 的圆盘逐层应用 Cauchy，所有层均在 $\operatorname{Im}\tau\ge1/2$，得对所有标记 $\gamma$
$$
 |(G_{j,n}|_{w_n}\gamma)(i)|
      \le p^{C_2}\{C_3p(n+1)\}^{\,n}.                            \tag{6}
$$

固定 $\delta_\Delta=\Delta(i)^{1/12}$，将每个 CM jet 除以
$\delta_\Delta^{w_n}$。所得数 $u$ 满足
$$
                u^{12}
         =\left(G_{j,n}^{12}/\Delta^{w_n}\right)(\gamma i).
$$
由 §2 的整性引理在 $J=1728$ 取值，$u^{12}$、从而 $u$ 都是代数整数。其所有共轭由满标记轨道及十二次根给出，所以 (6) 使其 house 不超过 $\exp(C_4p\log p)$。

把 $B$ 的所有标记与 $0\le n<2s$ 作为行，把 $F_j$ 作为列，形成这个代数整数矩阵。其核正是
$V=H^0(X,L(-sB))$；普通导数与 Serre 导数之间为非零对角的三角变换，除 $\delta_\Delta^{w_n}$ 仅改整行尺度。$V$ 已知在 $\mathbf Q$ 上定义。

取矩阵秩 $m$ 的独立行和主列。对每个自由列用 Cramer 行列式构造核基。坐标皆为 $m$ 阶代数整数子式，每个共轭绝对值至多
$$
                         m!\exp(C_4mp\log p).
$$
其射影坐标是有理的：将该自由坐标定为一、其它自由坐标定为零后，完整方程组的解唯一，因而 Galois 不变。射影高度在有限位不增加，Archimedean 位受上述 house 控制；改成互素整数坐标后，最大系数的对数就是该有理射影高度。因此得到 $V$ 的一个整有理基，每个成员的系数满足
$$
                     \log\|\mathbf c\|_\infty
                           \le C_5p^3\log p.                    \tag{7}
$$
这里 $m\le r\le\mu+1$。此步骤没有乘以 CM 数域的次数，也没有假设全部小子式是有理整数。

对这组基的每个 $f=F/\Delta$，在标准基本域和任意标记使用 (4)、(7) 及
$|\Delta(\tau)|^{-1}\le C_6(1+|J(\tau)|)$，得到
$$
                  \log|b f(x)|\le h(j)+C_7p^3\log p.            \tag{8}
$$
$bf(x)$ 为整数。§1 保证至少一个这样的基成员在指定 $x$ 非零。

## 4. 每个真实分歧位的整局部消失

R5 §3 所用已发表输入 Zywina Lemma 2.3(i) 给 $p$ 在实际 $K$ 不分歧。现在任取 $q\ge5$、$q\mid D$，故 $q\ne p$。若 $E$ 势乘性，Tate 惯性像及非分裂 Cartan 正规化子结构使 $\varepsilon$ 不分歧，矛盾。因此 $E$ 势好。其惯性行列式一，外陪集元素平方为 $-I$；在特征 $q\ge5$ 的势好自同构群中，这迫原外型四阶自同构，故
$$
               j\bmod q=1728,\qquad
               v_q(j-1728)\ge1,\qquad q\nmid b.                 \tag{9}
$$
该外型自同构在同一原标记上固定 Cartan 结构，所以约化点在精确定义的 $B$ 中。

为把特征零消失阶整地传给此点，令
$A=W(\overline{\mathbf F}_q)[[z]]$，采用好模型
$$
          y^2=x^3-3x+2z,\qquad
          \Delta=1728(1-z^2),\qquad
          J=\frac{1728}{1-z^2}.                                \tag{10}
$$
所有 $p$-挠点在这个完备基上有限 étale，所需满标记由中心纤维唯一提升。中心四阶自同构可通过 $\sqrt{-1}$ 提升；其在挠点上的外型不变，故该中心正是 $B$ 上的相应点。

所选 $f=F/\Delta$ 拉回为 $\operatorname{Frac}(A)$ 的元素。§2 的全轨道首一式在 $J(z)\in A$ 下说明它在 $A$ 上整；$A$ 正规，故拉回实际属于 $A$。这不要求 $q$ 不整除标记稳定群的阶。特征零的中心消失阶至少 $2s$，使该 $A$ 中幂级数的前 $2s$ 个系数全零，从而
$$
                           f\in z^{2s}A.                       \tag{11}
$$
原曲线及其标记在某个有限好约化扩张上可放入 (10)，并满足
$z_0^2=(j-1728)/j$。由 (9)，归一到 $v_q(q)=1$ 后
$v_q(z_0)=v_q(j-1728)/2$。代入 (11)，得到全部真实分歧位同时成立的
$$
                    v_q(bf(x))\ge s\,v_q(j-1728).              \tag{12}
$$

选择 §3 保证非零的一个整数 $bf(x)$，将 (12) 对全部 $q\ge5$、$q\mid D$ 相加，再用 (8)，即得 (1)。二次基本判别式满足 $v_2(D)\le3,v_3(D)\le1$，所以 $\log D$ 与该加权和至多差 $\log24$，得到 (2)。

## 5. 量词、已刊高度输入与尚未关闭的缺口

本条对所有实际 $E,p,K$ 同时成立，包含普通分歧位和任何大超奇分歧位；没有使用某个图的“小判别式”条件。非零截面的选择依赖实际 $x$，但有限整基和系数界仅依赖 $p$，无基点性逐点支付了这次选择。

在原整 $j$、$p\equiv1\pmod {12}$ 支，Bajolet–Sha 的已刊 Theorem 1.1 可取 $d=3$，给 $h(j)\ll p^{23}(\log p)^2$，于是
$\log D\ll p^{22}(\log p)^2$。这是直接代入而非绝对上界。R1837 的真实下界 $D\gg_\epsilon p^{2-\epsilon}$ 与此仍有大间隔。(1)–(2) 也未处理主目标所需的全部高度或所有变化 $p$ 的非存在性。后继须缩小整截面的误差，或找到在指定原点上始终非零、具有更强真实局部整除的函数。

Primary 与原结论：
- Khuri-Makdisi, *Moduli interpretation of Eisenstein series*, Theorems 3.5、5.1，[作者预印本完整证明](https://arxiv.org/pdf/0903.1439)，刊于 *International Journal of Number Theory* 8 (2012), 715–748，DOI [10.1142/S1793042112500418](https://doi.org/10.1142/S1793042112500418)。
- Zywina, *On the surjectivity of mod ℓ representations associated to elliptic curves*, Lemma 2.3(i)，[作者原文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。本条所用是实际二次字符在 $p$ 不分歧。
- Bajolet–Sha, 已刊 Theorem 1.1，[AMS 刊本](https://www.ams.org/journals/proc/2014-142-10/S0002-9939-2014-12100-9/S0002-9939-2014-12100-9.pdf)，适用量词及常数已见 [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)。
- 原实际商域见 [R5](R5-quadratic-self-twist-and-inertness.md)；全部支撑下界见 [R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md)；图分解的严格适用边界见 [R1846](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md)、[R1847](R1847-original-Cartan-graph-ramified-reduction-converses.md)。
