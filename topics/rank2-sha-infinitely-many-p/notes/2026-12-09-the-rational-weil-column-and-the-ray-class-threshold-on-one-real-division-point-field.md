# The rational Weil column and the ray class threshold on one real division-point field

Let $E/\mathbf Q$ have rank $r\ge2$, let $R\in E(\mathbf Q)$ be fixed and nontorsion, and write $b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. For $N=p^n$ choose compatible real points $[N]R_n=R$ and set $J_n=\mathbf Q(R_n)$. Such a choice exists since multiplication by the odd prime $p$ is surjective on the real elliptic group. The tested primes are sufficiently large good primes with $E(\mathbf Q_p)[p]=0$ and the linear image conditions verified below. In particular we may take the sufficiently large inert primes for $y^2=x^3+225$, $R=(-6,3)$, or its sufficiently large ordinary primes split completely in $\mathbf Q(\sqrt{-3},E[2])$.

For the finite ray class group of $J_n$ at the ordinary finite modulus $p^{n+1}\mathcal O_{J_n}$, let $t_n$ count the cyclic $p$-primary factors of order at least $p^n$. Then
$$
 [J_n:\mathbf Q]=N^2,\qquad
 (r_1(J_n),r_2(J_n))=(N,(N^2-N)/2),\qquad
 t_n\ \ge\ 1+\frac{N^2-N}{2}+r-2+b.                            \tag{1}
$$
In fact a particular strict multiplicative Kummer group *on $J_n$* contains a free $(\mathbf Z/N)^{r-2+b}$. For the curve with coefficient 225, a single count at most $2+(N^2-N)/2$ implies $b=0$ by evenness of $b$. The construction over $\mathbf Q$ uses one compact scalar equation. The [two individual ordinary fields over the CM field](2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md) give another tradeoff, with smaller degree and two compact scalar equations.

## The finite representation

Use additive notation $\epsilon:E[N]\times E[N]\to\mu_N$ for the perfect alternating Weil pairing, so scalar multiples on the source act by the corresponding powers on the target. Write $\rho$ for the linear action and $r_N(g)=gR_n-R_n$. Take $\Sigma$ to include the bad primes, $p$, and infinity. The column representation $U_N$ on $\mu_N\oplus E[N]$ has action
$$
    g(z,P)=(\chi_{\rm cyc}(g)z+\epsilon(r_N(g),\rho(g)P),\ \rho(g)P).
                                                                    \tag{2}
$$
The cocycle identity for $r_N$ and equivariance of $\epsilon$ verify (2). It is also the Cartier dual finite realization of $[\mathbf Z\xrightarrow{R}E]$, with the sign of the cyclotomic coordinate chosen as in (2). Indeed that realization before dualizing has a lift of $1$ given by $R_n$ and off-diagonal entry $r_N$. Dualizing and identifying the elliptic dual by the Weil pairing gives (2) after a possible inversion of the torus coordinate. Equivalently one may take the $N$-torsion of the corresponding extension of $E^\vee$ by $\mathbf G_m$. [Harari and Szamuely, §1, formula (3)](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/motive.pdf#page=6).

Let $M=H^1_c(\mathbf Q,T_pE)$ with the specified places and Tate-modified real cochains. For the large primes in question it is free of rank $r-1+b$. Here are the local and integral points. The usual integral Selmer group fits into the Kummer sequence with endpoints $E(\mathbf Q)\otimes\mathbf Z_p$ and $T_p\Sha(E/\mathbf Q)$, of ranks $r,b$. At a bad prime different from $p$ its integral local Kummer condition is zero for all sufficiently large $p$, since the local point group is an extension of a pro-$\ell$ group by a fixed finite group. At $p$ the local points have $\mathbf Z_p$-rank one, and the localization of a rational nontorsion point has nonzero elliptic logarithm after passage to the formal group. The kernel of this localization in the integral Selmer group consequently has rank $r-1+b$. Away from $\Sigma$ the unramified condition agrees with the integral finite condition, and at the specified finite places the residual representation has no invariants by the local hypothesis and exclusion of finitely many old prime divisors. Thus the compact group equals this strict kernel. The usual integral Selmer is torsion-free since the residual linear representation has no global fixed vector, and $M/N$ injects into finite compact cohomology by coefficient reduction. The latter injects into ordinary global cohomology by the local $H^0$ vanishing.

As over the CM field, the class number one Kummer sequence, compact localization and Brauer local–global injectivity give
$$
 H_c^1(\mathbf Q,\mu_N)=0,\qquad
 H_c^2(\mathbf Q,\mu_N)=U^1(\mathbf Q_p)/U^1(\mathbf Q_p)^N
                              \simeq \mathbf Z/N.                   \tag{3}
$$
In detail take $p$ outside the prime divisors of $\ell-1$ for all fixed bad $\ell$. Rational $\Sigma$-units remove each valuation independently and the old local unit quotients are trivial. The real place contributes zero to Tate cohomology at odd $p$. The global units $\{\pm1\}$ contribute no further relation. Taking inverse limits in (3) gives the single free integral target. The connecting map $\partial_R$ of (2) uses the compact cup with the genuine $r_N$ followed by $\epsilon$; the class of $R$ itself need not be strict. Its integral kernel on $M$ is saturated, of rank at least $r-2+b$, and reduces injectively into the finite kernel.

## The projection over the real division point

On the finite compact kernel, lift uniquely through $U_N$ by (3), and over $G_{J_n}$ project to the first coordinate since $r_N|_{G_{J_n}}=0$. On each specified local decomposition group the projected class is a coboundary, since the compact lift restricted and projected is locally trivial. The result is a multiplicative Kummer class in $J_n^\times/J_n^{\times N}$ which is locally an $N$th power at $\Sigma$ and whose valuations elsewhere are divisible by $N$.

Write $V=\mathbf Q(E[N])$. The two linear properties used here are
$$
 r_N(G_V)=E[N],\qquad
 \operatorname{End}_{\operatorname{Gal}(V/\mathbf Q)}E[N]
                      =(\mathbf Z/N)\operatorname{Id},             \tag{4}
$$
and the linear image contains central $-1$. For a fixed non-CM curve the image is $\mathrm{GL}_2(\mathbf Z_p)$ for all sufficiently large $p$ by Serre's open image theorem. For the specified CM curve the image over $K$ contains the full Cartan: at inert primes by Lubin–Tate and at split primes by the surjective unit actions of the two inertia groups on opposite lines. An element above complex conjugation induces conjugation on the Cartan, whose commutant over $\mathbf Q$ on $E[N]$ is therefore just the scalar ring. More explicitly the algebra generated by the Cartan is $\mathcal O_K/N$ acting regularly, and its fixed subring under conjugation is $\mathbf Z/N$. At residual level the full linear group is irreducible in each case; in the split CM case the two lines are exchanged. The residual Kummer class of the fixed point is nonzero for sufficiently large $p$ by finite generation; restriction to $G_V$ is injective by central $-1$ and inflation–restriction. Its image there is a nonzero stable additive subgroup and is therefore all of $E[p]$. Nakayama gives the first identity in (4) for all $n$. [Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=2).

The projection over $J_n$ is injective. If it vanishes, the central entry $z$ of the lifted cocycle vanishes on $G_{VJ_n}$ because $\mu_N$ is trivial there. For $g,h\in G_V$ the commutator lies in $G_{VJ_n}$. Its central entry is
$$
             \epsilon(r_N(g),y(h))-\epsilon(r_N(h),y(g)).
$$
Take $h$ in the kernel of $r_N|_{G_V}$. The first identity of (4) and the perfect Weil pairing imply $y(h)=0$, hence over $G_V$ the homomorphism $y$ has the form $A r_N$. Equivariance forces $A$ to commute with the full rational linear group. The second identity of (4) gives $A=a\operatorname{Id}$. The displayed commutator is then $2a\,\epsilon(r_N(g),r_N(h))$ by alternation, so $a=0$. Central $-1$ again shows that $y=0$ over $\mathbf Q$, and finite compact-to-usual injectivity completes the argument. This last alternating-pairing step uses the rational commutant.

The full translation subgroup in (4) acts transitively on the fiber of $R$, giving degree $N^2$. Conjugation fixes $R_n$ and has eigenvalues $1,-1$, each of multiplicity one on odd-order elliptic torsion. Precisely $N$ elements of the fiber are real, proving the signature in (1). In the inert case the local residual noninvariance at $p$ follows from good supersingular reduction and $p\nmid p+1$. At the indicated ordinary primes, divisibility of $\#E(\mathbf F_p)$ by four makes $a_p$ even; Hasse's inequality then excludes $a_p\equiv1\bmod p$ for sufficiently large $p$. Thus $E(\mathbf Q_p)[p]=0$ also there.

Finally apply the finite compact duality, integral Euler characteristic, and the modulus estimate $1+p^{n+1}\mathcal O_{J_w}\subset J_w^{\times p^n}$ of [the long elementary-divisor calculation](2026-12-09-all-tame-transfer-tests-for-the-affine-obstruction-and-the-long-elementary-divisors-of-a-single-ray-class-group.md) over $J_n$. Its free baseline is $1+r_2(J_n)$; real places at odd $p$ do not contribute a further factor. This proves (1). The result applies in particular to any fixed non-CM curve of rank at least two at its sufficiently large nonanomalous primes. An upper bound for the required count on an unbounded set of the associated division-point fields remains to be established.
