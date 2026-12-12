# R2407 — Two independent optimal auxiliaries lift every original residual Selmer class as an actual first difference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-independent-optimal-auxiliaries-lift-every-original-residual-selmer-class-as-an-actual-first-difference.md)。以下保留全部证明正文。

# Two independent optimal auxiliaries lift every original residual Selmer class as an actual first difference

Let $r$ be a sufficiently large prime, $S=\operatorname{Sel}_r(E/\mathbf Q)$ of dimension $s$, and $u_1,\ldots,u_b$ independent regular order-$r$ directions. Write $F/K$ for their elementary compositum, $G=\operatorname{Gal}(F/K)$, $V=G^\vee$ for the $\mathbf F_r$-valued character group, and $L$ for the reflection field. For $g\in G$ let $\tau_g=J(g-g^{-1})$ with $J=[\sqrt{-3}]$, acting on the restriction of scalars over $\mathbf Q$. A class of $\operatorname{Sel}(E/L)$ is viewed in $\operatorname{Sel}(E/F)$ by quadratic restriction when applying the individual $g-1$. Write $I$ for the augmentation ideal. Denote the linear first obstruction on $S$ by $D_u$ and define the contraction
$$
      d:V\otimes S\longrightarrow S^\vee,\qquad
                      u\otimes x\longmapsto D_u(x,-).
$$
For all the indicated support spaces there is an exact identification
$$
 \operatorname{Sel}_r(E/L)[I^2]/\operatorname{res}S
    \xrightarrow{\ \delta\ }\ker d,\qquad
       \delta y:g\longmapsto\operatorname{res}^{-1}(\tau_g y).
                                                                    \tag{1}
$$
The same harmless common scalar on all first differences does not change the kernel. Here $[I^2]$ means killed, over $K$, by all products $(g-1)(h-1)$. In particular if one of the $D_{u_i}$ is invertible, the quotient has dimension $(b-1)s$. If $b=2$ and both are invertible, **every** original residual class $x$, including either rational point class, has a lift $y$ in the actual usual $\operatorname{Sel}_r(E/L)$ with
$$
        \tau_{g_1}y=\operatorname{res} x,\qquad
        \tau_{g_2}y=-\operatorname{res}D_{u_2}^{-1}D_{u_1}x
                                                                    \tag{2}
$$
for the basis $g_i$ dual to $u_i$. This uses finite exponent $r$ even when the discrete first difference image from each cyclic subfield separately vanishes. All mixed directions in the compositum are allowed to have arbitrary obstruction. The two chosen optimal cyclic directions exist at every sufficiently large $r$ by [the rank-zero converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md).

## The actual two-step module on the compositum

Use the permutation module $R[r]$ for $R=\operatorname{Res}_{L/\mathbf Q}E$. Over $K$ it is $E[r]$ tensored with functions on $G$, with its translation action. The submodule $W=R[r][I^2]$ consists of affine-linear functions: a function whose every second difference is zero has additive first differences independent of the argument, so is constant plus a linear functional on $G$. The bottom $R[r][I]$ consists of constants and is the diagonal copy of $E[r]$. The quotient coordinates can be taken to be the first differences $\tau_{g_i}$; on affine-linear functions $g-g^{-1}=2(g-1)$, and $2J$ is invertible at $r$. They descend to $\mathbf Q$ since conjugation inverts $G$ and negates $J$. Equivalently $W$ is the sum of the pulled back two-step affine function modules on the $b$ cyclic quotients, with their bottom copies identified by addition. On a cyclic coordinate $u_i$ the restriction map on permutation lattices is composition of functions with $G\to\mathbf F_r$. It sends constants to constants and its first difference in direction $g$ is $u_i(g)$ times the first difference in its own generator direction. All coordinates have the same scale, since the same cyclic lattice, orientation rule and CM endomorphism are used.

The map $H^1(\mathbf Q,W)\to H^1(\mathbf Q,R[r])$ is injective and has image the classes killed by $I^2$ after restriction to $K$. Indeed over $K$ the relevant finite permutation modules and all their subquotients have filtrations by residual CM constituents of $E[r]$, none of which has invariants. This follows also from a central scalar $-1$ in the CM division group disjoint from $F/K$. Thus both the injection and the identification of its image can be checked via kernels of module maps in cohomology. More explicitly, map $R[r]/W$ into a finite direct sum of copies of $R[r]$ by all its second differences. The cokernel has no invariants over $K$, so this inclusion is still injective on $H^1$. Taking reflection invariants gives the assertion over $\mathbf Q$.

Give $W$ the local conditions pulled back from the actual Kummer conditions in $R[r]$. On its constant bottom the preimage is the ordinary local elliptic condition by injectivity of local restriction on Weil–Châtelet classes, dual to the local norm surjectivity in this regular tower. On each top coordinate it is the original local condition: applying $\tau_{g_i}$ gives a finite bottom class. Conversely if original finite top classes are prescribed, lift each one locally in its cyclic two-step sequence, using the elliptic point norm as in [the first obstruction computation](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md). Pull these lifts into $R$ by the corresponding intermediate restrictions and add them. The result is an allowed lift of the entire tuple, since local Kummer conditions are preserved by those maps. The kernel of the top map on allowed lifts is precisely the finite bottom condition in the sense of the preimage in bottom cohomology. This checks the local conditions also at $r$, the ramification primes, bad places and infinity.

To compute the global obstruction, choose unrestricted global cocycle lifts for each of the cyclic top classes, which exist by the locally trivial $H^2$ vanishing in the first obstruction computation. Add their pullbacks, and do the same with the chosen finite local lifts. The differences at the places add in the common bottom copy. Pairing them by the Weil pairing against any $z\in S$ gives exactly $\sum_i D_{u_i}(x_i,z)$ up to the common nonzero scalar of the top coordinate. Finite Poitou–Tate duality says that a global bottom correction puts the unrestricted lift in all local conditions if and only if every such sum is zero. Thus every tuple in $\ker d$ has an actual global finite lift and every finite lift gives such a tuple. Descent identifies the constant kernel with $\operatorname{res}S$. This proves (1); solving a single linear equation gives (2).

## First differences on the discrete group and its finite truncations

Now assume at least one direction, say $u_1$, is optimal. Put $P=\operatorname{Sel}_{r^\infty}(E/L)$ and $P_0=\operatorname{Sel}_{r^\infty}(E/\mathbf Q)$. Consider precisely those classes $y$ whose first differences $\tau_g y$, for every $g$, belong to $\operatorname{res}S$. Such classes have well-defined tensors $\delta y\in V\otimes S$: after restriction over $K$ the second differences vanish, and first differences add as functions of $g$. To see this in the discrete setting, $1+g^{-1}$ is invertible on $r$-primary modules for an odd-order $g$ and preserves the invariant socle; thus the condition on $\tau_g$ gives invariant killed-by-$r$ ordinary first differences. The kernel of $\delta$ is $\operatorname{res}P_0$ by global restriction and local norm descent. At precision $n$ let $Y_n$ be the tensors from such classes of order dividing $r^n$, and let $Y_\infty$ allow the whole discrete group. Write
$$
 U^{(n)}=r^{n-1}P_0[r^n]\subseteq S,\qquad U=(P_0)_{\rm div}[r].
$$
Then the exact tensor images are
$$
               Y_n=d^{-1}\operatorname{Ann}(U^{(n)}),\qquad
               Y_\infty=d^{-1}\operatorname{Ann}(U).             \tag{3}
$$
In particular $\dim Y_n=bs-\dim U^{(n)}$ and $\dim Y_\infty=bs-\dim U$. The case $n=1$ is (1).

Indeed for such a $y$ its multiple $ry$ belongs to $\operatorname{res}P_0$. On the optimal cyclic subfield $L_{u_1}$ one has $r\operatorname{Sel}_{r^\infty}(E/L_{u_1})=\operatorname{res} P_0$. Choose a cyclic $y'$ with the same multiple $ry$ in the full field. If $y$ is killed by $r^n$, so is $y'$ by injectivity of the intermediate restrictions. Then $y-y'$ is residual and still has invariant first differences, so contributes a tensor of $\ker d$ by (1). Conversely one may add any class in (1) and any such cyclic class. By [the finite-height orthogonal formula](../notes/2026-12-12-every-finite-height-elliptic-selmer-obstruction-is-the-orthogonal-of-an-actual-finite-tame-difference-image.md), $d$ carries the tensors from this cyclic $r^n$-part onto precisely $\operatorname{Ann}(U^{(n)})$. For the entire cyclic discrete group the corresponding image is $\operatorname{Ann}(U)$ by [the discrete orthogonal formula](../notes/2026-12-12-the-orthogonal-of-the-discrete-tame-image-is-the-original-divisible-selmer-subgroup-at-every-optimal-depth.md). This proves (3).

At maximal trace-space composites with $s>c$, the discrete tensors in (3) are already spanned by the cyclic subfield images by [the cyclic visibility calculation](../notes/2026-12-12-what-the-cyclic-subfields-see-inside-the-composite-of-independent-optimal-tame-extensions.md) and its dimension $bs-c$. If $s=c$ and $b\ge2$, all the individual cyclic differences are zero while the $(b-1)s$ independent first-order residual classes in (1) persist on the composite. This distinguishes the noncyclic lifting assertion from any estimate for the original corank.
