# R4647 — The undivided critical-prime height is quadratic for the original heat product at a deep split conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-undivided-critical-prime-height-is-quadratic-for-the-original-fermat-heat-product-at-a-deep-split-conductor.md)。以下保留全部证明正文。

# The undivided critical-prime height is quadratic for the original heat product at a deep split conductor

Fix \(q=19\) or \(37\), and an odd good split prime \(p>3\) different from \(q\). At one such prime use exactly the [six-factor signed norm-one test](../notes/2026-12-14-the-same-six-global-fermat-products-detect-the-original-derivative-at-every-large-split-or-inert-prime.md)
\[
 V(m)=\prod_{i=0}^7 W_q(p^{2(t-i)}m)^{[Z^i](1-Z)(1-Z^3)^2},\qquad (m,3pq)=1 .
\]
For all sufficiently large \(t\) (depending on \(q,p\)), fix this test and use the integral heat product \(Z(Y)=\prod_m V(m)^{c_m(Y)}\) with the original rounding at \(M=3pq\) and Hecke multiplier \(A(Y)=3^{h_Y}\asymp Y^2\). Then
\[
                      h(Z(Y))\asymp_{q,p,t}Y^2.                        \tag{1}
\]
The lower bound is for the reduced, undivided Weil height and includes the cancellation between both cubic colors. It comes from one compact band of genuine split exterior primes \(s\asymp Y\). It applies to this particular heat product; it does not give a lower bound over arbitrary integral combinations or over growing marked sets.

Use \(C,\phi,\kappa_q=C/C^c\) and \(F_C\) as in the [split valuation formula](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md). For a split prime ideal of \(K\) write \(\phi\) inside a character of \(K\) for \(\phi\circ N\). The identity \(C=\phi^{-1}\kappa_q^{-1}\) holds on ideles, including its declaration as an identity between Hecke characters at the ramified places; a Fourier coefficient at \(q\) must still use each primitive Euler factor separately.

## A deep test on the very same conductor

Choose a primitive character \(\eta\) in the anticyclotomic \(\mathbf Z_p\)-extension of conductor \(p^t\). Such characters exist at every sufficiently large \(t\): at a split \(p\) the pro-\(p\) ray direction is \(1+p\mathbf Z_p\), and \(K\) has class number one and only six units. All four central Hecke values for \(D\kappa_q^{\pm1}\eta^{\pm1}\) are nonzero for these \(t\). Indeed the signs at \(\eta=1\) are positive for both Fermat cubics, and are unchanged in this split tower. At three \(\eta\) is unramified and \(\eta_3(\sqrt{-3})=1\) by odd order. At other inert places it is unramified and trivial by anticyclotomicity. At every split prime the two local components of the unitarized character are inverse, and their paired epsilon factor is their value at \(-1\), unchanged by the odd-order character. There is no archimedean change. Nonvanishing follows from [Finis, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p02.pdf), taking \(k=1\) in the critical normalization and an auxiliary split coefficient prime prime to \(6pq\) and the fixed conductors; equivalently one can use [Jia's characteristic-zero anticyclotomic nonvanishing theorem](https://impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/224/2/116485/on-l-functions-of-hecke-characters-and-anticyclotomic-towers). There are only four fixed twists.

Let \(T_0=\theta(\eta)\otimes\phi^{-1}\). The highest old scale in the [critical Gram](../notes/2026-12-14-discrete-cuspidal-spectrum-at-the-critical-exterior-primes-of-the-integral-fermat-heat-product.md) is \(L=qp^{2t}\). Its coefficient comes from the top shell, whose coefficient in the six-factor polynomial is one, and from the \(U_q\) chart. All other scales are proper divisors of \(L\). At this scale put \(g=L f_0^{[3pq]}(Lz)\). Consider the Fourier coefficient of index one of the \(\overline{T_0}\)-projection of \(\overline{g^\#}B_0^\#\), with \(B_0=-F_{\bar C}+3F_{\bar C}^{9\mid}\). The superscript \(\#\) uses the usual unitary weight normalization. The distinguished term \(3F_C^{9\mid}\) has zero coefficient at index one. Up to a positive real scalar this Fourier functional is the Petersson trilinear
\[
                   A_0=\langle B_0 T_0^{[3pq]},g\rangle .             \tag{2}
\]
Indeed unit-index evaluation is represented in each local Kirillov model by projection onto the unit shells. At \(p,q\) the primitive \(T_0\) has no local Euler parameter: its two characters at \(p\) are both primitive of conductor \(p^t\), and at \(q\) both are ramified by \(\phi^{-1}\). Hence its newvector is unit-supported and its positive translates are orthogonal to it. At 3 the level is 27, and the unit-supported vector is exactly the 3-depletion in the old space, as follows from the three-vector Gram calculation in [the conductor comparison](../notes/2026-12-14-opposite-root-numbers-remove-the-remaining-ramified-dihedral-characters-from-the-critical-fermat-spectrum.md). Normalizing the resulting Riesz vector changes (2) only by a positive scalar. At all other finite places there is a single spherical line.

## The real \(q\)-chart and the three local integrals

The complex phases in (2) disappear only after using the actual top chart. Since \(q\mid L\), the vector \(g\) is fixed by translation by \(1/q\). Its pairing with any holomorphic cusp \(H\) equals its pairing with the additive projection retaining \(q\mid n\). This projection is orthogonal on the common refinement by the translations, whose normalized Petersson pairing agrees on the original forms. At such an index \(n=a+b\) all contributing \(a,b\) are units at \(q\): the \(T_0\) leg is already \(q\)-depleted. For the undilated spectator and test the coefficient phases are \(\phi(b)\phi(a)^{-1}=1\), since \(a\equiv-b\) and \(\phi(-1)=1\). This uses \(\bar C=\phi\kappa_q\). On the 9-dilation the extra factor is \(\bar C(3)\phi(9)^{-1}=\phi(3)^{-3}=1\). We can therefore replace \(B_0,T_0^{[3pq]}\) in (2) by the real forms
\[
                   -B+3B^{9\mid},\quad T^{[3pq]},
                \qquad B=\theta(\kappa_q),\quad T=\theta(\eta).        \tag{3}
\]
At \(q\) the primitive \(B\) from (3) is ramified in both inducing characters, whereas the unramified \(T\) must be genuinely depleted there. Equality is first established after the additive projection and suffices inside (2). Consequently \(A_0\) is real: the usual reflection \(z\mapsto-\bar z\) conjugates the now real-coefficient forms and preserves their Petersson pairing.

The trilinear on \(g,B,T\) is globally nonzero by [Ichino](https://doi.org/10.1215/00127094-2008-052) and the four nonzero centers. The selected inner form is split at every place. At infinity the holomorphic weight-one pair multiplies to weight two. At \(p,q\) two factors are spherical; the split trilinear exists. At 3 both weight-one representations are \(\operatorname{Ind}(1,\epsilon_{K,3})\); tensoring their parameters with the self-twist \(f_{0,3}\) gives four copies of that parameter, of total root number \(+1\). At unmarked places all factors are spherical. We now evaluate enough of the actual local integrals to conclude (2) is nonzero.

At 3 all reciprocal rational twists have disappeared. Formula (2) of the conductor comparison gives a nonzero multiple of \(\ell(v_0,\gamma^2u,w)\). Here \(u,w\) are the two conductor-three newvectors and the target has conductor \(27\). The vector is a test vector by [Dimitrov–Nyssen, Theorem 4](https://arxiv.org/abs/1005.0724).

For \(r=p,q\), write \(\gamma_r=\operatorname{diag}(r^{-1},1)\). With \(g_0\) and a second vector spherical, and \(w\) the remaining newvector of conductor exponent \(c\), let \(A_i=\ell(\gamma_r^i g_0,u,w)\). Then \(A_i=0\) for \(0\le i<c\) and \(A_c\ne0\) by the [two-unramified test theorem](https://arxiv.org/abs/0710.4791). For \(i\ge c\) the spherical tree recursion is
\[
                  rA_{i+1}+A_{i-1}=a_r(f_0)A_i .
\]
The stabilizer of the oriented segment out to \(i\) acts transitively on its \(r\) forward neighbors. The other two vectors are fixed by this subgroup at the split places in (3), since the central characters there are trivial. The adjacency eigenvalue on \(f_0\) with the unnormalized \(r+1\) neighbors is \(a_r(f_0)\). The unitary realization of \(f_0^{[r]}\) is \((1-a_r(f_0)\gamma_r/r+\gamma_r^2/r)g_0\).

At \(p\) the ramified vector is the primitive \(T\) newvector of exponent \(c=2t\), and \(T^{[p]}=T\). The exact local scalar after the top dilation and the depletion of \(g_0\), divided by \(A_c\), is
\[
                    \frac{(p-1)(p(p+1)-a_p(f_0)^2)}{p^3}\ne0.        \tag{4}
\]
This uses the recursion twice and \(|a_p(f_0)|\le2\sqrt p\), \(p>3\).

At \(q\) the ramified vector \(w\) is the conductor-\(q^2\) newvector of \(B\), with local \(L\)-factor one. For two positive indices \(i,j\) we have \(\ell(\gamma_q^i g_0,\gamma_q^j u,w)=0\). Indeed the stabilizer of the segment \([\min(i,j),\max(i,j)]\) fixes the first two vectors. Its invariants in the \(w\) representation are spanned by translates \(\gamma_q^d w\) for which \([d,d+2]\) is contained in that segment, by Casselman's oldvector basis. All such \(d\) are positive and the translates have disjoint Kirillov valuation support from \(w\); if the segment is too short the invariant space is zero. The same orthogonality holds in the contragredient pairing. Thus the positive shifts in \(T^{[q]}\) make no contribution, because the complete top \(g\) already has shifts \(1,2,3\). The local value divided by \(A_2\) becomes
\[
          (A_1-a_q(f_0)A_2/q+A_3/q)/A_2
                    =-\frac{(q-1)a_q(f_0)}{q^2}\ne0.                 \tag{5}
\]
Both \(a_{19}(f_0)\) and \(a_{37}(f_0)\) are nonzero. These computations prove \(A_0\in\mathbf R^\times\) with every old mask present.

## Separating the signed isobaric constituents

For \(j\bmod3\) put \(T_j=\theta(\eta\kappa_q^j)\otimes\phi^{-1}\). Let \(A_j\) denote the actual coefficient of index one of the corresponding top-scale projection on the differentiated \(C\) side, including the same positive normalization as for \(A_0\). At any index \(m\) prime to \(3pq\) the projected coefficient is its first coefficient times \(\overline{a_m(T_j)}\) by the good Hecke relations on the whole old space. The opposite \(\bar C\) chart has complex-conjugate amplitudes for the conjugate systems, by conjugating Fourier coefficients and reflecting the Petersson integral. Consider one fixed degree-one basis vector of the base-change Gram labelled by the \(K\)-character \(\eta\kappa_q^{-1}\). Any \(\mathrm {GL}_2\) system whose base-change twists contain this character must be \(K\)-dihedral. For this label the only \(C\)-chart systems are \(\overline{T_0}\) and \(\overline{T_1}\) with opposite signs: after removing \(\phi\), the two labels from the \(\eta\)-component of \(\overline{T_j}\) are \(\eta\kappa_q^{j-1}\) and \(\eta\kappa_q^{j+1}\). The conjugate \(\eta^{-1}\)-components cannot equal these since \(\eta\) has order greater than three and prime to three. Writing an induced representation by its conjugate inducing character does not give an additional system. The two opposite-chart conjugate systems give the same labels with reversed base-change signs, which the subtraction of the \(\bar C\) derivative reverses again. There are no other constituents at this coordinate.

In the exponential expansion of this one Gram coordinate, the coefficient at frequency \(m/L\) for \(m\) prime to \(3pq\) can only come from the top scale: a contribution from \(L'<L\) would require \(L/L'\mid m\). Each contributing system here is antiholomorphic weight one, so after dividing by the common horocycle-height factor the expansion is in ordinary exponentials \(e^{-4\pi m v/L}\). It converges for positive height and has unique coefficients. For a good split prime \(m\), write \(x=\eta(\mathfrak m)\), \(y=\kappa_q(\mathfrak m)\). Its coefficient at the chosen label, up to the same nonzero chart normalization, is
\[
 (y+y^{-1})\{2\Re(A_0)(x+x^{-1})
                 -2\Re(A_1)(xy+x^{-1}y^{-1})\}.                      \tag{6}
\]
Here \(b_C(m)=\phi(m)^{-1}(y+y^{-1})\) and
\(\overline{a_m(T_j)}=\phi(m)(xy^j+x^{-1}y^{-j})\). Both formulas use the full primitive \(C\) character off \(q\). The opposite chart gives the same real Fourier multipliers in (6). By the ray class prime theorem the two phases \(x,y\) run independently over the image of \(\eta\) and \(\mu_3\); the orders are coprime and degree-two primes do not affect the conclusion. If (6) vanished identically, \(y=1\) would give \(\Re A_0=\Re A_1\); taking \(x=1\) and \(y\ne1\) would then give \(\Re A_0=0\). Equation (2) rules this out. This proves that the actual Gram has a nonzero coefficient, hence positive squared norm on some interval of heights. The height dichotomy and the upper bound for the integral rounded product prove (1).

If the original split derivative vanishes, \(Z(Y)^{p-1}\equiv1\bmod p^{2t-12}\) still holds at the marked prime with the same exact Hecke multiplier \(3^{h_Y}\). This three-power is a local unit and leaves the indicated precision unchanged. The constants and detecting exterior band in (1) are for fixed \(p,t\). The result demonstrates why this heat choice alone cannot yield a subquadratic undivided height at these fixed deep split markings. It gives no nonvanishing assertion for the original derivative.

## One fixed test for the simultaneous interval row

There is also a fixed finite-order character \(\eta_*\), independent of the study primes and valid for both \(q=19,37\), which detects the quadratic-height alternative for every sufficiently deep [simultaneous interval test](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md). More precisely there is a constant \(k_0\), independent of the interval endpoint \(X\), such that for each fixed original interval and even \(k\ge k_0\) its integral heat product satisfies (1), with constants allowed to depend on that entire marked row. This assertion retains its original depth \(k_r=k\) or \(k+1\) at the split primes, its depth \(2j=2(C+k)\) at 11 and its two genuine bi-nonaxial old \(q\) terms. No uniform lower constant in (1) is asserted.

Choose \(\eta_*\) primitive of even conductor exponent \(a\) and \(11\)-power order in the anticyclotomic tower at 11. All eight Hecke centers \(D\kappa_q^{\pm1}\eta_*^{\pm1}\), for both \(q\), can be made nonzero simultaneously. The characters at three are trivial. At 11 the unramified twist \(D^u\kappa_q^{\pm1}\) sends the rational uniformizer to \(-1\); adding \(\eta_*^{\pm1}\) thus contributes \((-1)^a=1\) times the Fröhlich–Queyrut factor \(\eta_{*,11}(\delta)^{\pm1}=1\). Here the trace additive character has conductor zero and \(\delta^2\) is rational. At other places the signs are unchanged as before. The positive-sign cases of [Rohrlich–Jia, Theorem 1](https://arxiv.org/pdf/2412.05867) now give the simultaneous nonvanishing after deleting finitely many characters. Fix one choice. The relevant highest norm is \(L=q^2 11^{2j}\prod_r r^{k_r}\), the product over the remaining study primes. It has coefficient one before the fixed chart and theta normalization. This follows from the leading term of each original split filter \((1-a_rB+B^2)(E_k+E_{k-1})\), the primitive inert shell, and the leading \(E_1\) in \(E_1+E_0\) at the old \(q\). All other scale indices are proper divisors of \(L\).

At this top scale the two coordinate norms are prime to all study primes and \(q\). At a split prime this is exactly the bi-nonaxial condition. At an inert prime dividing the total norm, a coordinate norm divisible by that prime means both coordinates are divisible, which was removed by the primitive condition. The old \(q\) condition gives the same cubic ratio on the nonzero first entries. Thus the top theta expression is the same differentiated pair with both theta legs restricted to units at the marked primes. An exterior prime power dilation commutes with all these restrictions. The distinguished restriction does nothing at the good Fourier indices used in (6). In the projected first-coefficient period the spectator restriction at a prime \(r\mid L\) can be removed *after* the test \(\theta(\eta_*)\) has been depleted: if the two Fourier indices sum to a multiple of \(r\) and the test index is a unit then so is the other index. This is an equality after the additive multiple-of-\(r\) projection, with which the \(g\) pairing is unchanged. Do this at all marked primes simultaneously. Consequently (2) is again a real period of the two forms in (3), with the test genuinely depleted at every marked prime. The Kirillov unit-supported vector represents first Fourier evaluation at each such prime. Indeed its invariant inner product with any old vector computes its value at a unit up to the same positive constant; the ambient level contains the zero-, one- or two-step primitive Euler deletion as needed. At \(q\) use the previous segment argument with top exponent **two**. Its nonzero scalar is now (4) with \(p\) replaced by \(q\). At 11 the new exponent is \(c=2a\). For \(2j\ge c\) the same recurrence, using \(a_{11}(f_0)=0\), gives the scalar \((-1/11)^{(2j-c)/2}(1-11^{-2})A_c\ne0\).

Here is the calculation at every other marked prime \(r\). Normalize the unramified spherical triple to value one. Write
\[
 A(i,d)=\ell_r(\gamma_r^i g_0,u_B,\gamma_r^d w_T).
\]
If \(r\) is inert, the three traces are zero, the center of \(g_0\) is trivial and those of \(B,T\) take \(r\) to \(-1\). Thus \(A(i,0)=(-1/r)^{i/2}\) at even \(i\). Also \(A(2,2)=1/r=-A(2,0)\): applying \(\gamma_r^{-2}\) to all three slots gives the spherical coefficient of \(B\) at \(\gamma_r^{-2}\). Twisting \(B\) by an unramified character taking \(r\) to \(i=\sqrt{-1}\) gives trivial center and zero trace, hence the distance-two value \(-1/r\); undoing the twist changes its sign. The trace-zero recursion in the first variable gives \(A(i,2)=-A(i,0)\) for all even \(i\ge2\). With \(w_T^{[r]}=(1-\gamma_r^2/r)w_T\) and the original \(g_0^{[r]}\), the full scalar at depth \(i\) is
\[
                 (-1/r)^{i/2}(1+1/r)(1-r^{-2}) .
\]

If \(r=\pi\bar\pi\) is split, \(\pi,\bar\pi\) now denote the actual roots of \(X^2-a_r(f_0)X+r\). All three centers are trivial locally. Write \(\beta,\beta^{-1}\) and \(\xi,\xi^{-1}\) for the two spherical Satake pairs of \(B,T\). Their sums are \(b\) and \(c'\). Set
\[
            H_r(X)=\prod_{\epsilon,\epsilon'=\pm1}
                        (X-\beta^\epsilon\xi^{\epsilon'}).
\]
For \(i\ge2\), with only the \(T\) slot depleted, one has
\[
 (r+1)r^{i-1}\ell_r(\gamma_r^i g_0,u_B,w_T^{[r]})
 =\frac{\pi^{i-3}H_r(\pi)-\bar\pi^{i-3}H_r(\bar\pi)}{\pi-\bar\pi}.
                                                                        \tag{7}
\]
For verification put \(P_{i,d}=(r+1)r^{i-1}A(i,d)\). The endpoint values \(A(1,0),A(0,1),A(1,1)\) are \(a_r/(r+1),\sqrt r\,c'/(r+1),\sqrt r\,b/(r+1)\). Set \(A(0,0)=1\). For \(d=0,1,2\), after reaching the fixed segment \(P_{i+1,d}=a_rP_{i,d}-rP_{i-1,d}\). At its other endpoints \(P_{2,1}=\sqrt r(a_rb-c')\), \(P_{2,2}=r b^2-r-1\), and \((r+1)rA(1,2)=rbc'-a_r\), by the corresponding adjacency recursion on the outer vertex. These determine \(P_{i,d}\); in \(P_{i,0}-(c'/\sqrt r)P_{i,1}+P_{i,2}/r\) the coefficient of \(\pi^i\) is \(H_r(\pi)/(\pi^3(\pi-\bar\pi))\), and the conjugate coefficient gives (7). The polynomial in this identity is \(X^4-bc'X^3+(b^2+(c')^2-2)X^2-bc'X+1\). The final depletion of the \(g_0\) slot multiplies the \(\pi^i\) summand of the right side of (7) by \((1-1/r)(1-\pi^2/r^2)\), and uses the conjugate multiplier on \(\bar\pi^i\). This keeps both old traces exactly.

For a uniform nonvanishing threshold put \(E=K(\mu_3,\operatorname{im}\eta_*)\), and take a place over \(r\) with \(v(\pi)=0,\ v(\bar\pi)=v(r)=1\). The integer \(\pi-\zeta\) is nonzero for each of the four fixed-field roots of unity in \(H_r\). The absolute value of its norm is at most \((\sqrt r+1)^{[E:\mathbf Q]}\). Thus \(v(H_r(\pi))\le4[E:\mathbf Q]\), since \(r\ge5\). After dropping common factors, the \(\pi\)-summand after depletion contains \(\pi^{i-3}(r^2-\pi^2)H_r(\pi)\) of valuation at most \(4[E:\mathbf Q]\), while the conjugate summand has valuation at least \(i-1\). They are unequal once \(i>4[E:\mathbf Q]+1\). This proves the required local nonvanishing for every split study prime, simultaneously for the genuine exponents \(k,k+1\).

Taking \(k_0>4[E:\mathbf Q]+2a+3\) suffices for all the checks. In (6) take good witnessing primes \(m\) outside the *entire* fixed marked set, which is possible by the same ray class prime theorem. The proof of (1) then applies to the interval product. Its three-power Hecke multiplier remains a unit at the marked places; the actual inert depths \(k\), split depths \(k_r-3\) in the vanishing cases, and witness valuation \(j+C\) are those in the interval theorem. This fixed spectral test establishes the positive quadratic-height branch for the deep interval heat choice, without evaluating the marked native derivatives.
