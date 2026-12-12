# R2466 — A strict Selmer rank bound from the initial length of an actual Heegner trace and growth along its new prime factors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-strict-selmer-rank-bound-from-the-initial-length-of-an-actual-heegner-trace-and-growth-along-its-new-prime-factors.md)。以下保留全部证明正文。

# A strict Selmer rank bound from the initial length of an actual Heegner trace and growth along its new prime factors

Let $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Use the marked Cartan modular curve, the map $f:X\to E$ and the class-number-one CM point of [the single-orbit construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Write $K=\mathbf Q(\sqrt{-3})$. We work outside the fixed small set of study primes there. A new auxiliary rational prime is inert in $F,K$, coprime to the levels, and $-1\bmod p$.

For a finite tuple of distinct auxiliary primes $\ell_1,\ldots,\ell_s$ let $C_s/F$ be the compositum of the degree-$p$ ring class quotients for the individual primes, $c_s=\prod_i\ell_i$, and
$$
 U_s=\operatorname{Tr}_{F[c_s]/C_s} f(x_{c_s}).
$$
Use compatible neighbors. Put $\lambda_i=\sigma_i-\sigma_i^{-1}$ for generators of the individual factors of $\operatorname{Gal}(C_s/F)$. Assume that $\prod_{i=2}^s\lambda_i^{p-2}U_s$ is nonzero in $E(C_s)/p$. Put
$$
 a_s=\max\{a:\lambda_1^a\prod_{i=2}^s\lambda_i^{p-2}U_s\ne0\bmod p\},
 \qquad b_s=p-2-a_s .
$$
The empty product is allowed. At $s=1$, $b_1=p-1-m$ for the residual cyclic orbit dimension $m$ of $U_1$. In all cases let $x_s$ be the descended Kummer class of the vector attaining $a_s$, and $\epsilon_s$ its complex-conjugation sign. Let $V_s$ be the subspace of $\operatorname{Sel}_p(E/\mathbf Q)$ whose restrictions to $F$ are zero at the primes of $F$ above every $\ell_i$. Write $k=\dim V_s$. Then
$$
 \begin{array}{c|c|c}
 \epsilon_s & \text{upper bound} &\text{attainable lower bound after adding }k\text{ primes}\\ \hline
 -1 & k\le b_s & a_{s+k}\ge a_s+k\\
 +1 & k\le b_s+1 & a_{s+k}\ge a_s+k-1 .
 \end{array}                                                       \tag{1}
$$
In the positive row, if $x_s$ does not lie in the restriction of $V_s$, then $k\le b_s$. The inequalities concern the actual Mordell–Weil points $U_{s+i}$, not only auxiliary global cohomology classes.

In particular, if the actual trace at a single inert conductor has $m>0$, then
$$
        \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)
                       \le b_1+2=p+1-m.                              \tag{2}
$$
Equality in (2) requires that the original rational Selmer localization at the conductor have rank one, $x_1$ have positive sign, and $x_1$ be an actual nonzero member of the strict rational Selmer kernel at that conductor. If the negative generator at $\ell_1$ satisfies the local nondivisibility hypothesis of the single-orbit construction, then $b_1$ is even and $x_1$ has positive sign. Formula (2) applies without this supplementary hypothesis.

## The class on the last surviving vector

The norm in each cyclic factor annihilates $U_s$ by the Hecke relation $a_{\ell_i}=0$. Since $\lambda_i=(\sigma_i-1)(1+\sigma_i^{-1})$, the last factor is a unit modulo $p$ in the cyclic group algebra. Thus $\lambda_i^{p-1}U_s=0\bmod p$. The vector at $a_s$ is invariant, by maximality in the first factor and the norm in the others. The groups $E(C_s)[p]$ vanish: $E[p]$ is absolutely irreducible over $F$ with nonabelian image for the indicated $p$, and $C_s/F$ is abelian. Inflation–restriction therefore descends the nonzero Kummer class uniquely to $H^1(F,E[p])$.

Complex conjugation sends $U_s$ to the negative of a translate. This is the same reversal of the odd split markings and action of the nonsplit Cartan normalizer at two as on the conductor-one orbit. The action on auxiliary markings is a ring class translation, since all the auxiliary neighbors have been taken with the old prime-to-conductor marking. Fixed cuspidal torsion was cleared in the choice of $f$. Equivalently, one may center the trace by half the translating exponent in each odd-order factor. Conjugation sends each $\lambda_i$ to $-\lambda_i$. The translate does not affect the invariant vector, so
$$
                      \epsilon_s=-(-1)^{a_s+(s-1)(p-2)}.             \tag{3}
$$
In particular, increasing the maximum by $\delta$ at the next prime changes the sign by the factor $-(-1)^\delta$.

The class $x_s$ is finite away from the conductor primes. At good places of residue characteristic different from $p$ this follows from inertia and unramifiedness of $C_s/F$. At places above $p$ use the surjectivity of the point norm in a finite unramified extension of good reduction: Lang's theorem gives surjectivity on the special fiber, and traces on the successive formal quotients are surjective. By local duality restriction on the local Weil–Châtelet group has zero kernel. At old bad places the same argument on the connected reduction leaves only component group orders, which are prime to these $p$. This also proves the finiteness assertion for an invariant derived point after adjoining another conductor prime.

## The inertia value if the first maximum does not increase

Write $A_s=\lambda_1^{a_s}\prod_{i=2}^s\lambda_i^{p-2}$. Choose a fresh admissible $q$ detecting the finite localization of $x_s$. Such primes and the simultaneous prescriptions below are given by [the two-sign Chebotarev calculation](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md). Every prime of $F$ over a rational prime inert in $F$ away from the conductor splits completely in $C_s$, since it is generated by a rational integer prime to the conductor. The new cyclic quotient is totally ramified at $q$. For $Z=A_sU_{s+1}$, reduction of the new neighbors and partial trace give
$$
           \overline Z=[(q+1)/p]\operatorname{Fr}_q
                                  (\overline{A_sU_s})\ne O.           \tag{4}
$$
Indeed $E(\mathbf F_{q^2})=E[q+1]$ from $\operatorname{Fr}_q^2=[-q]$. Nonzero reduction modulo $p$ of the old point gives a point of order $p$ on the right in (4). The argument covers $p^2\mid q+1$. The reduction relation for the Cartan curve and its compatibility with the old operators are as in [the extension of the residual orbit](../notes/2026-12-12-an-arbitrary-number-of-genuine-first-derivative-axes-from-one-residual-heegner-orbit-at-the-same-prime.md).

The new inertia acts trivially on the residue. Thus $Z$ is primitive in the $\mathbf Z_p[\zeta_p]$-lattice given by the kernel of the new norm on points: a multiple of its uniformizer would reduce to zero, contrary to (4). The kernel is saturated, so $\lambda_{s+1}^{p-2}Z\ne0\bmod p$ on the full group of points and $a_{s+1}\ge a_s$.

Suppose $a_{s+1}=a_s$. Put $D=\sum_{i=0}^{p-1}i\sigma^i$ in the new cyclic factor, where $\sigma=\sigma_{s+1}$, and $W=DZ$. On the norm kernel $D$ is a unit times $\lambda_{s+1}^{p-2}$. Modulo $p$ its action in this top degree differs by a nonzero scalar, since the next uniformizer power vanishes. Thus $W$ is invariant mod $p$, and its descended class has sign $-\epsilon_s$ by (3). We compute its singular value at $q$ without imposing a local condition on a higher derivative at the old first factor.

The identity $(\sigma-1)W=pZ$ holds in the point group. For a global division point $P$ of $W$, a representative of the descended cocycle on $g\in G_F$ is
$$
          gP-P-Q_g,\qquad pQ_g=gW-W,\quad Q_g\in E(C_{s+1}).
$$
The $Q_g$ exist by invariance and are unique because $E(C_{s+1})[p]=0$. This gives a cocycle restricting to the Kummer cocycle. On an inertia lift of $\sigma$ take $Q_g=Z$. Reduction of $gP-P$ is zero, since $g$ is inertia and reduction is equivariant. Consequently the inertia value reduces to $-\overline Z\ne O$ by (4). Reduction is injective on $E[p]$ at this good $q\ne p$. This gives a nonzero singular value on the sign $-\epsilon_s$ line. No singular formula at a repeated factor was used. The first derivative with fresh factor is the one for which the displayed exact identity has no lower-derivative division term. For the general repeated-factor correction in the separate self-CM two-curve construction see [the earlier strict-rank calculation](../notes/2026-12-11-repeated-inert-derivatives-the-exact-old-prime-correction-and-strict-rank-bounds.md).

## Growth forced by a strict positive class

If $\epsilon_s=-1$ and $V_s\ne0$, choose $0\ne z\in V_s$. The new prime $q$ can detect both $x_s$ and $z$, which have opposite signs. If the maximum did not increase, the preceding calculation would give a nonzero positive singular line at $q$. The positive finite line of $z$ pairs perfectly with it by local Tate duality. Indeed the finite space is self-orthogonal, the two signs for the stable prime of $F$ are orthogonal to one another under local duality, and each sign has one finite and one singular dimension. At the old conductor primes $z$ is zero; elsewhere both classes are finite. Global reciprocity would have exactly one nonzero term. Therefore $a_{s+1}\ge a_s+1$ for this choice of $q$. If $\epsilon_s=+1$, simply detect $x_s$, giving $a_{s+1}\ge a_s$ as before. All these choices allow infinitely many primes at each step.

At every step there is at most one fewer strict positive dimension, because a positive finite localization is one row. Thus the construction can be performed $k$ times with a strict vector available before each step. For the total gain define $h(+1)=0$, $h(-1)=1$. For each gain $\delta=a_{j+1}-a_j$ on these steps, (3) and the strict gain for a negative sign give
$$
                       \delta\ge1+h(\epsilon_j)-h(\epsilon_{j+1}).
$$
For a positive-to-negative transition the minimum is zero, for a negative-to-positive transition it is two, and for equal signs the gain is odd and at least one. Summing proves the last column of (1); its upper bounds follow from $a_{s+k}\le p-2$.

There is one refinement in the positive case. If $x_s$ is outside the restriction of $V_s$, choose a fresh $q$ detecting $x_s$ and killing the whole of $V_s$. For precision, restriction to the $p$-division field over $F$ is injective on these residual classes by the central scalar different from one. For independent classes the joint translation image over that field is a submodule of a sum of copies of the absolutely irreducible $E[p]$. It is the whole sum: any proper submodule is annihilated by a nonzero intertwining row over $\operatorname{End}_{G_F}E[p]=\mathbf F_p$, contradicting independence. Taking a lift of complex conjugation and multiplying by a translation permits any fixed-line evaluation in each positive coordinate on its square, since $2$ is invertible. Chebotarev, with Frobenius conjugate to complex conjugation on $FK(E[p])$, gives the indicated prime. Adjoining $K$ to the division field preserves injectivity and fullness, equivalently by the same central scalar and the normal quadratic extension of degree prime to $p$.

At this step the strict dimension remains $k$. If the gain is positive, applying (1) to the new tuple gives $k\le b_{s+1}+1\le b_s$. If the gain is zero, the new sign is negative and the negative row gives $k\le b_{s+1}=b_s$. This proves the refinement. For $s=1$ the original positive Selmer subspace has at most one row more than $V_1$, giving (2) and its equality conditions.

The earlier [quadratic Gauss-sum middle-derivative theorem](../notes/2026-12-10-a-nonzero-middle-cyclic-derivative-and-the-simultaneous-lattice-of-the-prime-order-heegner-traces.md) gives $b_1<(p-1)/2$ at the specified many inert shifted-prime pairs. In particular the starting proportion in the multi-prime orbit construction can there be taken strictly greater than one half. The new lower bound in (1) gives further increase controlled by the actual strict dimension. A bound $b_1\ll p$ at those pairs still permits the original positive Selmer space to have dimension four. To conclude the requested infinitude from (2) alone one would need sufficiently small initial deficits at infinitely many distinct study primes, or an independent exclusion of this remaining dimension.