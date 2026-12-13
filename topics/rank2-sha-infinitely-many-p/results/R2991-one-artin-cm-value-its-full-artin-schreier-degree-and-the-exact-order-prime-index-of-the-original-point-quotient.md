# R2991 — One Artin CM value, its full Artin–Schreier degree, and the exact order-prime index of the original point quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-artin-cm-value-its-full-artin-schreier-degree-and-the-exact-order-prime-index-of-the-original-point-quotient.md)。以下保留全部证明正文。

# One Artin CM value, its full Artin–Schreier degree, and the exact order-prime index of the original point quotient

Let $K=\mathbf Q(\sqrt{-3})$, let $p>3$ be sufficiently large, and use a regular order-$p$ split conductor $q$ of [the Eisenstein CM comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md). Write $F/K$ for the cyclic ring-class subextension, $\Delta=\langle\sigma\rangle$ for its order-$p$ group, and $\Theta$ for the actual two-source Heegner point quotient of zero augmentation. Fix a place $\mathfrak p$ of $K$ over $p$, write $O=\mathcal O_{K,\mathfrak p}^{\wedge}$ and $k=O/p$. Both splitting types of $p$ are allowed.

Choose the identity first-edge label. Let $b$ be its single coefficient in the undepleted weight-one Artin CM table $B_1$, and $c$ its coefficient in the undepleted weight-one Eisenstein CM table $C_1$. Each is an algebraic number in $F$, given by the prescribed old-weighted CM sum over that label. Put $L=\mathcal O_F\otimes_{\mathcal O_K}O$; it is the degree-$p$ unramified étale algebra, either a local ring or a product of $p$ copies of $O$. Choose the generator of its cyclic action compatibly with the labels, allowing inversion. Write $v_\lambda$ for the normalized valuation of the primitive component at the place over $\mathfrak p$ of $K(\mu_p)$, so $v_\lambda(\zeta_p-1)=1$.

If $b=0$ the entire original point quotient vanishes. Otherwise set $m=\max\{s:b\in p^sL\}$. In $L/pL$ choose $u$ with $\sigma u=u+1$. There is a unique polynomial $B_0(X)\in k[X]$ of degree $d<p$ with
$$
                     B_0(u)=p^{-m}b\bmod p .
$$
Then
$$
               d\le p-2,\qquad
               v_\lambda\Theta=(p-1)m+p-1-d.                              \tag{1}
$$
The definition makes sense also when $\mathfrak p$ splits completely in $F$. When it is inert, $m$ is just an ordinary valuation of the indicated single CM number in the unramified local field. Replacing $u$ by another solution, or reversing the generator, leaves $d$ unchanged.

On a short retained conductor pair ($p=P^+(q-1)>X^\beta$, $q\asymp X$ and $2/3<\beta<0.6759$) the global toric norm estimate yields
$$
 m=0,\qquad
 d\ \ge\ p-1-\frac{(p-1)(\log q-\log\log q+O_\beta(1))}{4\log p}.         \tag{2}
$$
In particular $d>(5/8+o(1))(p-1)$, with a strict asymptotic improvement over $5/8$ for each fixed $\beta>2/3$. At the top permitted degree $d=p-2$ the usual group $\Sha(A/\mathbf Q)[p^\infty]$ vanishes. A one-trace sufficient condition on the original value itself is
$$
              \operatorname{Tr}_{(L/pL)/k}(u\,\bar b)\ne0.                \tag{3}
$$
In this condition there is no division of $b$ by $p$. It tests $v_\lambda\Theta=1$, also away from the short family. The Selmer implication here uses the short regular conductor theorem.

## Descent and the integral normal basis

Both scalar form and old test in each table are defined over $K$. An element of $G_K$ acts on first edges through the projective split-CM torsion ratio at $q$. Its order-$p$ quotient is the ring-class character for $F/K$. Indeed for a prime principal ideal away from the old and new levels the CM Frobenius is its generator times a sextic unit; the unit disappears in the order-$p$ ratio. Artin reciprocity gives the same quotient for all automorphisms. Consequently the coefficients of each table belong to $F$ and, in cyclic order, are the $p$ Galois translates of the identity coefficient. Integrality at $\mathfrak p$ follows from good reduction and the prime-to-$p$ old and $q$ isogenies, outside fixed old denominators. In particular $b,c\in L$.

The field trace of $b$ is the zero augmentation of $B_1$. The field trace of $c$ is a unit by regularity of $C:y^2=x^3+25$ and the nonzero old Eisenstein test. The conjugates of $c$ form an integral normal basis of $L$ over $O$. To check this modulo $p$, the identity $(\sigma-1)^{p-1}=\sum_{i=0}^{p-1}\sigma^i$ shows $(\sigma-1)^{p-1}\bar c\ne0$. In a $p$-dimensional vector space with $(\sigma-1)^p=0$, the resulting length-$p$ chain is a basis. Lift its determinant to $O$ to prove the claim.

Let $I=(\sigma-1)\subset O[\Delta]$. The normal basis map $r\mapsto rc$ identifies $O[\Delta]$ with $L$. Taking the identity coefficient of the table equality $B_1=(B_1/C_1)C_1$ shows that $b$ is the image of $B_1/C_1$ or its inversion, according to the convention for coefficient translation. By [the full CM and point identity](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md), it is the image of $\Theta$ up to inversion, a group translate and a fixed nonzero algebraic scalar which is a unit at all sufficiently large $p$. These operations preserve the $I$-adic filtration and divisibility by $p$. The primitive specialization identifies $I$ with $(\zeta_p-1)O[\zeta_p]$, and identifies each $I^j$ for $j\ge1$ with $(\zeta_p-1)^jO[\zeta_p]$. Indeed the kernel of specialization on the full cyclic group ring is the multiples of the norm element, with zero intersection with $I$, and specialization of the full ring is onto. Thus for the trace-zero original coefficient the valuation $v_\lambda\Theta$ is exactly its depth in the filtration $(\sigma-1)^jL$. If $b=0$ the normal basis identification gives the stated vanishing.

## The additive coordinate in the residue algebra

The image of $\sigma-1$ in $L/pL$ is the trace-zero subspace, by the regular-module description. Since the scalar $1$ has trace $p=0$, a solution of $\sigma u-u=1$ exists. It satisfies $u^p-u\in k$. At any geometric point of this étale algebra the $p$ translates of $u$ give $p$ distinct values; hence $1,u,\ldots,u^{p-1}$ are a basis, by Vandermonde. This proves the polynomial representation and works in the split product as well as in the finite field. A different solution differs by a scalar in $k$, and changing $\sigma$ to $\sigma^a$ permits $u/a$ as coordinate.

On polynomials of degree at most $p-1$, the operator $\sigma-1$ is $f(X+1)-f(X)$. It lowers each positive degree by exactly one. A polynomial of degree $d$ therefore has depth $p-1-d$ under $\sigma-1$ on the regular module. Trace zero means degree at most $p-2$: the trace is $(\sigma-1)^{p-1}$. After dividing $b$ by its maximal power $p^m$, the residual depth is $j=p-1-d\in[1,p-1]$. For a trace-zero integral group-ring coefficient which is nonzero modulo $p$, this is also its exact primitive valuation. In fact the image of $I^j$ under primitive specialization is $\lambda^j O[\zeta_p]$, and reduction on $I$ identifies $I/pI$ with $\lambda O[\zeta_p]/\lambda^p O[\zeta_p]$ since $p$ is a unit times $\lambda^{p-1}$. The image of $I$ modulo $p$ in the full group ring is faithful since $I$ is saturated by augmentation. Finally $p^m$ contributes $(p-1)m$ to the valuation, proving (1). The trace in (3) is nonzero precisely when $\bar b$ has degree $p-2$, since multiplying by $u$ then yields degree $p-1$. Independence of the choice of $u$ also follows directly from $\operatorname{Tr}\bar b=0$.

## The known norm budget and its consequence for this polynomial

On the retained short family write $H=K(\mu_p)^+$ and $J_A,J_C$ for the augmentation varieties of $A,C$ over the reflection subfield. At the order prime the [relative usual order identity](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md) gives
$$
     2v_\lambda\Theta
      = \ell_{H,w}\Sha(J_A/\mathbf Q)_w
         -\ell_{H,w}\Sha(J_C/\mathbf Q)_w
      \le v_p\#\Sha(J_A/\mathbf Q).
$$
The normalized relative valuation is unchanged under $K(\mu_p)/H$ at $p$, and a component length is bounded by the total rational $p$-valuation. By [the global toric norm bound](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md), the last valuation times $\log p$ is at most $(p-1)(\log q-\log\log q+O_\beta(1))/2$. This is the existing archimedean and integral estimate for the full finite group. Its consequence here is (2) for the actual additive polynomial: the valuation is strictly less than $p-1$ for all sufficiently large retained pairs, forcing $m=0$.

Finally the [original alternating presentation on this actual point lattice](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md) identifies the ideal of $\Theta$ with the original Selmer Pfaffian. For $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$ its mod-$p$ augmentation order is at least $s_p/2$, since the alternating presentation at augmentation has zero residual constant matrix in its minimal presentation and each Pfaffian term has $s_p/2$ entries. Thus residual order one implies $s_p=2$, the reverse bound coming from the two independent known rational points. The Kummer exact sequence then gives $\Sha(A/\mathbf Q)[p]=0$ and hence vanishing of the entire usual primary. Showing the top degree, or just (3), at infinitely many different $p$ remains open.
