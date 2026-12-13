# R2864 — A fixed non-genus CM reading fails the first local norm test on a positive-density Frobenius class and its reflections generate almost linear tame obstruction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-non-genus-cm-reading-fails-the-first-local-norm-test-on-a-positive-density-frobenius-class-and-its-reflections-generate-almost-linear-tame-obstruction.md)。以下保留全部证明正文。

# A fixed non-genus CM reading fails the first local norm test on a positive-density Frobenius class and its reflections generate almost linear tame obstruction

Let $K=\mathbf Q(\sqrt{-3})$, let $D$ be the second imaginary quadratic field ramified at the good odd switched prime $l$, and use the fixed compact projective-level Shimura curve $X$ and its integral old cubic Brandt vector $f$. The auxiliary prime $w$ is chosen large, inert in both $K$ and $D$, outside the conductors and structural level. Fix the actual order-$w$ last ring-class subgroup $\langle\delta\rangle$ at local conductor $w^2$ in $D$. The construction of [the last-character function](../notes/2026-12-12-bounded-degree-cm-functions-in-an-exact-last-ring-class-character-with-the-entire-original-angular-field-retained.md) gives a genuine fixed function $F=\delta G/G$, up to component constants, with its marked original reading. A fixed extra Hecke annihilator at a finite set of angle primes as in [the simultaneous global norm construction](../notes/2026-12-12-one-global-norm-from-an-entire-original-angular-compositum-for-a-study-unit-multiple-of-the-cubic-brandt-reading.md) is allowed.

Fix two $K$-CM points $P,Q$ on one geometric component, unramified at $l,w$, specializing at the marked $l$ to positive vertices with $f(v_P)\ne f(v_Q)$. More precisely the point fields are unramified there. This applies to any prescribed original split packet pair with this nonconstant reading. Such $K$-CM pairs exist allowing prime-to-$l,w$ conductors: on a component on which $f$ is nonzero, the sums of $f$ on the positive vertices vanish by the graph Laplacian calculation, so there are two different readings. At $l$ the unramified quadratic torus fixes the vertex in its maximal-order embedding. Just as for the midpoint lifts in the ramified case, one can align this vertex to either prescribed positive vertex by rational weak approximation in the definite quaternion algebra and vary the away-$l$ adelic coordinates. At $w$ simultaneously require the maximal local order; the two local conditions are open. The corresponding CM points are sections with the indicated vertices and maximal local orders at $l,w$. This construction only uses existence of a nonconstant pair. It imposes no nonvanishing condition on an angular first derivative.

Write $x=F(P)/F(Q)$. If necessary take the fixed common power used to normalize $h$ so
$$
            v_l(x)=h(f(v_P)-f(v_Q))\ne0,\qquad
                       N_{\langle\delta\rangle}(x)=1.                \tag{1}
$$
Let $M$ be a finite Galois field over $\mathbf Q$ containing the projective $D$-ring class fields used for the coefficients, the original $K$-ring class point fields, and the old geometric component field. One can use precisely this compositum including a common conjugation-stable old modulus. The quadratic order cut out at $l$ by every chosen second-CM midpoint is maximal in $D_l$; the away-$l$ Hecke operators preserve this. For the original CM points their $K_l$ order is maximal. We keep the old level maximal division at $l$, with full central units at the projective levels. Thus the second-CM ring class fields are unramified over $D$ at $l$, the original fields are unramified over $\mathbf Q$ there, and the norm component field is unramified there since the local level norm contains $\mathbf Z_l^\times$. In particular no arbitrary ramified extension at $l$ is included in $M$. The function ratios descend to the stated fields by principality and Hilbert 90, so additional coefficient fields are unnecessary.

The $D$-ring class group has conjugation action by inversion, since the product of an ideal with its conjugate comes from a rational scalar ideal. This holds with the indicated projective conductor data, where rational local units act trivially. The last $w$-unit extends as the identity on the original and component fields unramified at $w$. Let $\iota$ be the nonidentity inertia automorphism in $M$ for the chosen marked place over $l$. Its order is two by the preceding unramifiedness over $D$ and the ramified quadratic $D_l/\mathbf Q_l$. It fixes $K$, the original point fields and the component field. Its restriction to $D$ is nontrivial and $\iota\delta\iota^{-1}=\delta^{-1}$. It fixes the marked valuation. From (1), the numbers $v_l(\delta^i x)$ have zero sum yet include a nonzero member. Consequently one can choose $j$ such that the involution
$$
                 \sigma=\delta^j\iota,\qquad
                 \gamma=x/\sigma x
$$
satisfies $v_l(\gamma)\ne0$: indeed $v_l(\delta^j\iota x)=v_l(\delta^{-j}x)$. In particular $\gamma$ is nontorsion, and $\sigma$ still fixes the original coordinates.

## A fixed reading already fails in the tame layer

Take good rational primes $p$ belonging to the Chebotarev conjugacy class of $\sigma$ in $M/\mathbf Q$, avoiding all fixed ramification and support. For each such $p$ choose a place $v$ with arithmetic Frobenius $\sigma$. These primes have positive natural density, split in $K$ and are inert in $D$. Since $\sigma$ has order two, $M_v$ is the unramified quadratic local field $D_p$ and $\sigma$ acts there as its nonidentity Frobenius.

Let $M_a$ be obtained from $M$ by the full local $D$-ring class increase at $p$ to conductor $p^a$, $a\ge1$. All local units occur in inertia and their Artin kernel on the unit group is
$$
              \mathbf Z_p^\times(1+p^a\mathcal O_{D_p}).
$$
Indeed this is the defining ring-class local subgroup; there is no further global unit kernel since $D$ has units $\{\pm1\}$. These full-field local assertions are unchanged at the chosen completion $M_v=D_p$ by base change. For a unit $y\in M_v^\times$, the local norm condition is therefore exactly
$$
                       y/\sigma y\equiv1\pmod{p^a}.                   \tag{2}
$$
The equivalence on integral units follows also from averaging $y$ and $\sigma y$ over the involution, since $p$ is odd. A possible unramified local part has no effect on the unit test. For $y=x$, the fixed nonzero algebraic number $\gamma-1$ has only finitely many prime divisors away from its poles. Hence for every sufficiently large $p$ in the indicated positive-density class, the same fixed $x$ fails (2) already for $a=1$. It is not an everywhere local norm and thus fails the global norm test from every higher layer.

If the entire tame layer $M_1$ is adjoined first and $x$ is pulled up from $M$ to $M_1$, its local norm condition from $M_a/M_1$ at this place is instead
$$
                         \gamma^{p+1}\equiv1\pmod{p^a}.               \tag{3}
$$
In fact the local extension at conductor $p$ over $M_v$ is totally ramified of order $p+1$ for these $p$. The old ring class extension at $p$ is unramified, and the local increase is the inertia extension of order $p+1$. The full relative group has this order, all in inertia. Functoriality of local reciprocity on restriction of Galois groups uses the local norm down to $M_v$, which sends $x$ to $x^{p+1}$. Formula (2) gives (3). The first wild obstruction thus has a finite threshold at each such $p$. The largest allowed conductor exponent locally is $v_p(\gamma^{p+1}-1)$, at least one and finite by nontorsion. Writing $d=[M:\mathbf Q]$, an explicit upper bound from the product formula and the logarithmic Weil height is
$$
 v_p(\gamma^{p+1}-1)
       \le \frac{d((p+1)h(\gamma)+\log 2)}{2\log p}.
$$
Indeed the local degree is two at $v$ and the upper height inequality applies to $\gamma^{p+1}-1$. A bounded threshold independent of $p$ in (3) is not used.

## Almost linear size for the simultaneous tame obstruction

Consider all the rotations $x_i=\delta^i x$, $0\le i<w$. The multiplicative subgroup they span modulo torsion has rank $w-1$. Indeed its rational span $V$ is a nonzero cyclic $\mathbf Q[\langle\delta\rangle]$-module killed by the norm element by (1), so is isomorphic to $\mathbf Q(\zeta_w)$. Set $\gamma_i=x_i/\sigma x_i$. Their subgroup has rank at least
$$
                               r=(w-1)/2.
$$
If $\sigma V\ne V$, the two irreducible $\mathbf Q[\langle\delta\rangle]$-modules have zero intersection and $1-\sigma$ is injective on $V$. If $\sigma V=V$, the involution is semilinear for complex conjugation of $\mathbf Q(\zeta_w)$. Multiplication by $\zeta_w-\zeta_w^{-1}$ interchanges its positive and negative eigenspaces bijectively. They thus each have dimension $(w-1)/2$. This proves the stated independent rank. Choose $r$ of the $\gamma_i$ multiplicatively independent modulo torsion.

For $p$ in the same Chebotarev class, the tame local norm quotient of units in (2) for $a=1$ identifies by $y\mapsto y/\sigma y$ with $\mathbf F_{p^2}^1$, the norm-one subgroup of order $p+1$. The classes of the $x_i$ go to the reductions of the $\gamma_i$. With $r$ fixed, for a relative density-one subset of this class the order of their simultaneous obstruction subgroup is at least
$$
                               p^{\,r/(r+1)}/(\log p)^2               \tag{4}
$$
for sufficiently large $p$. Here is an elementary proof also covering the specified choice of Frobenius place at each $p$. On a dyadic interval $X/2<p\le X$, let $Y=X^{r/(r+1)}/\log X$. If the residual subgroup has size at most $Y$, two products with exponents ranging from $0$ through $\lceil Y^{1/r}\rceil$ have the same residue. Their difference gives a nonzero exponent vector $m$ of supremum norm at most $\lceil Y^{1/r}\rceil$ with $\prod_i\gamma_i^{m_i}-1\equiv0\bmod v$. The algebraic number on the left is nonzero by independence; its height is $O_M(1+\|m\|_\infty)$ with the fixed $\gamma_i$. The product formula bounds the sum of $\log p$ over all rational primes in this interval dividing any one such nonzero difference, outside the fixed denominators, by that height times $[M:\mathbf Q]$. There are $O_r(Y)$ vectors. Thus there are $O(Y^{1+1/r}/\log X)=o(X/\log X)$ exceptional primes in this dyadic interval even allowing every prime above them. Dyadic summation and positive Chebotarev density give (4). One can preselect $w$ sufficiently large so the exponent exceeds $1-\epsilon$ for any prescribed $\epsilon>0$.

By contrast, the actual Hecke transforms $B_a(T_p)F$ of this same fixed function have evaluation ratios that are global norms to the fixed field through every corresponding full $D$-layer, including the additional original angular compositum when the extra annihilator at $R$ is used, by [the full-sphere norm theorem](../notes/2026-12-12-actual-norms-through-every-wild-ring-class-depth-and-the-complete-local-cm-sphere-with-a-study-unit-original-brandt-reading.md). At the marked $l$ their valuations on $P,Q$ are $B_a(a_p(B))v_l(x)$. For large ordinary $p$ outside the zero-density exceptions $a_p(B)=\pm1$, these are $p$-unit multiples at every $a\ge2$. Consequently the difference between the original fixed function and its spherical transforms is detected at conductor $p$ already in a local unit quotient, even though the original positive-vertex valuations agree up to a $p$-unit. Bound (4) concerns the fixed evaluation units at inert $D$-places and their quotient of order $p+1$. The original cubic angular residue in the split $K$-angle of order $p-1$ involves a weighted product over a varying packet; its nonvanishing does not follow from (4).
