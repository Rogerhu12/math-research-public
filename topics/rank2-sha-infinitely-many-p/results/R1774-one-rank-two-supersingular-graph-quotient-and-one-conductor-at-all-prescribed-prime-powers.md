# R1774 — One rank-two supersingular graph quotient and one conductor at all prescribed prime powers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-rank-two-supersingular-graph-quotient-and-one-conductor-at-all-prescribed-prime-powers.md)。以下保留全部证明正文。

# One rank-two supersingular graph quotient and one conductor at all prescribed prime powers

Keep the marked $X$, $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ of [the supersingular moment calculation](../notes/2026-12-10-supersingular-tests-in-one-progression-and-the-exact-span-of-all-product-moments-through-degree-two.md). Write $\gamma_p$ for [the original alternating scalar](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md) and $g_p=v_p(\gamma_p)$, allowing infinity.

For **every** sufficiently large prime $\ell$ inert in $K$, take the integral supersingular graph at $\ell$ and the full old Hecke relations (3) below. For every sufficiently large prime $p\ne\ell$ the resulting quotient satisfies
$
             \boxed{\quad Q_{\ell,\mathbf Z}\otimes\mathbf Z_p
                      \ \xrightarrow[\ \sim\ ]{\,f\,}\
              E(\mathbf F_{\ell^2})\otimes\mathbf Z_p
                   \simeq(\mathbf Z/p^{v_p(\ell+1)})^2 .\quad}
$
The excluded primes are fixed independently of $\ell$. The image of all supersingular vertices under the fixed modular parametrization generates the whole group at these primes. Arithmetic Frobenius splits the two equal factors with opposite signs. This holds without any assumption on the original usual primary or any old point reduction.

In particular for $M\mid\ell+1$ supported at these primes the graph quotient modulo $M$ is the free rank-two module $E(\mathbf F_{\ell^2})/M$.

Take **any** nontrivial $M=\prod_{p\in\mathcal P}p^{a_p}$ with sufficiently large prime factors. Put $R=\mathbf Z/M$. Among the rational primes $\ell$ inert in $F,K$ with $\ell\equiv-1\bmod M$, there is a subset of relative natural density at least
$$
                             \prod_{p\mid M}(1-1/p)^3                 \tag{1}
$$
on which the following conclusions all hold. Everything uses one supersingular graph at $\ell$.

* The Hecke quotient $Q_{\ell,M}$ defined below is free of rank two over $R$. Arithmetic Frobenius on the vertices splits it into two free lines. Evaluation by $f$ identifies the quotient with $E(\mathbf F_{\ell^2})/M$.
* For $q$ split in $F$, inert in $K$, and $q\equiv1\bmod M$, take the cyclically labeled downward $q$-neighbors of the fixed marked center. The first moments $\sum_i i [y_i]$ in the graph quotient, as $q$ varies, generate exactly
$$
                        \boxed{\quad c_M Q_{\ell,M}^{+},\qquad
                  c_M=\prod_{p\mid M}p^{\min(g_p,a_p)}.\quad}         \tag{2}
$$
One single prime $q$ gives a generator, and we can avoid any prescribed finite set. The assertion is insensitive to the starting label and the choice of generator.
* Even allowing all distinct-prime product moments through degree two as in the supersingular moment calculation, the ideal of all their coordinates in a free basis is exactly $c_M R$.

For a precise vertex test one can take a fixed small auxiliary conductor $r$, independent of the study primes. On the subset asserted here a single downward $r$-neighbor $y$ can be chosen with $[y]+[\operatorname{Fr}_\ell y]$ generating the positive line. Then $c_M$ is the smallest integer $b\ge1$ for which $b([y]+[\operatorname{Fr}_\ell y])$ belongs to the span of the first moments in the quotient.

This uses the full old Hecke relations, including those at bad primes. In particular a single nonzero moment in this explicitly defined quotient forces a finite original usual primary at some $p\mid M$. Existence of such nonzero moments for moduli with least prime tending to infinity remains open.

## Definition and dimension bound

Write $N=24300$ and let $\pi:X_0(N)\to X$ be the map using the middle curve in the two successive $2$-isogenies and forgetting the extra ordering down to the nonsplit Cartan marking. Recall [the construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Use $V_0,V$ for the free modules with coefficients $R$ (or $\mathbf Z$ for $Q_{\ell,\mathbf Z}$) on the geometric supersingular points of these curves at $\ell$. Then $\pi_*:V_0\to V$ is onto. Indeed one can choose the ordered lines of the middle curve over the algebraic closure, and the isogenous curves are all supersingular. On $V_0$ take the usual outgoing Hecke correspondences $T_s$ at primes $s\ne\ell$, including $U_s$ at $s\mid N$. Define
$$
        Q_{\ell,M}=V\Big/\pi_*\left(\sum_{s\ne\ell}
                                        (T_s-a_s(E))V_0\right).      \tag{3}
$$
These relations are Frobenius stable. At every sufficiently large $p\ne\ell$, evaluation by $f$ followed by passage to the $p$-part factors through (3), since $f\circ\pi$ is the old modular parametrization up to fixed multiplication and cusp normalization. The Hecke relations including the $U_s$ follow from the newform differential and equality up to a cusp torsion constant, harmless here. Each point is defined over $\mathbf F_{\ell^2}$.

For every sufficiently large $p\mid\ell+1$, the quotient modulo $p$ has each sign of dimension at most one. We give the argument because omitting the old bad-prime operators from this bound could admit extra copies of an eigensystem. The dual injects by pullback into the functions on the supersingular points of $X_0(N)$ which are eigenvectors for the transposed vertex operators with eigenvalues $a_s(E)$ for all $s\ne\ell$. Restriction of these functions to degree-zero divisors is injective. A constant eigenfunction would require $a_s(E)=1+s\bmod p$ at every good $s\ne\ell$. This fails already at a prime inert in $K$ and $1\bmod p$.

We use [Ribet, *On modular representations of $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)$ arising from modular forms*, Invent. Math. 100 (1990), §§2–3 and Theorem 5.2(b)](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf). The character group of the torus in the reduction of $J_0(N\ell)$ at $\ell$ is the integral degree-zero supersingular divisor group. In the Picard convention of that paper the induced operators for $s\ne\ell$ on the character group are the outgoing sums used in (3), including the sum omitting the marked line at $s\mid N$. The operator $U_\ell$ on the character group is Frobenius by Proposition 3.8. Thus taking homomorphisms to $\mu_p$ puts each sign of the indicated function space into the $p$-torsion of the torus with $U_\ell$ equal to that sign. This torsion embeds Hecke-equivariantly in $J_0(N\ell)[p]$ over the maximal unramified extension at $\ell$ by unique prime-to-$\ell$ torsion lifting in the Néron model. Its arithmetic Frobenius acts by $\ell$ times the sign because of the values in $\mu_p$.

For either sign, a nonzero space gives a full Hecke maximal ideal with residue field $\mathbf F_p$, since the prime operators generate the Hecke ring. Its residual representation is $E[p]$ by the good-prime traces and determinants. This is absolutely irreducible for the sufficiently large primes in use. The hypothesis $p\nmid 2N\ell$ of Theorem 5.2(b) holds. Hence the corresponding torsion in the Jacobian is a single copy of $E[p]$. Frobenius at $\ell$ has two distinct eigenvalues $1,-1$ on it by trace zero and determinant $-1\bmod p$. Fixing the sign therefore bounds the space by one dimension. This proves the bound.

## The integral exponent

Fix $p$ as above, allowing $p\nmid\ell+1$. A homomorphism from (3) with integral coefficients to $\mu_{p^b}$ injects into the $p^b$-torsion of the same torus by restriction to degree-zero divisors. Indeed the constant-function argument still works at $p^b$ since $1+s-a_s(E)$ was a unit at the chosen $s$. Denote the resulting lifted point of the Jacobian by $u$. The action of $T_s$ is by $a_s(E)$ for all good $s\ne\ell,p$.

By the Eichler–Shimura relation for the Jacobian at a good prime $s$, arithmetic Frobenius $g_s$ satisfies
$$
                         (g_s^2-a_s(E)g_s+s)u=0 .
$$
This holds for all choices of Frobenius, as $T_s$ commutes with Galois. By Chebotarev in the finite quotient recording $J_0(N\ell)[p^b]$ and $E[p^b]$, every Galois element $g$ satisfies the corresponding identity with the trace and determinant of $g$ on $E[p^b]$. Take a lift of arithmetic Frobenius at $\ell$. On $E$ these coefficients are $0,\ell$. On the toric point $u$ its square acts by $\ell^2$, because the character group is split over $\mathbf F_{\ell^2}$. Thus $\ell(\ell+1)u=0$. This proves that $\ell+1$ kills the $p$-adic graph quotient, by taking all $b$ and using finite generation. Together with the dimension bound this gives order at most $p^{2v_p(\ell+1)}$.

## Why the vertices fill both factors

Put $A=v_p(\ell+1)>0$, $L=p^A$, and $\varphi=f\circ\pi$ on $X_0(N)$. Use the two degeneracy maps $\alpha,\beta:X_0(N\ell)\to X_0(N)$, given by forgetting the $\ell$-subgroup and quotienting by it. There is an injection
$$
 \begin{split}
 E[L]\times E[L]&\longrightarrow J_0(N\ell)[L],\\
       (R_1,R_2)&\longmapsto
             (\varphi\circ\alpha)^*R_1+(\varphi\circ\beta)^*R_2 ,
 \end{split}                                                       \tag{4}
$$
where points are understood as degree-zero line bundles. To prove this it suffices to check at $p$. A nonzero Galois-stable kernel there would contain a copy $(aR,bR)$ for all $R\in E[p]$, with $a,b$ integers not both zero modulo $p$, by absolute irreducibility. The corresponding homomorphism from $E$ to the Jacobian would factor through $[p]$. Dualizing, the map $a\varphi\circ\alpha+b\varphi\circ\beta$ to $E$ would be a multiple of $p$ up to a constant. Its reduced differential at $p$ would vanish by good reduction and the Néron mapping property. But its differential at the infinity cusp, up to a fixed unit and the logarithmic parameter differential, is
$$
                     a\sum_{n\ge1}a_n(E)t^n+
                     b\ell\sum_{n\ge1}a_n(E)t^{\ell n}.
$$
The coefficients in degrees $1,\ell$ preclude vanishing. This proves (4) uniformly.

Consider the geometric special fiber at $\ell$. We use the two components and torus description of §3 of Ribet cited above. The level $N$ excludes elliptic stabilizers, so the two copies of $X_0(N)$ meet at the supersingular nodes without thickness corrections. The two degeneracy maps restrict on the first component as the identity and Frobenius, and on the second in the opposite order. Write $G$ for the $\ell$-Frobenius endomorphism of $E$ on this fiber. Then $G^2=-\ell$ and its dual is $-G$. The combined map $(\varphi\circ\alpha,\varphi\circ\beta)$ lands on the two respective graphs in $E^2$ given by
$$
                           (1,G),\qquad (G,1).
$$
Their intersection consists of the pairs $(P,GP)$ for $P\in E[\ell+1]$.

For $R_1\in E[L]$ in this reduction take $R_2=GR_1$. The corresponding algebraically trivial line bundle on $E^2$ restricts trivially to both graphs, since the two restriction classes are
$$
                          R_1-GR_2=0,\qquad R_2-GR_1=0 .
$$
Choose trivializations on the two graphs agreeing at zero. Their ratio on the intersection is a multiplicative character $h$ of $E[\ell+1]$ of order dividing $L$. Indeed a rigidified algebraically trivial line bundle pulls back by addition to the tensor product of its two pullbacks, by the theorem of the square. On either graph the normalized trivializations respect that isomorphism since the scalar discrepancy on a proper connected product is constant and is one at zero. The same normalization for the $L$-th power gives $h^L=1$.

Pulled back to the nodal curve, the line bundle restricts trivially to the two components, and its gluing values are precisely $h(\varphi(y))$ at the supersingular points $y$, up to inversion of every value by the choice of orientation. Gluing values are taken modulo a common constant. The resulting classes are distinct for the $L^2$ choices of $R_1$. In fact the prime-to-$\ell$ points $R_1,R_2$ lift over the maximal unramified extension. Their images in (4) specialize to the described bundles by pullback, which has degree zero on each component. Specialization of these unramified prime-to-$\ell$ torsion points to the Néron model is injective, since its kernel is formal. The componentwise degree-zero bundles give the identity component of the special fiber, with toric classes described by exactly this gluing quotient.

It follows that the subgroup generated by the $\varphi(y)$ in $E(\mathbf F_{\ell^2})/L$ admits at least $L^2$ distinct characters to $\mu_L$. Indeed two characters agreeing on that subgroup would give identical gluing classes. The entire target has order $L^2$, so the vertices generate it. Passing through $\pi$ gives the same assertion for $f$. The upper bound already proved now gives the claimed integral isomorphism. In particular (3) over $R$ is free of rank two when $M\mid\ell+1$, by reduction and the Chinese remainder theorem.

## Both signs and an old rational generator

Fix once for all a sufficiently large auxiliary $r$ split in $F$ and inert in $K$. Let $H=F[r]$ and $P_r\in E(H)$ be the actual downward point. We can take its orbit modulo torsion to have size greater than four. The downward neighbors are distinct CM points, $f$ has fixed degree, and $E(F^{\rm ab})_{\rm tors}$ is finite. Thus the orbit size modulo torsion is at least $(r-1)/(\deg(f)\cdot |E(F^{\rm ab})_{\rm tors}|)$.

For every reflection $\theta$ of $H/\mathbf Q$ choose a translate $B$ of $P_r$ with $B+\theta B$ and $B-\theta B$ both nontorsion. If every translate were an eigenvector up to torsion, then writing $\tau$ for a rotation generator, $P_r$ and $\tau P_r$ would be eigenvectors. Since $\theta\tau=\tau^{-1}\theta$, this would give $\tau^2P_r=\pm P_r$ modulo torsion, impossible. For a fixed nontorsion rational point $P$ put
$$
                          P,\qquad B+\theta B,\qquad B-\theta B .    \tag{5}
$$
These three points are independent. The last two have opposite signs and zero trace to $F$ by the zero norm of the conductor orbit, whereas $P$ has nonzero trace. Since there are only finitely many choices, the triples are independent modulo every sufficiently large $p$ in $E(H)/p$.

The fields $H$ and $\mathbf Q(E[M])$ are disjoint since their finite ramification sets are disjoint, namely subsets of $\{11,r\}$ and of the primes dividing $NM$. Here $r$ is fixed before the lower bound on the primes of $M$. Include $K$ if needed, which does not change the disjointness argument. On the subgroup fixing $H$, $K$ and the division fields the Kummer translations of (5) at all $p\mid M$ fill the product of three copies of each $E[p]$. Indeed at each individual $p$ this follows by residual independence, the central scalar and matrix units as in the [joint denominator law](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md). Enlarging by the other division fields and higher powers preserves the translations by the abelian CM extension over $HK$ and the action of a lift of $-1$ by negation on translations. Different prime parts combine by coprimality.

Condition on any Frobenius in $HK(E[M])$ satisfying the required inertia in the two quadratic fields and determinant $-1\bmod M$. Its restriction to $H$ is some reflection $\theta$, and it squares to the identity on the compositum since the CM division action has trace zero and determinant $-1\bmod M$. Choose (5) for this $\theta$. At each $p\mid M$, the Frobenius square on the Kummer translations of (5) is uniform on the invariant subgroup, by the same square calculation as in the supersingular moment theorem. For clarity the three classes are stable as a span under this particular Frobenius since the signs are $+,+,-$. A lift normalizes their translation field, and multiplying it by a translation changes the square by one plus the Frobenius action applied to this translation. One may work in a normal closure containing all conjugate triples since restriction of translations onto this triple is surjective. Thus the three square translations at $p$ are independent uniform vectors on three one-dimensional sign spaces. They are also independent over different $p$.

Nonzero translation of the square is precisely nondivisibility by $p$ of the reduced point in $E(\mathbf F_{\ell^2})$. Thus all three entries of (5) have nonzero reductions modulo every $p\mid M$ with conditional probability $\prod_{p\mid M}(1-1/p)^3$. Taking the invariant event that the rational point is primitive and that some one translate $B$ has both signed combinations primitive simultaneously at all $p$ gives at least this probability for every allowed restriction. Chebotarev proves (1) for this event. The two last entries give the indicated pair of vertices spanning both signs, and $P$ generates the positive line locally at each $p$.

There are also infinitely many pairs with $M=p>\ell^{.67}$ where the two-sign and rational-point conditions hold. Apply the shifted-prime argument of the supersingular moment calculation to all the finitely many fixed points (5). Each is defined over the fixed $H$, and $\ell$ has residue degree two there. For $\ell\le Y$ a failure implies that a prime above $\ell$ divides a denominator of one of the multiples by $n\le2Y^{.33}$ of those points. Their total logarithmic denominator norm is $O(Y^{.99})$, as before.

## Reading the graph coordinates

For the retained $\ell$ consider a prime $q$ as in (2), avoiding the fixed levels and $\ell$. All conductor points reduce over $\mathbf F_{\ell^2}$ at the chosen prime since the prime over $\ell$ in $F$ is principal generated by a rational integer. At $p^{a_p}\Vert M$ the single-prime first moment maps under evaluation to the reduction of
$$
                        (-2)\eta_p\,\mathcal J(l_q|_{\text{old plane}})
                                  \pmod {p^{a_p}}
$$
up to a unit from orientation, by the simultaneous split scalar formula and $a_q(E)=0$. This uses grouping of the full downward orbit by the degree-$p^{a_p}$ character. It lies on the positive line. A change of starting label adds a multiple of the zero trace. The conditional row law from the joint denominator calculation allows a single $q$ with the old row modulo $p$ prescribed up to scale for every $p\mid M$, all at once, keeping $q\equiv1\bmod M$ and the two splitting conditions. One can impose exact valuations $a_p$ of $q-1$. Choose the rows so that their alternating rotations have nonzero reduction on the positive line at $\ell$, possible by (5). This proves the generator assertion (2) at every prime power and hence over $R$.

The same proof for an arbitrary $\ell$ inert in $F,K$ with $M\mid\ell+1$ gives the first-moment subgroup $c_M\operatorname{im}(E(\mathbf Q)\to E(\mathbf F_\ell)/M)$ in the positive line, whether or not the old image fills it. Indeed the row prescription is uniform at every prime power and its product, so one can rotate to any desired rational coordinates, up to units. The graph identification here holds for every such $\ell$.

Finally multiply all the conductor points at a given precision $p^{a_p}$ by $p^{\max(a_p-g_p,0)}$. The scaled derivatives vanish at that precision and the second-moment argument of the simultaneous split formula applies to the scaled points. Thus all the indicated moments of the scaled points through degree two vanish after reduction. Since evaluation is an isomorphism at this precision, their unscaled coordinates lie in $p^{\min(a_p,g_p)}$ times the graph quotient. The one generator in (2) proves exactness of the total coordinate ideal.