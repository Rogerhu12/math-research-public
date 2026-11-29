# R1300：固定五域原全标量的无穷位高度、Fermat 主相位权重及双零的平方模分母

日期：2026-11-29。**已证明。** 会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

取 R1285、R1287 的五个固定二挠域之一，$K=\mathbf Q(\sqrt{-d})$，$d=11,19,43,67,163$，$H=\mathbf Q(F[2])=\mathbf Q(A_d[2])$ 为原有序标记所在的 $S_3$ 域。原有理扭 $F$ 有 $\Delta_F=-d^3 B^{2p}$，$B>1$，$(B,6dp)=1$，$j(F)$ 的最简正分母为 $B^{2p}$。对全部 R1287 全局标量 $c$，有有效绝对常数 $C,p_0$，使 $p>p_0$ 时
$$
 2p\log B\le h(j(F))\le (2p+C\log(2p))\log B.                 \tag{HM.1}
$$
在 $c=0$ 支，把按赋值计重的原分母中约化到三个有理 Fermat cusp 的部分记作 $B_{\rm pr}$。证明 $p\log B_{\rm pr}\le (1+O(\log(2p)/p))\log B+3\log2$。故非主相位必有分母，且其权重至少为总权重的 $1-(1+o(1))/p$。再有 R1290 的第二标量 $c_1=0$ 时，这一整部分分母满足 $\ell\equiv\chi_K(\ell)\bmod p^2$。原 $c=0$ 点确为次数六，且不在直线 $X+Y+Z=0$ 上。

## 1. 三坐标的逐位高度恒等式

选 $0\le c<p$，置 $(a_1,a_2,a_3)=(x_A,1-x_A,1)$。由 R1287 同一全局标量，取 $T=(U,V,-1)$ 满足
$$
 X=(x_F,1-x_F,-1)=(a_1^cU^p,a_2^cV^p,-1),\qquad \sum X_i=0.
$$
三个 $a_i$ 都是固定 $H$ 的全局单位。$H$ 次数六，恰有三个复位。用自然对数，复绝对值取通常模，每个复位局部次数二，有限位绝对值延拓 $\mathbf Q$ 上的通常标准化；$h$ 是绝对对数射影高度。

在 $w\mid\ell\mid B$，$H/\mathbf Q$ 未分歧，取 $v_w(\ell)=1$，$e_\ell=v_\ell(B)$。R1285、R1287 的原 Legendre 赋值给如下精确局部深度：把 $X$ 在当地同乘一标量使最小赋值零，则三个赋值依次为 $0,0,p e_\ell$ 的某个置换。也可直接见于
$$
 j(F)=256\frac{(X_1^2+X_1X_2+X_2^2)^3}{X_1^2X_2^2X_3^2}.
$$
在 $\ell\mid B$，两单位与一个非单位时，分子单位；三坐标全单位时 $j$ 整。另有至少两个单位，因为 $\sum X_i=0$。同理奇的非分母位无深度，二位的全部有序坐标是单位已由 R1287 §1 的真实三轮换惯性证明，包含 $p,d$ 在内的其余位均无贡献。对 $T$ 作同样当地归一时，因 $a_i$ 是单位，三个赋值为 $0,0,e_\ell$ 或全零。所有这里说的坐标差和比均与所选当地共同标量相容。

每个复位 $v$ 置 $W_{v,i}=|a_i|_v^{c/p}|T_i|_v$，$M_v=\max_i W_{v,i}$，$m_v=\min_i W_{v,i}$。设 $H_X=h(X)/p$，则
$$
   3H_X=\log B+
   \frac16\sum_{v\mid\infty}2\sum_{i=1}^3\log(M_v/W_{v,i}).   \tag{HM.2}
$$
事实上各 $X_i$ 的乘积公式把 $3h(X)$ 化为逐位求和的三个 $\log(\max_j|X_j|/|X_i|)$；每个有限 $w\mid\ell\mid B$ 贡献 $f_w p e_\ell\log\ell/6$，其中 $\sum_{w\mid\ell}f_w=6$。最后除 $p$。又因 $c/p<1$ 且仅五组三单位，$|h(T)-H_X|\le C_0$，$C_0$ 可由固定 $a_i$ 的所有复绝对值有效给出。在 $c=0$ 时两高度严格相等。

## 2. 每个复位各自排序的复对数

在给定复位取 $j,i,k$ 使 $W_{v,j}\ge W_{v,i}\ge W_{v,k}$。设 $\alpha=-T_i/T_j$，$\beta=a_i/a_j$，则
$$
 |1-\beta^c\alpha^p|=|X_k/X_j|=(m_v/M_v)^p>0.
$$
$h(\alpha)\le h(T)$，由两坐标投影的逐位最大值不增而得；$\beta$ 属于固定有限集。若左侧至少 $1/2$，则 $p\log(M_v/m_v)\le\log2$。其余情况取各因子的主值复对数，选整数 $s$ 使
$$
 \Lambda=p\log\alpha+c\log\beta-2s\log(-1)
$$
为 $\beta^c\alpha^p$ 在 $1$ 附近的对数；$|s|\le p+1$，$0<|\Lambda|\le2|1-\beta^c\alpha^p|$。这里 $\Lambda\ne0$ 来自第三个实际坐标非零。$H$ 的单位根只有 $\pm1$：其阿贝尔 Galois 子域只有 $\mathbf Q,K$，且本五个 $K$ 的单位根仅 $\pm1$。故若 $\alpha$ 或 $\beta$ 是单位根，$1$ 的对数可去掉，$-1$ 的对数并入末项，系数仍为 $O(p)$；若只余 $\log(-1)$，非零形式的绝对值至少 $\pi$。其他情形用 Baker–Wüstholz 复对数下界，至多三个对数，次数至多六。主值 $\log\alpha$ 的实部绝对值至多 $6h(\alpha)$、虚部至多 $\pi$，故该定理所用修正高度至多 $O(1+h(T))$；另两个因子的修正高度有固定有效界。任一复位遂有
$$
 p\log(M_v/m_v)\le C_1(1+h(T))\log(2p).                       \tag{HM.3}
$$
参考 Baker–Wüstholz，[Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19)，J. reine angew. Math. 442 (1993), 19–62；两位作者专著 [Logarithmic Forms and Diophantine Geometry, Ch. 7, Th. 7.1](https://www.cambridge.org/core/books/abs/logarithmic-forms-and-diophantine-geometry/quantitative-theory/23FA26710B76362AB76BBE9FDC3D9958)。只用非零复对数形式的下界，无须因子乘法独立。

将 (HM.3) 代入 (HM.2)，每个复位内求和至多 $2\log(M_v/m_v)$。吸收 $O(H_X\log(2p)/p)$，取充分大 $p$，又 $B\ge2$，得到
$$
  \log B\le3H_X\le(1+C_2\log(2p)/p)\log B.                    \tag{HM.4}
$$
齐次 $j$ 公式在任一复位给 $\log^+|j(F)|\le\log(256\cdot27)+6p\log(M_v/m_v)$。而 $h(j(F))=2p\log B+\log^+|j(F)|$，合并 (HM.3)–(HM.4) 得 (HM.1)。所有常数、吸收阈值只取决于五组显式 CM 标记，故有效且绝对。

## 3. 有理 Fermat cusp 分母质量

现取 $c=0$。在 $w\mid\ell\mid B$ 归一后把唯一非单位坐标标作 $C$，其余 $A,B_0$ 为单位，$v_w(C)=e_\ell$；此段 $B_0$ 是坐标，不是有理分母 $B$。Fermat 方程 $A^p+B_0^p+C^p=0$ 给
$$
      \xi_w=-\overline{B_0/A}\in\mu_p(k_w).
$$
交换两个单位使 $\xi_w$ 取逆。R1290 §1 已证，$\mathrm{Gal}(H/\mathbf Q)$ 在 $(U:V:-1)$ 上就是齐次三坐标置换。因而换 $w$、作对应的当地归一，只会对相位置换单位、施剩余域同构；是否 $\xi_w=1$ 是整个有理 $\ell$ 的性质。定义 $B_{\rm pr}=\prod_{\ell:\xi_w=1}\ell^{e_\ell}$，积仅遍及 $\ell\mid B$。

以同一顺序置 $D_A=B_0+C,D_B=C+A,D_C=A+B_0$。三者都非零，否则 Fermat 方程迫第三坐标为零。在主相位处，$D_A,D_B$ 为单位；$\ell\ne p$，且 $(A^p+B_0^p)/(A+B_0)\equiv p A^{p-1}\ne0$ 模 $w$，故 $v_w(D_C)=p e_\ell$。对射影点 $D=(D_A:D_B:D_C)$ 使用三个坐标各自的乘积公式，所有局部非负项中，单取这些 $w$ 就有 $p\log B_{\rm pr}\le3h(D)$。其给定的整线性坐标变换在有限位的最大绝对值至多原最大值，在每个复位至多原最大值的两倍。因此
$$
 p\log B_{\rm pr}\le3h(D)\le3h(T)+3\log2
 \le(1+C_2\log(2p)/p)\log B+3\log2.                           \tag{HM.5}
$$
也即 $\log B_{\rm pr}/\log B\le p^{-1}(1+O(\log(2p)/p+1/\log B))$。R1285 的原分母符号及奇偶给 $\ell\ge2p-1$，所以误差一致趋零，且 $B/B_{\rm pr}>1$ 对充分大 $p$ 成立。没有删去由线性变换产生的 $3\log2$。

## 4. 第二标量同时为零与非主相位的平方模

保持 $c=0$，另有 $c_1=0$。在 R1290 §1 的原有序标记中
$$
 X'=(1-V)/(U+V)=-D_A/D_C,\qquad Y'=(1-U)/(U+V)=-D_B/D_C.
$$
该篇 (FD.2) 是**两条**同一标准表示的乘法类等式 $[X']=c_1[x_A]$、$[Y']=c_1[1-x_A]$。两式同时使 $D_A/D_C,D_B/D_C$ 成为 $H$ 中 $p$ 次幂，因为 $-1=(-1)^p$。于是所有 $D_i/D_j$ 都是全局 $p$ 次幂，可任意重排。其实际加法关系为 $X'+Y'=(2-U-V)/(U+V)$。

在§3 的归一与重排下，$D_A/D_B$ 是单位且约化为 $B_0/A$。它的全局 $p$ 次根在 $w$ 仍是单位，所以 $\xi_w=-\overline{B_0/A}$ 属于 $(k_w^\times)^p$。当 $\xi_w\ne1$ 时它阶恰 $p$，从有限域乘法群得到 $p^2\mid \ell^{f_w}-1$。由 R1285 的原 $2p$ 严格标记，分裂分母的二挠 Frobenius 为恒等，$f_w=1,\ \ell\equiv1\bmod p$；惰性分母为换位，$f_w=2,\ \ell\equiv-1\bmod p$。后者 $\ell-1$ 是模 $p$ 单位。两者合为
$$
        \ell\mid B/B_{\rm pr}\quad\Longrightarrow\quad
        \ell\equiv\chi_K(\ell)\pmod {p^2}.                     \tag{HM.6}
$$
由 (HM.5) 此类分母至少一个，按重数计至少承载 $(1-(1+o(1))/p)\log B$，每个皆为奇素数 $\ell\ge2p^2-1$。若 $B$ 只由一个素数支撑，该素数必满足 (HM.6)。此处只给 $c=c_1=0$ 的原候选必要条件。

## 5. 真正的次数六点与费马直线

$c=0$ 时 $\mathbf Q(U)=H$。事实上 $x_F=U^p$ 的六个 anharmonic 共轭全异，否则 $j(F)=0$ 或 $1728$，与 $B>1$ 矛盾。故该射影点 $(U:V:-1)$ 的定义域次数恰六。若它落在 $X+Y+Z=0$，则 $V=1-U$，从而 $U$ 与 $V$ 都是
$$
        \{T^p+(1-T)^p-1\}/p\in\mathbf Z[T]
$$
的根。多项式次数 $p-1$ 且首一，所以都是代数整数。R1290 的三轮换 $(U,V)\mapsto(1/V,-U/V)$ 及换位还使 $1/V,1/U$ 是它们的共轭，故皆为单位。这与§1 在任何 $\ell\mid B$ 的正深度矛盾。可见本支要求直线外的一个真正次数六点。Debarre–Klassen 对低度点是否全在该直线上的问题及不同指数的已证范围见 [Tzermias, Acta Arith. 108 (2003), pp. 25–26](https://www.impan.pl/shop/en/publication/transaction/download/product/83103)；固定 $p$ 的有限性不提供本族的全 $p$ 排除。

(HM.1) 控制的是原分母给定后的高度，(HM.5)–(HM.6) 控制其有权相位分布。$B$ 和全局点仍可变化，主目标尚开。
