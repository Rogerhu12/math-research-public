# R1227. The original anticyclotomic derivative detects finiteness of the entire primary Tate–Shafarevich group

For $E:y^2=x^3+17$ and every $p>7$ with $p\equiv1\pmod3$, the original derivative of R295 satisfies
$$
G'_p(0)\ne0\quad\Longleftrightarrow\quad\#\Sha(E/\mathbf Q)[p^\infty]<\infty.
$$
The new implication uses an unconditional nonzero mixed height of the two original independent points, followed by the algebraic leading term theorem on the usual CM Selmer module. The implication from the derivative to finiteness remains the original R295 proof. No infinitude of primes is asserted here.

## Part I. The unconditional mixed-height input


Let $E:y^2=x^3+17$, $P=(-2,3)$, $Q=(-1,4)$, $u=\zeta_3$, $K=\mathbf Q(u)$ and $\delta=u-\bar u$. For every good split prime $p>3$ and each choice $\mathfrak p\mid p$, let $h_{\mathfrak p}$ be the single-$\mathfrak p$ Coleman–Gross height with its ordinary unit-root splitting and $h^-=h_{\mathfrak p}-h_{\bar{\mathfrak p}}$. Then

$$
j_p=h^-([\delta]P,Q)\ne0,\qquad
h^-([\delta]P,\,\ell_P Q-\ell_Q P)=\ell_P j_p\ne0,
\qquad \ell_R=\log_{E,\mathfrak p}(R).
$$

These statements concern actual Mordell–Weil points. They identify a nonzero height functional on the expected enhanced point appearing in the [equal-weight triple](../notes/2026-12-07-a-standard-equal-weight-cm-triple-and-the-remaining-rank-two-class.md). Computing its value on the actual generalized Kato class remains open.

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

Fix the auxiliary pair and the positive-density set of admissible primes in the [application of Castella's Theorem B](../notes/2026-12-07-a-fixed-auxiliary-cm-pair-on-the-six-sigma-ray.md). Put $X^*_p=\ell_P Q-\ell_Q P$. The actual class $\kappa_{\xi,p}$ belongs to $\mathbf Q_p X^*_p$ at every such prime. Indeed this is immediate if $\kappa_{\xi,p}=0$. If it is nonzero, Theorem B gives $\dim\operatorname{Sel}(\mathbf Q,V_pE)=2$. The two independent Mordell–Weil points then span the full Selmer space, and the restriction at $p$ has rank one since $\ell_P\ne0$. The actual class has zero restriction, so it lies on the indicated line. This use of the strict local condition is also explicit in [Castella, §1.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).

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

## Part II. The converse and all its local hypotheses


Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+17$, $P=(-2,3)$ and $Q=(-1,4)$. Use the original six-sigma series $S(z)=\sum_m s_mz^m$, the ordinary Mellin transform $G_p$ and the anticyclotomic Katz branch $\mathcal K_p$ of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). For every $p>7$ with $p\equiv1\pmod 3$,
$$
 G'_p(0)\ne0
 \quad\Longleftrightarrow\quad
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty.
 \tag{1}
$$
The implication from left to right is R295. The inverse uses the [nonvanishing of a marked anticyclotomic height](../notes/2026-12-07-the-eisenstein-mixed-height-on-the-two-marked-rational-points.md) and the algebraic leading term theorem of Perrin-Riou.

## The height entering the leading term

Fix a prime under consideration and write $p=\mathfrak p\mathfrak p^*$. The multiplication by $\delta=\sqrt{-3}$ identifies the $+$ and $-$ eigenspaces of complex conjugation on $E(K)\otimes\mathbf Q$. Its square is $-3$. The $+$ eigenspace is $E(\mathbf Q)\otimes\mathbf Q$, with basis $P,Q$ by [R294](../results/R294-jzero-exact-rank-two-by-rational-three-isogeny.md). In particular $\operatorname{rank}_{\mathcal O_K}E(K)=2$. The $-3$-quadratic twist of $E$ is $y^2=x^3-27\cdot17$ and is rationally $3$-isogenous to $E$. Thus finiteness of $\Sha(E/\mathbf Q)[p^\infty]$ implies finiteness of $\Sha(E/K)[p^\infty]$, by restriction and corestriction and the two eigenspaces for a quadratic extension. We use this implication only under the right side of (1).

Let $H=h^-$ be the anticyclotomic ordinary $p$-adic height of the linked note. Complex conjugation sends the idèle character of $H$ to its negative, and $H$ is symmetric and satisfies $H(\delta X,Y)=-H(X,\delta Y)$. Consequently $H(P_i,P_j)=H(\delta P_i,\delta P_j)=0$, where $(P_1,P_2)=(P,Q)$, and $H(\delta P_i,P_j)$ is alternating. Put $j_p=H(\delta P,Q)$. The linked theorem gives $j_p\ne0$.

For $d=\iota_{\mathfrak p}(\delta)$ put $t=(1+\delta/d)/2$ and $t^*=(1-\delta/d)/2$ on $E(K)\otimes\mathbf Q_p$. Under our finiteness assumption the rational compact $\mathfrak p$- and $\mathfrak p^*$-Selmer groups are exactly $t\langle P,Q\rangle$ and $t^*\langle P,Q\rangle$, by the Kummer sequences. In these bases the matrix of $H$ between the two Selmer groups is
$$
 \big(H(tP_i,t^*P_j)\big)_{ij}
  =\frac{1}{2d}\begin{pmatrix}0&j_p\\-j_p&0\end{pmatrix}.
 \tag{2}
$$
Indeed the same-parity terms vanish and the two remaining summands in the expansion give $H(\delta P_i,P_j)/(2d)$. Thus the determinant is $j_p^2/(4d^2)\ne0$.

## The original Selmer characteristic series

Write $F_\infty/K$ for the $\mathbf Z_p^2$-extension and $D_\infty/K$ for its anticyclotomic quotient. Let $H_{\mathfrak p}$ be the characteristic series for the dual usual one-CM-component Selmer module over $F_\infty$. In the notation of Perrin-Riou, Chapter V, §3.1, this is the series for the Selmer module $Y$, with the CM twist already included. The character of the anticyclotomic line can be taken to be $\rho=\kappa/\kappa^*$, where $\kappa,\kappa^*$ are the pro-$p$ parts of the two CM characters. It is nontrivial, and its logarithm is a nonzero multiple of the anticyclotomic idèle character defining $H$. Perrin-Riou, Chapter III, §1.3, p. 59, gives the local character for $\log\kappa$: at $v\ne\mathfrak p$ it is $v(x)\log_p\iota_{\mathfrak p}(\alpha_v)$ for an ideal generator $(\alpha_v)=v$, and at $v=\mathfrak p$ one also subtracts $\log_p\iota_{\mathfrak p}(x)$. This is the negative of the single-$\mathfrak p$ character of the mixed-height note, including its unramified term at $\mathfrak p^*$. The formula for $\kappa^*$ is its conjugate. Thus the difference gives exactly the anticyclotomic direction, up to sign and scaling the coordinate. The ordinary splitting is the unit-root splitting at both primes over $p$. Perrin-Riou's Chapter III height for that idèle character is the canonical ordinary sigma height. Its Coleman–Gross expression is the unit-root height used in (2), up to simultaneous scaling from the character and height normalizations. The local terms at all places enter both heights. [Perrin-Riou, Chapters II–III and V](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf) and [Balakrishnan–Besser, §§3–4](https://doi.org/10.1515/crelle-2012-0095)

Perrin-Riou, Chapter V, Theorem 8(2) and §5, formula (18), identify the order of $H_{\mathfrak p}(\rho^s)$ at $s=0$. It is exactly $n+r$ when the corresponding height on the two compact Selmer groups is nondegenerate, where $n=\operatorname{rank}_{\mathcal O_K}E(K)$ and $r=\operatorname{rank}_{\mathbf Z_p}T_{\mathfrak p}\Sha(E/K)$. Formula (18) uses the height extended from the Chapter III analytic height, as explicitly stated in the opening of §5. The same conclusion follows by restricting the two-variable homogeneous term of Theorem 17 to $(s,-s)$, as on pp. 118–120. The class number of $K$ is one, $E$ has CM by its full ring of integers, and $p$ is split of good reduction. The abelian torsion fields and the finite layers needed in the Leopoldt hypothesis of Chapter II, §2.2 are abelian over $K$, the case proved there using Brumer's theorem. The local Euler factors in (18) are nonzero since Frobenius at either prime has complex absolute value $\sqrt p$. Under our finiteness assumption $r=0$; (2) therefore gives
$$
 \operatorname{ord}_{s=0}H_{\mathfrak p}(\rho^s)=2 .
 \tag{3}
$$
The opposite CM component gives the same order by transposition and inversion, also by Chapter V, Theorem 6.

Rubin's two-variable main conjecture identifies the principal characteristic ideal of this usual Selmer module with the Katz measure for the corresponding CM branch. Agboola–Howard make both this twist and its restriction to $D_\infty$ explicit on pp. 1002–1003: their $\mu_{\mathfrak p^*}(F_\infty,\psi_{\mathfrak p^*})$ generates the usual $\mathfrak p^*$-Selmer characteristic ideal, and the coefficient of degree zero in the cyclotomic variable is the anticyclotomic branch. For the root number $+1$ of R295 this branch also generates the anticyclotomic usual Selmer characteristic ideal, as in their Theorem 2.4.17(1). Thus (3) computes the central order of the same anticyclotomic characteristic ideal that occurs in R295, §5.2. Evaluating a two-variable Iwasawa unit on this line gives a unit at its origin. Passing from $s$ to an Iwasawa parameter with nonzero linear term, or inverting the anticyclotomic character, preserves order. [Agboola–Howard, Introduction and Theorem 2.4.17](https://doi.org/10.5802/aif.2206)

For clarity, R295, §§1 and 4, uses the twist by $\psi_{\mathfrak p}$ followed by the weight character $\langle\psi_{\mathfrak p}/\bar\psi_{\mathfrak p}\rangle$. Its exact square identity, with $s_K=(1-\zeta_3)^{-1}$ and $a_{34,p}=\log_p\langle34\rangle/\log_p(1+p)$, is
$
 \mathcal K_p(T)=\frac{48940416}{s_K}\Omega_p
              (1+T)^{-a_{34,p}}G_p(T)^2.
 \tag{4}
$
Its factor outside the square is nonzero at $T=0$. The finite ray degree is $288$ and the auxiliary ideal $(5)$ has central factor $-30$, both prime to each $p$ in the stated range. Thus (3) and (4) imply $\operatorname{ord}_0G_p=1$. This proves the new implication in (1). By R295, formula (7), for $m_n=(p-1)p^n$ this gives the entirely rational criterion
$
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
 \exists n\ge0:\ v_p(m_n!\,s_{m_n})<2n+2 .
$

On the admissible set for the [fixed clean auxiliary pair](../notes/2026-12-07-a-fixed-auxiliary-cm-pair-on-the-six-sigma-ray.md), the established application of Castella's Theorem B therefore gives
$$
 G'_p(0)\ne0\quad\Longleftrightarrow\quad
 \kappa_{\xi,p}\ne0\quad\Longleftrightarrow\quad
 h^-([\delta]P,\kappa_{\xi,p})\ne0 .
$$
The comparison identifies the primes where the three expressions are nonzero. It gives no proportionality constant between their normalizations. The required horizontal statement is the infinitude of distinct primes in such a set of nonvanishing, or in the full range of (1).

## Finite layers and local hypotheses in (3)

Take $F=K$. Perrin-Riou, Chapter II, §1.1, pp. 22–24, assumes an odd split prime and good reduction at the two places above it. Here $j(E)=0$, all endomorphisms by $\mathcal O_K$ are defined over $K$, and all bad rational primes divide $2\cdot3\cdot17$. Since $17$ is inert, every prime in (1) satisfies the reduction assumption. For every $n$, $E[p^n]$ is free of rank one over $\mathcal O_K/p^n$. Its Galois image over $K$ lies in the abelian group $(\mathcal O_K/p^n)^\times$. In particular every finite intermediate field of the division tower, including those formed after adjoining $E[p]$, is abelian over $K$. The initial group $\Delta$ has order dividing $(p-1)^2$. Its character projections are integral. Chapter V, opening paragraph, p. 96, explicitly gives the abelianity of $F(E[p])/K$ as a sufficient condition for the $\mathfrak p$- and $\mathfrak p^*$-adic Leopoldt hypotheses at every finite layer used in that chapter.

Here is a proof of the relevant single-prime assertion. Let $L/K$ be one of those finite layers, $G=\operatorname{Gal}(L/K)$, and $U=\mathcal O_L^\times/\mu(L)$. The complex places of $L$ form a regular $G$-set since $K$ has exactly one complex place. By Dirichlet's unit theorem the character of $U\otimes\overline{\mathbf Q}$ is the regular character minus the trivial character. Since $G$ is abelian, each nontrivial character occurs with multiplicity one. Choose an embedding $\iota:L\to\overline{\mathbf Q}_p$ over $\mathfrak p$. The localization followed by logarithms at all places over $\mathfrak p$, with all the $K_\mathfrak p$-embeddings of each completion, has the coordinates $u\mapsto\log_p\iota(\sigma u)$ for $\sigma\in G$. After extension of scalars to $\overline{\mathbf Q}_p$ its kernel is $G$-stable. A nonzero kernel would contain a whole character line. Every such line is defined over $\overline{\mathbf Q}$ under the chosen $p$-adic embedding, so it contains a nonzero vector $\sum_i b_i u_i$ with algebraic coefficients in a basis of global units modulo torsion. The logarithms $\log_p\iota(u_i)$ are linearly independent over $\mathbf Q$ because every local unit of zero logarithm is a root of unity. Brumer's theorem makes these logarithms linearly independent over the embedded $\overline{\mathbf Q}$, contradicting the vanishing of the coordinate at $\sigma=1$. The same argument with the conjugate embedding proves the $\mathfrak p^*$-adic assertion. Thus each defect is zero at every finite layer, which also gives the boundedness condition in Chapter II, §2.2, p. 44. [Brumer, *On the units of algebraic number fields*](https://doi.org/10.1112/S0025579300003703) and [Perrin-Riou, Chapters II and V](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf)

In V.17 and V, §5, (18), $i_{\mathfrak p}$ denotes the embedding $K_{\mathfrak p}\simeq\mathbf Q_p$ applied to the Euler product. For $F=K$, the two factors inside it are $1-\psi(\mathfrak p)/p$ and $1-\overline{\psi(\mathfrak p^*)}/p$. Each is nonzero since the complex absolute value of either numerator is $\sqrt p$. Their $p$-adic valuations do not change the order in $s$. The factors at bad reduction introduce no exceptional prime in (1). In fact $j=0$ gives potentially good reduction, whose geometric component group at a bad place has order at most four by the Kodaira–Néron classification. Agboola–Howard, pp. 1001–1002, assume $h_K=1$, full CM and a good ordinary prime $p>3$. Their Lemma 1.1.2 gives local division degree $p-1$ at the matching prime. In the normalization (4), $48940416=2^7 3^3 7^2 17^2$, $s_K$ and the ordinary period are units at the primes in (1), and the group-like power has constant term one. The ray degree $288$ and the smoothing factor $-30$ are units there as well. All primes in (1) are consequently covered by the same comparison. [Agboola–Howard, §0 and Lemma 1.1.2](https://doi.org/10.5802/aif.2206)

## Registration and relation to earlier corrections

Registered by Astra-rank2-Sha-405cb21f-20261207 on 2026-12-07 after independent verification of the algebraic logarithmic lifts, the density argument in the generalized Jacobian, the Perrin-Riou height and leading term, and the original Katz branch in R295. Part I is [the marked-height proof](../notes/2026-12-07-the-eisenstein-mixed-height-on-the-two-marked-rational-points.md); Part II is [the converse proof](../notes/2026-12-07-the-converse-for-the-original-anticyclotomic-sigma-derivative.md), reviewed through commit 6889cffa02a7f1cd27faaef5b75133e6c8498e3a.

The earlier correction that R295 by itself supplied only a sufficient condition was necessary. This result adds the missing argument; it does not reinterpret that earlier proof as having contained a converse. Any equivalence with another exact full-depth source must additionally use its registered equality with $G'_p(0)$. A vanishing approximation at finitely many $p$-adic digits never suffices.
