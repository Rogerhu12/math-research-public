# The anticyclotomic mixed height of the two marked rational points on $y^2=x^3+17$

Let $E:y^2=x^3+17$, $P=(-2,3)$, $Q=(-1,4)$, $u=\zeta_3$, $K=\mathbf Q(u)$ and $\delta=u-\bar u$. For every good split prime $p>3$ and each choice $\mathfrak p\mid p$, let $h_{\mathfrak p}$ be the single-$\mathfrak p$ Coleman–Gross height with its ordinary unit-root splitting and $h^-=h_{\mathfrak p}-h_{\bar{\mathfrak p}}$. Then

$$
j_p=h^-([\delta]P,Q)\ne0,\qquad
h^-([\delta]P,\,\ell_P Q-\ell_Q P)=\ell_P j_p\ne0,
\qquad \ell_R=\log_{E,\mathfrak p}(R).
$$

These statements concern actual Mordell–Weil points. They identify a nonzero height functional on the expected enhanced point appearing in the [equal-weight triple](2026-12-07-a-standard-equal-weight-cm-triple-and-the-remaining-rank-two-class.md). Computing its value on the actual generalized Kato class remains open.

## Algebraic lifts and the height

By [R294](../results/R294-jzero-exact-rank-two-by-rational-three-isogeny.md), $P,Q$ are independent and $E(\mathbf Q)$ has rank two. They are independent over $K=\operatorname{End}^0(E)$ by conjugating a relation and subtracting. In particular $P,Q,[u]P,[u]Q$ are $\mathbf Z$-linearly independent. Set $\omega=dx/(2y)$ and choose an algebraic multiple $\beta$ of $x\omega$ whose image in $H^1(E,\mathcal O_E)$ is dual to $\omega$. The two lines have distinct CM characters, with $[u]^*\omega=u\omega$ and $[u]^*\beta=\bar u\beta$. For the chosen embedding $K\hookrightarrow\mathbf Q_p$, the second line is the ordinary unit-root complement: it is stable under Frobenius, its reduction maps isomorphically to $H^1(\mathcal O_E)$, and the induced Frobenius there is a unit. These statements also follow from the CM action on the ordinary Hodge and slope lines.

For each of the four points $T$, the differential $\eta_T=((y+y(T))/(x-x(T)))\omega$ has divisor of residues $(T)-(O)$. Write the logarithm of its algebraic lift to the universal vector extension as $\Psi_{\mathfrak p}(\eta_T)=a_T\omega+\ell_T\beta$. We use the $p$-adic branch and the idèle class character of [R37, §§2–4 and 6.1](../results/R37-cm-period-reciprocity-nonvanishing.md). In the Eisenstein field every ideal is principal and all units are roots of unity, so the same construction uses a generator $\pi$ of $\mathfrak p$, normalizes the local logarithm by $\log(\pi)=0$, and is unramified at every other finite place, including $\bar{\mathfrak p}$.

Let $\mathfrak m=(O)+(P)+(Q)+([u]P)+([u]Q)$. Its generalized Jacobian $J$ is an extension of $E$ by $\mathbf G_m^4$. The invariant differential $\theta_T$ pulling back to $\eta_T$ is defined over $K$. Its restriction to the torus is $d\log$ of the $T$-coordinate by the residue vector of $\eta_T$. Put $R=2P+2Q$, and use the disjoint column divisors $(R+S)-(R)$ for $S=P,Q$. Let $b_S\in J$ be their divisor classes. For each column add to $b_S$ a torus point with coordinates equal to the products of powers of algebraic prime generators representing the unramified local height corrections. Explicitly, the local term at $\mathfrak q\ne\mathfrak p$ has the form $c_{T,S,\mathfrak q}\log_{\mathfrak p}\alpha_{\mathfrak q}$ for the rational local intersection number with its sign and generator $(\alpha_{\mathfrak q})=\mathfrak q$. Use $\prod_{\mathfrak q}\alpha_{\mathfrak q}^{c_{T,S,\mathfrak q}}$ in the $T$-coordinate. The product is finite and the choice of roots has zero logarithmic effect. Outside the finite set of bad reduction and intersections of these fixed divisors, the sets of contributing places and their intersection numbers are fixed. Thus the two algebraic lifts can be fixed simultaneously outside this set. At an exceptional good split prime the construction uses the actual intersection terms there. Denote the resulting algebraic lift by $b'_S$ and set $\mathcal B_{T,S}=\theta_T(\log b'_S)$. Every one of the needed $\mathcal B_{T,S}$ is now a linear logarithmic coordinate on the same $J$. Coleman–Gross integration of the normalized third-kind differential $\eta_T-a_T\omega$ gives

$$
h_{\mathfrak p}(T,S)=\mathcal B_{T,S}-a_T\ell_S.
\tag{1}
$$

The logarithm of the generalized Jacobian computes the Coleman integral of each invariant differential by [Besser, Proposition 2.3 and Corollary 2.4](https://arxiv.org/pdf/math/0209006). The identification of $\Psi$ with the universal extension logarithm is [Besser, Theorem 3.7](https://arxiv.org/pdf/1711.06957). For the intersection formula including unramified places above $p$, see [Bianchi–Kaya–Müller, §2, (2.2)](https://antsmath.org/ANTSXVI/papers/BianchiKayaMuller.pdf).

## Cancellation of the quadratic period

The automorphism $[u](x,y)=(ux,y)$ gives $[u]^*\eta_{[u]S}=\eta_S$, so functoriality of $\Psi_{\mathfrak p}$ gives $a_{[u]S}=\bar u\,a_S$. The isotropic complement yields a symmetric height, and invariance under $[u]$ gives $h_{\mathfrak p}([u]S,T)=h_{\mathfrak p}(S,[\bar u]T)$. Thus

$$
a_P\ell_Q-a_Q\ell_P=\mathcal B_{P,Q}-\mathcal B_{Q,P},\qquad
h_{\mathfrak p}([\delta]P,Q)=h_{\mathfrak p}([u]P,Q)-h_{\mathfrak p}([u]Q,P).
$$

Substitution into (1) yields

$$
h_{\mathfrak p}([\delta]P,Q)=
\mathcal B_{[u]P,Q}-\mathcal B_{[u]Q,P}
-\bar u(\mathcal B_{P,Q}-\mathcal B_{Q,P}).
\tag{2}
$$

Define the following $K$-linear form on the fixed algebraic Lie algebra $\operatorname{Lie}(J^2)$.

$
L(z_P,z_Q)=\theta_{[u]P}(z_Q)-\theta_{[u]Q}(z_P)-\bar u\bigl(\theta_P(z_Q)-\theta_Q(z_P)\bigr).
$

The right side of (2) is exactly $L(\log b'_P,\log b'_Q)$. The coefficient of $d\log$ on the $[u]P$-coordinate of the second torus is $1$, so $L$ is nonzero.

To verify the criterion for the analytic subgroup theorem, a torus character of $J$ could extend only if the corresponding integral combination of $P,Q,[u]P,[u]Q$ vanished in $E$. Their independence gives $\operatorname{Hom}(J,\mathbf G_m)=0$, hence $J^2$ has no nontrivial torus quotient. The connected algebraic group generated by a nonzero multiple of $(b'_P,b'_Q)$ projects onto $E^2$, by the $K$-independence of its projections. Any remaining quotient would be a quotient of the torus kernel and hence trivial. If required to use the logarithm on its compact domain, first multiply the two lifts by a common positive integer and adjust their torus valuations by algebraic rational powers of $\pi$, which have logarithm zero. This preserves their projected independence and their scaled logarithms, as in [R37, §3.1](../results/R37-cm-period-reciprocity-nonvanishing.md). If (2) vanished, the $p$-adic analytic subgroup theorem would place that pair in an algebraic subgroup whose Lie algebra lies in a proper hyperplane, a contradiction. Thus $h_{\mathfrak p}([\delta]P,Q)\ne0$. [Fuchs–Pham, Theorem 2.2](https://arxiv.org/abs/1502.00768) and [published restatement, Theorem 1.1](https://hrcak.srce.hr/en/file/250856)

Conjugation fixes $P,Q$ and takes $\delta$ to $-\delta$. With conjugate choices of height this gives $j_p=2h_{\mathfrak p}([\delta]P,Q)$. Skew adjointness of $[\delta]$ for each single-prime height also gives $h^-([\delta]P,P)=0$. Finally $\ell_P\ne0$, since $P$ has infinite order and the elliptic logarithm is injective on an open subgroup of $E(\mathbf Q_p)$ of finite index. This proves both claims without a finiteness assumption on $\Sha$.


## Application to the actual class for the clean auxiliary pair

Fix the auxiliary pair and the positive-density set of admissible primes in the [application of Castella's Theorem B](2026-12-07-a-fixed-auxiliary-cm-pair-on-the-six-sigma-ray.md). Put $X^*_p=\ell_P Q-\ell_Q P$. The actual class $\kappa_{\xi,p}$ belongs to $\mathbf Q_p X^*_p$ at every such prime. Indeed this is immediate if $\kappa_{\xi,p}=0$. If it is nonzero, Theorem B gives $\dim\operatorname{Sel}(\mathbf Q,V_pE)=2$. The two independent Mordell–Weil points then span the full Selmer space, and the restriction at $p$ has rank one since $\ell_P\ne0$. The actual class has zero restriction, so it lies on the indicated line. This use of the strict local condition is also explicit in [Castella, §1.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).

Consequently the height $h^-([\delta]P,\kappa_{\xi,p})$ can be evaluated on the Mordell–Weil subspace even before the dimension of the Selmer group is known. The unique scalar $c_p\in\mathbf Q_p$ satisfying $\kappa_{\xi,p}=c_p X_p^*$ is
$$
c_p=\frac{h^-([\delta]P,\kappa_{\xi,p})}{\ell_P j_p}.
$$
The denominator is nonzero by (2). For this fixed clean choice, the equivalence in Theorem B gives
$$
h^-([\delta]P,\kappa_{\xi,p})\ne0
\ \Longleftrightarrow\
\kappa_{\xi,p}\ne0
\ \Longleftrightarrow\
\#\Sha(E/\mathbf Q)[p^\infty]<\infty .
$$
The unproved assertion is that the numerator is nonzero at infinitely many admissible primes. The comparison with the original test vectors of common conductor at $17$ is a separate issue.
