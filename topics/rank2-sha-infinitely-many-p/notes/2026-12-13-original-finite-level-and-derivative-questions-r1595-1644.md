# 原有限层检验与导数命题 R1595–1644

## 实际有限群的全深度检验：R1635–44

**待证命题。** 对无穷多个不同素数 $p$，存在 $j\ge1$，在 [R1640](../results/R1640-all-prescribed-depths-of-the-mixed-pencil.md) 所造混合塔的次数 $p^j$ 反射子域 $k$ 上，令 $H=\ker(\operatorname{Tr}:\operatorname{Res}_{k/\mathbf Q}E\to E)$，$C=\Sha(H/\mathbf Q)[p^\infty]$，$\alpha:H\hookrightarrow\operatorname{Res}_{k/\mathbf Q}E$。证明
$
 \operatorname{Pf}\big(\langle\alpha u_i,\alpha u_h\rangle_k\big)_{i,h}
             \ne0\quad\bmod p^j
$
其中 $u_i$ 是 $C$ 任意 $\mathbf Z/p^j$ 基，配对值以 $1/p^j$ 为单位。空矩阵取一。这与完成目标在 $E_{225}$ 上等价。

- [R1635](../results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md) 通过有限交换子指定原 Selmer 群的约化行和核上任意交替提升障碍。R1636 可指定去可除商上的限制核，两个次数 $p$ 域的有限层群阶之比恰为一或 $p^2$。R1639 以两行填满有理点，所有混合方向的新商主部都是原 $\Sha[p]$ 的一个副本；相对像满才给原通常有限。
- R1640 对任意给定的有限组 $p$ 及任意有限深度可共用一对导子。原有限部分长度逐层加一。R1643 在 $p^{j+1}$ 层的真实旋转读出原 Smith 指数及两个点方向。R1644 给 $C$ 自由、秩为 $\dim\Sha(E)[p]$。上述 Pfaffian 非零当且仅当原主部有限且阶小于 $p^{2j}$。增大辅助深度时各层新商均为有限，并不能推出该不等式。
- R1637–38 在负十一环类塔通过双素整商和第三导得到原两类及其混合提升配对；[长 Kummer 轨道](2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md) 给真混合迹非挠与阶数界。原剩余 Selmer 维四时，这些真类在共同扩张中消失不等于它们非可除；仍须证原类在有限商上的可见性，或直接付上面的配对非零。
- R1641–42 给第七 Toda 商的全深避极和同一原矩形的外部 Smith 主项；原两行逐项比较商尚未得到同一估计。R1634 的单方向临界原像需与真实算术系数给出的上界相接。

[早期原比较及未闭命题](2026-12-10-earlier-original-comparisons-before-the-elementary-pencil.md) 保留 R1579–95 的详细入口。

## 原有理类与有限群指数：R1620–34

对满足 R1627 局部行非零、辅助解析秩一的 $(\ell,p)$，记 $k$ 为二面体次数 $p$ 子域、$C=\Sha(H'/\mathbf Q)[p^\infty]$，$V=\Sha(E/k)[p^\infty]/\operatorname{res}\Sha(E/\mathbf Q)[p^\infty]$。**待证无穷多个不同 $p$ 有 $[C:V]\le p$**。二者有限，$V\supset\lambda C$。R1625 已用已发表的一般模数界和筛法给出同一 $p$ 的幂次多个联合无交辅助域；残维等式还不足。R1621 的另一充分命题是无穷多个原交替标量 $c_p\ne0$。R1622、26 的实际迹和判别式 $O(\ell^2)$ 窗测剩余单位，尚缺原始性。R1630 在 $|\Delta|\le\ell^{1/3}$ 的实际 Cartan 迹皆非挠。R1633 排除负311、1511两行（负秩至少三，剩余恒零），保留负71、239两行（解析秩一，同一二面体域主部为零）；待证后一对在无穷多 $p$ 有单位。负11单点 R1631 之阶 $b$ 偶且 $0\le b<(p-1)/2$，待证无穷多个 $b=0$。R1634 的等价命题是 $\operatorname{lcm}_{6\mid n\le X}b_n$ 增长快过每个固定幂。R1632 的105条独立方向尚未给原系数。

## 可直接检验的原命题：R1595–1615

1. [R1597](../results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md) 与 [R1598](../results/R1598-the-odd-smith-positions-of-the-original-division-class-groups.md)。令 $r=p-\chi_K(p)$。待证无穷多个 $p$ 各存在一个 $L,r\mid n$ 的正权，原两行的导数比满足 $v_p(u_{225,n}/u_{5625,n})<2(1+v_p n)$。这与原主部有限等价；亦等价于原类群某个 $b$ 层的第三大指数小于 $b$。同时逼近无穷多素数需要随选取改变权，不能从单一固定权的例外集有限直接推出。
2. [R1605–08](2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md) 已去掉两型同余限制。写 $e=p-\chi_K(p)=6m$，固定原对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$。无穷多个 $p$ 上 $H_{1+e}$ 为单位足以给原通常主部零。它等价于真实点局部指数一、原首权 Hermite 比赋值一。[R1611](../results/R1611-unweighted-algebraic-traces-of-the-actual-neighbors.md) 令 $T$ 是六旋转整参数，$\prod_y(t-T(y))=t^e+pD(t)$。分裂处要 $\operatorname{tr}(T^{-p}G_{\le p})$ 模 $p$ 非零，惯性处要 $[t^{p+1}]G'D^2$ 模 $p$ 非零。只需此无标号多项式模 $p^2$。R1610 的七次根参数给同一两检验的固定系数。R1612–13 给真 Hasse 与七支独立；尚缺指定点的 Cartier 非零。[R1615](../results/R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md) 给各层有号 CM 和与水平常数项之差的精确格，须对指定原对数行而非任意主部取到所需精度。
3. [R1603](../results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md) 将原普通平凡驯角的全部一导写成一条对侧同源上的对数项和无穷微分修正。无穷多个素数上每次有限截断都超越；须控制同一极限，排除全精度抵消。R1596 的真一导单位角数量未指定平凡角。
