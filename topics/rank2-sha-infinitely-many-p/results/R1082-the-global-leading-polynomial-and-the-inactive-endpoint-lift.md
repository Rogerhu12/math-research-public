# The global leading polynomial on every full original direction and its inactive-endpoint lift

**已证明。** 固定 $j$ 个原辅助标，把所有满导子的度 $p$ 商同时保留。其完整 Heegner 点在各自范数核中的最小额外增广阶若为 $w<p-2$，则各方向首项的真实全局 $z$-Kummer 类，除以规定的 $j-1$ 个一次角因子后，是总次数不超过 $w$ 的同一 Selmer 值多项式。在单次加标的稳定阶情形，这个多项式在新坐标的首项还具有真正的旧系数二层提升，可允许新标处分歧。这一比较保留旧横截群的全部维数。

## All the cyclic quotients together

Use $k=\mathbf F_p$, $e=p-1$, the fixed curve $E=E_{137}$ and the original independent degree-$p$ ring circles at $j$ marks. Write $W$ for the single full Hall point on their compositum $U$, whose norm in each coordinate is zero. For the full directions $\mathbf c=(1,c_2,\dots,c_j)$, with each $c_i\in k^\times$, the generator $s_i$ maps to $s^{c_i}$; use the same first generator $s$ throughout. The coordinates and the maps to their residual diagonal modules are fixed in this order; a slope-dependent relabeling is not made. Put $X=s-1$, $X_i=s_i-1$ and $z=s^{1/2}-s^{-1/2}$. Let $B_{\mathbf c}$ denote the actual norm of $W$ down to this direction. All points and quotients are taken in their Mordell–Weil lattices completed at $p$. All comparisons use the full original marks.

Assume at least one $B_{\mathbf c}$ is nonzero and put $\rho=\min\operatorname{ord}_X(B_{\mathbf c})$ over the nonzero points. By [integral removal of the conductor factors](R1082-integral-removal-of-the-conductor-factors-in-the-complete-hall-system.md) one has $w=\rho-(j-1)\ge0$. Suppose $w<e-1$ and $j\ge2$. Set $T_{\mathbf c}=B_{\mathbf c}/X^\rho$, using zero for a zero projection. Let $b_{\mathbf c}$ be the actual $z$-Kummer class of $T_{\mathbf c}$ under the physical diagonal $A_{\mathbf c}[z]=E[p]$. These lie in the same group $H_n$ over $K$, with transverse conditions at all $j$ marks and usual conditions elsewhere. Their restrictions to $U$ are the $p$-Kummer images of $(p/z)T_{\mathbf c}$. They are zero exactly off those full directions attaining the minimum $\rho$.

In the integral point lattice,
$$
 p^{j-1}W=\sum_{\mathbf c} B_{\mathbf c}.
$$
Indeed each nonzero rational character has full support and is retained by exactly one norm, which acts on it by $p^{j-1}$. In $k$ choose $0\le h_i\le e-1$ for $2\le i\le j$, with $H=\sum h_i\le D=(j-1)(e-1)-w-1$. Apply the integral operator $F=X_1^{D-H}\prod_{i=2}^j X_i^{h_i}$. Dividing the result by $p^{j-2}$ still gives a sum of integral points and an exact equality to $pFW$. In fact, on the direction $\mathbf c$ the exponent of $X$ in $FB_{\mathbf c}$ is at least
$$
 D+\rho=(j-1)e-1.
$$
After division by $p^{j-2}$ the result equals $(p/z)T_{\mathbf c}$ multiplied by
$$
 \frac{X^{(j-1)e-1}z}{p^{j-1}}
 \,\prod_{i=2}^j\left(\frac{s^{c_i}-1}{X}\right)^{h_i}.
$$
The first factor is the same cyclotomic unit at every direction. The other factors have residual product $\prod c_i^{h_i}$. The reduction of the whole point modulo $p$ only sees this unit modulo $X$. Since $E[p](U)=0$, Kummer and restriction–inflation give the global relation
$$
 \sum_{\mathbf c}\left(\prod_{i=2}^j c_i^{h_i}\right)b_{\mathbf c}=0 .
$$

Expand the vector-valued function in the character basis $\prod c_i^{d_i}$ of $(k^\times)^{j-1}$. A coefficient survives only when the sum of the representatives $h_i\in[0,e-1]$ of $-d_i\bmod e$ exceeds $D$. For a surviving term put $u_i=e-1-h_i$. Then $\sum u_i\le w$, and $d_i\equiv 1+u_i\bmod e$. Hence there is a unique global polynomial $P$ with coefficients in $H_n$ and total degree at most $w$ such that
$$
 b_{\mathbf c}=(c_2\cdots c_j)P(c_2,\ldots,c_j).
$$
The uniqueness uses $w<e-1$. In particular $w=0$ gives one fixed global class up to the displayed units. More generally the polynomial is nonzero and the number of its zeros on the full torus is at most $w e^{j-2}$, by the grid form of the polynomial zero bound (successive division in one variable proves this bound). Thus at least $e^{j-2}(e-w)$ of the full directions attain the exact minimal order, in one fixed simultaneous conductor.

## A true old-coefficient lift of the first new-coordinate class

Use the genuine normalized old two-circle array of the conductor removal calculation. Let its old excess order be $w<e/2$, with the new prime $t$ detecting its primitive finite class. Assume all the mixed array norms to full directions have order at least $w+1$ before removal of the last compulsory factor. Then their minimum $\rho$ equals $w+1$. The global polynomial above, in its two-coordinate form, says $b_c=\sum_{i=1}^{\rho} c^i v_i$. The physical singular value at $t$ of $v_1$ is nonzero, by the exact complete-parent reduction. Here we may take $p\ge7$ so $\rho+1<e$.

Let $Z_i$ be continuous cocycles representing the $v_i$ in $H^1(K,V)$ with $V=E[p]$. Use $k[\epsilon]/\epsilon^2$ for each faithful length-two coefficient with the split basis from [the study-prime local descent](R1082-integral-study-prime-local-descent-and-signed-duality-on-the-faithful-norm-label.md). Its $G_K$ action is $\rho_E(g)(1+\epsilon(d_{\rm old}(g)+c d_t(g)))$. The $z^2$-Kummer class of the genuine point $T_c$ provides a cocycle $A_c+\epsilon B_c'$ with bottom class $b_c$. Subtracting an actual global coboundary, arrange $A_c=\sum_i c^i Z_i$ as cochains. This is allowed because any correction in $V$ lifts to this length-two vector space. Let $a_c=e^{-1}c^{-1}$ and use multiplicative orthogonality. Coefficient extraction gives the cochain identities
$$
 \sum_c a_c A_c=Z_1,\qquad \sum_c a_c c A_c=0.
$$
Therefore $Z_1+\epsilon\sum_c a_c B_c'$ is a genuine cocycle for the pure old length-two coefficient: the extra term $d_t\cup\sum a_c cA_c$ in the differential vanishes identically.

At each old marked place $d_t=0$, so the classes being added have the actual same local coefficient and local condition. The same argument works at places of bad reduction where the chosen local characters vanish. At good places away from $p$ and the marks, each input is unramified on inertia; common restriction and the cochain addition preserve this. At a study place, pass to the common unramified splitting field of the characters. There all the coefficient systems are the same constant labels, and the new restriction is an actual linear combination of true finite classes. Reflection by the integral normal-basis descent gives the finite condition on the old system. More generally the same restriction argument at unramified bad places applies when the residual local cohomology vanishes as in the norm-kernel construction. At $t$ we impose the relaxed condition. Thus $v_1$ has a pure old length-two lift usual at every place other than $t$.

If the old group contains an independent same-sign test $a_0$ with a true opposite-sign $z^2$-Selmer lift $a$, the standard commutator prescription can impose jointly $y(t)\ne0$, $a_0(t)=0$, $a(F_t^2)=\epsilon v$ nonzero in the required Frobenius line, and zero evaluation of every old opposite-sign residual class. All residual readings are compatible by the two signs and the independence of $a_0,y$. The inert new prime is chosen after these tests. At $t$ the local pairing of $a$ with the pure old lift of $v_1$ is then nonzero: its finite socle pairs with the nonzero tame value of the opposite Frobenius eigenline. All other places pair to zero by the actual usual conditions. This contradicts reciprocity. Consequently the assumption that every mixed norm had order at least $w+1$ fails for this choice of $t$, even when the old opposite-sign space has positive dimension. Some new full branch has excess at most $w-1$ and total residual dimension is preserved. The argument requires the independent old length-two test. It does not assert that a balanced residual group always supplies one.
