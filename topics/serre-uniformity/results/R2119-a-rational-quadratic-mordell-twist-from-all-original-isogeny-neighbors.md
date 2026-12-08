# R2119 — A rational quadratic Mordell twist from all actual degree-p isogeny neighbors

Let $E/\mathbf Q$ be non-CM, let $J=j(E)$ be nonintegral, and let $p>37$ be an actual nonsplit Cartan normalizer prime of $E$, with quotient field $K$. Write $d_K$ for its quadratic class, $\Delta$ for the discriminant of a rational Weierstrass equation, and $B_a:Y^2=X^3+a$. In particular the original marked point is $(c_4,c_6)\in B_{-1728\Delta}(\mathbf Q)$. Changing the equation or taking a quadratic twist does not change the sixth class of $\Delta$. Define
$$
 \epsilon=\begin{cases}1&p\equiv1\pmod6,\\-1&p\equiv5\pmod6,\end{cases}
 \qquad p^*=(-1)^{(p-1)/2}p,\qquad
 D=p^*d_K^{\,\mathbf1_{p\equiv3\ (4)}}\quad\bmod\mathbf Q^{\times2},
 \qquad C=B_{-1728\Delta^\epsilon}.
$$
The quadratic field $\mathbf Q(\sqrt D)$ is real, and ramifies at $p$ since the original $K$ is unramified there. Put $\eta=(\cdot/p)$, choose any nonsquare $b\in\mathbf F_p^\times$ and a primitive $\zeta_p$, and set
$$
 N_p=\left|\operatorname {Norm}_{\mathbf Q(\zeta_p)^+/\mathbf Q}
          \left(\sum_{x\in\mathbf F_p}\eta(x^2-b)\zeta_p^x\right)\right|.
$$
This is a positive integer depending just on $p$. Write $H=\operatorname{den}(J)$ in lowest terms. The original Tate congruences give $p\mid v_q(H)$ and $q\equiv\pm1\pmod p$ at every $q\mid H$, so $H^{1/p}$ is an integer and $q\ge2p-1$. We prove
$$
 \operatorname{rank} C^{(D)}(\mathbf Q)=0
 \quad\Longrightarrow\quad H^{1/p}\mid N_p,\qquad
 N_p\le (p+1)^{(p-1)/4}.                                     \tag{1}
$$
The same implication holds if the particular point in the proof is torsion. Thus if $H^{1/p}\nmid N_p$, this explicitly specified quadratic twist has a point of infinite order. One pole with $p^2\mid v_q(H)$ suffices, as $p^2\log(2p-1)>\tfrac14p(p-1)\log(p+1)$. Other pole orders may be shallow. For $p\equiv1\pmod3$, $C=B_{-1728\Delta}$ itself has the nontorsion original marked point, as its formal logarithm at any pole, after transfer to the fixed good model $B_{-1728}$ and the differential specified in §3, has finite valuation $v_q(H)/6$. The point detected by (1) gives a second independent direction over the particular quadratic field $\mathbf Q(\sqrt D)$, anti-invariant for that field. For $p\equiv2\pmod3$ the base curve used in (1) is $B_{-1728/\Delta}$.

## 1. Identifying the marked neighbor curves over their genuine line fields

Give $E$ its chosen rational invariant differential $\omega$. For each cyclic order-$p$ subgroup $L$ of $E[p]$ let $\phi_L:E\to E_L$ be the quotient and choose $\omega_L$ uniquely by $\phi_L^*\omega_L=\omega$. The invariants $c_{4,L},c_{6,L},\Delta_L$ belong to the actual line field. The following sixth root is defined there with its sign and phase and is functorial under Galois:
$$
                         a_L^6=\Delta_L/\Delta^\epsilon .       \tag{2}
$$
On the moduli space of such pairs form $F_\epsilon(\tau)=p^2\eta_{\rm Ded}(p\tau)^4\eta_{\rm Ded}(\tau)^{-4\epsilon}$, where $\eta_{\rm Ded}$ is Dedekind's eta function. The two exponent sums for the Newman criterion are $4(p-\epsilon)$ and $4(1-\epsilon p)$, divisible by $24$ in both cases. The weight $2(1-\epsilon)$ equals zero or four. The exponent product $p^4$ is square and the weight is even, so the character is trivial. This is a weakly holomorphic form on $\Gamma_0(p)$ with rational $q$-expansion at infinity, regular and nonzero away from the cusps. It descends over $\mathbf Q$ as a rational section of the indicated power of the differential line by the $q$-expansion principle at the rational cusp. The criterion is given, with the two congruences and square condition, in Rouse–Webb, *On spaces of modular forms spanned by eta-quotients*, p. 2 ([author PDF](https://users.wfu.edu/rouseja/cv/etaquos.pdf#page=2)); their references [12,13] are Newman's original papers.

Take $a_L=F_\epsilon(E,L,\omega)$. At the Tate cusp corresponding to $\mu_p$, the map is $z\mapsto z^p$ and the quotient differential is $p^{-1}dz'/z'$. Thus $\Delta_L=p^{12}\Delta(q_T^p)$ for the standard source differential; this accounts for the displayed $p^2$. The Fourier product gives (2) at that cusp and hence on the entire modular curve. The weights in (2) agree upon replacing $\omega$ by an arbitrary nonzero multiple. Define actual points on a common elliptic curve
$$
       Y_L=(a_L^{-2}c_{4,L},a_L^{-3}c_{6,L})\in C(\mathbf Q(L)).
                                                                    \tag{3}
$$
All choices are made over the line field. In particular $\sigma Y_L=Y_{\sigma L}$ without a line-dependent automorphism of $C$.

## 2. The sign on the original normalizer

Identify the underlying two-dimensional residual vector space with $\mathbf F_{p^2}$, its nonsplit torus acting by multiplication, and fix a reference line $\mathbf F_p$. For $L=\mathbf F_p z$ set
$$
                     h(L)=\eta(N_{\mathbf F_{p^2}/\mathbf F_p}z).
$$
It is independent of scaling $z$ by $\mathbf F_p^\times$. Translations in the torus multiply it by $\eta(\det)$ and the involution $z\mapsto\bar z$ fixes it while having determinant $-1$. These generate the full normalizer. On the actual Galois image $h(gL)/h(L)$ is therefore the character represented by $D$: the determinant is cyclotomic and the outer sign is the true character of $K$. This argument also works for a proper subgroup of the normalizer. A different identification or reference line can change the overall sign only, with the normalizer fixed. The sum in the group law
$$
                             Y=\sum_L h(L)Y_L                    \tag{4}
$$
satisfies $gY=\chi_D(g)Y$. Quadratic descent identifies it with an actual rational point of $C^{(D)}$. Neither a rational idempotent nor the inverse of a group order occurs here. In particular the sign is $p$ for $p\equiv1,5\bmod12$ and $-p\,d_K$ for $p\equiv7,11\bmod12$. The base exponent $\epsilon=1$ for $p\equiv1,7$, and $\epsilon=-1$ for $p\equiv5,11$.

## 3. One formal logarithm at every true pole

Fix $q\mid H$, $d=v_q(H)$ and $s=d/(6p)\ge1/6$. In a splitting extension put the source in Tate form with parameter $q_T$ of valuation $d$ and write $w^{6p}=q_T$. Normalize a valuation by $v(q)=1$. Over a further extension choose $\Delta^{1/6}$ and transfer $C$ to the fixed good curve $B_{-1728}$ by dividing its coordinates by the square and cube of $\Delta^{\epsilon/6}$. Formula (3) now normalizes the marked coordinates of $E_L$ by the corresponding sixth root $a_L\Delta^{\epsilon/6}$ of $\Delta_L$. A common change of differential is harmless since its square scales that sixth root (up to one common sixth root of unity). This argument can be performed on the universal Tate curve before specialization, so requires no nontrivial local Kummer automorphism of the *specialized* Tate parameter.

For the $p$ étale lines let the neighbor parameters be $u_j=\zeta_p^j w^6$, $j\in\mathbf F_p$. The quotient differential is $dz/z$. If $h_0(T)=\prod_{m\ge1}(1-T^m)^4$, the Tate discriminant is $u_j h_0(u_j)^6$. Over the universal series field containing $\mu_{6p}$, fix the sixth root of the source discriminant $w^p h_0(w^{6p})$. The substitution $w\mapsto\zeta_p^a w$ fixes that root, the source and the coefficient field; it permutes the étale lines by $j\mapsto j+6a$. By the rationality and equivariance of (2) the sixth roots for these neighbors are therefore exactly
$$
            \xi\,\zeta_p^{j/6} w\,h_0(u_j) \qquad (j\in\mathbf F_p)           \tag{5}
$$
for one common $\xi\in\mu_6$, where $1/6$ is taken in $\mathbf F_p$. Indeed the quotient of each root by its indicated expression is constant in $\mu_6$, and the substitution acts transitively on the labels. This proves that the actual marking contributes no variable sixth-root phase. For the $\mu_p$ neighbor the root is $p^2$ times a sixth root of the Tate discriminant at $q_T^p$; the factors $p^4,p^6$ in its invariants cancel, and its resulting formal parameter on $B_{-1728}$ has valuation $p^2s$.

On this good curve take the usual local parameter $-X/Y$ at the origin and the Néron differential $dX/(2Y)$. For an étale neighbor it equals, as a parameter, $-\xi Z h_0(Z^6)c_4(Z^6)/c_6(Z^6)$ with $Z=\zeta_p^{j/6}w$. The Tate series have integral coefficients at $q$, with $c_4(0)=1$ and $c_6(0)=\pm1$ according to the common convention. Thus this is a unit times $Z$ times an integral series in $Z^6$ with constant one. The $\mu_6$ automorphisms on $B_{-1728}$ scale this parameter and the invariant differential by the same character. The pullback of the formal logarithm has expansion
$$
                     \sum_{\substack{n\ge1\\ n\equiv1\ (6)}} c_n Z^n/n,
            \qquad c_n\in\mathcal O_q,\quad c_1\in\mathcal O_q^\times.       \tag{6}
$$
Here the coefficients are integral before integration by the regular differential and integral substitution. There is one common set of coefficients for all $j$. Equivalently one can obtain the congruence $n\equiv1\bmod6$ by scaling $Z$ by a sixth root of unity. All points in (4) are in the formal neighborhood; (6) converges and has unit derivative, and $s\ge1/6>1/(q-1)$ puts every summand in the logarithm disk. If $Y$ is torsion, its logarithm is zero.

Relative to the affine chart of lines $j\in\mathbf F_p$ with the multiplicative line at infinity, their weights $h(L_j)$ are the quadratic character of the anisotropic norm form on a linear affine section of the underlying vector space. Thus they are $\pm\eta((j-j_0)^2-b_q)$ for some $j_0\in\mathbf F_p$ and a nonsquare $b_q$. The leading coefficient of the logarithm of (4) is consequently $c_1$ times a sign, a $p$-th root of unity and
$$
                    S_{a,b_q}=\sum_{x\in\mathbf F_p}
                                \eta(x^2-b_q)\zeta_p^{ax},
                            \qquad a\ne0.                          \tag{7}
$$
For $n\ge7$ in (6), $ns-v_q(n)\ge7s$: this is immediate when $q\nmid n$, and if $v_q(n)=e\ge1$ then $n\ge q^e\ge7+6e$ since $q\ge2p-1$. The $\mu_p$ neighbor has logarithm of valuation $p^2s\ge7s$. The vanishing of the sum forces $v(S_{a,b_q})\ge6s=d/p$. All these estimates are invariant under the temporary extensions; the normalization has $v(q)=1$.

## 4. The single integer and the scope of the rational test

Every nonsquare $b_q$ is $b$ times a nonzero square. Therefore (7) is a Galois conjugate of the one integer in $\mathbf Q(\zeta_p)^+$ used in $N_p$. It is real by $x\mapsto-x$. It is nonzero because the unique rational linear relation among $1,\zeta_p,\ldots,\zeta_p^{p-1}$ is the constant relation, whereas $\eta(x^2-b)$ is nonconstant: its values are signs and its sum equals $-1$ by counting $(x-y)(x+y)=b$. The real cyclotomic field is unramified at $q$, and the integer norm consequently has $v_q(N_p)\ge d/p$, even if the chosen conjugate changes with $q$. Plancherel for the additive group gives $\sum_{a\ne0}|S_{a,b}|^2=p^2-1$, since the zero term is $-1$. Pairing $a$ with $-a$ and applying arithmetic–geometric mean to the $(p-1)/2$ absolute squares in the real norm gives $N_p\le(p+1)^{(p-1)/4}$. This proves (1).

The points (3) also give information below the numerical threshold. Write $m$ for the order of the actual projective rotation group over $K$. It acts freely on $\mathbf P^1(\mathbf F_p)$ as a subgroup of the nonsplit torus. On the orbit of the multiplicative line $L_0$, its points in (3) are all distinct modulo torsion. Indeed, at the chosen pole $Y_{L_0}$ has logarithm of valuation $p^2s$ and each of its other translates has logarithm of valuation $s$, by (5)–(6). Translating a putative equality modulo torsion back to $L_0$ now contradicts these different valuations. In particular their span modulo torsion over the actual projective division field is a faithful rational representation of that cyclic rotation subgroup. This statement has no denominator-size threshold. It does not by itself force the nontrivial *quadratic* character in (4) to occur at every shallow pole.

The earlier R2119 [two cubic targets](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) use the cuspidal or principal type coming from the curves with cubic twisting parameters divisible by $p$; on the width-$6p$ branch those parameters have $p$-valuation $1$ or $2$ modulo three. Here ordinary degree-$p$ isogenies on the original $E$ furnish all marked points on $C$, and the quadratic character on its projective lines selects (4). The finite cyclotomic sum estimate is the elementary quadratic case of the older physical Fourier estimates. The new assertion concerns this quadratic twist and its actual rational point. In sixth-power coefficient classes, the earlier width-$6p$ coefficients are $-1728\Delta^\epsilon\,s_0^2 d_K^{3\mathbf1_{p\equiv2\ (3)}}$ with the table's twisting parameter $s_0$; the new coefficient is $-1728\Delta^\epsilon D^3$. Their ratio has $p$-valuation nonzero modulo three because $p\nmid d_K$ and $3\nmid v_p(s_0)$. The width-$3p$ column involves the opposite cubic contact and has its own arithmetic coincidences; (1) does not presume that three curves are always pairwise nonisogenous.

For example if $J$ is a rational cube then $\Delta$ is a cube and $C^{(D)}$ is a quadratic twist by $d_2D$ of $B_{-1728}$, where $d_2=[\Delta]$ is the two-division sign. If $d_2D$ is $1$ or $-3$ in $\mathbf Q^\times/\mathbf Q^{\times2}$, this curve has rank zero: $B_{-1728}$ is rationally $3$-isogenous to a curve isomorphic to $B_1$, and the $-3$ twist of a rational $j=0$ curve is again rationally $3$-isogenous to it. The classical curve $B_1$ has rank zero (curve $36\mathrm a$, also used in the original discriminant-curve result). Hence $H^{1/p}\mid N_p$ for these specified inputs. [R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) already gives integrality for sufficiently large $p$ in the $d_2=D$ row by stripping $p$ from the appropriate sign conductor; that older asymptotic exclusion is retained. For $p\equiv3\bmod4$ and $d_2=-3D$ the stripped $\chi_{d_2}\chi_K$ row is the even character of odd conductor attached to $3p$; R1923's odd-conductor row for this product requires an odd character. Individual other criteria may still apply. No rank-zero assertion for arbitrary $\Delta$ or $K$ is made.


## 5. Two distinct original primes force the new direction without a deep single-prime hypothesis

Suppose the same original curve has another nonsplit-normalizer prime \(r\ge p\), with \(r\ne p\). At every actual pole its order \(d\) is divisible by \(pr\), and \(q\ge2r-1\). Hence
\[
 H^{1/p}\ge q^r\ge(2r-1)^r
      >(p+1)^{(p-1)/4}\ge N_p .
\]
The point (4) therefore has infinite order. This uses the actual original second prime and does not require assigning it to the same Eisenstein companion as \(p\). If there is more than one original nonsplit-normalizer prime, the construction for each prime other than the largest supplies its stated nonzero quadratic direction. No independence between directions constructed for different \(p\) is asserted here; when \(\epsilon=1\), independence from the original rational marked point follows from the opposite quadratic Galois action as above.

The same argument gives the previously stated single-prime conclusion when \(p^2\mid d\) at just one pole. These are rational positive-rank conclusions about the specified curves, rather than a bound on their possible ranks or twisting parameters.

## 6. A self-contained rank-zero calculation for the stated specializations

The rank-zero fact used in §4 can be verified by a two-isogeny descent. Translate \(B_1:y^2=x^3+1\) to
\[
 E_1:\ y^2=x^3-3x^2+3x.
\]
For \(y^2=x^3+ax^2+bx\), let \(\alpha\) be the standard two-isogeny descent map, taking a nonzero abscissa to its square class and the point \((0,0)\) to \(b\). Its image is represented by squarefree divisors \(d\) of \(b\), and membership is detected by a primitive equation
\[
 N^2=dU^4+aU^2V^2+(b/d)V^4.
\]
On \(E_1\), all nonzero real abscissas are positive because \(x^2-3x+3>0\). Thus \(\alpha(E_1)=\{1,3\}\), both classes being supplied by the origin and the rational two-torsion.

The two-isogenous curve is
\[
 E_1':\ y^2=x^3+6x^2-3x.
\]
Its classes \(1,-3\) are present. Class \(3\) would require
\(N^2=3U^4+6U^2V^2-V^4\).
Modulo three this forces \(3\mid V,N\), and primitivity then gives valuation exactly one on the right, impossible for a square. Class \(-1\) would require
\(N^2=-U^4+6U^2V^2+3V^4\); reduction modulo three instead forces \(3\mid U,N\) and the same contradiction. Thus \(\alpha(E_1')=\{1,-3\}\).
The standard two-isogeny rank formula
\(2^{\operatorname{rank}E_1}=|\alpha(E_1)|\,|\alpha(E_1')|/4\)
gives rank zero.

The rational three-isogeny on \(B_a\) has target \(B_{-27a}\). Scaling by two identifies \(B_{-27}\) with \(B_{-1728}\), and a quadratic twist by \(-3\) has coefficient \(-27a\). These observations prove both rank-zero specializations in §4.

## 7. Exact inputs and verification

The local fact that the actual Cartan field \(K\) is unramified at \(p\) is contained in the inertia argument of [Le Fourn–Lemos, Appendix B, pp. 769–770](https://pure.mpg.de/rest/items/item_3326327_10/component/file_3402793/content?download=true): the original inertia is contained in the nonsplit Cartan. Also complex conjugation lies in its outer coset, since it has distinct eigenvalues \(1,-1\) over \(\mathbf F_p\), whereas a nonscalar nonsplit-Cartan element does not. Thus \(K\) is imaginary, the class \(D\) defined above is positive, and its \(p\)-valuation is odd. These properties hold for the actual image, including the proper index-three case.

The [complete immutable source](https://github.com/Rogerhu12/math-research-public/blob/18395dda5cf364948d0f69c5b2a47bd6f438a2cd/topics/serre-uniformity/notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md) has been read in full. A second independent review checked the eta weights and \(p^2\) factor, the universal sixth-root phase argument, the normalizer character, the simultaneous logarithm valuations, and the single cyclotomic norm. The root review also directly read the eta-quotient criterion in the cited author PDF and the quoted inertia argument, and checked the exact two rows of R1923 used for comparison. The rational two-isogeny descent in §6 is included to avoid a database rank assumption.
