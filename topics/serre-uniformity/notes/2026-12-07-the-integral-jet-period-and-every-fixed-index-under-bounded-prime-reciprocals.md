# 有界素因子倒数和下原六层邻点的每个固定指数层

设 $p>37$ 是某个原非 CM 有理椭圆曲线的异常素数，$N=p+1$。记 $W_E$ 为原六层伴随的全部 $N$ 个真邻点生成的有理 Mordell–Weil 子空间，$C$ 为原阶 $N$ 旋转群。此处沿用[全 $C$ 线性首标与原积分](2026-12-07-the-true-half-order-neighbors-and-the-ordinary-logarithm.md)。

**定理。** 给定 $h\ge1$ 和有理数 $B\ge0$，存在可计算的 $p_0(h,B)$。若 $p>p_0(h,B)$，$h\mid N$ 且
$$ \sum_{r\mid N,\ r\ {\rm prime}}\frac1r\le B,$$
则 $W_E$ 含有精确阶 $N/h$ 的全部旋转角色。允许全部原 $J$ 与原 Cartan 商。特别地任何无穷多个反例的素数列上，上述倒数和必趋无穷。该量词把[有界不同素因子数结论](2026-12-07-all-fixed-index-neighbors-and-nearly-full-rank-of-the-original-orbit.md)的固定指数部分推广到素因子个数无界。仅从倒数和有界不能断言 $\sum_{h\mid N,h>L}\varphi(N/h)/N$ 在 $L\to\infty$ 时一致趋零。无条件的密度一近满秩另见[逐素平均证明](2026-12-07-density-one-near-full-rank-of-the-original-six-level-neighbor-orbit.md)。

## 1. 辅助特征中的整多项式周期

设 $y^2=x^3-1/108$，$P_k(x,y,1,g)$ 是所引文章实际比较的 $k!a_k$。令 $\Theta=q\,d/dq$，$F=\eta^4$，$a^6=1/(108\cdot1728)$。在形式级数域中写
$$ x=\frac{a^2E_4}{F^2},\qquad y=\frac{a^3E_6}{F^3},\qquad g_{\rm aff}=-\frac{aE_2}{2F} .$$
$F^6=\Delta$ 和 $E_4^3-E_6^2=1728\Delta$ 给上述椭圆方程。Ramanujan 方程给 $\Theta x=-Fy/(3a)$、$\Theta y=-Fx^2/(2a)$；因此 $dZ=dx/(2y)=-F\,dq/(6a q)$。取在基点单位归一的仿射参数 $T=(dZ/d\log q)_0(\log q-\log q_0)$，则 $Z_T'(0)=1$、$Z_T''(0)=2g_{\rm aff}$，并且在级数环中有
$$ P_k(x,y,1,g_{\rm aff})=(-6a)^{k-1} F^{-k}\Theta^{k-1}F.\tag{1}$$
此式也可由 $f^2=dZ/dT=F/F_0$、$D f=g$、$Dg=-xf/4$ 直接核对。$\Theta E_2=(E_2^2-E_4)/12$ 给最后的线性方程。任意基点斜率 $g$ 由 $T\mapsto T/(1+(g-g_{\rm aff})T)$ 得到，因而有整系数恒等式
$$ P_k(g)=\sum_{i=0}^{k-1}{k-1\choose i}(k)_{\underline i}
             (g-g_{\rm aff})^i P_{k-i}(g_{\rm aff}),\qquad
 (k)_{\underline i}=k(k-1)\cdots(k-i+1).\tag{2}$$

取**辅助**素数 $\ell\ge5$，$\ell\equiv2\bmod3$。$F(6\tau)$ 是权二级 $36$ 的归一化新形式，在该素的系数为零（其 $q$ 指数都为 $1\bmod 6$）。[Martin–Ono, *Eta-quotients and elliptic curves*, Theorems 1–2](https://uva.theopenscholar.com/files/ken-ono/files/026_8.pdf)。Hecke 递推 $b_{\ell m}=-\ell b_{m/\ell}$ 说明连被 $\ell$ 除的全部指数也都没有非零剩余系数。因此
$$\Theta^{\ell-1}F=F\bmod\ell\tag{3}$$
在 $\mathbf F_\ell((q^{1/6}))$ 中成立，包括常规比较 $\Theta^rF\equiv\Theta^sF$ 的 $r=0$ 边界。$1/6$ 是单位。

设 $1\le t<\ell$，$k\ge t$，$k\equiv t\bmod{\ell(\ell-1)}$。令 $\mathcal A_\ell(E_4,E_6)$ 表示权 $\ell-1$、$q$ 展开为 $1$ 的 Hasse 不变量。$\ell>3$ 时它是 $E_4,E_6$ 的加权齐次多项式：非奇异 Weierstrass 曲线上可用 $\left[X^{\ell-1}\right](X^3+uX+v)^{(\ell-1)/2}$ 在固定不变微分下计算，延期到尖点用 Tate 曲线的乘法形式群给 $q$ 展开 $1$。令
$$ H_\ell(x,y)=\mathcal A_\ell(x,y)^2 .$$
则在 $\overline{\mathbf F}_\ell[x,y,g]/(y^2-x^3+1/108)$ 中有
$$
 \boxed{\quad P_k(x,y,1,g)=H_\ell(x,y)^{(k-t)/(\ell-1)}P_t(x,y,1,g).\quad}\tag{4}
$$
证明时先在 $q$ 端代入(2)。$t\le i<\ell$ 的二项式模 $\ell$ 为零，因为 $k-1$ 的低位为 $t-1$；$i\ge\ell$ 的降阶乘为零。$i<t$ 的两个系数与 $k=t$ 时相同。将(3)用于(1)可知这些项均只差公因子 $(-6a/F)^{k-t}$。$q$ 端有
$$(-6a/F)^{\ell-1}=(-6a)^{\ell-1}\mathcal A_\ell(E_4,E_6)^2/F^{\ell-1}
     =(-6)^{\ell-1}\mathcal A_\ell(x,y)^2=H_\ell(x,y) .$$
第二个等号用 $4i+6j=\ell-1$ 的每个单项式，最后用 Fermat。由于 $x(q)$ 有非零极阶，当地 $q$ 展开从上列整椭圆曲线坐标环单射，增添自由变量 $g$ 仍单射。这就将(4)从 $q$ 端还原成多项式恒等式，特别对所有斜率以及 $g=0$ 成立。在 $\bar j=1728\cdot108x^3$ 为普通的点，$H_\ell$ 是单位。换 $(x,y)$ 的六层标架只乘非零权标量；所需单位性仅依 $j$。

## 2. 负一进程中能使同一个非 CM 代数点普通

设 $E_0$ 定义于数域，非 CM，$m$ 是 $12$ 的倍数。存在无穷多有理素数 $\ell\equiv-1\bmod m$ 以及其上一素位，使 $E_0$ 好普通。这里特意证明有理素数同余，不把数域中余度较大的素理想按其下有理素数计密度。

取有限 Galois 扩张 $L/\mathbf Q$，包含 $E_0$ 的定义域、所需有限个代数参数及 $\zeta_m$。在绝对 Galois 群取实际阶二的复共轭 $c$。令 $\rho$ 为 $G_L$ 在 $E_0$ 的一个固定 $t_0$ 进 Tate 模上的射影表示，$t_0$ 与这里的指标 $t$ 无关。由 [Serre 开像定理](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf)，$\rho$ 与 $\rho^c(u)=\rho(cuc)$ 都在 $\mathrm{PGL}_2$ 中 Zariski 稠密。其联合像的闭包之恒等分量 $D$ 在代数闭包上亦满射两因子；由 Goursat 引理及 $\mathrm{PGL}_2$ 无非平凡正规代数子群，$D$ 是全积，或是某个自同构的图。特征零的 $\mathrm{PGL}_2$ 的每个代数群自同构均为内自同构，故图写作 $(A,VAV^{-1})$。$c$ 交换两坐标，保 $D$，故图情形 $V^2=1$ 于射影群。

$\rho((cu)^2)=\rho^c(u)\rho(u)=BA$。在全积上 $BA$ 可任取；在图上 $BA=(VA)^2$ 亦不恒有 $(BA)^{12}=1$。真实联合像与 $D$ 的交稠密，故可取实际 $u\in G_L$ 使 $\rho((cu)^2)^{12}\ne1$。在某个有限 $t_0$ 幂商仍如此。用有限 Galois 正规闭包同时记录 $L$ 和该幂的表示；Chebotarev 选在某个素位的 Frobenius 等于 $cu$ 的像，无穷多此类 $\ell$ 上的 $L/\mathbf Q$ Frobenius 等于 $c|_L$，所以 $\ell\equiv-1\bmod m$ 且余度恰二。排掉有限坏素。在此 $L$ 位 $E_0$ 的 Frobenius 之射影第十二幂非恒等，所以普通：在 $\mathbf F_{\ell^2}$ 上、$\ell>3$ 的超奇特征值为 $\ell$ 乘有界阶根单位，特征根比的阶整除 $12$，标量重根时真实 Frobenius 也半单。[Waterhouse, *Abelian varieties over finite fields*, Theorem 4.1](https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf#page=17)。故可取得所需 $\ell$，并可避开任何指定有限集。

## 3. 剥去全部剩余代数点

若原定理失败，取反例素数对角子列，使每个固定的 $r\mid p+1$ 真值最终稳定。极限素数集 $S$ 满足 $\sum_{r\in S}1/r\le B$。对于每个被 $S$ 中所有素数互素的 $n$，实际缺阶迫 $P_{hn}=0$（在堆栈 $g=0$ 时用 $a_{hn-d_{hn}}=0$，$d_k=(k-1)\bmod e$ 来自对非零原坐标先真除）。上述为全部在同一原点成立的有限性相容方程。[密度一稿 §2–3](2026-12-07-density-one-near-full-rank-of-the-original-six-level-neighbor-orbit.md)已独立证明，在 $\sum_{r\in S}1/r<\infty$ 的假设下，非同心的复解和同心 CM 解全不存在，两种堆栈均已排尽。此处只调用期望密度之前的解析和 CM 命题，逐原素的有效阈值另行给出。

若仍有非堆栈真理想，Hilbert 零点定理给一组**代数数** $(x,y,g)$，$xy\ne0$，所有 $P_{hn}$ 同时为零。它有非 CM 的 $j_0=1728\cdot108x^3$。取 $t$ 如下：$h$ 奇取 $t=1$，$P_1=1$；$h$ 偶且 $g\ne0$ 取 $t=2$，$P_2=2g$；$h$ 偶且 $g=0$ 取 $t=4$，$P_4=-y\ne0$。应取 $\ell>t$、$P_t$ 在所选素位为单位；除去固定有限素即可。在上一节取 $m=12ht$。取同 $j_0$ 的一条实际非 CM 椭圆曲线，得到某个 $\ell$ 及各标架均整的 $\ell$ 上素位，且 $H_\ell(x,y)$ 为单位。

令 $D=\ell(\ell-1)$。$\ell\equiv-1\bmod 12ht$ 表明 $D$ 的二部分正好为 $2$、三部分为 $1$。任意 $r\ge5$ 整除 $ht$ 均不除 $D$，因为 $\ell$ 和 $\ell-1$ 分别模 $r$ 为 $-1,-2$。故 $(h,D)=(t,D)$，并且 $hn\equiv t\bmod D$ 有单位剩余类 $n$ 解。$\sum_{r\in S}1/r<\infty$ 保证此单位进程包含无穷多个 $S$-free $n$（有限乘积与尾和）。取 $hn\ge t$。按(4)，$P_{hn}$ 在此辅助素位是单位；其在原代数基点为零，矛盾。此处 $\ell$ 与被研究的异常素数 $p$ 完全独立。

## 4. 阈值有效性

对每个 $L$ 枚举不大于 $L$ 的素数子集 $S_L$，只保留倒数和不大于 $B$ 的集合。用 $n\le L$、$(n,\prod_{r\in S_L}r)=1$ 对各类原点写出前稿五种相应多项式理想：非堆栈，两个堆栈各取 $\bar g\ne0$ 或 $\bar g=0$；后一类使用真除后的已登记移位系数。工作于 $\mathbf Q$ 上，开条件加反元。若任意大 $L$ 仍有真理想，取同一情形及成员关系稳定的对角子列，得到倒数和 $\le B$ 的 $S$；这时一切有限个极限方程仍有公共解，与 §§1–3 矛盾。故某个 $L$ 的所有理想均为单位。有限 Gröbner 运算与 Bézout 清分母给原 $p$ 的有效阈值，取超过 $hL+5$ 以及清分母整数的全素因子。没有运行阈值搜索或原异常素数探针。
