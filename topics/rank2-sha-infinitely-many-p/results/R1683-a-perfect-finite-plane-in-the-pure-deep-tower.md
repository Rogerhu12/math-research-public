# R1683 — A perfect finite plane in the pure deep tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-free-selmer-lattice-and-a-perfect-finite-plane-in-the-pure-deep-tower.md)。以下保留全部证明正文。

# A free Selmer lattice and a perfect finite plane in the pure deep tower

Use [the simultaneous deep conductors](../notes/2026-12-10-simultaneous-deep-conductors-preserving-the-original-weil-chatelet-group-and-all-its-finite-factors.md) for $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and $n=\dim\Sha(E/\mathbf Q)[p]>0$. Use the rows annihilating the rational point plane to the prescribed depth $A$. We take at most $p-3$ initial primes. There is a simultaneous choice of $J$ retaining all the previous conclusions and with the following property.

Prescribe a unit slope modulo $p$ on the first $n-1$ deep directions. With at most one exception among the $p-1$ nonzero last coefficients modulo $p$, the assertions below hold for every $1\le a\le A$ and every lift of these slopes to depth $a$. Let $D/F$ be the resulting cyclic degree-$m=p^a$ field on **just the deep primes**. Write $\Lambda=\mathbf Z_p[\operatorname{Gal}(D/F)]$, $N=\sum_g g$, $z=\sigma-1$, $H=\ker(\operatorname{Res}_{D/F}E\to E)$, $\mathcal S=\operatorname{Sel}_{p^\infty}(H/F)$, $C=\Sha(H/F)[p^\infty]$. Denote quotient by the maximal divisible subgroup by a subscript $0$.

Then
$$
  (\mathcal S_{\rm div})^\vee\simeq\Lambda/(N),\qquad
  \mathcal S_0=C_0\simeq(\mathbf Z/m)^2,\qquad z C_0=0.              \tag{1}
$$
Each sign of $C_0$ has order $m$. The two finite directions are paired perfectly by the Cassels–Tate pairing using the skew identification with the dual. Each primitive layer has Selmer corank one over its own cyclotomic ring. These assertions allow the possibility that one or more point layers are absent. They are statements about the entire usual Selmer and reduced groups.

## Choosing a nonzero obstruction while retaining all switches

During the common insertion of the new primes impose one further negative detection whenever the switched negative residual group on the **common prefix alone** has dimension one. With the old negative point and all removal tests this requires fewer than $p$ hyperplanes to be avoided. Thus on the prefixes alone the negative dimensions alternate from one to zero and back, and the positive group is always the ordinary strict group by independence. Just before the last insertion the dimensions are three positive and zero negative. At the end they are two positive (the rational points) and one negative.

Fix a nonzero residual point vector $t$ and the prescribed character $\chi$ on the prefix. As in [the two-step flag calculation](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md) take a global finite second lift of $t$ for $\chi$, possible since its opposite switched space is zero. At the last prime require the second cochain to have nonzero finite value. The first value is zero by the prescribed rational rows. To see compatibility with the deeper prescriptions, use the commutator of two elements over the entire division field through $p^A$, one detecting $\chi$ with zero first vector and one with zero $\chi$ and prescribed $t$-value. The old character remains nontrivial there by its ramification and its scalar weight is zero, independent of the vector translations of weight one. All prescribed translation values through $p^A$ on that subgroup are homomorphisms, so the commutator preserves them, as it does the auxiliary radical values. The second cochain changes by the prescribed vector. Squaring the rational Frobenius projects onto the required line as in the flag. This prescription is made after preparing the separate removal tests.

For the last character $\eta$ the first obstruction on $t$ against the new negative generator for $\chi+c\eta$ is affine linear in $c$ with nonzero constant term. The constant is the local pairing of that second cochain with the negative transverse generator at the last prime, as in equation (4) of the flag. At the other switched places both corrections are transverse, and at the study and bad primes the characters split. Thus for all but at most one $c$ the residual class $t$ does not lift to the second level. The local coefficient calculation only uses the order-$p$ fields and $\ell\equiv-1\bmod p$.

## The switched group at the entire depth

The $z$-Selmer group $W_a=\mathcal S[z]$ is the switched elliptic group at precision $a$ by total ramification at $J$. Its positive part consists of the two rational directions over $\mathbf Z/m$. Its negative part is free of rank one over $\mathbf Z/m$. In fact before the last switch the negative group is zero at every precision by cartesian pullback and the residual vanishing. Relaxing at the last place gives an isomorphism onto the singular coordinate by finite Poitou–Tate. Its local image is an isotropic graph over the transverse line in the negative hyperbolic plane. The graph is the transverse line, since pairing its generator with itself gives twice a unit times its finite coordinate. This proves the negative claim. In particular the map $W_a\to W_1$ by ordinary coefficient projection is onto with kernel $pW_a$, since inclusion identifies $W_1$ with $W_a[p]$ and both signs are free at full length.

## The pairing and the exact effect of lower trace

Let $\psi_a:H^\vee\to H$ be induced from $\sigma-\sigma^{-1}$ on the ambient restriction of scalars. On the quotient by the diagonal it is an isomorphism on $p$-primary groups since $\sigma-1$ identifies the quotient with the trace kernel and $1+\sigma^{-1}$ is a unit. As in [the reflected pairing calculation](../notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md), the pairing
$$
             B_a(v,w)=\langle v,\psi_a^{-1}w\rangle
$$
on $C_0$ is perfect symmetric and changes sign under simultaneous reflection. Its twist in the second variable by reflection is alternating and makes $\sigma$ self-adjoint. Pull $B_a$ back to $W_a$ using the natural map to $C_0$.

We explain its radical on $W_a$. The kernel of $\mathcal S\to C_0$ is exactly $\mathcal S_{\rm div}$, since the point subgroup is divisible and a quotient by a divisible subgroup splits as an abelian group. Multiplication by $z$ is onto on this divisible group by the isogeny identity. Consequently $W_a$ surjects onto $C_0[z]$. The orthogonal complement of $C_0[z]$ for $B_a$ inside $C_0$ is $zC_0$, by perfection and the adjoint $\sigma^{-1}-1$. Its inverse image on $W_a$ is precisely
$$
                      W_a\cap z\mathcal S=z\mathcal S[z^2].
$$
Indeed a discrepancy in the divisible kernel can be corrected using surjectivity of $z$. This last group consists of the classes lifting to the second isogeny level because there is no rational $p$-torsion. At level one our obstruction therefore implies $B_1(t,\cdot)\ne0$. The two signs are isotropic and the negative line is one-dimensional, so $B_1$ has rank two.

Let $j:H^{(1)}\to H$ repeat the lower degree-$p$ coordinates and $r:H\to H^{(1)}$ sum them in each fiber. Under the skew identifications the adjoint of $j$ is $r$. In fact the transpose on the ambient product is the sum over fibers and it descends on the dual quotients by the diagonals, commuting with $\sigma-\sigma^{-1}$ for compatible generators. On the diagonal torsion, $r$ is multiplication by $p^{a-1}$ with target $E[p]$, while $j$ is inclusion. Thus $r$ gives the coefficient projection on $W_a$, and $jr$ there is multiplication by $p^{a-1}$. Functoriality gives
$$
                  p^{a-1}B_a(v,w)=B_1(rv,rw),\qquad v,w\in W_a.     \tag{2}
$$
In particular two elements, one in each sign, map to a perfect plane of exponent $p^a$ in $C_0[z]$.

## Exhausting the finite and divisible factors

For every primitive layer $H_s$ the residual Selmer dimension is three. Its reduced primary admits the perfect alternating pairing with self-adjoint $\sigma$ from the reflected pairing calculation, using the skew map for the order-$p$ relative rotation. In particular its finite part has an even number of cyclic factors over the cyclotomic discrete valuation ring. Indeed for an element of maximal length choose a partner detecting its last nonzero multiple. The two cyclic spans are isotropic by self-adjointness and pair perfectly, so split off together, and induction applies to the orthogonal complement. The remaining Selmer corank over this ring is odd and at least one, since the uniformizer is onto on the divisible subgroup.

Rational isogeny decomposition now gives $|\mathcal S_{\rm div}[z]|\ge p^a$. Each primitive constituent contributes one power of $p$ per copy by the determinant of $z$ on its rational representation, independently of integral gluing. Since $|W_a|=p^{3a}$, the perfect plane already fills $C_0[z]$. Equality holds in the determinant bound and every primitive layer has corank one. Moreover $C_0[z]\cap zC_0=0$ by the perfect pairing on that plane. Nilpotence of $z$ on the remaining finite $p$-group forces $zC_0=0$.

Finally $\mathcal S_{\rm div}[z]$ is the radical on $W_a$, a free rank-one summand over $\mathbf Z/m$ by (2) and the split perfect plane. The dual divisible lattice is cyclic over the local ring $\Lambda/(N)$ by Nakayama. Its integral rank is $p^a-1$, so the surjection from that ring is an isomorphism. This proves (1).
