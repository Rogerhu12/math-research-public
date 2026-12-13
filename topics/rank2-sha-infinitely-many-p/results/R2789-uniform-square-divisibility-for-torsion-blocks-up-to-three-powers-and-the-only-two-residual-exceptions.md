# R2789 — Uniform square divisibility for torsion blocks up to three powers and the only two residual exceptions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-uniform-square-divisibility-for-torsion-blocks-up-to-three-powers-and-the-only-two-residual-exceptions.md)。以下保留全部证明正文。

# Uniform square divisibility for torsion blocks up to three powers and the only two residual exceptions

Take $A=E_{225}$ over $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large **split** $p$. Let $\xi\in\Sha(A/\mathbf Q)$ have order $p^m$, $X$ its torsor, and take any closed point of $X_K$, of arbitrary degree $d$. Write $b$ for its block size under equivalence by torsion differences, $e=d/b$ for the number of blocks, $B$ for one block field, $h=v_p(e)$ and $\nu=(m-h)_+$. Use the two $p$-adic CM characters $\Psi_1,\Psi_2$ of $A$. Put
$$
     B_j=K(\Psi_1/\Psi_2\bmod p^j),\qquad
     c=\log_p|\ker(\langle\xi_K\rangle\longrightarrow H^1(B_3,A))|.
$$
Here $B_j$ has degree $(p-1)p^{j-1}$ and $0\le c\le2$. Write $\xi_* =p^{m-1}\xi$ and let $L_p$ be the subspace of dimension at most one of [R2785](../notes/2026-12-12-the-unique-possible-rational-sha-line-with-a-subquadratic-p-torsion-block-and-its-exact-projective-field.md).

Then for **all** $m,e,d$ one has
$$
                    v_p(b)\ge 2\nu-1-c\ge 2\nu-3 .                 \tag{1}
$$
There is no prime-to-$p$ restriction on the block field degree. More precisely, if $v_p(b)<2\nu$, then $B\supset B_1$ and one of the following holds:

* $\xi_*$ maps to zero over $B_3$;
* $\xi_*\in L_p$ and $v_p(b)=2\nu-1$.

Thus outside these two residual exceptions one has $v_p(d)\ge h+2(m-h)_+$ even for a nonnormal field and arbitrary prime-to-$p$ degree. If $p\nmid e$, one can discard the first exception entirely. In that case the single possible saving of one power for a member of $L_p$ is attained at every thickness at which that residual member lifts to order $p^m$.

## Restriction along the projective fields

For $j\ge3$ restriction from $B_3$ into $B_j$ is injective on the image of $H^1(K,A)[p^\infty]$. We include the reason for the uniform cutoff. Write $K_a$ for the degree-$p^a$ principal part of $B_{a+1}$. These are the pure wild anticyclotomic layers, since the finite old factor of the CM ratio has prime-to-$p$ order. Passing between $K_{j-1}$ and $B_j$ costs only prime-to-$p$ degree.

At every new character of $K_a$ of order $p^a$ for $a\ge3$, the local conductor is $p^{a+1}$ and the angular kernel has size $p-1$. The old character is fixed, and the sign is positive: at the split pair the ramified epsilon product evaluates the twisting unit character at $-1$, hence is $+1$ for a pure wild character, while the original sign is positive. Away from $p$ the twist is unramified, with inverse values above split primes and trivial values on conjugation-fixed primes, since it has odd order. Apply [R2104](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) with $1/4<\delta<1/3$. All these central values are nonzero. The rank-zero theorem for the CM constituents, using the character decomposition as in [R2106](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md), gives equality of Mordell–Weil ranks over $K_2$ and $K_a$.

There is no $p$-torsion even over $B_{a+1}$ by the scalar subgroup. Thus the new group of points modulo the old one has order prime to $p$: any point whose $p$-multiple is old is fixed under the relative group by the absence of $p$-torsion. The first cohomology of the relative group with coefficients in points has zero $p$-part, since after $p$-completion the action is trivial on a torsion-free lattice. Inflation–restriction proves the asserted injectivity. Consequently restriction from $K$ to any $B_j$ on the given cyclic group loses at most $c$ powers, with the bound $c\le2$ by transfer. On either CM projection separately the same bound holds, because the two projections of the original rational class are interchanged by conjugation, including over every $B_j$.

## The two integral lengths of the translation image

We can take $\nu>0$. As in R2785 use the orbit divisor of the block over $B$ and its $b$-covering. The $p$-part $y$ of the zero-fiber cocycle is valued in $A[p^l]$ with $l=v_p(b)$. Its Weil–Châtelet image is $\xi_B$ up to the fixed sign convention. Over $F=B(A_{\rm tors})$ its restriction has image a subgroup $H\subset A[p^l]$ with $|H|\mid p^l$. This is the $p$-part of the orbit over $F$, which divides the block size by normality over $B$.

Each slot projection of $H$ has exponent at least $p^\nu$. Indeed corestrict $y$ to $K$. Its Weil–Châtelet image is $e\xi_K$ of order $p^\nu$ in **each** slot. Restriction on the coefficient cohomology over $K$ to $K(A_{\rm tors})$ is injective by the scalar involution. By the restriction–corestriction double coset formula the image on that subgroup in each slot is killed by the exponent of the corresponding projection of $H$. In detail the intersections in that formula are conjugates of $G_F$ inside $G_{K(A_{\rm tors})}$, and each conjugate restriction is killed by this exponent before summation and transfer. The two slots are individually stable under $G_K$.

Reorder the slots so their projection orders are $p^r,p^{r'}$ with $r\ge r'\ge\nu$. Let $p^s$ be the order of the kernel of projection onto the first slot. If $s\ge\nu$ then $l\ge r+s\ge2\nu$. Otherwise set $j=r'-s>0$. The subgroup $H$ is the inverse image of a graph on the common cyclic quotient of order $p^j$ of its two projections. This follows by dividing each projection by its intersection with $H$ on that axis. Since $H$ is stable under $G_B$, the two characters must agree modulo $p^j$ there. In particular $B\supset B_j$, $h\ge j-1$, and $H$ itself is stable under $G_{B_j}$.

Corestrict $y$ only to $B_j$. The second-slot order in coefficient cohomology is at most $p^{r'}$. To verify this, restrict further to $K(A_{\rm tors})$, which is injective for coefficient cohomology over $B_j$ by the central scalar $-I$ still present on both slots. Apply the same double coset argument. But the Weil–Châtelet image in that slot is $[B:B_j]$ times the second slot of $\xi_{B_j}$, of order at least $p^{\nu+j-1-c}$ whenever the exponent is positive. Thus
$$
                   r'\ge \nu+j-1-c,\qquad s\ge\nu-1-c .
$$
Together with $l\ge r+s$ this proves (1).

## The residual line and sharpness

Suppose the first exception does not hold. Then $c=0$. If $l<2\nu$ the preceding inequalities force $r=r'=\nu$, $s=\nu-1$, $j=1$ and $l=2\nu-1$. The same conclusion holds when $p\nmid e$: then $j=1$ from the field degree and no restriction loss occurs on $B_1$. The image of the corestriction to $B_1$ over the full torsion field lies in $H$, since $H$ is stable under $G_{B_1}$ and transfer on trivial coefficients sums values. Hence this corestriction is killed by $p^\nu$. Its multiple by $p^{\nu-1}$ is a class on the order-$p$ graph $p^{\nu-1}H$. Indeed reduction to this subgroup follows first over the torsion field, then over $B_1$ by the scalar involution on the quotient, or directly by inflation–restriction. Its Weil–Châtelet image is a prime-to-$p$ multiple of $\xi_*$ restricted to $B_1$. The graph projection argument of R2785 gives $\xi_*\in L_p$.

Conversely take $\xi_*\in L_p$. Over $B_1$ there is a point on its torsor whose orbit is a coset of the indicated graph of order $p$. Use a covering of the torsor of $\xi_*$ by $X$ with linear part $[p^{m-1}]$, obtained by pushout. Take any inverse image of the graph point. Over $B_1$ its orbit has at most $p^{2m-1}$ members, all differing by torsion. The number of blocks over $K$ therefore divides $p-1$. Its degree over $K$ is at most $(p-1)p^{2m-1}$, so the just-proved bound in the prime-to-$p$ case forces $v_p(b)=2m-1$ and $B\supset B_1$. Both sizes are now exact.

The remaining possible loss at arbitrary depth has accordingly been confined to the single tame point line and capitulation of the residual class over a fixed number of wild layers. The bound does not imply that every original class has an orbit with a loss.
