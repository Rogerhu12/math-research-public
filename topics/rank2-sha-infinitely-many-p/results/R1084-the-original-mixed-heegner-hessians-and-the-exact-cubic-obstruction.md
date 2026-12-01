# The original mixed Heegner Hessians and the exact cubic obstruction over the neutral cyclic field

**已证明（原 ordinary bad-prime 假设及同一三标签选择下）。** 未加入新分裂辅助素的那个全标记 Heegner 点，其混合二次矩直接给出中性域上两条配对非零的严格负号类。任意选取的非中性切向，还给出一个真平面点的三次矩。它在中性核上的平移差等于原负点 $Z$ 的确定非零倍数。该差使一个适用于全部平面点的二阶 Weil–Châtelet 读数完全确定。

Use the [complete quadratic neutral source](R1084-full-conductor-quadratic-neutral-and-exact-three-label-original-orbit.md) on $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, $p\ge11$ and $k=\mathbf F_p$. Keep the original negative-projected full three-label integrated coefficient $w$ over $D$, coming in $L$ from the physical Heegner point with its complete conductor. Put $G=\operatorname{Gal}(D/K)$ and fix the neutral covector $\nu:G\longrightarrow k$, with cyclic field $C$. Choose $\sigma$ on $C/K$ with $\nu(\sigma)=1$, and write $x_C=\sigma-1$. In finite $H^1$ the linear moments are
$$
     L_\ell=\sum_{g\in G}\ell(g)\,g w,\qquad \ell\in G^\vee .
$$
Here and below a sum over $G$ may equivalently be taken on a quotient supporting the weight, with the full corestriction of $w$ as coefficient. The total sum of the point labels and $L_\nu$ are zero. Each $L_\ell$ is the restriction of a well-defined protected $Y_\ell\in P_+=\langle X_1,X_2\rangle$, giving a linear isomorphism $G^\vee/k\nu\simeq P_+$. The [integral quadratic coefficient](R1084-the-integral-split-circle-lift-reads-the-full-quadratic-heegner-coefficient.md) is denoted by $c_2\in k^\times$: the true $\binom{\nu(g)}2$ moment equals $c_2 Z$ after restriction. Throughout $Z$ is the original negative point with its fixed normalization.

## The three-dimensional space of original signed Hessians

Define
$$
        H_\ell=-\sum_{g\in G}\nu(g)\ell(g)\,g w.                     \tag{1}
$$
For $s\in G$, reindexing $g$ to $s^{-1}g$ gives
$$ (s-1)H_\ell=\nu(s)L_\ell+\ell(s)L_\nu=\nu(s)L_\ell .             \tag{2}$$
The product of the two constant corrections multiplies the zero total sum. Consequently $H_\ell$ is fixed by $\ker\nu$ and has a unique finite-cohomology descent $\mathcal H_\ell$ in $H^1(C,E[p])$. This uses inflation–restriction in degrees one and two on $E[p](D)=0$. The sign is negative: the elliptic input is negative and inversion preserves the product of the two additive labels. Equation (2) gives $x_C\mathcal H_\ell=(Y_\ell)_C$ as a literal equality of finite cohomology classes. Moreover
$$
        \mathcal H_{\ell+a\nu}=\mathcal H_\ell-2a\,c_2 Z_C,          \tag{3}
$$
since $\nu^2=2\binom{\nu}2+\nu$. Thus $\ell\mapsto\mathcal H_\ell$ is injective, and its line at $\ell=\nu$ accounts for the precise point ambiguity when passing to $G^\vee/k\nu$.

Here is the local and integral point comparison responsible for the asserted descent properties. For $\ell$ independent of $\nu$, use the plane $V$ dual to $\langle\nu,\ell\rangle$. Write $h,t$ for the basis of $\Gamma=\operatorname{Gal}(V/K)$ with $(\ell(h),\nu(h))=(1,0)$ and $(\ell(t),\nu(t))=(0,1)$. Put $X=h-1,Y=t-1$, $A=k[\Gamma]$, $I=(X,Y)$. The group-ring polynomial of (1) on $V$ is $-T_h T_t$, where $T_h=\sum_j j h^j$ and likewise for $t$. These two factors start in degree $p-2$, so the polynomial lies in $I^{2p-4}$. The [three-inertia point comparison](R1084-every-plane-over-the-neutral-field-capitulates-its-prescribed-strict-negative-line.md) gives $I^{p+2}w_V\subset M_V/p$ for the actual projected coefficient $w_V=\operatorname{cor}_{D/V}w$. It applies since all three inertia images are nontrivial. More explicitly the product of the three true differences kills the complete local cohomology at their respective blocks through the preliminary depth. The $p^2-N_\Gamma$ integral faithful numerators and the $p$-annihilated faithful Sha then cost three digits before saturation in $M_L/M_V$. The degree-$p+2$ ideal is contained in that product ideal at coefficient $p$. Each old localization here actually vanishes: at a place over an old mark inertia acts trivially at the stipulated depth, and $I^p$ has zero image in the group algebra of the cyclic quotient of $\Gamma$ by that inertia. This latter calculation is a sum over the full fiber of branches and does not require the entire coefficient $w_V$ to be a point.

The extension $V/C$ is split at the old marks, since each of their decomposition groups is cyclic inertia mapping isomorphically to $\operatorname{Gal}(C/K)$. It is split at the study and fixed bad places and unramified at the remaining good places. Thus the descent of (1) is strict at the old marks and usual everywhere: at unramified good places of residue characteristic different from $p$ the singular part is detected on the same inertia after restriction. The case $\ell\in k\nu$ follows from (3) and the strictness of $Z$. The [strict negative description](R1084-neutral-cyclic-strict-negative-pair-and-exceptional-relative-kernel.md) now identifies $[\mathcal H_\ell]=[\boldsymbol b(Y_\ell)]$ in $\Sha(E/C)[p]$. In fact the difference in finite cohomology is a multiple of $Z_C$: it is negative, strict, and fixed under $\sigma$, so belongs to the negative invariant part of the strict group. In its proved decomposition this is the invariant line $N M_C$ generated by $Z_C$ on the regular point summand; the invariant bottoms of the two short chains are positive. Combining with the integral pairing calculation gives the actual unsupplemented mixed-moment identity
$$
  \langle[\mathcal H_{\ell_1}],[\mathcal H_{\ell_2}]\rangle_C
   =c_2\, (J^{-1}Y_{\ell_1})(Y_{\ell_2}),                           \tag{4}
$$
in the same signed invariant convention, where $J:P_+^\vee\to P_+$ is the alternating original first-lift isomorphism. Any independent pair of directions modulo $k\nu$ therefore gives a nonzero pairing. Each such class is already a point after restriction to its particular plane $\langle\nu,\ell\rangle$.

## A cubic moment determines a second derivative for every solution of its point equation

Keep $\nu,\ell,V,h,t$ as above. In the same full physical packet put
$$
               Q_\ell=\sum_{g\in\Gamma}\nu(g)^2\ell(g)\,g w_V .
$$
Its group-ring factor is $T_h\sum_j j^2t^j\in I^{2p-5}$. The same true point comparison applies, since $2p-5\ge p+2$; hence $Q_\ell$ is an actual residual $V$ point Kummer. Direct reindexing gives the three equations
$$
 \begin{aligned}
 (h-1)Q_\ell&=-2c_2 Z_V,\\
 (t-1)Q_\ell&=2H_\ell+(Y_\ell)_V,\\
 (t-1)^2 Q_\ell&=2(Y_\ell)_V .
 \end{aligned}                                                       \tag{5}
$$
The second equation uses $(j-1)^2-j^2=-2j+1$; the first uses the higher pure neutral moment and $L_\nu=0$. In particular the first equation has a genuinely nonzero right hand side in finite cohomology even though $Z_V$ is a point. Here the primitive point $Z$ stays nonzero under restriction.

A consequence independent of the chosen physical representative is as follows. Write $M=M_V/p$ with its true Kummer inclusion. For every $m\in M$ solving
$$                           (h-1)m=Z_V                                \tag{6}$$
the class $(t-1)^2m$ is $h$-invariant. Descend it uniquely to $H^1(C,E[p])$ and take its Weil–Châtelet image. The result is **always**
$$                         -c_2^{-1}[(Y_\ell)_C]\ne0.                 \tag{7}$$
Indeed $m_0=-Q_\ell/(2c_2)$ solves (6) and has (7) by (5). For any other solution $m-m_0$ is an $h$-invariant point Kummer. Its finite cohomology descent is usual at every place: the extension is split at the ramified old, study and fixed bad places and unramified good elsewhere, where unramifiedness descends on inertia. Its second $\sigma-1$ difference therefore has trivial WC image by the genuine equality $x_C^2\Sha(E/C)[p^\infty]=0$ in the strict-negative theorem. This proves independence in (7). The nonzero value follows from the zero full WC kernel of $C/K$ and the protected positive class for the nonneutral direction $\ell$.

Thus the nonzero cubic translation in (5) cannot be removed by a $V$-point correction whose horizontal second derivative descends to a point over $C$. The computation describes a genuine obstruction compatible with the two-step usual group. It supplies no third Jordan layer in that group, and does not establish finiteness of the original usual Sha.
