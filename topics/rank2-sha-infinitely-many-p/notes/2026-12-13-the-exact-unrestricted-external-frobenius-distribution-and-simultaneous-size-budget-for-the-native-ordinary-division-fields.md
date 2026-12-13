# The exact unrestricted external Frobenius distribution and simultaneous size budget for the native ordinary division fields

Fix a sufficiently large strong split study prime $p$ on $A=E_{225}$ over $K=\mathbf Q(\sqrt{-3})$. Put $F_b=K(A[p^b])$. Let $\mathcal E_b/F_b$ be the true translation extension of the original integral graph numerator, generated over the graph base with its fixed old translation by the [two actual chord values](2026-12-13-two-unpowered-chord-values-generate-the-full-ordinary-division-field-over-the-original-graph-base-at-its-exact-degree.md). The auxiliary fixed translation is unnecessary in the definition of $\mathcal E_b$. Write $\nu=\nu_p$ for the strict content, possibly infinite.

At a good prime $\mathfrak l\nmid p$ unramified in these fields let $p^{k_b(\mathfrak l)}$ be the order of the relative Frobenius at a place of $F_b$ above $\mathfrak l$ in $\mathcal E_b/F_b$. Its order is unchanged on conjugating the place. For $\nu<\infty$, $k\ge1$ and $b\ge\nu+k$, the natural density among **all primes of $K$** is
$$
 \Pr\{k_b\ge k\}
     =\frac{p^2}{p^3-1}\,p^{-2(\nu+k-1)}
                            \big(1-p^{-3(b-\nu-k+1)}\big).              \tag{1}
$$
For $\nu=\infty$ or $b<\nu+k$ this density is zero and the event is empty. For each fixed good $\mathfrak l$, $k_b(\mathfrak l)$ stabilizes as $b$ increases. The density for its eventual value $k_\infty$ to be at least $k$ is (1) with the final parenthetical factor replaced by one. For any finite set of sufficiently large study primes these finite-level and eventual statistics are independent.

## The precise ceiling at every good place

Fix the connected coefficient embedding and let $x=\psi_A(\mathfrak l)$, $y=\bar\psi_A(\mathfrak l)$ be viewed as $p$-adic units. Both are algebraic numbers of absolute complex value $\sqrt{\operatorname{Nm}\mathfrak l}$, so neither is a root of unity. If $y\not\equiv1\bmod p$, then $k_b=0$ for all $b$. Otherwise put
$$
 d=\min\big(v_p(x^{p-1}-1),v_p(y-1)\big),\qquad e=v_p(y-1).
$$
For the genuine primitive strict combination of the two fixed rational points, let $\eta$ be the valuation of its unramified Kummer localization in $\mathbf Z_p/(y-1)$, truncated at $e$ and set equal to $e$ for the zero class. Equivalently its order in this cyclic local quotient is $p^{e-\eta}$. Then for every $b$,
$$
                k_b(\mathfrak l)=\big(\min(b,d)-\nu-\eta\big)_+.        \tag{2}
$$
Use zero for an infinite $\nu$. This absolute ceiling concerns the original centered specialization at all depths. The [single raw graph vertex at a moving weight](2026-12-13-the-exact-distribution-of-the-missing-digits-of-one-original-graph-point-at-a-fixed-split-prime-through-the-entire-wild-tower.md) has a different residue statistic.

Indeed the [one-sided reference field formula](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) gives $\mathcal E_b=F_bD_{(b-\nu)_+}$. Over $K$ write the reference Frobenius on the affine one-sided module as $v\mapsto yv+t$. Changing the origin changes $t$ by a multiple of $y-1$. For $y\not\equiv1\bmod p$ there is an integral fixed point, so every power fixing the full torsion acts trivially on the reference translations. Otherwise $\eta=\min(e,v_p(t))$.

The residue degree $f_b$ in $F_b/K$ is the least common multiple of the orders of $x,y$ modulo $p^b$. For odd $p$, lifting a unit from its prime-to-$p$ order modulo $p$ gives $v_p(f_b)=(b-d)_+$. For example $v_p(x^{p-1}-1)$ gives the same valuation as the power by the exact order of $x\bmod p$. The relative Frobenius on the reference line is translation by
$$
                    t(1+y+\cdots+y^{f_b-1}).
$$
Since $y\equiv1\bmod p$, the geometric sum has valuation $v_p(f_b)$ by the lifting-the-exponent identity. Reduce this translation modulo $p^{(b-\nu)_+}$. If $v_p(t)\ge e$ its order is one since $e\ge d$, so truncation is valid. These observations give (2), including when $b\le\nu$.

If $k_\infty(\mathfrak l)>0$, the result implies
$$
  p^{\,k_\infty+\nu+\eta}\mid \#A(\mathbf F_{\mathfrak l}),\qquad
  \operatorname{Nm}\mathfrak l\ \ge\
                   \big(p^{(k_\infty+\nu+\eta)/2}-1\big)^2.             \tag{3}
$$
Indeed the exponent is bounded by $v_p(y-1)$ and the group order is the norm of $1-\psi_A(\mathfrak l)$. The second bound is Hasse's inequality. The divisors in (3) can be multiplied across distinct study primes detected by this same $\mathfrak l$. For a good inert rational $q$ under $\mathfrak l$, the Frobenius over $\mathbf F_{q^2}$ is $[-q]$, so their product actually divides $q+1$. In particular the exact sum of the detected digit costs $(k_\infty+\nu+\eta)\log p$ is at most $\log(q+1)$ at such an inert place.

## Counting without prescribing the external Frobenius

In the full CM torsion field the pair $(x,y)$ varies with Haar distribution in $(\mathbf Z_p^\times)^2$ at every sufficiently large split $p$. The primitive strict Kummer homomorphism on the absolute commutator surjects onto $\mathbf Z_p$, by the same reference field formula. Conditional on the abelian data, its affine coordinate $t$ is therefore Haar-uniform on $\mathbf Z_p$ at each finite precision. For finitely many study primes the CM pairs are independent by openness of the CM adelic image away from a fixed finite set. Over the abelian data the joint translation image is a closed subgroup of the product of the $\mathbf Z_p$ with surjective projections. The finite quotients have relatively prime orders, so this image is the whole product. These Haar computations give natural densities by finite Chebotarev for the conjugation-invariant conditions under consideration.

For each $j\ge0$ with $j\le b-\nu-k$, the contribution with $v_p(t)=j$ requires $y\equiv1\bmod p$ and $d\ge\nu+k+j$. This last threshold is strictly larger than $j$, so the true truncated local valuation in (2) equals $j$ here. For every $D\ge1$ one has
$$
 \Pr(y\equiv1\bmod p,\ d\ge D)=\frac{p^{-2(D-1)}}{p-1}.
$$
The two factors come from the principal parts of $x,y$ and the requirement that the tame part of $y$ equal one. Multiplying by $(1-p^{-1})p^{-j}$ and summing the disjoint events produces the geometric sum (1). Although $t$ depends on a choice of origin, $v_p(t)=j<e$ is invariant under a change modulo $y-1$ and under multiplication by a unit.

For the eventual statistic the undecided tail at cutoff $b$ requires $d\ge b$ and $y\equiv1\bmod p$. Those are finite congruences with density tending to zero. Upper and lower natural densities therefore agree with the limiting formula. The same approximation for a finite list of primes proves the asserted mixed independence. In particular these are unconditional frequency formulas for the actual relative residue degrees at a given study prime, including the all-zero case. Establishing that the formula has positive support for infinitely many different $p$ still requires control of the original strict classes.
