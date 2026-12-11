# R1849 — Full four-dimensional span at one arbitrarily prescribed large prime in a fixed progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-full-four-dimensional-span-at-one-arbitrarily-prescribed-large-prime-in-a-fixed-progression.md)。以下保留全部证明正文。

# Full four-dimensional span at one arbitrarily prescribed large prime in a fixed progression

Use the fixed genus, the shell $R_M(p)$, and the auxiliary primes of [the one-vector formula](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md). The row $\mathcal A_M(P)$ of [the full neighbor transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md) is the linear covector **after** all prime vectors, both orientations and all line logarithms have been summed. We prove the following for every sufficiently large $p$ and then every sufficiently large admissible $q$ depending on $p$.

* For each fixed lattice $M$, the covectors $\mathcal A_M(P)$ span the full four-dimensional dual already using $P$ outside every circle of a prime vector. In fact every nonzero element of $M/pM$ is detected by $\gg_p q$ such directions.
* Fix a unit residue $r\bmod60$. There is a fixed prime progression depending only on $r$ and the genus. For any one sufficiently large prime $u$ therein, fixed **before** $p,q$, retain the same full span requiring each direction $P$ to have a witness $z\in M$ with
$$
       Q_M(z)=q^2 u,\qquad \nu_M(z)=r,\qquad
       [z\bmod q]=P,\qquad
       \eta(\nu_M(z))\mathcal A_M(P)(z)\ne0 .                       \tag{1}
$$
The bounds on $p$ and then $q$ may depend on this single fixed prime $u$.

These are individual terms at the same fixed prime index of the neighbor transfer, with no modification of the logarithm weights. The assertion does not take the trace over the directions themselves.

## 1. The two local cases

All $M$ have at least two pairs of different prime vectors for large $p$ by the uniform main term in [the shell count](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md). Distinct pairs have distinct projective reductions modulo $p$. Indeed $B(e,e')/(2a)$ is integral of absolute value strictly less than $p$ by positive definiteness. Proportional reductions would force this integer to be zero since $B(e,e)$ is divisible by $p$. Writing $e'=j e\bmod p$ would then give
$$
                       p^2\mid Q_M(e'-j e)=ap(1+j^2),
$$
impossible since $p\equiv3\bmod4$. The prime vectors are primitive. Thus for each nonzero $z_0\bmod pM$ some $e$ has $w=P_e z_0\ne0\bmod pL_0(e)$, since the projection is surjective with kernel $\mathbf Z e$ before reduction.

Use this $e$ in the [circle separation calculation](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). On its circle we need two distinct values of $J_U(w)-J_U(w)^p$ each occurring on $\gg_p q$ torsion lines. If the diagonal residue $a_w\ne0$ this is exactly Section 3 there. We give the complementary check when $a_w=0$.

In that case $w$ is a nonzero radical class modulo $p$ in the division order. Transport to a target $y$ with $h_1(y)\ne0$ as there. Among transports of degree $-1\bmod p$ one can compose with each unit having norm-one residue in $\mathbf F_{p^2}^\times$. Conjugation on the radical class multiplies its nonzero coordinate by the ratio of the two conjugates of the residue. This gives $(p+1)/2$ distinct multipliers of norm one. The lower-left crystalline entry divided by $p$ on the radical is, in an adapted frame, a fixed nonzero scalar times this coordinate or its conjugate. Hence $J_U=h_1 C$ ranges over at least $(p+1)/2$ distinct elements on one nonzero norm circle in $\mathbf F_{p^2}$. Each fiber of $j\mapsto j-j^p$ is an affine $\mathbf F_p$-line, intersecting that circle in at most two points by the quadratic norm equation. The required two values therefore exist. Each occurs $\gg_p q$ times by the coset theta estimate in Section 3 of the circle calculation.

By the separating sums in Section 2 there, the total over all prime vectors at $z_0$ is nonzero at $\gg_p q$ points outside every prime-vector circle. The old functional in the transfer was already factored out, so there is no unit marking requirement on $z_0$. All covectors in this normalization have values in the same trace-zero line in $\mathbf F_{p^2}$ because their coefficients are sums of $\mathbf F_p$-multiples of $J_U-J_U^{(p)}$. Dividing by one generator of that line gives covectors over $\mathbf F_p$. Trivial common annihilator proves full span even after extending the field.

## 2. A fixed prime frame at the receiving end

For each lattice $T$ of the fixed genus and every unit residue $r\bmod60$, we can choose seven integral vectors with marking $r$ and prime norms, any four linearly independent over $\mathbf Q$. Here is a construction without a prime assumption on a one-variable quadratic.

Start at $M_*$ of the one-vector formula and choose an integer $t$ prime to $60$ in the desired marking class. Use the same $t$ for every lattice and the same $A,l$ below. At any old places outside $60$ in the lattice level, including $7$, take $t$ a unit too. The vector $tb$ has norm $t^2$ and the desired marking. Transfer it locally to $T$ with the correct endpoint signs by the genus identification. At the old primes an isometry reversing the sign of the local marking exists by changing the sign of the diagonal coordinate in the displayed local model. Impose these local residues by a single coset modulo a fixed integer $A$ supported on the bad primes and divisible by $60$. Take the same depth at all primes where needed to fix the marking. All seven sought vectors will be drawn from this coset.

For detail on primes represented by this coset, take a prime $l$ outside $A$ not dividing the Gram determinant. Prescribe separately seven nonzero vectors modulo $l$ of norm one, any four independent. Such vectors exist for large $l$. The norm-one quadric has $l^3+O(l^2)$ points by the elementary quadratic Gauss sum, and each hyperplane has at most $2l^2$ by the polynomial root bound. Choose successively avoiding all spans of at most three earlier choices. For each prescription, $T$ with the coset modulo $A l$ is a fixed positive quaternary lattice coset. The local density at the bad primes is uniformly positive at the primes
$$
                         u\equiv t^2\bmod A',\qquad u\equiv1\bmod l,
$$
where $A'$ is a sufficiently high power of $A$. Indeed the prescribed local vectors can be multiplied by units congruent to one at the given depths to achieve those norms by taking square roots. They are nonsingular over the local fields, with uniformly bounded valuation of a nonzero partial derivative. At every other prime the lattice is unimodular and the density at unit targets is $1+O(s^{-2})$ at the prime $s$, by the four-dimensional Gauss sum and Hensel lifting. At $s=u$ itself the nonsingular points on the zero quadric give a uniform positive lower bound. Include $2$ and all determinant primes in $A$.

The Siegel–Weil formula for lattice cosets (Shimura, *Inhomogeneous quadratic forms and triangular numbers*, American Journal of Mathematics 126 (2004), 191–214) therefore gives a genus term $\gg_{T,A,l} u$ and the cusp error is $O_{T,A,l}(\sqrt u)$ as in Section 1. Thus all seven prescriptions occur for sufficiently large primes in this progression. Independence modulo $l$ gives the desired rational independence. For the prescribed output $r$ use the marking class $-r$ before multiplication by $q$. There are finitely many lattices, so one prime $u$ works simultaneously on all of them.

Transport these frames to each $M_P$, with its functional transported unchanged from $M$. Choose the local functional on a representative so as to agree on transport. If a representative needs its marking signs changed, the same construction there uses $t b$ with the corresponding local signs changed separately, preserving the norm $t^2$ and the progression. For large $p,q$ every four vectors are still independent at both primes, since only fixed nonzero determinants have to be excluded. A nonzero row $\mathcal A_M(P)$ kills at most three of them at $p$. Membership in $M$ cuts another hyperplane at $q$, which kills at most three further choices. At least one vector $b'$ now survives both tests. Put $z=q b'$. The neighbor description gives $z\in M$ with projective reduction $P$, and (1) holds. This argument applies separately to each nonzero row and so retains the full span.
