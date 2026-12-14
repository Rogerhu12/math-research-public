# R4328 — Opposite growing mixed directions contribute only one actual capitulation kernel to the full rank-zero transgression bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-opposite-growing-mixed-directions-contribute-only-one-actual-capitulation-kernel-to-the-full-rank-zero-transgression-bound.md)。以下保留全部证明正文。

# Opposite growing mixed directions contribute only one actual capitulation kernel to the full rank-zero transgression bound

Use the fixed $389\mathrm a1$ rectangle, the rank-zero coefficient curve $B$, the common base $L$, and the two independent Heegner heights of [the two-direction theorem](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). Keep the notation $G=G_n=C_{p^n}^2$, $\Delta=C_2^2$, $W=B(J_n)\otimes\mathbf Z_p$ and $W_0=B(L)\otimes\mathbf Z_p$. Let $\mathcal S$ be the finite stable collection of homogeneous point directions containing the two Heegner axes in [the finite-direction saturation theorem](../notes/2026-12-14-only-the-integral-saturation-of-finitely-many-homogeneous-point-directions-can-support-unbounded-rank-zero-transgression.md), and write $t=|\mathcal S|$. A pure axis is a singleton orbit under $\Delta$. Each mixed orbit $o$ consists of two opposite slopes. The actual kernels
$$
 K_{\ell,n}=\ker\big(\Sha(B/L)[p^\infty]\to\Sha(B/D_{\ell,n})[p^\infty]\big)
$$
are equal for $\ell$ in the same orbit: the common base primary is the original $\Sha(E/\mathbf Q)[p^\infty]$ with $\Delta$ acting by its character $(-,-)$. Denote the common subgroup by $K_{o,n}$. Then for $e(H)=\log_p\exp H$, $e(0)=0$,
$$
 e\big(H^2(G,W)^\Delta\big)
 \ \le\ (t-1)e\left(\ker\left[\bigoplus_{o\in\mathcal S/\Delta}K_{o,n}
                            \xrightarrow{\sum}\Sha(E/\mathbf Q)[p^\infty]\right]\right)
                  +O_{p,\mathcal S}(1).                                      \tag{1}
$$
Thus an automatic anti-diagonal relation from a conjugate pair, even one of arbitrarily large order, can be removed from the bound for the *entire* rank-zero transgression. In particular if the two pure kernels are bounded and there is at most one orbit of mixed directions with unbounded true point rank, the full group on the left has bounded exponent. The size of the single remaining cap subgroup is unrestricted in this conclusion. All computations concern the actual integral point lattices, including the saturation inside each pair.

## Cohomology of the saturation of a single mixed orbit

For $o=\{\ell,\ell'\}$ write $V_1,V_2$ for its actual point groups over the two cyclic fields, $S_o=V_1+V_2$, $T_o=W\cap(S_o\otimes\mathbf Q_p)$, and $C_o=T_o/S_o$. For a pure orbit put $S_o=T_o=V_\ell$ and $C_o=0$. The proof of the invariant-saturation formula in [the relation bound](../notes/2026-12-14-an-upper-bound-for-rank-zero-transgression-by-relations-among-actual-capitulation-kernels-and-an-exact-test-for-growing-mixed-point-directions.md) works for the mixed pair alone. Indeed its argument with the kernel of $V_1\oplus V_2\to S_o$ only uses the bounded trace modulo $p^nW_0$ on each of these two mixed directions. Thus there is a $\Delta$-equivariant bounded-kernel, bounded-cokernel map
$$
 \{(a,-a):a\in K_{o,n}\}\ \longrightarrow\ C_o^G.                       \tag{2}
$$
Each reflection swaps the entries and acts as $-1$ on the underlying $a$. Their product fixes each entry and acts as $+1$. Hence the source of (2) has character $(+,+)$.

Let $h,h'$ generate the perpendicular directions of the two slopes. Both $h-1$ and $h'-1$ kill $C_o$ integrally: either sends a point in $T_o$ into the other actual branch by its rational character support. For $b$ fixed with $p^b\Gamma\subset\langle h,h'\rangle$, $I_b C_o=0$. The operator
$$
 P_b=\prod_{i=1}^2(1+g_i+\cdots+g_i^{p^b-1})
$$
therefore maps $C_o$ into $C_o^G$. Average $P_b$ over the reflections (divide by four) to take this map equivariantly. It has augmentation $p^{2b}$ and hence acts on cohomology by that scalar. Only the trivial coefficient-character summand of $C_o^G$ can have unbounded order. For a $G$-trivial module $A$ with trivial $\Delta$ action, $H^1(G,A)=\operatorname{Hom}(G,A)$ has the two pure nontrivial reflection characters and no $(-,-)$ summand. In degree two the universal coefficient sequence has outer terms $\operatorname{Ext}_{\mathbf Z}^1(G,A)$ and $\operatorname{Hom}(\bigwedge^2G,A)$. The former carries the two coordinate characters and the latter the determinant character $(-,-)$. In particular the invariant part is zero. Exactness of taking reflection characters at odd $p$ and the bounded errors in (2) give
$$
 e(H^1(G,C_o)^{(-,-)})=O(1),\qquad e(H^2(G,C_o)^\Delta)=O(1).         \tag{3}
$$

There is a natural inclusion $H^1(G,T_o)\hookrightarrow H^1(G,W)$ because $T_o$ is saturated and $(W/T_o)^G=0$. The Weil–Châtelet restriction kernel for $J_n/L$ is locally trivial. Indeed local norms from the full local tower are surjective on completed points, by composing the same cyclic norm surjections used for each direction: at $p$ ordinary nonanomaly persists after each ramified or unramified $p$-power step, and away from $p$ the extensions are unramified with the old component orders prime to $p$. Thus $H^1(G,T_o)$ is an actual subgroup of $\Sha(E/\mathbf Q)[p^\infty]$, with the single character $(-,-)$. The map $H^1(G,V_1)\oplus H^1(G,V_2)\to H^1(G,S_o)$ has bounded-exponent cokernel by the old relation calculation giving (2). Its image in $H^1(G,W)$ is just $K_{o,n}$. Now (3) and the cohomology sequence for $C_o$ show
$$
 K_{o,n}\ \subset\ H^1(G,T_o)\ \subset\ \Sha(E/\mathbf Q)[p^\infty],
 \qquad e(H^1(G,T_o)/K_{o,n})=O(1).                                     \tag{4}
$$
For a pure direction (4) holds with equality. This use of saturation to inject into actual base classes removes the potential extra first-cohomology components of a finite gluing module.

## Old classes that vanish on a whole saturated pair

For each mixed orbit the kernel
$$
          H^2(G,W_0)\longrightarrow H^2(G,T_o)                          \tag{5}
$$
has bounded exponent in *every* reflection character. To check this, regard an old class as a homomorphism $f:G\to W_0/NW_0$, where $N=p^n$. Restriction to the cyclic subgroup generated by $h$ shows that $f(h)$, lifted to an old point $P$, is a norm $N_h w$ of an actual $w\in T_o$. This is exact after absorbing an element of $NW_0$ into that norm. On every nontrivial character exclusive to the first line the norm of $h$ acts by $N$. Since $P$ is an old point, $w$ has zero component on all those characters. Every remaining component belongs to the second line, including all intersections of the two lines. Consequently $w$ lies in $V_2$, by saturation of invariants.

In that second line $h$ maps onto a subgroup of its cyclic Galois group of index $d$, with $d$ also the size of its kernel on the degree-$N$ group. Thus $P=d\,N_{\mathrm{sub}}w$. Tracing this equality through the quotient of order $d$ gives $dP=d\,N_{\mathrm{full}}w$. Cancellation in the torsion-free old lattice shows $P$ is the *full* point norm down the other mixed direction. The same argument applied to $h'$ makes $f(h')$ such a full norm down the first direction. Both are in $p^{n-O(1)}W_0$ by the actual mixed-height bound. Since $h,h'$ span a subgroup of fixed finite index in $\Gamma$, the full old homomorphism is killed by a bounded scalar. This proves (5) and includes pairs with slopes arbitrarily close to a coordinate axis for the fixed study prime.

## Combining all orbits

Put $S_*=\sum_o T_o$, $S=\sum_\ell V_\ell$, $T=W\cap(S\otimes\mathbf Q_p)$ and $C_*=T/S_*$. The natural surjection $\bigoplus_o C_o\to S_*/S$ has uniformly bounded kernel. For a relation modulo $S$, subtract entries in $\bigoplus S_o$ with the same sum to obtain an exact relation among the $T_o$. The rational components of its entries are confined to a fixed layer $J_b$ containing all intersections between lines from distinct orbits. The integral entries then lie in $W_b$. Inside each $T_o\cap W_b$ a fixed scalar puts them into $S_o$, by the character decomposition at this one fixed level. This proves the claim, with the finitely many small levels absorbed. By (3) it gives bounded exponent on $H^2(G,S_*/S)^\Delta$; cohomology of a group of bounded order used as coefficient is killed by that same order. By the finite-direction saturation theorem the integral sum $S$ already has bounded image in $H^2(G,W)^\Delta$. Hence so does $S_*$.

We next compare $C_*^G$ with the relation group in (1). One still has
$$
 C_*^G=\ker(H^1(G,S_*)\to H^1(G,W)).
$$
For $U_*=\ker(\bigoplus T_o\to S_*)$, all relation entries lie in the same bounded old layer by rational intersections, and the lattice stabilizes. For $n\ge b$ its trivial lattice is $\{(P_o)\in W_0^{\mathcal S/\Delta}:\sum P_o=0\}$. Its other rational components contribute only bounded cohomology after the fixed norm projection, as in the relation bound for individual lines. Thus $H^1(G,U_*)$ is bounded. An element of $H^2(G,U_*)$ vanishing in all $H^2(G,T_o)$ can, after bounded scaling, be viewed as a tuple of old homomorphisms $G\to W_0/NW_0$ summing to zero. By (5) its mixed-orbit entries have bounded order. The remaining two homomorphisms factor through the respective pure coordinates by restriction to their perpendicular subgroups, acting trivially on the pure lattices. Their sum vanishes, so both vanish. This bounds the second-cohomology relation kernel. The long exact sequence now compares $C_*^G$ up to bounded error with the relation group among the subgroups $H^1(G,T_o)$ of the *same* old usual primary. By (4) these subgroups can be replaced by $K_{o,n}$ at bounded cost.

Finally $C_*$ is a quotient of $T/S$. Thus the integral nilpotence $I_b^{t-1} C_*=0$ and the fixed-norm calculation of the finite-direction relation bound give $e(H^2(G,C_*))\le(t-1)e(C_*^G)+O(1)$. Use the bounded image from $S_*$, and the fact that a bounded scalar multiple of any class on the left in (1) comes from $H^2(G,T)^\Delta$, to obtain (1). Formula (2) of the preceding relation bound identifies bounded mixed point rank with bounded true capitulation, yielding the stated consequence.

A possible relation between *different* orbits, or between a pure orbit and a mixed one, remains. The argument neither asserts that these subgroups of the original divisible primary are independent nor identifies an invariant rank-zero torsor of large order from arbitrary extra original Selmer classes.
