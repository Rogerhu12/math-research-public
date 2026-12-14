# R4163 — A short integral Hecke projection and a positive integer supported on small primes for each original Fermat first digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md)。以下保留全部证明正文。

# A short integral Hecke projection and a positive integer supported on small primes for each original Fermat first digit

Let $p$ be a sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$ and $q=19$ or $37$. Retain the [actual signed first-orbit reading](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md) $U_{q,p}$ and its [integral transfer to weight $p+3$](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). Put $B_p=6p+12$. The same good Hecke correspondence
$$
                 \sum_{\substack{n\le B_p\\(n,3p)=1}} c_n T_n              \tag{1}
$$
projects integrally to the marked characteristic-zero line of the high definite space. Its coefficients may be taken in $\mathbf Z_p$. For both original first digits only their residues modulo $p$ are required. These residues can be obtained from the first $B_p^2$ coefficients of an integral Fourier expansion basis at the fixed classical level $27$, together with the Hecke character $D^{p+2}$. The construction does not use either active toric reading.

There are positive integers $M_{q,p}$ so obtained, all of whose prime factors are at most $Cp$, with
$$
   \log M_{q,p}\le C'p^2,\qquad
   \frac{U_{q,p}}p\equiv \frac{M_{q,p}^{p-1}-1}{p}\pmod p.               \tag{2}
$$
The constants depend only on the two fixed packets and the old level. In particular $p$ does not divide $M_{q,p}$. This gives a finite good-Hecke computation for the actual marked digit, with a linear norm bound on every quaternion correspondence, including the cross-component arrows. The [lower bound for a short family of translates](../notes/2026-12-14-the-two-actual-fermat-colors-remain-independent-under-all-short-hecke-correspondences-and-cannot-generate-the-unit-full-fibre-by-cartan-translates.md) concerns producing the full fibre in the low principal-level space. Here the characteristic-zero projection is taken on the transferred high coefficient space.

## Prime-to-$3p$ Fourier duality with a linear bound

Set $k=p+3$ and $h=(p+1)/2$. Untwist the high definite coefficient at $p$ as in the transfer. The classical simultaneous eigenforms then have weight $k$, trivial central character and conductor $27$. They are new at $3$, where the fixed local type, possibly multiplied by the indicated unramified quadratic, has exponent three. They are spherical at $p$. The change of Hecke normalization for every $(n,3p)=1$ from the classical $T_n$ to the definite operator is multiplication by $(n/p)n^{-h}$. This follows on primes from the transfer, and on prime powers from the weight-two and weight-$k$ Hecke recursions. This factor is a $p$-adic unit. The classical spectral subspace $S$ is the span of the normalized newforms having the specified type. The toric test at $3$ has multiplicity one. This subspace is defined over $\mathbf Q_p$: the fixed local type of the rational weight-two eigenform, its quadratic twist and the trivial central character are stable under coefficient conjugation. Equivalently one may work with the full conjugation-stable packet of these newforms and their single local test lines. The untwisted marked eigenform is $\theta(D^{p+2})$, with rational Fourier coefficients.

Take for $S_{\mathbf Z_p}$ its full integral Fourier-expansion lattice. Over $\mathbf Q_p$ the Hecke algebra on $S$ is the product of its coefficient fields by multiplicity one. A linear functional on this product corresponds to the form whose $n$th coefficient is its value on $T_n$: over a splitting field this just pairs each coordinate with the normalized eigenform, and the description descends. Hence the full integral Hecke algebra spanned by all $T_n$ is the lattice dual to $S_{\mathbf Z_p}$. Indeed the dual of their span consists exactly of the integral Fourier expansions. This argument uses no integral Jacquet--Langlands isometry.

The prime-to-$3p$ coefficients with $n\le B_p$ already detect reduction modulo $p$ in this entire lattice. All coefficients at multiples of $3$ vanish in characteristic zero by newform theory at exponent three with trivial central character. If the asserted coefficients vanish for a residual form $f$, its Katz derivative $\Theta f$ has all coefficients through $B_p$ zero, including multiples of $p$. Its weight is $k+p+1=2p+4$. The index of $\Gamma_0(27)$ is $36$, so the [Sturm bound](https://doi.org/10.1007/BFb0072985) gives $\Theta f=0$. Equivalently one can use the degree bound for the Hodge bundle on the good modular curve in this weight. A nonzero residual form killed by $\Theta$ has filtration divisible by $p$. The filtration must be nonnegative, at most $p+3$, and congruent to $4\bmod(p-1)$. Neither $0$ nor $p$ satisfies that congruence for large $p$. This uses the prime-to-level theta and Hasse-invariant filtration theorem of Katz, *A result on modular forms in characteristic $p$*, LNM 601, pp. 53–61; see also [Diamond, the theta kernel and partial Frobenius](https://doi.org/10.1017/S1474748021000530). The full Fourier lattice is saturated, so zero reduction of the Fourier expansion is zero in $S_{\mathbf Z_p}/p$. Duality and Nakayama prove that the indicated short good $T_n$ span the *whole integral Hecke algebra as a module*. Generalized residual eigenspaces are included.

The marked residual block in the definite high coefficient $X^\vee$ has characteristic-zero rank one by the integral transfer. Its projector belongs to the completed good Hecke algebra by the finite Henselian decomposition. The good-prime character algebra acts faithfully on the classical characteristic-zero packet and on the definite one with the displayed normalization. In either normalization its integral ring is the same. Consequently the preceding module span gives (1) as an equality of characteristic-zero operators on all definite forms of the given type, preserving their actual lattice.

For an explicit prescription, extract a $\mathbf Z_p$-basis from the short $T_n$ by choosing independent coefficient rows modulo $p$ on $S_{\mathbf Z_p}$. In this basis the multiplication matrices for the short $T_m$ modulo $p$ follow from the Hecke formula for the $n$th coefficient of $T_m f$: it uses only indices $mn/d^2\le B_p^2$. In the resulting finite algebra solve for the element $E$ with $(T_n-a_n(\theta(D^{p+2})))E=0$ for every basis operator and with marked eigenvalue one. It is unique: the marked local algebra has rank one and in every other local factor at least one of the differences is a unit. This gives $E$ and hence the coefficients in (1) modulo $p$, applying the unit normalization when passing to the definite model. Henselian lifting gives the full integral projector if desired. No height bound for a characteristic-zero eigenbasis or a rational idempotent denominator is used.

## The divided active divisor only needs the residual projector

Use the raw old arrays and their fixed stabilizer and $3$-projectors from the transfer. On the fixed $K_p$-eigenlines write $E_s$ for its integral high test reducing to the invariant Dickson polynomial $\theta=X^pY-XY^p$ in the full reduction of $X$. In component $i$ the genuine real active test is a sum $\sum_g c_{ig}X(g)E_s$ with $\sum_g c_{ig}=0$ exactly. This identity holds in each raw component since projecting the corresponding scalar array gives an old multiple of the rank-zero passive form, on which the active toric period is zero. Here “rank-zero” refers to the conductor-$27$ passive elliptic curve. Therefore the *whole* active test is divisible by $p$ in the high coefficient lattice.

Modulo $p$, pass its divided test to the quotient $Q$ of $\bar X$ used in the transfer. Its vector is $\sum_g c_{ig}B(g)$ with
$$
       B(g)=\frac{X(g)E_s-E_s}{p}\pmod{p,\ \det^{-1}\mathscr D
                                                   \operatorname{Sym}^2}.
$$
The marked high dual eigenfunction reduces to $Q^\vee$, so this quotient retains its evaluation. Normalize the scalar old vector $\phi_0$ by passive value one. As raw seed in $X^\vee$, lift the array $\phi_0(i)L_s$, where $L_s(\theta)=1$ is the nonsplit endpoint functional in $Q^\vee$, then perform the fixed old averages. Its reduction in the trivial quotient of $Q^\vee$ is $\phi_0$. Project with (1). The resulting high eigenfunction still has passive value one modulo $p$, since the good projector is one on the scalar old residual system. Thus its evaluation on the divided active test, multiplied by $-2$, is $U_{q,p}/p\bmod p$ by (5)–(6) of the transfer, with the same real phase built into $c_{ig}$. A change of the coefficients of (1) by multiples of $p$ makes no change here.

## Prime support and height of the actual integer

Applying (1) to the averaged seed expresses this evaluation as a finite sum of scalars $L_s(hB(g))$ with the Hecke coefficients, seed values and fixed old weights. Inverses on duals may equivalently transpose the representatives. Here $h$ is the transition for an index-$n$ correspondence with fixed old operations, and $g$ is an actual active or old transition of bounded norm. The [finite-type cocycle with its normalized toric evaluation](R1082-actual-cuspidal-first-carry-finite-logarithm.md) gives the *scalar identity*
$$
                  L_s(hB(g))=L_s(B(hg))-L_s(B(h)).
$$
For a transition $a+bJ$ in the rational quaternion model, each scalar on the right is
$$
             -\tfrac12\mathcal L_1\!\left(\frac{Na}{Na+Nb}\right),
       \qquad \mathcal L_1(x)=\sum_{d=1}^{p-1}\frac{x^d}{d}.
$$
The common conjugate-line frame at $p$ has $J:z\mapsto C\bar z$, $N C=-1$, and $C^{p+1}=-1$. The two norms in this formula are the rational norms of the coefficients in the fixed model $K+KJ$. The same factors and the $-2$ comparison are proved for both inert residue classes modulo $12$ in the extreme transfer. The cocycle expansion requires no linearization of $hg$ as a product of norms.

Represent each old class by a fixed rational quaternion ideal. As in the short-translate bound, every index-$n$ relative ideal identification has reduced norm at most a fixed multiple of $n$ after clearing a fixed denominator. Taking inverses may be implemented projectively by quaternion conjugation. Multiplying by fixed old representatives preserves this bound. Thus the fraction in each finite logarithm is $A/H$, with $A,B,H=A+B$ nonnegative integers, $H>0$ and $H\le C n$. They can be taken to be $Na,Nb,Na+Nb$ after one fixed integral scaling, in particular $p\nmid H$. A nonzero $A$ or $B$ divisible by $p$ would be divisible by $p^2$, by inertness, which is impossible in this range for large $p$. An endpoint gives $\mathcal L_1(0)=\mathcal L_1(1)=0$.

Write $q_p(t)=(t^{p-1}-1)/p\bmod p$ for a positive integer prime to $p$. The exact binomial identity in the residue field gives
$$
       \mathcal L_1(A/H)=
       -\frac{Aq_p(A)+Bq_p(B)-Hq_p(H)}{H}.
$$
Use this only away from the endpoints. The identity follows by expanding $A^p+B^p-(A+B)^p$ and using $H^{p-1}\equiv1\bmod p$. The Fermat quotient is additive on products modulo $p$, so the genuine digit is now an explicit linear combination of $q_p(\ell)$ for rational primes $\ell\le C B_p$, $\ell\ne p$. If fixed old coefficients were written over the unramified quadratic residue field, take the half trace of each coefficient: the complete left side is rational in the residue field, since $U_{q,p}$ lies in the maximal real subfield of $\mathbf Q(\mu_{p+1})$, totally split at $p$. The passive normalization has residue one. Fixed real cubic color weights may equivalently be written using the two inverse colors together.

For each $\ell$ let $b_{\ell,q,p}\in\{0,\ldots,p-1\}$ be the representative of its collected coefficient in $\mathbf F_p$. Set $M_{q,p}=\prod_\ell\ell^{b_{\ell,q,p}}$. This construction uses the same projector for both curves and only their two prescribed fixed active tests. It gives (2), since $\sum_{\ell\le y}\log\ell\ll y$. The associated test is $M_{q,p}^{p-1}\not\equiv1\bmod p^2$, which implies order two of the native Rubin function and finiteness of the entire usual $p$-primary for that curve. The bounds on the support and height of $M_{q,p}$ do not determine this congruence at infinitely many primes.
