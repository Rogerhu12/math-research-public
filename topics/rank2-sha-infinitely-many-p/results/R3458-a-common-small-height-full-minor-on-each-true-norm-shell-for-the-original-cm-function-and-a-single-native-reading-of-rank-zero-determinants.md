# R3458 — A common small-height full minor on each true norm shell for the original CM function and a single native reading of rank-zero determinants

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-common-small-height-full-minor-on-each-true-norm-shell-for-the-original-cm-function-and-a-single-native-reading-of-rank-zero-determinants.md)。以下保留全部证明正文。

# A common small-height full minor on each true norm shell for the original CM function and a single native reading of rank-zero determinants

Let $\mathcal O=\mathbf Z[\omega]$, $f=90$, and $G=G_{225}^{[90]}$ on the fixed CM elliptic curve with the Néron normalization. Its poles are simple and are precisely the points of exact CM annihilator $(f)$, with residue weights $\chi=\overline\epsilon_{225}$ on the old unit labels. Enlarge a fixed number field $F$ to contain the endomorphisms, the old labels and all fixed coefficients. For a rational prime $q\nmid f$, fix a CM generator of $E[q]$ and write $T_x$ for its multiple by $x\in\mathcal O/(q)$. For $u\in\mathbf F_q^\times$ define its true norm shell
$$
       X_q(u)=\{x\in(\mathcal O/q)^\times:Nx=u\}.
$$
Its size is $q-1$ at a split prime and $q+1$ at an inert prime. Fix once and for all one generator of each nonzero ideal of the Eisenstein ring whenever it is used as a multiplier. Reordering those generators by norm makes an infinite sequence independent of $q$ and of all study primes. One may restrict to ideals prime to $90$.

**Theorem.** There are positive absolute constants for this fixed curve, a fixed finite exceptional set of rational primes, and for each $m$ a fixed list of $m$ distinct ideal multipliers $a_i$ with $Na_i\ll m$, such that the following holds. Let $q$ be sufficiently large outside the exceptional set, prescribe any norm shell, and prescribe $s\ge1$ reduction maps from $F(E[q])$ at places of residue characteristics outside that set and different from $q$. If $q>C s m^2$, there are $x_1,\ldots,x_m$ **in the prescribed shell** such that
$$
       D=\det_{1\le i,j\le m} G([a_i]T_{x_j})                         \tag{1}
$$
is a unit at every prescribed place. For every choice of these unit labels giving a nonzero $D$ one has the uniform absolute logarithmic height bound
$$
                             h(D)\le C' m\log(2m).                      \tag{2}
$$
In particular the sum of $\log p$ over all nonexceptional $p\ne q$ at which this same $D$ reduces to zero at *all* places over $p$ is at most $C'm\log(2m)$. If instead $s$ rational primes are specified, the labels may be chosen so that the sum over these primes of the normalized proportions of places where $D$ vanishes is $O(s m^3/q)$. This last assertion is informative when the bound is below one. It counts places with weights equal to their local degrees divided by the global degree.

## Independence in all the study characteristics

Outside a fixed finite set the old orbit stays étale with simple nonzero residues on good reduction. For every such characteristic $p$, the meromorphic functions $G\circ[a]$ for pairwise nonassociate $a$ are linearly independent over the algebraic closure of the residue field. The argument also handles multipliers divisible by primes over $p$.

If $p$ is split, precisely one prime generator $\pi$ above $p$ gives a purely inseparable map of degree $p$. Write $a=\pi^v a_s$ with $[a_s]$ separable, allowing the prime conjugate to $\pi$ in $a_s$. If $p$ is inert the curve has supersingular reduction and $[p]$ is purely inseparable of degree $p^2$. Write $a=p^v a_s$ with $(p,a_s)=1$. These descriptions also follow by separating the connected and étale parts of the CM $p$-divisible group. A separable CM kernel for $[f a_s]$ contains a geometric generator with annihilator exactly $(f a_s)$. For its prime-to-$p$ factors this is the free CM torsion module after étale specialization. The possible étale ordinary $p$-factor is cyclic at the other prime of $\mathcal O$ and has geometric points of the full order.

In the support of a proposed nontrivial relation choose a separable ideal factor $a_s$ maximal under divisibility, and then the largest $v$ with that factor. At a point $V$ of exact annihilator $(f a_s)$, $[a]V$ has exact annihilator $(f)$, since the removed inseparable factor is a unit modulo $f$. If $G([b]V)$ has a pole then $f[b]V=0$, so $a_s\mid b_s$. By maximality its separable ideal factor must equal the one chosen. For these remaining terms the pole orders are respectively $p^v$ in the split case and $p^{2v}$ in the inert case, since a separable isogeny is étale and the original pole is simple. The largest order occurs only once. This contradiction proves independence. The same new-pole argument in characteristic zero simply uses exact annihilator $(fa)$. Multipliers associated by units were excluded, as required by the six-unit invariance of $G$.

Counting Eisenstein lattice points in a disk up to the six units gives $\gg B$ ideals of norm at most $B$, even after restriction to those prime to $90$. For example use a fixed reduced residue class of generators inside a sector strictly narrower than sixty degrees and compare with boxes for the fixed residue lattice. Take the first $m$ such ideals. Since $\deg(G\circ[a])=\deg(G)Na$, a common polar divisor of the $m$ functions has degree at most
$$
                           d_m=\deg(G)\sum_{i=1}^m Na_i\ll m^2.       \tag{3}
$$
This bound survives good reduction. We have $Na_i<q$ by the size requirement after adjusting constants. Consequently multiplication by $a_i$ preserves the unit labels in $E[q]$. For any of the stipulated reduction maps the labels remain distinct as $q\ne p$, and none meets an old pole, since their CM annihilator is $(q)$.

## Simultaneous columns and the global height

Suppose $j<m$ columns have been chosen independently at each of the $s$ places in the sense that each reduced matrix has column rank $j$. At each place choose a nonzero linear functional on the $m$ rows annihilating these columns. By independence, its evaluation at a prospective column is a nonzero meromorphic function, so at most $d_m$ labels of the prescribed shell can give zero there. Exclude the union of the $s$ zero sets and choose another label. This increases the column rank at *all* the places. Induction proves (1).

For the version about proportions, choose independent uniform labels of the shell. At any one place the probability of rank failure is at most $m d_m/|X_q(u)|$, by the same argument conditioned successively on the preceding columns being independent. Average over all places above each specified $p$, using their local-degree weights, then sum over $p$. At least one tuple does no worse than the expectation. If that expectation is below one, its determinant must also be nonzero in characteristic zero.

The individual entries have a uniform common denominator. Over fixed local extensions attaining good reduction at the finitely many original bad places (the CM curve has integral $j$), the horizontal pole support is contained in $E[f]$. At a place of characteristic different from $q$ a nonzero $q$-torsion label remains nonzero of order $q$ and cannot meet this support. At a place over $q$ the old primitive sections remain nonzero of prime-to-$q$ order while the specialization of a $q$-torsion point has $q$-power order, including the possibility of zero. Vertical pole components of the fixed rational function are bounded by multiplying by one fixed integer. The argument applies uniformly to each $[a_i]T_{x_j}$, which is again a unit $q$-label. It bounds the total finite-place contribution to $h(D)$ by $O(m)$.

At the archimedean places there is an absolute *first moment* bound
$$
     \frac1{[F(E[q]):\mathbf Q]}\sum_{\iota:F(E[q])\hookrightarrow\mathbf C}
                        |\iota(G(T_x))|\ll 1,\qquad x\in U_q.         \tag{4}
$$
Indeed the CM theorem gives an image of bounded index in $U_q$ over $F$, uniformly in $q$. For this class-number-one curve the Weber-function division field over $K$ contains the ray class field of modulus $q$, of degree at least $|U_q|/6$; the full division-field image lies in the Cartan and restriction to the fixed $F$ loses at most a fixed factor. Equivalently see [Lozano-Robledo, Galois representations attached to elliptic curves with complex multiplication](https://arxiv.org/abs/1809.02584). The orbit of each unit label therefore has $\gg q^2$ terms. The average of absolute values over its orbit is bounded by a constant times the average over the full grid with any pole omitted. On each fixed complex torus the distance of a $q$-grid point from any of the fixed primitive $f$-poles is at least $c/q$. For an annulus between radii $j/q$ and $(j+1)/q$ about such a pole, the number of grid points is $O(j+1)$ by lattice spacing and the area of a slightly enlarged annulus. A simple pole is bounded there by $O(q/(j+1))$ with the minimal distance used for $j=0$. Summing up to $O(q)$ annuli costs $O(q^2)$ per pole. Away from the poles the function is bounded. The finite collection of conjugate old functions and lattices only changes the constant.

Bound the absolute determinant at each embedding by the product over rows of $1+\sum_j|\iota(G([a_i]T_{x_j}))|$ using Hadamard. Jensen's inequality and (4) bound the average logarithm of each factor by $\log(1+Cm)$. Together with the finite places this proves (2). Finally, outside a fixed set and $q$, $F(E[q])/\mathbf Q$ is unramified at $p$ by good reduction and the prime-to-$p$ torsion criterion, enlarging the fixed exceptional set for the discriminant of $F$. If every prime above $p$ divides $D$, its contribution to $h(1/D)=h(D)$ is at least $\log p$. This proves the assertion on all-conjugate rank loss, with no factor of the division-field degree.

## A single native reading from the rank-zero full determinants

In the [old additive decomposition](../notes/2026-12-14-the-old-additive-components-of-the-actual-moving-cm-product-cancel-every-pairwise-pole-in-a-full-determinant-quotient.md) both $G$ and the rank-zero moving coefficient $K$ have only primitive old additive components, with all such components present. For $G$ this follows from the Gauss transform of its primitive residue weight $\chi$ on $\mathcal O/(90)$. Its trivial projection is zero: averaging each defining zeta translate over all of $E[90]$ produces the same function independent of its old label, then the old weights sum to zero. For a primitive additive parameter $v$ write $k_v$ for the common equivariant kernel with residue one at zero. Uniqueness follows from the absence of nonzero constants in this additive character. Hence there are fixed nonzero residue coefficients $b_v,c_v$ with
$$
                 G=\sum_{v\ {
m primitive}} b_v k_v,\qquad
                 K=\sum_{v\ {
m primitive}} c_v k_v.               \tag{5}
$$
There is an invertible finite old *translation* between these specific functions on the whole primitive part. Fix a primitive additive character to identify the dual labels with $\mathcal O/(90)$. A Gauss transform of a residue weight $\alpha$ at the unit parameter $v$ is its value at one times $\alpha(v)^{-1}$. For $K$ the $2$-factor is constant on the nonzero parameters, and its $45$-factor is the transform of $\rho$; the old multiplicative $\rho$ has trivial component at $2$. Thus $b_v/c_v$ is one fixed nonzero scalar times $(\rho/\chi)(v)$. With $\beta=\chi/\rho$ define
$$
            T_\beta h(z)=\sum_{t\in U_f}\beta(t)h(z+T_t).
$$
Its eigenvalue on $k_v$ is a fixed nonzero Gauss sum times $\beta(v)^{-1}$. In fact $\beta$ is primitive at every prime dividing $90$: its quotient character is, up to inversion, the cubic Kummer character of $60$. At $2$ and $5$ the corresponding Kummer valuations are nonzero modulo three. At the prime over $3$ its two factors are the Kummer characters of $12$ and $5$, of conductor exponents four and at most three respectively, as shown in the [fixed two-source calculation](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). Thus $T_\beta K$ is a fixed nonzero multiple of $G$. Composing the conjugate-character translation with $T_\beta$ on the primitive spectrum gives $\beta(-1)|E[f]|$ by the finite Gauss identity. In particular the translation automorphism after removing fixed denominators is integral and invertible away from a fixed finite set.

Write $D_v=\det(k_v(X_i-Y_j))$ for the full determinants of the actual rank-zero components with any common configurations. With $S=\sum_i(X_i-Y_i)$, for any fixed primitive $w$ the previous Cauchy quotient theorem now gives
$$
           k_w(S)\frac{\sum_v b_v D_v}{D_w}=G(S),\qquad
                  \frac{\sum_v b_v D_v}{\sum_v c_v D_v}
                         =\frac{G(S)}{K(S)}.                          \tag{6}
$$
These are rational function identities, so coincident or removable evaluations are taken after continuation. For every prescribed $S$, configurations avoiding poles, repeated rows and repeated columns modulo $E[90]$ exist in every size by taking generic points subject to the one sum relation, except for forced single-entry poles, which are handled by the same rational continuation. As $S\to0$, $G$ has a zero of order exactly six. Indeed its constant term is the zero central value for the original curve; six-unit symmetry leaves only multiples of six and the sixth Taylor coefficient is a nonzero period multiple of $\sum_{\alpha\ne0}\chi(\alpha)\alpha^{-7}$, absolutely convergent and nonzero by its ideal Euler product. Here the weight is extended by zero off old units and the six unit associates contribute equally. Thus the first quotient without the factor $k_w(S)$ has order seven. In the second $K(0)\ne0$, giving order six.

For $S=T_x$ with $x\in U_q$ the first expression in (6) recovers the genuine angular summand. Applying the norm brackets, fixed old normalizations and Gauss factor of the [complete modular-symbol identity](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md) reads the original $H_q$ once, without inserting the same $H_q$ into every matrix row. The functions sampled in (1) are also exactly in this family with $S=[a_i]T_{x_j}$. In the unweighted evaluations the small full minor remains a unit at the stipulated places, regardless of any constraint on the weighted norm-shell sum. A transfer of the original bad Selmer condition to a sufficiently large rank loss in a common weighted minor is still required to deduce the stated infinitude of finite primary groups.
