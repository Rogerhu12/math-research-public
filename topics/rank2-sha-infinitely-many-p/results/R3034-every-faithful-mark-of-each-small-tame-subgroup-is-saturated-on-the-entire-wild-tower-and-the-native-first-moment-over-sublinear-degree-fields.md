# R3034 — Every faithful mark of each small tame subgroup is saturated on the entire wild tower and the native first moment over sublinear-degree fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-faithful-mark-of-each-small-tame-subgroup-is-saturated-on-the-entire-wild-tower-and-the-native-first-moment-over-sublinear-degree-fields.md)。以下保留全部证明正文。

# Every faithful mark of each small tame subgroup is saturated on the entire wild tower and the native first moment over sublinear-degree fields

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and use the fixed raw points $X_b\in A(L_b)$ of the [all-split integer theorem](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md). Here $p$ is sufficiently large and split in $K$, and the ratio $\kappa_b=\psi_A/\bar\psi_A\bmod p^b$ identifies $\operatorname{Gal}(L_b/K)=\Delta\times\Gamma_b$ with $(\mathbf Z/p^b)^\times$, where $|\Delta|=p-1$ and $|\Gamma_b|=p^{b-1}$. For a divisor $h>1$ of $p-1$ take the subgroup $H\subset\Delta$ of order $h$. Set $d=\varphi(h)$ and $F=L_1^H$.

For every $\epsilon>0$, uniformly over all such $h$ and all sufficiently large split $p$ with
$$
                  d\le(1-\epsilon)\frac{\log p}{\log\log p},             \tag{1}
$$
the orbit of $X_b$ generates a saturated copy of the entire faithful part of $\mathbf Z_p[H\times\Gamma_b]$ inside the global point lattice at every $b$. More precisely, apply the sum of the faithful $H$ idempotents to the orbit. Its reduction modulo $p$ has dimension $d p^{b-1}$, and its injection stays saturated in the absolute abelian point group modulo torsion. This statement selects every faithful character of $H$ at the given study prime.

In particular, restricting the **same** $\kappa_b$ to $\operatorname{Gal}(L_b/F)=H\times\Gamma_b$, the integer point
$$
 B_{b,H}=\sum_{u\in H\times\Gamma_b}[u]_{p^b}\sigma_{u^{-1}}X_b
                                                                        \tag{2}
$$
has order exactly $p^b$ modulo $[p^b]A(L_b)$ and modulo $[p^b]A(K^{\rm ab})$. The brackets indicate the least positive representative. All depths use one base field $F$ for that $p,H$. For each fixed $0<\delta<1$, a set of relative natural density $1-\delta$ among the split primes admits such a field with
$$
                      [F:K]\le (p-1)/(\log p)^\delta .                  \tag{3}
$$
Here the exact density refers to the explicit prime-divisor selection below. Other divisors can give the same bound.

## A simultaneous estimate from global heights

We use two properties of the actual $X_1$. Its canonical height satisfies $\widehat h(X_1)\le C\log p$ with an absolute constant for these fixed data. Its rational $\Delta$-orbit has a nonzero faithful part. The height bound follows from the isogeny at the first vertex, the fixed morphism and the bounded old trace as in [the integral-orbit height estimate](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md). For the **specified** direct point the [all-split global orbit square](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md) gives a full-rank orbit at $b=1$ on the first faithful $\Delta$-character. Rationally the $H$-restriction of this character is faithful as well.

For each prime $\ell\mid h$ select $t_\ell\in H$ of order $\ell$ and put
$$
             D_H=\prod_{\ell\mid h}(1-\sigma_{t_\ell}),\qquad
             Z=D_H X_1 .
$$
On characters of $H$ the product kills exactly the nonfaithful ones, and every surviving multiplier is a $p$-unit. In the group modulo torsion the rational span of the $H$-orbit of $Z$ has dimension exactly $d$. Indeed this cyclic rational representation is a quotient of the faithful factor $\mathbf Q(\zeta_h)$ and is nonzero. Its integral orbit lattice $M$ identifies with $\mathbf Z[\zeta_h]$.

Let $M'$ be the saturation of $M$ in this rational span inside $A(K^{\rm ab})$ modulo torsion. The fixed height gap for nonzero points there gives minimum squared length at least $\beta>0$. One can take the Euclidean height metric first on the rational span in $A(L_1)$, where the canonical-height pairing is positive definite on its realification. Any rational division in the absolute abelian group is then represented by the corresponding rational vector with precisely the same height. The uniform separation makes $M'$ a discrete lattice containing $M$. See [Baker and Silverman, Theorem 0.1](https://arxiv.org/abs/math/0312393).

There are $d$ independent translates of $Z$, each of height at most $4^{\omega(h)}C\log p$, by the triangle inequality for the square-root height. Their determinant bounds the covolume of $M$ from above. The Hermite constant in dimension $d$ is at most $C_0d$, hence the covolume of $M'$ is at least $(\beta/(C_0d))^{d/2}$. Consequently
$$
               [M':M]\le
           \big(C_1\,2^{\omega(h)}\sqrt{d\log p}\big)^d.                \tag{4}
$$
For completeness $h\le 2d^2$, by multiplying the inequalities $q^{a}\le\varphi(q^a)^2$ for prime powers other than $2$, with a factor two for $2$. Also $\omega(h)=o(\log h)$ as $h\to\infty$, since $h$ is at least the product of the first $\omega(h)$ primes. Under (1), uniformly in $h$, the logarithm of the base on the right of (4) is at most $(1+o(1))\log\log p$. Thus (4) is strictly less than $p$. This proves simultaneous $p$-saturation of the faithful $H$-orbit at depth one. The idempotents split already over $\mathbf Z_p$ since $h\mid p-1$. Each faithful idempotent applied to $Z$ gives a primitive vector in $M\otimes\mathbf Z_p$, hence a primitive vector in the global point quotient. The nonzero residual statement also holds for $X_1$ at each of these characters by the unit multiplier.

The covolume method and the averaged division bound for the full faithful tame orbit originate in [the global division-depth estimate](../notes/2026-12-12-the-global-division-depth-of-the-actual-faithful-tame-component-and-a-half-primitive-bound.md). Applying the height argument to the actual **subgroup orbit** changes its rational dimension to $\varphi(h)$. It bounds the entire index by less than $p$ in the growing range (1). The conclusions at a prescribed restricted mark and on sublinear-degree base fields use this uniform bound.

## The restricted integral orbit and the first moment

Let $\xi$ be any faithful $H$-character and $e_\xi$ its integral idempotent. The raw Hecke relation on this component gives
$$
       \operatorname{Tr}_{L_b/L_1}e_\xi X_b
                   \equiv a_p^{b-1}e_\xi X_1\bmod p .
$$
For $b=2$ the old parent has trivial $H$-component at $\xi$, since its old field is unramified at $p$ and $L_1/K$ has full inertia there. Each later two-step parent contributes a factor $p$ to the iterated trace. The ordinary eigenvalue $a_p$ is a unit. The depth-one vector stays primitive upstairs, already by its primitivity in the absolute abelian point group modulo torsion. Therefore the full $\Gamma_b$-norm of $e_\xi X_b$ is nonzero modulo $p$. In the cyclic group ring $\mathbf F_p[\Gamma_b]$ the norm spans the unique minimal nonzero ideal: writing $s$ for a generator it is $(s-1)^{p^{b-1}-1}$. The map from this group ring sending $1$ to $e_\xi X_b$ is injective modulo $p$, including in the absolute abelian quotient. This gives the integral saturated rank $p^{b-1}$ on this character. The $d$ summands are independent by the orthogonal idempotents. For the absolute quotient one can take any putative division at a finite level, or use that $A(L_b)/p\hookrightarrow A(K^{\rm ab})/p$ by the diagonal-scalar argument of the all-split integer theorem. All $p$-primary torsion of $A(K^{\rm ab})$ is divisible there, and $A(L_b)$ has no $p$-torsion.

In (2), modulo $p$, the terms on the wild subgroup have coefficient one. Writing $\omega$ for the Teichmüller character, the sum becomes
$$
          h\,e_{\omega|H}\operatorname{Tr}_{L_b/L_1}X_b\pmod p .
$$
This is nonzero by the preceding argument because $\omega|H$ is faithful. The point is primitive, giving its exact order modulo every $p^b$ as asserted. Here the trace lands in $L_1$ and its point is then viewed by inclusion in $L_b$.

## Density of the base fields

Write $L=\log x$. Among split primes $p$ in $[x,2x]$ consider primes $q\mid p-1$ in
$$
                    L^\delta<q\le L/(3\log L).
$$
These $q$ satisfy (1), for instance with $\epsilon=1/2$ for large $x$. The number of such divisors has limiting Poisson distribution of mean $\lambda=\log(1/\delta)$. Here is a direct count that also retains splitting in $K$. For any fixed $k$, count ordered distinct divisors $q_1,\ldots,q_k$ by primes $p\equiv1\bmod{3q_1\cdots q_k}$. The moduli are $\ll_k L^k$, so Siegel–Walfisz gives the relative main term $\prod_i(q_i-1)^{-1}$ on the split primes. The summed error tends to zero by using an arbitrarily large fixed logarithmic saving. Mertens' formula gives $\sum_q(q-1)^{-1}\to\lambda$ in this window, and the repeated-prime terms tend to zero since its lower endpoint tends to infinity. The $k$th factorial moment therefore tends to $\lambda^k$. Bonferroni inequalities followed by $k\to\infty$ give limiting probability $e^{-\lambda}=\delta$ of no such $q$ (or the factorial moments give the full Poisson law). The same estimates hold with either endpoint multiplied by a fixed positive constant. Therefore using $\log p$ in place of $L$ does not affect the limits. Dyadic summation gives relative natural density. The general Poisson model for divisors of shifted primes is studied by [Ford](https://doi.org/10.1093/imrn/rnaf079).

Taking $h=q$ proves (3), since $[F:K]=(p-1)/h$. Also, on a set of relative density one there are admissible $h$ growing without bound: for instance for each fixed $B$ the fraction admitting no $h>B$ tends to zero by letting $\delta$ decrease, and the usual diagonal selection gives the assertion. This last consequence only needs a saving tending to infinity.

Finally the full original numerator modulo $p^b$ is obtained from (2) by the remaining weighted sum over $(\Delta\times\Gamma_b)/(H\times\Gamma_b)$, with the corresponding reciprocal translates and weights. This further sum may annihilate a primitive restricted vector. The bound (3) reduces the degree of this outstanding descent; it does not prove the original primary finite at those primes.
