# R3566 — The specified analytic divisions of the CM neighbors equidistribute on the noncongruence cover in every original angular class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-specified-analytic-divisions-of-the-cm-neighbors-equidistribute-on-the-noncongruence-cover-in-every-original-angular-class.md)。以下保留全部证明正文。

# The specified analytic divisions of the CM neighbors equidistribute on the noncongruence cover in every original angular class

Let $E=E_{41}$, $N=32\cdot41^2$, and $\varphi:X_0(N)\to E$ be as in the [real-quadratic loop and its CM endpoints](../notes/2026-12-14-a-real-quadratic-unit-on-the-original-two-point-branch-detects-the-quadratic-symbol-on-one-marked-loop-and-all-its-cm-endpoints-are-locally-divisible.md). Fix a sufficiently large study prime and a depth $M=p^a$. Write
$$
 Y=X_0(N)\times_{E,[M]}E,\qquad
 \widetilde z=\left(z,\exp_E\left(\frac1M\int_\infty^z
                                      \varphi^*\omega_E\right)\right).
$$
Here $z$ in the first component denotes its old modular-curve point. The integral on the upper half-plane selects one particular lift. The connected covering subgroup $\Delta\subset\Gamma_0(N)$ is the kernel of the period homomorphism modulo $M$. It contains the width-one translation at $\infty$. In particular these are the branches selected by the same paths as the original modular symbol.

Put $y_*=1/\sqrt N$ and $z_*=iy_*$. Take primes $q\to\infty$ with $M\mid q-1$, $(q,N)=1$, and arbitrary surjections $j_q:\mathbf F_q^\times\to\mathbf Z/M$. One can restrict throughout to the progression $q=5\bmod8$, $\chi_{41}(q)=1$ with both original point Kummer columns prescribed and the real quadratic unit marking primitive. Write $\kappa_q=-1/N\bmod q$, $v_q(u)=\kappa_q/u\bmod q$, and for $w\in\mathbf F_q$ write $\langle w\rangle/q\in\mathbf T=\mathbf R/\mathbf Z$ for its least nonnegative representative divided by $q$. The actual neighboring CM divisions are the second components of
$$
                   \widetilde{z_u},\qquad z_u=(u+z_*)/q .
$$

For each fixed finite set $J\subset\mathbf Z$, prescribe $b_n\in\mathbf Z/M$ and intervals $I_n\subset\mathbf T$ for $n\in J$, and an interval $I\subset\mathbf T$. For any hyperbolic-area continuity set $U$ in $Y$, the following count has an individual-prime limit:
$$
\begin{aligned}
 \frac1q\#\{u:\ &\widetilde{z_u}\in U,\quad \langle u\rangle/q\in I,\\
       &j_q(u+n)=b_n,\quad \langle v_q(u+n)\rangle/q\in I_n
                                         \ (n\in J)\}\\
 &\ \longrightarrow\
        \mu_Y(U)\,|I|\prod_{n\in J}\frac{|I_n|}{M}.                 \tag{1}
\end{aligned}
$$
Omit any index for which a displayed residue label is undefined. Here $\mu_Y$ is normalized hyperbolic area, so if $U$ is a single sheet over an evenly covered domain of old area proportion $w$, then $\mu_Y(U)=w/M^2$. In particular (1) genuinely distinguishes every actual analytic sheet, with the original angular weights and the two boundary coordinates of the Fricke pair retained. The limits hold for any sequence of choices of $j_q$. The cover and the depth are fixed in the limit.

## The discrete orbit on the specified sheet

Work on the unit-tangent bundle $\Delta\backslash G$, $G=\mathrm{PSL}_2(\mathbf R)$, equipped with Haar probability $m$. Let $n(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$, $a(y)=\mathrm{diag}(\sqrt y,1/\sqrt y)$, and
$$
             x_{q,u}=\Delta n(u/q)a(y_*/q).
$$
Projection sends $x_{q,u}$ precisely to the selected $\widetilde{z_u}$. Since $\Delta$ contains $n(1)$, this is a periodic orbit of length $q$ for right translation by $n(1/y_*)$, with $u\mapsto u+1$. Averaging its uniform discrete measure over one step of the continuous horocycle flow gives the normalized entire closed horocycle at height $y_*/q$. These continuous measures converge to $m$ by the expanding closed horocycle theorem for cofinite lattices, which applies to this fixed noncongruence subgroup. See [Sarnak](https://doi.org/10.1002/cpa.3160340602) and the unit-tangent-bundle formulation in [Strömbergsson, Theorem 1](https://doi.org/10.1215/S0012-7094-04-12334-6).

The discrete measures have no escaping mass. For a compact set carrying all but $\varepsilon$ of the averaged measure, the union of its translates over one bounded step is compact and carries at least that mass of the discrete measure. Every subsequential limit $\nu$ is invariant under $n(1/y_*)$, and its translates over one step average to $m$. The Haar measure $m$ is ergodic for this single nonzero time by Moore's ergodicity theorem applied to the noncompact closed cyclic subgroup. Its extremality among invariant probabilities forces almost every translate of $\nu$, hence $\nu$ itself, to be $m$. This proves equidistribution of the actual discrete lifts without assuming that their division cover or their lifts of Hecke correspondences are congruence. [Moore, *Ergodicity of flows on homogeneous spaces*](https://doi.org/10.2307/2373052)

Adjoin $\langle u\rangle/q$ as a circle coordinate. A subsequential joint limit is invariant under horocycle time $1/y_*$ on the first coordinate and the identity on the second. Its second marginal is Lebesgue measure, and its invariant conditional first-coordinate measures average to the ergodic measure $m$. Therefore this joint marginal is $m$ times Lebesgue measure.

## Independence of the whole mark process

For uniform $u\in\mathbf F_q$ consider the stationary process with coordinates
$$
     s_n(u)=\big(j_q(u+n),\ \langle v_q(u+n)\rangle/q\big),
       \qquad n\in\mathbf Z .
$$
Use any fixed symbols at the undefined residues. They do not affect a fixed window in the limit. This process converges to the bilateral Bernoulli shift whose single-site measure is uniform on $\mathbf Z/M$ times Lebesgue measure on $\mathbf T$. Indeed a finite Fourier test away from the poles reduces to
$$
 \frac1q\sum_u
       \psi_q\!\left(\prod_{n\in J}(u+n)^{e_n}\right)
       e_q\!\left(\kappa_q\sum_{n\in J}k_n/(u+n)\right),             \tag{2}
$$
where $\psi_q=\exp(2\pi i j_q/M)$ has exact order $M$, $0\le e_n<M$, and $k_n$ are ordinary fixed integers. For all sufficiently large $q$ the sites are distinct modulo $q$. If some $k_n\ne0$, the additive rational function has a simple pole, which rules out an Artin–Schreier coboundary; its wild pole cannot be canceled by the tame multiplicative character. The complete mixed Weil bound gives $O_{J,M,\mathbf k}(q^{-1/2})$. If all $k_n=0$ and some $e_n\ne0$, the multiplicative rational function is not an $M$th power by its order at $-n$, so the multiplicative Weil bound gives the same conclusion. Only the trivial Fourier test has limit one. [Weil, *On some exponential sums*](https://doi.org/10.1073/pnas.34.5.204)

Every subsequential limit of $(x_{q,u},\langle u\rangle/q,(s_n(u))_n)$ is thus a joining of this Bernoulli system and the system with Haar horocycle time on $\Delta\backslash G$ and an idle Lebesgue circle. The latter has zero metric entropy. One direct verification for the noncompact quotient is as follows. On each compact set a ball of radius $O_\varepsilon(n^{-2})$ in local $G$ coordinates remains within $\varepsilon$ under the first $n$ iterations: the adjoint action of $n(t)$ has at most quadratic growth. Polynomially many such initial balls cover the compact set. For a finite partition, choose pairwise separated compact cores of its atoms whose union has measure at least $1-\delta$. Apart from a set of measure at most $\sqrt{\delta}$, at most $\sqrt{\delta}n$ of the first $n$ visits lie outside the cores, by invariance and Markov's inequality. On any one of the small initial balls the names of these retained points differ in at most $2\sqrt{\delta}n$ positions. Taking a large compact initial set, the polynomial ball count and the elementary Hamming-ball bound give entropy per step tending to zero as $\delta\to0$; the exceptional mass contributes at most its mass times the logarithm of the number of atoms. This proves zero entropy. Adding an identity factor preserves it.

Furstenberg's entropy-disjointness theorem says that a Bernoulli system and a zero-entropy system have only the product joining. This applies also to the circle-valued Bernoulli component, either directly or by its finite alphabet Bernoulli factors and passage to their generating limit. Therefore the whole subsequential joint limit is the product. Projecting to the surface and the prescribed cylinders gives (1). See [Furstenberg, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*, Part I, Section 6, Theorem I.2](https://math.ucsd.edu/~asalehig/F_Disjointness.pdf).

## A second path stopped above the partner CM point

For any fixed $y>0$ the actual lift of the partner path at that height is
$$
                 \widetilde{\langle v_q(u)\rangle/q+iy}.
$$
On the lift from $\infty$ this is a continuous periodic function of its boundary coordinate, since $n(1)\in\Delta$. Its joint limit with the first full CM division, conditional on any fixed finite word of the original multiplicative marks, is $\mu_Y$ times the normalized closed horocycle at height $y$. The same holds with prescribed intervals for $\langle u\rangle/q$; the partner coordinate can itself be restricted to an interval, which gives the corresponding restricted arc measure. This follows directly from (1) and continuous approximation. In particular there is a choice $y_q\downarrow0$ with $q y_q\to\infty$ so slowly in its decrease that the two actual path lifts, the first at its CM endpoint and the second stopped at $y_q$, converge jointly to $\mu_Y\otimes\mu_Y$ under each of the fixed finite angular words. To see this, apply the fixed-$y$ assertion on a countable convergence-determining family and take a diagonal sequence of thresholds, using continuous closed-horocycle equidistribution as $y\downarrow0$.

This statement does not set $y_q=y_*/q$. At that precise height the two projected old points satisfy the Fricke relation and their chosen elliptic divisions have sum in the finite group $E[M]$. Their joint measure cannot be the product: it is supported on a finite union of graphs over the old Fricke involution. The canonical angular sum instead uses the integer windings
$$
        \int_{u/q}^{\infty}\varphi^*\omega_E
                  =-\int_{\infty}^{z_u}\varphi^*\omega_E
                   -\int_{\infty}^{z_{v_q(u)}}\varphi^*\omega_E
$$
at precisely this final height, as proved in the real-quadratic calculation. Even an asymptotic for the proportions of all possible winding residues would not by itself determine the residue of their complete finite angular-weighted sum. Formula (1) controls the individual chosen CM branches on every old angular class; the second endpoint correlation and the exact integer sum remain separate issues.

The preceding [simultaneous division-cover monodromy theorem](../notes/2026-12-14-all-simultaneous-hecke-neighbor-division-paths-have-exactly-the-ordinary-face-sums-as-geometric-monodromy-relations.md) concerned all continuations of the paths on a framed curve. Here the paths are fixed and the CM conductor actually varies. For related residual distribution of the endpoint-to-cusp modular symbols averaged over their denominators, see [Constantinescu and Nordentoft](https://arxiv.org/abs/2010.12403) and [Lee and Sun](https://doi.org/10.4171/JEMS/1665). Their denominator-averaged conclusions concern a different observable. The assertion above is an individual-conductor limit for the half paths on a fixed division cover and imposes the original finite multiplicative marks.
