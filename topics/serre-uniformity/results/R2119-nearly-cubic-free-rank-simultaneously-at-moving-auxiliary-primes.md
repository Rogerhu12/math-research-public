# A nearly cubic free rank at each moving prime and a nearly quartic sum

Use the exact-level free good-Hecke span of [the simultaneous detection theorem](R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) on the original line differences over $M_r=\mathbf Q(\mathbf P(E[r]))$. Take its rational dimension $D_r$ after projection to exact level $rp^2$. Fix $0<\delta<1/7$ and put $R=(\log p)^\delta$.

**Theorem (proved).** For every sufficiently large actual exceptional prime $p$, simultaneously on all primes $R\le r\le2R$,
$$
                       D_r\ge r^{3-o(1)},\qquad
                       \sum_{R\le r\le2R}D_r\ge R^{4-o(1)} .
$$
The $o(1)$ is for fixed $\delta$ and is uniform in the curve. When the projective $r$-image is full we have $D_r\gg_\delta r^3/\log r$. These dimensions can all be realized independently over the compositum of the $M_r$ on one common marked curve. The assertion concerns an actual collection of Mordell–Weil points. The level and field vary with $p$.

## 1. Orders forced on the restricted span

Fix $0<\epsilon<1/2$. Use the subspace retaining only rotation orders $\ge r^{1-\epsilon}$ in the normalizer case as in [the high-order detection theorem](R2119-exponential-detection-after-deleting-all-low-rotation-orders.md), and the entire augmentation in the full case. Its exact-level image has an Eisenstein quotient of order $n$ with $\log n\gg_{\delta,\epsilon}r$. Put $a_s=v_s(n)$.

Apply §§2–4 of [the principal-order proof](R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md), using the exact level $rp^2$. The polynomial annihilating an inertia trace and the argument with the lowering twists only require this exact level, trivial nebentype, and nonsplit-normalizer invariance at $p$. They give at least $a_s$ distinct orders $d=s^j>2$ for odd $s$, and at least $\max(0,a_2-2)$ distinct orders $d=2^j>2$ for two. Every counted order gives a distinct rational Hecke factor in the indicated restricted span. The coefficient field of this factor contains $\mathbf Q(\zeta_d+\zeta_d^{-1})$.

In the full case every such factor contributes at least $r\varphi(d)/2$ by the irreducible dimension-$r$ augmentation. Since the sum of these degrees is $\gg(\log n)^2/\log(2+\log n)$ by the same Chebyshev argument as there, monotonicity proves the asserted full-case bound.

## 2. The two cyclotomic fields in a common factor

Suppose now that $r$ is itself exceptional. On a counted nonzero rational factor the Hecke field acts faithfully, and a generator of the rotations acts compatibly with this field. On extending scalars to $\overline{\mathbf Q}$ there is a common eigenvector. Its rotation eigenvalue is a primitive $t$-th root with
$$
                         t\mid r+1,\qquad t\ge r^{1-\epsilon}.
$$
Indeed the original map from the restricted span is equivariant and every good Hecke translate has the same restriction on its allowed characters. All Galois conjugate simultaneous eigencharacters occur. Therefore the rational dimension contributed is at least
$$
       [\mathbf Q(\zeta_t,\zeta_d+\zeta_d^{-1}):\mathbf Q]
          \ \ge\ \tfrac12\varphi(\operatorname{lcm}(t,d)).           \tag{1}
$$
This lower bound allows any overlap of the two fields.

Write $L=\log n$. If the primes $s\mid r+1$ account for at least $L/2$ in $\sum_s a_s\log s$, one of them has $a_s\log s\gg L/\log r$ since there are $O(\log r)$ such primes. Its largest witnessed order has $d\ge s^{a_s}/4$, so $\varphi(d)\ge d/2$ alone is eventually larger than $2r^3$.

Otherwise the sum over $s\nmid r+1$ exceeds $L/2$. For these primes (1) is at least $\varphi(t)\varphi(d)/2$. Uniformly in $r^{1-\epsilon}\le t\le r+1$ we have $\varphi(t)\ge r^{1-\epsilon-o(1)}$, using $t/\varphi(t)\le 2^{\omega(t)}=t^{o(1)}$ by the factorial bound for the product of distinct primes. On the primes under consideration the sum of the $\varphi(d)/2$ is $\gg L^2/\log(2+L)$ by applying the same Chebyshev argument to their part of $n$. This gives
$$
                     D_r\ge r^{3-\epsilon-o(1)}.
$$
Taking $\epsilon$ arbitrarily small proves the uniform assertion.

## 3. Independence on a single curve

Take the smooth complete modular curve with the same normalizer marking at $p$ and one line at every prime in the interval, i.e. the normalization with the auxiliary cyclic level equal to their product. It is geometrically connected by independence of the reductions of $\mathrm{SL}_2(\mathbf Z)$ at distinct primes and transitivity on each set of auxiliary lines. Forgetting all but the $r$-line gives a finite map to $Y_r$. The pullback on rationalized points of Jacobians is injective since the pushforward composite is multiplication by the degree.

For precision, the $r$-new quotient can first be embedded up to isogeny in $\operatorname{Jac}(Y_r)$ using the orthogonal complement of the old abelian subvariety under the canonical polarization. This splitting over $\mathbf Q$ respects good Hecke by self-adjointness. The exact-level summand is the image of a rational Hecke idempotent. After extending the fields of definition to the compositum, pull back each resulting rational vector space to the common Jacobian. All pullbacks commute with Hecke operators away from the combined level, and distinct $r$ have disjoint systems there by newform multiplicity one since their exact conductors differ. Thus the sum is direct, without any disjointness condition on the fields. The prime number theorem on $[R,2R]$ now gives the claimed sum bound.
