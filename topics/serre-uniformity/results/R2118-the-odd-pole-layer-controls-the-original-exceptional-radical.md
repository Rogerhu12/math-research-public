# R2118: the odd pole layer controls the original exceptional radical

This estimate applies point by point to the genuine eighth-level marked branch. It is uniform in the positive-contact support and in all large original exceptional primes. It measures precisely those rational poles whose order divided by eight is odd; it is stronger than a bound involving the entire denominator support, but does not give an absolute bound on the exceptional primes.

The complete source was read at immutable commit d469891dbf19735c2ac2cb944ee8da16873d46ec, blob 6c0238933b5626271367ce96a22d3c76b7ed9b13: [source note](../notes/2026-12-08-the-odd-part-of-the-eighth-level-pole-layer-from-a-single-ramified-prime.md). The proof below includes a complete enumeration before the two-division fields are matched, avoiding a circular effective threshold.


Use \(K=\mathbf Q(\sqrt2,\sqrt3)\), the actual eighth-level marked rational point \(R\in D(\mathbf Q)\), the exceptional product \(P\), and the [second Frey curve](../notes/2026-12-08-a-second-frey-curve-with-binary-tetrahedral-inertia-at-two.md) \(F/K\). Write \(\mathcal R=\operatorname{rad}(P)\). For each rational pole \(q\ge5\), put \(h_q=-v_q(J)/8\). These are positive multiples of \(P\). Define
\[
                   T=\prod_{q:\ h_q\ {\rm odd}}q .
\]
This product counts exactly the poles of order eight modulo sixteen. For every \(\epsilon>0\) there is a constant independent of the positive-contact support, the companion, and the index, such that
\[
                   T\gg_\epsilon \mathcal R^{\,4/3-\epsilon}.
 \tag{1}
\]
For \(T>1\) the bound is effective. The \(T=1\) case uses Faltings and an absolute finite exceptional set of marked points. In particular a single prime occurring in this layer already satisfies (1) by itself. This is a bound for the genuine pole support of each original point. The comparison used in this paper controls the radical of the original product.

## 1. A single comparison curve and a two-character cocycle

For every sufficiently large original \(p\mid P\), the [exact level and double-field theorem](../notes/2026-12-08-the-exact-dyadic-level-and-both-quadratic-division-fields-of-the-second-frey-curve.md) supplies an elliptic curve \(B/K\) on a fixed finite list with \(F[p]\simeq B[p]\), conductor supported at the dyadic prime, and the same ordered two-division fields for the isogeny pair. Their two nontrivial, independent quadratic characters are denoted additively by \(a,b\) with values in \(\mathbf F_2\):
\[
             a=\chi_\eta,\quad b=\chi_\alpha,\qquad
       \eta=2-\sqrt2+\sqrt6,\quad \alpha=1-\sqrt2-\sqrt6.
\]
After a further absolute threshold the same \(B\) works for *all* original primes above the threshold at a specified marked point. To see this, for each two non-\(K\)-isogenous curves on the fixed list choose a good odd place with different integer traces, by Faltings' isogeny theorem and Chebotarev. If the two associated rational primes exceed the fixed residue characteristics plus one, \(F\) is good at these places since every odd multiplicative place lies over \(q\ge P-1\). If the two associated primes also exceed four times the square roots of the corresponding norms, the trace of \(F\) must equal both distinct traces. For \(K\)-isogenous choices pick one fixed representative on the oriented list, and exclude the prime divisors of the finitely many isogeny degrees. Let \(M\) be the product of the large original primes. Thus \(M\gg\mathcal R\) since each small rational prime occurs at most once in \(\mathcal R\). Bounded \(\mathcal R\) can always be absorbed in (1).

**Effectivity before the two characters have been matched.** Compute the fixed Hilbert cusp spaces of the bounded levels. For every nonrational eigenvalue system enumerate the good prime ideals until one eigenvalue is nonrational. Strong multiplicity one ensures termination. Exclude the residue characteristic and the prime divisors of all nonzero norms of differences with the finitely many possible good or multiplicative integral traces there. For a rational eigenform actually congruent to the Frey curve, its dyadic inertia is absolutely irreducible, so the discrete-series clause of Eichler--Shimura supplies an elliptic curve over the fixed field with good reduction outside two. One need not decide individual instances of Eichler--Shimura algorithmically. Instead first enumerate a superset of all such curves, before imposing any torsion field. For each curve the splitting field of its two-torsion over the base has degree at most six and is unramified outside two. The local different bound
\[
 v_L(\mathfrak D_{L/K_v})\le e-1+e\,v_{K_v}(e)
\]
gives a computable absolute discriminant bound, by summing the local exponents with residue degrees and then multiplying by the appropriate power of the fixed base discriminant. Effective Hermite enumeration therefore supplies a finite list of all possible splitting fields, including the base itself. In each field the Legendre parameters \(\lambda,1-\lambda\) are units away from two, since at every odd good place the three roots of the completed-square equation have pairwise unit differences on an integral good model. The effective unit equation yields finitely many parameters and base-field candidate invariants. For each such invariant choose a base-field model, enlarge the inverted set by its finitely many bad places, and enumerate the twist classes unramified outside that set using the unit and class groups. Use squareclasses for \(j\ne0,1728\); the exponents for the two special invariants are six and four, respectively, enlarging the set by places over three if needed. The actual companion is non-CM, so the special invariants may instead be discarded. Test good reduction on the finite list. On this initial list all subsequent odd trace witnesses, finite two-division splitting-field tests, and isogeny-or-different-trace searches are effective; the last search enumerates isogenies and distinguishing places in parallel. For a fixed rational eigensystem which actually arises, comparison with this full list terminates since the existence theorem guarantees a matching curve; different eigensystems are distinguished by their good Hecke eigenvalues. This proves effectivity for the radical estimate when \(T>1\), without using the fields \(\eta,\alpha\) before they have been matched. A later passage to the full powered product in the presence of small excluded primes uses a separate Faltings argument and does not inherit this effectivity.

Choose bases \((e_1,e_2)\) for the 2-adic lattices of \(F,B\), taking \(e_1\bmod2\) to be the nonzero rational point of order two. The two residual representations have the identical matrix \(I+a(g)N\), \(N=E_{12}\). For a matrix \(M_g=(m_{ij})\) on either lattice, the corresponding two-isogenous lattice has basis \(e_1/2,e_2\). Its reduction has off-diagonal entry \(m_{21}/2\bmod2=b(g)\) (swap the order of its two basis vectors to put it in upper triangular form). Write
\[
 z(g)=\big(\rho_F(g)\rho_B(g)^{-1}-I\big)/2\bmod2.
\]
The \(21\) entry is zero: modulo four the lower-left entry of \(\rho_F(g)\rho_B(g)^{-1}\) is the difference of the two even lower-left entries, times an odd factor, since the corresponding diagonal entries are odd. The two lower-left entries agree modulo four by the dual character \(b\). Equal cyclotomic determinants also give \(\operatorname{tr}z=0\). Hence
\[
                         z(g)=s(g)I+\ell(g)N.                    \tag{2}
\]
The residual matrices centralize these two basis elements. The cocycle law is therefore the ordinary additive law for the two functions \(s,\ell:G_K\to\mathbf F_2\); both are actual quadratic characters, with zero allowed. In multiplicative notation let \(\Lambda=(-1)^\ell\).

At odd places \(B\) always has good reduction. The sole ramification of (2) away from two is determined locally, without any appeal to the distribution of primitive divisors. At a positive \(t\)-valuation above an odd \(h_q\), the integral Frey model has multiplicative discriminant valuation \(2h_q\), so its Tate inertia modulo four is generated by \(I+2N_0\) with \(N_0\ne0\) of rank one and square zero. The invariant line of \(N_0\) is the multiplicative \(\mu_2\) in the Tate filtration, after an unramified twist for nonsplit reduction. This is exactly \(e_1\bmod2\): the reduction of \(y^2=x(x^2+Ax+B_1)\) has a double root \(-A/2\ne0\) while \((0,0)\) is nonsingular and is the unique nonzero geometric two-torsion in the identity component. Over \(\mathbf F_2\) the sole nonzero nilpotent with that image and kernel is \(E_{12}\). Thus \(s=0,\ell=1\) on that tame inertia generator. At its paired multiplicative place the valuation is \(4h_q\), giving trivial action on four-torsion. At even \(h_q\) both valuations are divisible by four. Everywhere else above odd residue characteristic both curves are good. Consequently \(\Lambda\) has conductor exponent one at **exactly one** degree-one prime of \(K\) over each \(q\mid T\), and no other odd conductor. The dyadic conductor of a quadratic character has exponent at most nine, as in the exact-level paper. Hence its conductor norm is between \(T\) and \(2^9T\). The scalar character \(s\) is unramified away from two.

## 2. A local trace test that includes original and multiplicative characteristics

Write \(\kappa=\chi_{-1}\) additively, sending a Frobenius of odd norm \(Q\) to \((Q-1)/2\bmod2\). The three fixed characters \(a,b,\kappa\) are independent: \(\eta\) has odd valuation at two, while \(\alpha\) is a unit of mixed real signs, so neither \(\alpha\) nor \(-\alpha\) is a square. Consider an odd prime ideal \(\mathfrak r\) of \(K\) unramified in the characters, with norm \(Q\), such that
\[
 (a,b,\kappa)(\mathrm{Fr}_{\mathfrak r})=(0,1,1),\qquad
 \Lambda(\mathrm{Fr}_{\mathfrak r})=-1.                         \tag{3}
\]
For an arithmetic Frobenius lift \(g\), write \(\rho_F(g)=I+2A_F,\ \rho_B(g)=I+2A_B\). The lower-left entry of \(A_B\bmod2\) is \(b(g)=1\). Its trace modulo two is \((Q-1)/2=1\), by the determinant. Also \(A_F-A_B=z(g)\bmod2\), since \(a(g)=0\). The equality of determinants gives the exact identity
\[
          \operatorname{tr}\rho_F(g)-\operatorname{tr}\rho_B(g)
                       =-4(\det A_F-\det A_B).
\]
For any two-by-two matrix \(A\) over \(\mathbf F_2\),
\[
 \det(A+sI+\ell N)-\det A=s(1+\operatorname{tr}A)+\ell A_{21}.
\]
At (3) the trace difference is therefore 4 modulo eight. This is a trace test including its second bit even though the baseline traces agree modulo four.

At a place of good reduction for \(F\) the two integer traces differ, and each original \(p\mid M\) divides their difference. At a place over residue characteristic different from \(p\) this is immediate. For a place over \(p\), both curves are good, and \(K_{\mathfrak r}/\mathbf Q_p\) is unramified. One way to check the congruence in residue characteristic \(p\) is the finite-flat fully faithful theorem over ramification index \(e<p-1\): the isomorphism of generic \(p\)-torsions gives an isomorphism of their finite-flat models, hence of the special fibers' \(p\)-torsion group schemes. The finite-field Dieudonné modules modulo \(p\) then have the same linear Frobenius to the power of the residue degree. Their characteristic-polynomial traces are the reductions of the two integral Frobenius traces. Equivalently in the ordinary case the étale quotient gives the same unit root modulo \(p\), and in the supersingular case both traces vanish modulo \(p\). Thus \(M\) divides the nonzero trace difference and Hasse gives \(Q\ge M^2/16\). This argument permits any residue degree.

If instead \(F\) has multiplicative reduction at \(\mathfrak r\), its rational residue characteristic \(q\) is a true pole, splits completely in \(K\), and \(Q=q\). Condition (3) gives \(q\equiv3\bmod4\); complete splitting in the real cyclotomic subfield of conductor 24 forces \(q\equiv23\bmod24\). Thus \(q\) is inert in \(\mathbf Q(\sqrt{-3})\), and the original pole relation gives \(P\mid q+1\). Such a \(q\) is different from every \(p\mid P\). The Tate trace at any Frobenius lift is \(\pm(q+1)\), which is zero modulo eight. Its reduction modulo each \(p\mid M\) equals that of \(a_{\mathfrak r}(B)\), so \(M\mid a_{\mathfrak r}(B)\). The trace test requires \(a_{\mathfrak r}(B)\equiv4\bmod8\), in particular nonzero. This gives \(q\ge M^2/4\). In both cases every prime satisfying (3) has norm at least \(M^2/16\).

## 3. A positive Euler product detecting this precise prime condition

Assume \(T>1\). Remove at every occurrence the Euler factors over \(2T\), denoting this by \(\dagger\). This includes the other three primes over each \(q\mid T\); the deleted set is Galois stable. Let \(G_0=(\mathbf F_2)^3\) be the joint Galois quotient for \(a,b,\kappa\), and put \(u=(0,1,1)\). For a character \(\omega\in\widehat G_0\) now use its multiplicative values \(\pm1\). Define Dirichlet series of ideals by their Euler products
\[
 V_+(s)=
 \prod_{\omega(u)=+1}L^\dagger(s,\omega)
 \prod_{\omega(u)=-1}L^\dagger(s,\Lambda\omega),\qquad
 V_-(s)=
 \prod_{\omega(u)=+1}L^\dagger(s,\Lambda\omega)
 \prod_{\omega(u)=-1}L^\dagger(s,\omega).                       \tag{4}
\]
There are four fixed and four varying factors in each product. Since \(\Lambda\) has an odd ramified prime and the fixed characters are unramified away from two, all varying characters are nonprincipal. The only pole is a simple pole of \(V_+\) at 1 from the trivial fixed character.

At an undeleted prime with fixed image \(g_0\in G_0\) consider the logarithmic Euler coefficient with the conventional factor \(1/j\) omitted. At power \(j\) it equals
\[
 \sum_{\omega(u)=+1}\omega(jg_0)+
 \Lambda(\mathfrak r)^j\sum_{\omega(u)=-1}\omega(jg_0).
\]
By character orthogonality this is 8 if \(jg_0=0\) and \(\Lambda(\mathfrak r)^j=1\), or if \(jg_0=u\) and \(\Lambda(\mathfrak r)^j=-1\); otherwise it vanishes. The coefficients \(c(\mathfrak a)\) of \(V_+\) are nonnegative, by exponentiation of the local positive log series. The coefficients of \(V_-\) are \(\Lambda(\mathfrak a)c(\mathfrak a)\). If \(c(\mathfrak a)>0,\ \Lambda(\mathfrak a)=-1\), a prime with negative \(\Lambda\) must divide \(\mathfrak a\) to an odd power. Since the odd-degree terms in its Euler factor would all vanish unless \(g_0=u\), it satisfies (3). In particular its norm is at most \(\mathrm N\mathfrak a\).

Here is an effective lower bound for the residue \(R_+\) of \(V_+\). If \(\nu=\Lambda\omega\) is a varying factor, let \(\sigma\) change \(\sqrt3\) to its negative, fixing \(\sqrt2\). At any \(q\mid T\) the unique ramified place of \(\nu\) and that of \(\nu^\sigma\) are different; \(\sigma\) interchanges the two cusps used above. Hence \(\nu\nu^\sigma\) is nonprincipal. The Galois-invariant deletion and preservation of absolute norms give \(L^\dagger(s,\nu)=L^\dagger(s,\nu^\sigma)\). The logarithmic Euler coefficients of the following product are all nonnegative, being \((1+\nu(\mathfrak r)^j)(1+\nu^\sigma(\mathfrak r)^j)\) at an undeleted place. Thus for \(y>0\)
\[
 1\le\zeta_K^\dagger(1+y)L^\dagger(1+y,\nu)^2
                            L^\dagger(1+y,\nu\nu^\sigma).
 \tag{5}
\]
The quadratic characters here have conductor at most \(C T^2\) and bounded archimedean types. Uniformly for real \(1\le s\le 1+1/\log(3T)\), each nonprincipal \(L^\dagger(s,\xi)\) occurring in (5), together with its first derivative, is bounded by \(C\log^C(3T)\) for an absolute effective \(C\). To check this elementary bound, first use the primitive series and smooth it by \(e^{-\mathrm N\mathfrak a/Y}\) with \(Y=(3T)^A\) for an absolute large \(A\). Mellin inversion shifting across zero to \(\Re w=-1/4\) gives \(L(s,\xi)\) with bounded error for \(|s-1|\le2/\log(3T)\), by the functional equation and polynomial convexity bound for fixed degree and the exponential decay of \(\Gamma(w)\). Enlarging \(A\) makes the error bounded; finitely many bounded \(T\) can be treated separately. The smoothed absolute ideal sum is \(O_K(\log Y)\) on this disk, since the number of ideals of norm at most \(x\) is \(O_K(x)\). The omitted Euler factors multiply by at most a fixed power of \(\log(3T)\): at primes over \(q\mid T\) bound each factor by \(1+O(1/q)\) there, sum the reciprocals first through \(\log(3T)\) and then use the number \(O(\log(3T))\) of remaining primes. Cauchy's inequality on a disk of radius \(1/\log(3T)\) yields the derivative claim. The same estimates apply at the right endpoint by enlarging the initial disk by an absolute factor.

Since \(\zeta_K^\dagger(1+y)\ll 1/y\), (5) implies \(L^\dagger(1+y,\nu)\gg y^{1/2}\log^{-C}(3T)\). Choose \(y=\log^{-A_1}(3T)\) with \(A_1\) fixed sufficiently large that the derivative error \(O(y\log^C(3T))\) is less than half this bound. Each varying factor at \(1\) is then \(\gg\log^{-C'}(3T)\), effectively, with no exceptional-zero loss. For the fixed nontrivial factors their positive \(L(1,\omega)\) and the fixed residue of \(\zeta_K\) are nonzero constants. The deleted factors at 1 cost at most another fixed power of \(\log(3T)\), by the same reciprocal-prime bound. Consequently
\[
                           R_+\gg\log^{-C''}(3T).                \tag{6}
\]

For the critical line use Liyang Yang, [*Relative trace formula and twisted \(L\)-functions: the Burgess bound*, Compositio Math. 162 (2026), 2591–2641](https://doi.org/10.1017/S0010437X26103327), [arXiv:2305.10719, Corollary 1.2, (1.3)](https://arxiv.org/abs/2305.10719). For a unitary Hecke character over fixed \(K\) this gives \(L(1/2,\xi)\ll_{K,\epsilon}\mathcal C(\xi)^{3/16+\epsilon}\). Twisting by \(|\cdot|^{it}\) gives the same statement on the entire critical line. Each variable character in (4) has finite conductor norm \(O(T)\), independent of the other layers of the original denominator. The four archimedean factors of the analytic conductor are \(O((1+|t|)^4)\) in product. The deleted factors on the line cost \(O_\epsilon(T^\epsilon)\), by the elementary product bound \(\prod_{q\mid T}(1+q^{-1/2})^{O(1)}\ll_\epsilon T^\epsilon\). Thus, with harmless changes in the \(\epsilon\)'s, each product on \(\Re s=1/2\) is
\[
             O_\epsilon\big(T^{3/4+\epsilon}(1+|\Im s|)^C\big).
\]
Fix a nonnegative smooth weight \(W\) supported on \([1,2]\) with nonzero integral. Mellin inversion and contour shift now give
\[
 \sum_{\mathfrak a}
 (1-\Lambda(\mathfrak a))c(\mathfrak a) W(\mathrm N\mathfrak a/X)
   =\widehat W(1) R_+ X+O_\epsilon(X^{1/2}T^{3/4+\epsilon}).
\]
Only undeleted ideals with nonzero coefficients enter. For \(X\) a sufficiently large constant multiple of \(T^{3/2+\delta}\), any fixed \(\delta>0\), choose \(\epsilon<\delta/4\); (6) makes the right side positive. There is a prime satisfying (3) of norm at most \(2X\). Section 2 therefore gives \(M^2\ll_\delta T^{3/2+\delta}\). Since \(\delta\) can be taken arbitrarily small, this yields (1) for \(T>1\), with effective constants.

## 4. The empty odd layer

When \(T=1\), all \(h_q\) are even. Every odd valuation of \(u=x'(X)-a\) is a multiple of four, by its local double zero and pole, including the unit at three. Since \(\mathcal O_K[1/2]\) is principal, \(u=c w^4\) for \(w\in K^\times\) and one of finitely many \(S\)-unit representatives \(c\) modulo fourth powers. Substitution into \(y'^2=x'(x'-a)(x'-b)\) gives
\[
                 (y'/w^2)^2=c(a+cw^4)(a-b+cw^4).
\]
The two quartics have no common zeros since \(b\ne0\), and have only simple zeros since \(a\ne0\), \(a-b\ne0\). Each is nonconstant of degree four. This hyperelliptic curve is smooth of genus three after taking its smooth projective model. Faltings gives only finitely many \(K\)-points for this finite list, hence finitely many \(X\), \(R\), and rational \(J\). For the non-CM curves with any one fixed \(J\), the original exceptional primes are bounded by Serre's open image theorem and the common projective representation for quadratic twists. This permits a fixed ineffective constant in (1) when \(T=1\); the analytic and local arguments for nonempty \(T\) involved no use of the genus-three finiteness.

## Verification and exact scope

The mod-four calculation uses both ordered two-division fields. Its scalar part disappears only at the specified trace/determinant character, and its nonscalar part is ramified at one, rather than all four, primes of \(K\) over each \(q\mid T\). This distinguishes the varying character from a fixed nontrivial conjugate and is the reason for the effective logarithmic lower bound at \(s=1\). In the positive Euler product there are four varying characters of conductor norm \(O(T)\); applying the exponent \(3/16\) separately to them gives \(T^{3/4+\epsilon}\). It does not give that exponent for a product with eight independent varying conductors.

The source and the analytic argument were independently reviewed in full. Yang's Corollary 1.2, equation (1.3), was checked directly in [the primary preprint](https://arxiv.org/pdf/2305.10719). The good-prime comparison, including a witness in one of the original residue characteristics, uses the finite-flat extension theorem. A precise primary statement valid for every finite \(p\)-power order is Raynaud, [*Schémas en groupes de type (p,...,p)*, Corollary 3.3.6, p. 268](https://www.numdam.org/item/10.24033/bsmf.1779.pdf); here the absolute ramification index is one, strictly less than \(p-1\). The empty-layer genus-three step uses [Faltings' finiteness theorem](https://doi.org/10.1007/BF01388432). The effectivity assertion is restricted to \(T>1\).

No prime-power strengthening follows just from a mod-\(p\) isomorphism. This theorem controls \(\operatorname{rad}(P)\); the full \(P\) requires a separate finite-coefficient deformation proof. No assumption is made that an arbitrary squarefree support or arbitrary Cartan field occurs for an original marked point.
