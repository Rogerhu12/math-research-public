# R2391 — A rank-zero converse produces single-prime toric periods of exact Selmer order without a prior successful direction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md)。以下保留全部证明正文。

# A rank-zero converse produces single-prime toric periods of exact Selmer order without a prior successful direction

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $r$ a sufficiently large rational prime, $V=E[r]$ and $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. A regular prime $q$ is good and split with $6r\mid q-1$ and $r\nmid\#E(\mathbf F_q)$. For a nonzero order-$r$ angular direction $u$ of finite regular support write $C_u/K$ for its cyclic field, $L_u$ for the reflection field, $B_u$ for the kernel of the norm $\operatorname{Res}_{L_u/\mathbf Q}E\to E$, and $P(u)$ for the integral primitive toric period of [the actual toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). Set $d(u)=v_{\zeta_r-1}P(u)$, with value $+\infty$ for a zero period. Let $D_u$ be the actual first Selmer obstruction of [the minimum-degree calculation](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md).

For **all sufficiently large original primes $r$**, and for every such $u$,
$$
          D_u\text{ is invertible}\quad\Longleftrightarrow\quad d(u)=s.
                                                                    \tag{1}
$$
There is a positive-density Chebotarev set of **single** regular primes $q$ for which an order-$r$ primitive direction of conductor $q$ attains (1). All generators of that line do. At these primes
$$
 \operatorname{Sel}_r(E/\mathbf Q)\xrightarrow[\rm res]{\ \sim\ }
 \operatorname{Sel}_r(E/L_u)\simeq \Sha(B_u/\mathbf Q)[r^\infty],
 \qquad |\Sha(B_u/\mathbf Q)[r^\infty]|=r^s.                     \tag{2}
$$
The entire $\Sha(B_u/\mathbf Q)$ is finite. In particular $\min_{u\ne0}d(u)=s$ for **characteristic-zero** values for every sufficiently large $r$, without a short-conductor or $s<r-1$ hypothesis. On all the primes with $s<r-1$, the degree-$s$ normalized initial polynomial $H$ of the genuine joint toric sum satisfies
$$
                          H(u)=c_r\det D_u                         \tag{3}
$$
on **all regular supports**, with a fixed $c_r\in\mathbf F_r^\times$ in a fixed Selmer basis. The original Selmer dimension $s$ remains on the right of these conclusions.

## From the first obstruction to a rational Bloch–Kato group

Write $\sigma$ for a generator of $\operatorname{Gal}(C_u/K)$, $J=[\sqrt{-3}]$ and $\tau=J(\sigma-\sigma^{-1})$. The two-step Galois extension with finite local conditions in the minimum-degree calculation has its obstruction kernel exactly the top classes admitting a finite global lift. The bottom copy injects in global cohomology: the further quotient in the residual permutation module is filtered over $K$ by copies of $V$, with no fixed points because $E(K)[r]=0$. The Jordan-chain argument there therefore gives
$$
           D_u\text{ invertible}\quad\Longleftrightarrow\quad
                     \tau\operatorname{Sel}_r(E/L_u)=0
                                                                    \tag{4}
$$
before any central nonvanishing or rank-zero hypothesis. Namely a chain of length at least two supplies a top class with allowed lift in the two-step submodule, and an allowed lift with nonzero top supplies such a chain. Restriction and local norm surjectivity identify the $\tau$-kernel with the old Selmer group. At regular places the local elliptic points are $r$-divisible, at unramified places the norm on the identity component and the prime-to-$r$ component quotient is onto, and the ramified quadratic and infinite places have degree-one reflection factors. These are the local identifications in [the Selmer filtration](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md), independent of the extra top-length assumption used there.

Put $C=C_u$. The two reflection eigenspaces in $\operatorname{Sel}_r(E/C)$ are isomorphic by the unit $J$. The positive space is the restriction from $L_u$, since two is invertible, and $\tau$ commutes with $J$. Also $\sigma-\sigma^{-1}=(\sigma-1)(1+\sigma^{-1})$, with the second factor invertible on a residual module of a cyclic $r$-group. Thus invertibility in (4) makes $\sigma$ act trivially on the entire $\operatorname{Sel}_r(E/C)$.

Let $X$ be the Pontryagin dual of the discrete usual $\operatorname{Sel}_{r^\infty}(E/C)$. This is a finitely generated $\mathbf Z_r$-module. Since $E(C)[r]=0$, the original finite Selmer group equals its discrete $r$-socle. The absence of $r$-torsion follows already by disjointness of $C$ from the prime-to-$r$ CM division field over $K$. Hence $\sigma$ acts trivially on $X/rX$, and on the reduction of the free quotient $X/X_{\rm tors}$. The principal congruence subgroup of $\mathrm{GL}_n(\mathbf Z_r)$ has no element of order $r$ for odd $r$: for a first nonzero term $1+r^jU$ with $j\ge1$, its $r$th power has first nonzero term $r^{j+1}U$ by the binomial formula. Consequently $\sigma$ acts trivially on $X\otimes\mathbf Q_r$. This argument allows arbitrary base dimension and an arbitrary unknown divisible Tate–Shafarevich group for the original elliptic curve.

Equivalently, the primitive rational Bloch–Kato Selmer space of the cyclic norm factor is zero. Indeed the Tate module of the discrete Selmer group, tensored with $\mathbf Q_r$, is the rational finite cohomology $H^1_f(C,V_rE)$ by the local Kummer description for abelian varieties. Its finite-group action is contragredient to that on the rational dual just used. Shapiro respects the finite local conditions via Weil restriction, and the primitive permutation projector $1-r^{-1}\sum_i\sigma^i$ over $K$ removes the trivial summand. Thus it annihilates this rational Selmer space. Quadratic descent gives vanishing also on the reflection primitive factor over $\mathbf Q$. Equivalently the same conclusion follows from the isogeny decomposition after tensoring the finite local conditions with $\mathbf Q_r$.

Every irreducible modular factor here is the weight-two CM newform induced by the original type-one Hecke character twisted by a nontrivial character of $C/K$, or its conjugate. The angular character is trivial on the rational ideles, so the nebentype is trivial. Rationally all the corresponding $\lambda$-adic summands at $r$ have zero Bloch–Kato Selmer space by the preceding projection, also after coefficient extension. In the modular cohomology normalization this is the critical twist $V_{F_\lambda}(f)(1)$ for weight two. Apply **Burungale–Tian, Theorem 3.1**: the rational finite Selmer space zero implies nonvanishing of the central complex value for any even-weight CM newform and any prime. This is the modular-form theorem inside their paper. It applies also to inert $r$ and to the ramified Hecke coefficient field of this primitive orbit. See [the authors' version, Theorem 3.1, p. 5](https://arxiv.org/pdf/2506.03465v2#page=5) and [Annals of Mathematics 203 (2026), 1–13](https://annals.math.princeton.edu/2026/203-1/p01). Its rational main-conjecture input suffices for nonvanishing. We obtain every central Hecke value of the orbit and hence $P(u)\ne0$ by the primitive Waldspurger formula.

## Exact integral size after obtaining nonvanishing

Write $A=(B_u)_K=\ker(\operatorname{Res}_{C/K}E\to E)$ and $M=\Sha(A/K)[r^\infty]$. The rank-zero CM formula of [Burungale–Flach, Theorem 1.2 and Corollary 6](https://arxiv.org/pdf/2206.09874), with the true toric period and the integral Néron and Tamagawa calculations in the cardinality formula, now gives finiteness of the entire $\Sha$ and
$$
             \log_r|M|=2d(u),\qquad
             \log_r|\Sha(B_u/\mathbf Q)[r^\infty]|=d(u).
$$
These equalities for a nonzero characteristic-zero period use its exact cyclotomic norm and apply without an upper bound on $d(u)$. At every actually ramified regular place $E[r]$ has no Frobenius invariants in the component-group calculation, the period determinant is minimal at $r$ in the unramified splitting extension, and the fixed old factors are $r$-units for all sufficiently large $r$. This also proves $\min d(u)\ge s$, by the injection of the original rational Selmer group into the finite polarization kernel on every nonzero-value direction; zero values have infinite valuation.

The norm sequence on $r$-torsion over $K$ identifies
$$
 \operatorname{Sel}_r(A/K)=
 \ker\bigl(\operatorname{cor}:\operatorname{Sel}_r(E/C)
                                  \to\operatorname{Sel}_r(E/K)\bigr).
$$
This is the cohomology of the connected norm kernel, with $E(K)[r]=0$ and the locally injective $H^1(A)\to H^1(\operatorname{Res}E)$ from surjectivity of local norms. Under (4) the norm is zero, since restriction back is $\sum_i\sigma^i=0$ on the residual group and restriction is injective. Descent identifies this entire residual group with $\operatorname{Sel}_r(E/K)$. Since $A(K)$ is finite of order prime to $r$, its $r$-Selmer group is $M[r]$. The diagonal polarization exact sequence, followed by the integral isomorphism $\sigma-1:(\operatorname{Res}_{C/K} E)/E\to A$, also identifies $M[\pi]$ with $\operatorname{Sel}_r(E/K)$ for $\pi=\sigma-1$. It follows that $M[\pi]=M[r]$ by cardinality and inclusion. As an $\mathcal O=\mathbf Z_r[\zeta_r]$-module, $M$ must then be killed by $\pi$, since $r$ is a unit times $\pi^{r-1}$ and $r-1>1$. Its length is $2s$, so $d(u)=s$, proving the forward implication of (1).

Conversely, if $d(u)=s$, the same period formula and diagonal kernel give $M=M[\pi]$, killed by $\pi$. To check that the residual top elliptic Selmer group is also killed by $\pi$ without any bound on $s$, use the top norm exact sequence just displayed. Its kernel is $M[r]$, on which $\pi$ acts by zero. In the cyclic permutation module the composite of norm with restriction is $\pi^{r-1}$ modulo $r$, and restriction on the target is injective. A Jordan block of length at least $r$ would therefore give a block of length $r-1\ge2$ in the kernel. Such a block is impossible. Thus the norm vanishes identically, the top Selmer group is itself killed by $\pi$, and (4) proves invertibility. Taking reflection invariants in the resulting residual identifications, or using the rational version of the same norm exact sequence, gives (2).

## One prime and the full determinant

The sign of $E/\mathbf Q$ is plus, as in [the original Fourier kernel computation](../notes/2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md). By the [Dokchitser–Dokchitser parity theorem for all elliptic curves over $\mathbf Q$](https://annals.math.princeton.edu/2010/172-1/p11) the $r^\infty$-Selmer corank is even. The $r$-socle of the finite reduced $\Sha$ adds an even dimension, by the perfect alternating Cassels–Tate pairing on the quotient by its divisible subgroup. There is no rational $r$-torsion. Hence $s$ is even for every sufficiently large $r$.

The proof of linearity and alternation of $u\mapsto D_u$ on all regular supports in [the first-obstruction determinant calculation](../notes/2026-12-12-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md) only uses simultaneous local norm lifts, the actual two-step local conditions and reciprocity. In particular this part does not require an existing nonzero period. Choose any old nonzero regular direction. For every prescribed alternating form $D$ on the original Selmer space, the fresh single-prime increment in the minimum-degree calculation supplies $\eta$ with $D_{u+\eta}=D_u+D$; prescribed data are in a finite Galois quotient and are realized by a Chebotarev set of primes. By linearity this gives $D_\eta=D$, up to the harmless choice of generator. Conjugation of Frobenius or rescaling the generator preserves nonsingularity. Since $s$ is even take a nonsingular alternating form. Every resulting single-prime direction satisfies (1), proving the density and the claimed exact minimum. Existence of the first old regular direction only requires scalar $-1$ in the residual CM image and Chebotarev. No period is required at that old direction.

Finally suppose $s<r-1$. On any finite set of regular primes the multivariate class sum has augmentation degree at least $s$ modulo $r$: if a lower degree were present, evaluation of its homogeneous part on the actual residue labels would find a primitive direction with valuation below $s$. The individual degrees are below $r-1$, so one may even take all its support coordinates nonzero. The trace factors at omitted primes are units. Some direction realizes $s$ by (1), so its degree-$s$ term is present. Normalization by $\prod_q(a_q-2)^{-1}$ gives the coherent homogeneous polynomial $H$ on the union of the support spaces. For $u\ne0$, $H(u)\ne0$ is equivalent to $d(u)=s$, since the lower-degree coefficients are divisible by $r$, of valuation $r-1>s$. This is equivalent to nonsingularity of $D_u$ on **every** regular support by (1).

Choose a finite-dimensional subspace mapping onto all alternating matrices by $D$ and coordinates on a complementary kernel. Such a subspace exists by the preceding single-prime prescription. Enlarge it by any finitely many regular directions. The [finite-field Pfaffian rigidity theorem](../notes/2026-12-12-sharp-pfaffian-rigidity-for-functions-supported-on-the-singular-alternating-locus.md) applies, since $H$ is homogeneous of degree $s<r$ and its nonzero locus consists exactly of the nonsingular matrices, including the extra kernel coordinates. It gives (3) on the enlargement. The scalar is fixed by evaluating at any old nonsingular matrix, so all finite enlargements give the same value. This proves (3) on the full space.
