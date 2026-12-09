# A fixed-level harmonic Bockstein for the two original supersingular first derivatives

Let \(K=\mathbf Q(i)\), \(S=\{2,3,73,137\}\), and use the same definite algebra \(\mathcal D=K+Kj\), \(j^2=-3,\ jz=\bar z j\), maximal order \(\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]\), \(\omega=(-1+j)/2\), and rational integral vector \(v\) of \(E':y^2=x^3+3x\) as R195, R199 (4), R210. Write \(x=X+Yj\), \(q_0(x)=X\bar X+3Y\bar Y\). In particular \(2X,2Y\in\mathbf Z[i]\). For the actual compact old unit quotient \(H_{\rm old}\) put
\[
 F_\lambda(x)=\operatorname {Im}\sum_{b\in H_{\rm old}}(\lambda\theta)(b)\,
 v((x_\ell^{-1}b_\ell)_{\ell\in S},1^S),\qquad
 \theta=\delta_{-3}^{-1},\quad
 \lambda=\chi_{137}\circ N\ \text{or}\ \chi_{73}\circ N.
\]
Use this on all integral \(x\) of norm prime to \(S\), including imprimitive ones, and extend by zero on the rest. This is an integer-valued periodic function on the fixed lattice. The two choices correspond to the original curves \(E_{137},E_{219}\). Let \(p>3\) be any sufficiently large inert prime of \(K\), put \(g_p=(1+ip)/(1-ip)\), \(\epsilon_{\rm loc}=-1\), and let \(D_{\lambda,p}=(\Theta^-_{\lambda\theta})'(0)\) with the primitive projective torus coordinate and the spherical packet of R210. Let \(f=f_{E'}^{[S]}\) denote the fixed weight-two CM newform with all coefficients of indices meeting \(S\) removed; its first coefficient is one. Write \(z\) for the Fourier parameter, and \(\vartheta=z\,d/dz\).

There is one level \(M\) independent of \(p,\lambda\), supported on \(S\), and the following two fixed sequences in \(K^\times\):
\[
 L_\lambda(n)=\prod_{\substack{x\in\mathcal O\\q_0(x)=n}}
 \left(\frac X{\bar X}\right)^{4N X\,F_\lambda(x)}
 \left(\frac Y{\bar Y}\right)^{12N Y\,F_\lambda(x)},\qquad n\ge1.       \tag{1}
\]
Here and below \(N X=X\bar X\); a zero coordinate contributes one in its own factor. All twelve generators of each ideal are used before any reduction, and the exponents are integers. The Gaussian numbers have norm one, so they are units at every inert place, including inert places dividing \(n\). Put \(L_\lambda(n)=1\) when the product is empty. We prove there is a single \(\mathbf F_p\)-linear map on the relevant fixed-level modular input, the same for both rows, such that
\[
 \mathcal B_p\!\left(
   -\sum_{n\ge1}\frac{n^{p-2}}{4i}\,\frac{\log_p L_\lambda(n)}p\,z^n
                \pmod p\right)
  =48\epsilon_{\rm loc}(p+1)\frac{\log_p g_p}{p}\,D_{\lambda,p}\ f
                \pmod p.                                                \tag{2}
\]
The argument gives the domain and geometric construction of \(\mathcal B_p\). The series in parentheses is a cusp form of weight \(3p-1\) modulo \(p\). It suffices to give its coefficients up to
\(\lfloor (3p-1)[\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)]/12\rfloor\), with any larger fixed-level Sturm bound equally valid. Thus the two specified signed first digits use actual toric logarithms at norms \(O_M(p)\). The scalar times \(D_{\lambda,p}\) is rational \(p\)-adic: both the logarithm of \(g_p\) and \(D_{\lambda,p}\) are anti-invariant (for the latter, see R210 (4) for all depths). After identifying the anti-invariant line by \(i\), the multiplier is a unit. A nonzero output therefore proves finiteness of the corresponding original usual \(p\)-primary group by R210. All the constructions in (1),(2) apply to both inert rays \(p=7,11\bmod12\). No use is made of a norm-one quadratic denominator that can vanish on the former ray.

**1. The integral harmonic projection.** Use four independent coordinates \(X,\bar X,Y,\bar Y\) on the complexified quaternion space and the contraction
\(\Delta=\partial_X\partial_{\bar X}+\tfrac13\partial_Y\partial_{\bar Y}\). It differs by a nonzero universal factor from the real Laplacian for \(q_0\). Set \(J=p-2,\ N_0=3p-3,\ W_A=A^{p+1}-\bar A^{p+1}\),
\[
 P=(NX)^J(W_X-3W_Y),\quad
 H_p=\sum_{j=0}^J
    \frac{(-1)^j}{j!(N_0)_{\underline j}}q_0^j\Delta^jP,\qquad
 (a)_{\underline j}=a(a-1)\cdots(a-j+1).                              \tag{3}
\]
The sum stops since the smaller of the holomorphic and antiholomorphic degrees of every monomial is \(J\). If \(R\) is homogeneous of degree \(N_0-2j\), differentiation gives
\(\Delta(q_0^jR)=q_0^j\Delta R+j(N_0-j+1)q_0^{j-1}R\), including the contribution \(\Delta q_0=2\). Consecutive terms of (3) cancel under \(\Delta\), proving in characteristic zero that \(H_p\) is harmonic and \(H_p=P\bmod q_0\). Explicitly
\[
 \Delta^jP=(NX)^{J-j}
 \left((2p-1)_{\underline j}(J)_{\underline j}\,W_X
                 -3(J)_{\underline j}^2 W_Y\right).                    \tag{4}
\]
In particular there is no \(Y\)-contraction of the pure \(Y^{p+1}\) or \(\bar Y^{p+1}\) in the second term. At an inert place \(\bar A\equiv A^p\bmod p\), whence \(W_A\in p\mathcal O_{K_p}\) for every \(A\in\mathcal O_{K_p}\), even at zero. For \(j<J\) the rational coefficient in (3) is \(p\)-integral. For \(j=J\) its valuation is precisely \(-1\), since \((N_0)_{\underline J}\) runs from \(3p-3\) down to \(2p\) and \(J! \in\mathbf Z_p^\times\). Thus \(H_p\) is integer-valued at every \(p\)-integral quaternion. If \(p\mid q_0(x)\), \(H_p(x)\in p\mathcal O_{K_p}\), and if \(p^2\mid q_0(x)\),
\[
                         H_p(x)=P(x)\pmod {p^2}.                       \tag{5}
\]
In fact (5) already holds when \(p\mid q_0(x)\): the \(j=1\) term has both factors of \(p\), and for the terminal term \(J\ge3\). We only require (5) at depth at least two.

Normalize to rational values by division by \(i\), and set
\[
 \mathcal F_{\lambda,p}=\frac1i\sum_{x\in\mathcal O} F_\lambda(x)H_p(x)z^{q_0(x)}.
\]
It is a holomorphic cuspidal form of weight \(N_0+2=3p-1\) and level bounded independently of \(p\). Here are level and integrality details. Choose a fixed integer \(m\) supported on \(S\) so that the old test, including the condition of invertibility at \(S\), factors through \(\mathcal O/m\mathcal O\). Use the positive even lattice \(m\mathcal O\) with quadratic form \(q_0\), and its discriminant module, extending the old function by zero off \(\mathcal O/m\mathcal O\). Poisson summation for a Gaussian times a harmonic homogeneous polynomial gives the finite Weil representation on the cosets with scalar weight \(2+N_0\): the Fourier transform of the harmonic Gaussian has the same polynomial in the dual variable and the usual factor \(i^{-N_0}\). This can also be seen by differentiating the Gaussian transform with an auxiliary linear source; all contraction terms vanish by harmonicity. The translation operator multiplies each coset by \(\exp(2\pi i q_0)\) and the Fourier operator is the finite Fourier transform of the discriminant module times the signature scalar. These give the same fixed finite level in every degree in question. Both degrees below are even. The discriminant order is \(9m^8\), a square, and the \(2\)-part is a scaled sum of two hyperbolic planes (the split matrix maximal order with determinant). Its oddity is zero. In the action of \(\Gamma_0\) at a multiple of the discriminant level the determinant/oddity factors are therefore one, the quadratic phase is one on each supported coset of integral norm, and multiplication of the coset by a central unit fixes \(F_\lambda\) by the trivial central character of \(v\). This gives trivial nebentype; the formula for the finite action is Scheithauer, *The Weil representation of \(\mathrm{SL}_2(\mathbf Z)\) and some applications*, Proposition 4.8. Take any fixed common multiple \(M\) of this level, \(36\), and a level for \(f\), still supported on \(S\). We may use a multiple divisible by \(4,9\) to remove elliptic stabilizers modulo the center. Constant terms at every cusp are zero since the polynomial has positive degree. All the finitely many old dual cosets consist of \(p\)-integral points at good \(p\); the cusp transforms have \(p\)-integral finite Fourier matrices, roots of unity and inverse old denominators. Thus the *integer-valued*, possibly coefficient-denominator-\(p\) polynomial makes an integral form, including at the other cusps. Equivalently use the integral \(z\)-expansion principle on the connected good fiber. Rational coefficients follow from division of the pure imaginary values by \(i\).

Only the last summand of (3) can survive modulo \(p\) on the full lattice. Put
\[
 u_p=\frac{(-1)^J p J!}{(N_0)_{\underline J}},\qquad b_p=\binom{2p-1}{J}.
\]
Then \(u_p\equiv1\bmod p\), since the denominator divided by \(p\) is \(2(p-3)!\bmod p\), and \(b_p\equiv-1\bmod p\) by Lucas. Consequently
\[
 \overline{\mathcal F}_{\lambda,p}=\vartheta^{J}\overline{\mathcal E}_{\lambda,p},\qquad
 \mathcal E_{\lambda,p}=\frac{u_p}{ip}\sum_x F_\lambda(x)
                 (b_pW_X-3W_Y)z^{q_0(x)}.                              \tag{6}
\]
The second form is also a genuine \(p\)-integral harmonic cusp form, of weight \(p+3\), by the same argument with the pure powers. If \(A\) is a \(p\)-unit, then
\[
 W_A/p\equiv (p+1)\,N A\,\log_p(A/\bar A)/p\bmod p
\]
by raising the ratio to \(p+1\), using the first logarithmic term, and \(\bar A^{p+1}\equiv N A\bmod p\). For a nonzero nonunit both sides vanish modulo \(p\); at zero use the convention in (1). Equations (1),(6) give precisely the argument of (2), since \(p+1\equiv1\bmod p\). In particular the normalized reduced coefficient at \(n\) uses no auxiliary choice of lifts at \(p^2\). The factors in (1) can be generated from ratios of conjugate Gaussian primes over split rational primes \(\ell\le4n\), with Gaussian roots of unity disappearing in the logarithms: \(N(2X),N(2Y)\le4n\). This is a linear, fixed-window supply of possible primes, with no assertion of independence of the particular weighted products.

**2. The full Hecke image.** We use the characteristic-zero operator \(T_p\) at level \(M\), whose coefficient at \(n\) in weight \(k\) is \(a_{pn}+p^{k-1}a_{n/p}\) (the second term is zero unless \(p\mid n\)). Write \(U\) for extraction of \(p\)-multiple indices as formal series. From (3)–(5), \(T_p\mathcal F_{\lambda,p}/p\) is an integral cusp form, by the expansion principle. For the second image we claim
\[
 \frac{T_p^2\mathcal F_{\lambda,p}}p\bmod p
   =c_{\lambda,p}\, f,\qquad
 c_{\lambda,p}=48\epsilon_{\rm loc}(p+1)
                         (\log_p(g_p)/p)D_{\lambda,p}\bmod p.           \tag{7}
\]
On the right, the weight-two form is read in weight \(3p-1\) by multiplication by the cube of the Hasse invariant, whose expansion is one. The added terms in \(T_p^2-U^2\) are multiples of \(p^{3p-2}\) on the integral expansion.

For \(r\ge2\) write \(q_0(x)=p^r m'\), \(p\nmid m'\), with \((m',S)=1\). The contributions with \(x\in p\mathcal O\) vanish modulo \(p^2\) by homogeneity of \(H_p\) and its integrality on the entire lattice. For primitive-at-\(p\) generators, \(X,Y\) are both \(p\)-units: the norm relation imposes simultaneous vanishing in the residue field if either vanishes. On this locus \(N Y\equiv-NX/3\bmod p\), and (4) with \(j=0\) gives
\[
           P(x)\equiv(p+1)\log_p(XY/\overline{XY})\pmod {p^2}.          \tag{8}
\]
Indeed \((NX)^{p-2}\) is the reciprocal of \(NX\bmod p\), and multiplies a bracket already divisible by \(p\).

We recall explicitly the image-line count, which uses neither the character of \(3\bmod p\) nor division by the number of units. Write \(x\) as the map \(h\mapsto Xh+\tau Y\bar h\) on the unramified quadratic lattice, \(N\tau=-3\). Its primitive image modulo \(p^r\) determines a line, written using the ratio \(z_x=h/\bar h\bmod p^r\) of an image generator. Then \(X=z_x\bar\tau\bar Y,\ \tau Y=z_x\bar X\bmod p^r\). Thus \(\log_p(XY/\overline{XY})\) on the whole line is \(2\log_p z_x\) plus a constant independent of the line modulo \(p^r\). This follows also by taking the anti-invariant part of the first image identity as in R210 (8),(9). There are twelve global generators per right ideal. Holding the image line and the old torus unit fixed, the complete away ideals of norm \(m'\) give the spherical operator \(T_{m'}v=a_{m'}(E')v\); these ideals include all central multiples. Global class number one gives exactly the weights \(F_\lambda(x)\) after reducing the adelic representative by \(x^{-1}\). The full old unit list introduces its original projective multiplicity two, as in R210 (9), and every constant angular contribution vanishes by the old zero toric mass. This proves, with precisely that normalization,
\[
 \epsilon_{\rm loc}
 \sum_{\substack{q_0(x)=p^r m'\\x\notin p\mathcal O}}F_\lambda(x)
       \log_p(XY/\overline{XY})
   =48\log_p(g_p)\,a_{m'}(E')\,S_{\lambda\theta,r}\pmod {p^r}.         \tag{9}
\]
R212 used the same away-Hecke count on the \(p=11\bmod12\) ray for its quadratic source; the count for \(XY\) here needs only the unramified quadratic lattice, valid at all inert \(p\).

At \(r=2\), \(iS_{\lambda\theta,2}=-D_{\lambda,p}\bmod p\) by R210 (4). At \(r>2\) we have \(S_{\lambda\theta,r}=0\bmod p\), including odd \(r\). Indeed take the depth-two angular coordinate modulo \(p\), with the same half-translate as in R210. The true spherical tree recurrence at \(a_p(E')=0\) is \(\operatorname{Tr}A_r=-\operatorname{inf}A_{r-2}\) for \(r\ge3\). At \(r=3\) the repeated predecessor along the \(p\) lifts has zero sum against the centered coordinate modulo \(p\); at \(r\ge4\), tracing one further step gives \(-p A_{r-2}\), hence zero modulo \(p\) at depth two. This argument keeps the complete fiber of the imaginary coefficient as well as of the real coefficient. Similarly \(a_{p^s}(E')=0\bmod p\) for all \(s>0\) by the unramified recursion with \(a_p=0\). Combining (5),(8),(9), division by \(ip\), and the old depletion on both sides proves (7) for *all* coefficients. At indices prime to \(pS\), the two minus/imaginary factors cancel as \((-1)/i^2=1\) in the specified \(c_{\lambda,p}\). Its nonzero multiplier on the anti-invariant line uses \(v_p(\log g_p)=1\). This comparison uses only the first supersingular digit. R210 remains the separate, all-depth equivalence for \(D_{\lambda,p}=0\) in characteristic zero.

**3. The canonical divided map on fixed-level forms.** A Hecke operation divided by \(p\) need not depend on its argument modulo \(p\). We now prove this dependence after one specified geometric projection; it is essential for the window in (2). Work over \(\mathbf F_p\) on the smooth proper \(X=X_0(M)\), at sufficiently large primes of good reduction. Write \(A\) for the Hasse invariant, \(Z\) for its reduced supersingular divisor, and \(\mathscr C\) for Cartier on meromorphic one-forms. The zeros of \(A\) are simple on fine tame level (and on the indicated level with no elliptic points). For a cusp form \(h\) of weight \(k=3p-1\) the weight-two differential
\[
                  \eta_h=(h/A^3)\,dz/z
\]
is specified here by its expansion at the rational Tate cusp, via the weight-two identification with differentials. At supersingular points it has pole order at most three and elsewhere is regular, including the cusps. Since \(A(z)=1\), the expansion of \(\mathscr C\eta_h\) is the \(U\)-expansion of \(h\) times \(dz/z\). Indeed Cartier takes \(a_nz^n dz/z\) to \(a_{pn}^{1/p}z^n dz/z\) after summation; our forms and cusp are rational over \(\mathbf F_p\). At other points this formula in a local parameter shows \(\mathscr C\eta_h\in V=H^0(X,\Omega^1(Z))\), since \(3<p\). The assertions may equivalently be checked upstairs on a fixed fine level and descended at the good primes.

Let \(P_{\rm nil}\) be the Fitting projector of Cartier on the finite \(\mathbf F_p\)-space \(V\) onto the generalized zero eigenspace. It commutes with Cartier. All its values are regular differentials, since the residue of Cartier is the inverse Frobenius of the residue, invertible on the sum of the finite residue fields at \(Z\). This construction includes all supersingular points. Let \(e\) be a fixed rational projector on regular weight-two cusp forms onto the entire \(E'\)-isotypic old subspace at this level. For example, use the semisimple characteristic-zero Hecke algebra generated away from \(M\), and separate the distinct systems by a finite linear combination of good operators and polynomial interpolation. Include all Galois conjugates, retain every copy of \(E'\), and clear the resulting fixed denominators. This defines \(e\) integrally outside a fixed finite set (including the finitely many chosen Hecke primes if needed). Good reduction and base change of \(H^0(X,\Omega^1)\) identify its image with the reduction of this fixed old subspace. On regular forms Cartier agrees at the Tate cusp with \(T_p\bmod p\) in weight two, hence commutes with \(e\) and is zero on its image, since \(a_p(E')=0\) on every old copy at \(p\nmid M\). In particular
\[
                    (eP_{\rm nil})\,\mathscr C|_V=0.                    \tag{10}
\]

On reductions of integral characteristic-zero cusp forms \(u\) of weight \(3p-1\) with \(T_p u=0\bmod p\), define
\[
      \mathcal B_p(\bar u)=eP_{\rm nil}\mathscr C\,
                     \eta_{(T_p u/p)\bmod p},                           \tag{11}
\]
identifying the regular output with a weight-two cusp form. Integrality of \(T_pu/p\) uses saturation of the expansion lattice at this tame level. If \(u\) is changed by \(p h\), the change inside \(eP_{\rm nil}\) is \(\mathscr C^2\eta_{\bar h}\). To see this compare expansions of \(\eta_{(T_ph)\bmod p}\) and \(\mathscr C\eta_{\bar h}\) at the Tate cusp. Both are meromorphic differentials on the same smooth curve, so the equality there implies equality everywhere. Now \(\mathscr C\eta_{\bar h}\in V\), and (10) kills the change. This proves that (11) is a well-defined \(\mathbf F_p\)-linear operation on the stated domain and is identical for the two physical inputs. For \(u=\mathcal F_{\lambda,p}\), (7) gives the full holomorphic differential \(c_{\lambda,p} f\,dz/z\) before applying either projector. Cartier kills \(f\) and \(e f=f\). This proves (2).

For these actual lifts one can make the de Rham coordinate explicit. Set \(G_\lambda=(T_p\mathcal F_{\lambda,p}/p)\bmod p\). From (7), \(\mathscr C\eta_{G_\lambda}=c_{\lambda,p} f\,dz/z\) is regular, so \(\eta_{G_\lambda}\) has no residues, even at supersingular points. Its poles have order at most three. Local principal parts therefore have primitives of orders at most two, uniquely with zero regular part after choosing parameters, as \(2\) is a unit. Subtracting these local differentials and retaining the Čech differences defines a class \([\eta_{G_\lambda}]\in H^1_{\rm dR}(X/\mathbf F_p)\). Cartier of this class in the conjugate filtration is the indicated regular differential (or use relative Cartier, then the rational model identifies the Frobenius twist). A fixed rational combination \(\phi:J_X\to E'\) of the modular parametrization and old degeneracy maps can be normalized to satisfy \(\phi^*\omega_E=f\,dz/z\), with \(\omega_E=dx/(2y)\). Indeed deletion at an unramified old prime is \(1-a_\ell V_\ell+\ell V_\ell^2\) on expansions, and at a ramified place use the actual local reciprocal Euler polynomial; each \(V_d\) is \(1/d\) times the differential pullback of the degeneracy map. The modular parametrization for the normalized rational newform changes by a fixed nonzero rational differential factor. Thus \(\phi\) is a nonzero rational homomorphism. Using the polarizations, write \(\phi\phi^\vee=[m_\phi]\), \(m_\phi\in\mathbf Q_{>0}\), and normalize the de Rham trace by \(\psi=(\phi^\vee)^*/m_\phi\); it sends \(\phi^*\omega_E\) to \(\omega_E\). All these maps commute with Cartier and are integral outside fixed primes.

In the basis \(\omega_E,x\omega_E\) on \(E'\), write
\(\psi[\eta_{G_\lambda}]=s_{\lambda,p}[\omega_E]+t_{\lambda,p}[x\omega_E]\).
The second member has only a double pole at the origin and zero residue before passage to cohomology; this is a basis in good characteristic \(p>3\), e.g. by the usual Weierstrass de Rham computation or the unit pairing of the simple local primitive of \(x\omega_E\) with \(\omega_E\). Directly using \(y^2=x^3+3x\), Cartier gives
\[
 \mathscr C\omega_E=0,\qquad
 \mathscr C(x\omega_E)=
   \binom{(p-1)/2}{(p-3)/4}\,3^{(p+1)/4}\,\omega_E
                 =b_E(p)\omega_E,\qquad b_E(p)\in\mathbf F_p^\times .
\]
Indeed these are the coefficients at \(x^{p-1}\) of \((x^3+3x)^{(p-1)/2}\) and \(x(x^3+3x)^{(p-1)/2}\), and no higher \(x^{jp-1}\) term occurs. Consequently \(b_E(p)t_{\lambda,p}=c_{\lambda,p}\). This gives the original signed first digit on the anti-CM coordinate of a fixed elliptic quotient. Its value can also be paired with \(\phi^*\omega_E\) by summing local residues of the principal-part primitives against the fixed regular differential; only the leading two polar coefficients of \(\eta_{G_\lambda}\) are needed. Rank two of the quotient places no nonzero lower bound on this specified coordinate.

Finally the Sturm bound in (2) applies to the *argument modulo \(p\)* at fixed tame level and weight \(3p-1\); it is not a bound in weight two for the divided characteristic-zero form. For example one can take the usual valence bound by passage to a good reduction of a fine level or by the integral Sturm theorem on \(\Gamma_0(M)\). Equality of the specified initial coefficients implies equality of the forms modulo \(p\), and the lift independence just proved then gives equality of their divided outputs. At every inert prime the same linear functional therefore takes the two lists of logarithms of (1) through a common window to their own signed first digits. The usable representatives of that functional and the supersingular divisor vary with \(p\). Neither a uniform list of finitely many Gaussian logarithms for the complete \(D_{\lambda,p}\) in characteristic zero, nor nonvanishing of the contractions for infinitely many study primes, follows from this calculation.


## Root review and the fixed-level geometric inputs

The root read the complete two-part proof and fetched the actual
21,797-byte source blob
\(\texttt{7851b8ff0b347fc8a96c8ad6c23aa9c779392a22}\).
The first read request returned a temporary unknown error; the unchanged
request then succeeded. No numerical test is used for the assertions
below.

### Original character and scalar

This is the unreflected \(a\theta,c\theta\) spherical packet of
R195/R199/R210. In the separate balanced-source construction of R208,
the 137 row is represented by \(a\theta^{-1}\). That change is not made
here. The complete original usual-primary implication is the one
already proved for these unreflected first derivatives in R210. All
twelve ideal generators, the projective multiplicity, and the factor
48 remain in the proof. In particular a nonzero first digit suffices,
whereas a zero first digit does not exclude a nonzero first derivative
of positive \(p\)-adic valuation.

The terminal harmonic denominator has valuation exactly \(-1\).
All earlier denominators are units, and every \(W_A\) is divisible by
\(p\) at a good inert local lattice. On \(p\mid q_0\), the earlier
corrections are divisible by \(p^2\), and the terminal correction is
also divisible by \(p^2\) since \(J=p-2\ge3\). These are the valuations
needed for the full \(T_p^2/p\) computation; no division of an arbitrary
modular form by \(p\) is being inferred merely from a finite numerical
sample.

### Scalar modularity

The root directly checked the primary statement of Scheithauer,
*The Weil representation of \(SL_2(\mathbb Z)\) and some applications*,
IMRN 2009, no. 8, 1488–1545, Proposition 4.8
([author PDF](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf),
[DOI](https://doi.org/10.1093/imrn/rnn166)).
For a matrix in the discriminant level subgroup, that statement
separates the discriminant character, the oddity phase, the phase of
the coset norm, and multiplication of the coset by a unit. Here the
discriminant has square order, the stated two-primary form has oddity
zero, the supported cosets have integral norm, and the old table is
invariant under central units. Each factor is therefore accounted for
on the actual fixed lattice. Harmonicity supplies weight \(3p-1\);
the level and its prime support do not vary with \(p\).

### A direct proof of the simple Hasse zeros used here

For completeness, the required local geometric fact can be proved
without treating the order of the supersingular zero as an additional
hypothesis. Put \(m=(p-1)/2\) and
\[
 H(t)=\sum_{j=0}^{m}\binom mj^2t^j\in\mathbb F_p[t].
\]
For the Legendre curve \(y^2=x(x-1)(x-t)\), expansion of
\([x(x-1)(x-t)]^m\) shows that its Hasse invariant, in the invariant
differential trivialization, is \((-1)^mH(t)\).
Coefficient comparison gives
\[
 t(1-t)H''+(1-2t)H'-m^2H=0.
\]
Also \(H(0)=1\) and
\(H(1)=\binom{p-1}{m}=(-1)^m\ne0\).
If \(a\ne0,1\) were a multiple root, write the differential equation
in the Taylor coordinate \(t-a\). Since \(a(1-a)\ne0\), its constant
term determines the second Taylor coefficient from the first two;
successive terms determine the next coefficients. Every required
integer \(j(j-1)\) is nonzero for \(2\le j\le m<p\).
The first two coefficients being zero would force all coefficients
through degree \(m\) to vanish. This contradicts \(H(0)=1\).
Consequently all its supersingular roots are simple.

A fine level prime to \(p\) gives an étale local chart of the moduli
stack. Adding full level two and making the usual Legendre
trivialization gives the preceding calculation up to a nowhere-zero
factor. The fixed \(\Gamma_0(M)\) used in the proof has no elliptic
stabilizers; descent through these étale charts preserves the order of
a zero. At a Tate cusp, Cartier fixes \(dT/T\), so the Hasse invariant
has Fourier expansion 1 and does not vanish there. This proves the
simple-zero and cusp facts required for \(Z\) and \(A\).

### Why the map is independent of the lift

For a local parameter \(t\), Cartier retains only the terms
\(t^{pj-1}dt\), with the usual inverse Frobenius on their coefficients.
When \(p>3\), a differential with a pole of order at most three
therefore becomes a differential with at most a logarithmic pole.
On residues, Cartier is invertible. The nilpotent Fitting part of its
action on \(H^0(X,\Omega(Z))\) is consequently contained in
\(H^0(X,\Omega)\).

The fixed away-Hecke projector \(e\) is needed only on this last,
holomorphic space. Its rational denominator excludes a fixed finite
set of primes. It commutes with Cartier there, and Cartier is zero on
the complete old space of the supersingular form \(f\), including all
its fixed degeneracies. It follows that \(eP_{\rm nil}C=0\) on
\(H^0(X,\Omega(Z))\). Changing a characteristic-zero lift \(u\) by
\(ph\) changes the proposed answer by
\(eP_{\rm nil}C^2\eta_{\bar h}\); the first Cartier image belongs to
that logarithmic space, so this change is zero. Thus the construction
really defines one linear map on the stated domain of reductions.
It does not depend on a tacit choice of a preferred harmonic lift.

The resulting de Rham class is formed with local primitives of poles
of order at most two, as in the proof. No identification of algebraic
de Rham cohomology with rational differentials modulo all rational
exact forms in characteristic \(p\) is being used. The explicit
elliptic Cartier coefficient and the actual modular quotient retain
the normalization of the original first derivative.

Finally, the quoted finite coefficient bound follows on this
elliptic-point-free fixed level from the degree
\(k[\mathrm{SL}_2(\mathbb Z):\Gamma_0(M)]/12\) of the weight-\(k\)
modular line bundle: a nonzero section cannot vanish to greater order
at a cusp than its degree. This applies to the input with
\(k=3p-1\). It gives a window of size \(O_M(p)\), not a fixed finite
list of characteristic-zero logarithms. The supersingular divisor
and the functional still vary with \(p\); cross-prime nonvanishing is
not supplied by the bound.
