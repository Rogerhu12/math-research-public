# A four-period comparison on the balanced supersingular branches

Let \(K=\mathbf Q(i)\), \(D=K+Kj\), \(j^2=-3\). Use a sufficiently large study prime \(P\) inert in \(K\), the orientation of its anticyclotomic tower in R210, and all but finitely many finite characters \(\nu\) of the independent \(\mathbf Z_5\)-extension in R208. The exceptional set of \(\nu\)'s may depend on \(P\). The characters \(\psi_1,\theta,\kappa,a,c\) and the curves in the note are those of R195. Write \(\lambda_{137}=a,\ \lambda_{219}=c\). The balanced row \(d=137\) uses \(a\theta^{-1}/\nu\), and \(d=219\) uses \(c\theta/\nu\). Denote by \(W\) the simultaneous integral definite vector constructed in R226, on the algebra of discriminant \(3\), using its central calibration at this **inert** valuation prime. Both signed tests will use this same \(W\).

For \(d=137,219\), let \(\Theta^-_{d,\nu}(W)\) be the negative quaternionic signed series assembled from the even study conductor exponents, as specified below, and let \(\Theta^-_{\lambda_d\theta}(v)\) be the original R210 signed reading of its fixed rational \(v\). In the case \(d=137\) put \(\Theta^-_{\rm orig,d}=\Theta^-_{(a\theta)^{-1}}(v)\); for \(d=219\) put \(\Theta^-_{\rm orig,d}=\Theta^-_{c\theta}(v)\). At the chosen study place, with coefficients extended to the integers of a single finite extension containing the relevant vectors, one has
\[
      (\Theta^-_{d,\nu}(W))=(\Theta^-_{\rm orig,d}),\qquad
      v_P((\Theta^-_{d,\nu})'(W;0))
        =v_P((\Theta^-_{\lambda_d\theta})'(v;0)).                  \tag{1}
\]
Both statements include zero series or zero derivatives, with \(v_P(0)=+\infty\). Thus a nonzero one of these balanced inert first moments implies finiteness of the full \(P\)-primary usual group of the corresponding original curve by R210. The proof compares the four actual automorphic periods needed to cancel the moving donor. No Rubin interpolation for a nonelliptic moving Hecke character is required.

## The second definite representation

Set \(b_{137}=1,\ b_{219}=\kappa,\ l_{137}=137,\ l_{219}=73\). For either row fix \(l=l_d\) and let \(\delta_l(\sigma)=\sigma(\sqrt[4]l)/\sqrt[4]l\) be the Gaussian quartic Kummer character. Then \(\delta_l^2=\lambda_d\). Over \(K\) its conjugate by complex conjugation is its inverse, since the fourth root can be chosen real. Its restriction to rational ideles is trivial: it is trivial on unramified split rational primes by pairing conjugate prime ideals, and at an inert rational prime \(q\equiv3\bmod4\) the exponent \((q^2-1)/4\) of the quartic residue symbol on the rational unit \(l\) is a multiple of \(q-1\). These good prime values determine the restriction. Thus \(\delta_l\) is projectively anticyclotomic. For \(u=1,\nu\) consider, in the arithmetic weight-two convention, the inductions and the old torus characters
\[
\begin{array}{c|c|c|cc}
&\text{inducing character}&\text{toric character}
 &\text{positive factor}&\text{inverse factor}\\ \hline
1,u &\psi_1\theta u & e_d/u &\psi_1 m_d &\psi_1 n_du^2\\
2,u &\psi_1\theta\delta_l u & b_d/(\theta\delta_l u)
                              &\psi_1 b_d &\psi_1 n_du^2 .
\end{array}                                                        \tag{2}
\]
Here \((m_{137},n_{137})=(a,a\kappa)\), and \((m_{219},n_{219})=(c\kappa,c)\). Multiplying the inducing character in row 2 by the torus character gives \(\psi_1 b_d\). Dividing gives \(\psi_1\kappa\lambda_d u^2/b_d=\psi_1n_du^2\). Conjugating the ideal in the conjugate inducing factor then gives the opposite finite study twist on the second Hecke value in each row. In particular the identification in the last column is an equality of complete primitive Hecke \(L\)-functions. It does not compare a moving donor with a different normalized finite Fourier coefficient.

All four representations transfer to \(D^\times\). At 3, \(l\) is a fourth power in \(\mathbf Q_3(i)\): its residue is \(1\) or \(-1\), both fourth powers in \(\mathbf F_9\), and 4 is invertible there. The character \(u\) is unramified and is trivial on this projective torus. Hence the original supercuspidal parameter and its division-algebra transfer are unchanged. The two possible reciprocal characters \(\theta,\theta^{-1}\) both occur, by the two distinct quartic residue lines of R195. At 2, \(l\equiv9\bmod16\) allows a square root of \(l\) in \(\mathbf Q_2\) congruent to 5 modulo 8 (choose the sign of the square root). The extra fourth-root extension over \(K_2\) is therefore quadratic unramified: the quotient of that square root by 5 is a square in \(\mathbf Q_2\), and the ramified quadratic \(K_2/\mathbf Q_2\) is disjoint from the unramified quadratic. In particular \(\delta_{l,2}\) is the pullback by \(N_{K_2/\mathbf Q_2}\) of the rational unramified quadratic, since the residue degree of \(K_2/\mathbf Q_2\) is one. The new local automorphic representation is the original one twisted by this rational quadratic of the determinant. The factor \(\delta_{l,2}^{-1}\) in its toric character cancels the determinant twist on restriction to the torus. The remaining toric character \(b_d/\theta\) is \(\theta^{-1}\) or \(\theta\). Both are admissible, transported by \(j\) where needed. Thus these are actual old toric lines at both nonsplit places, including for the companion representation. The representation at infinity is unchanged. All towers used below are unramified at 2,3 and their odd-order characters restrict trivially to the whole of each of these projective tori.

At the active split \(l\) of the second representation the inducing branch on the units is a primitive quartic character of exact tame exponent one: adjoining a fourth root of a uniformizer at its Gaussian prime is totally tamely ramified of degree four. Put \(\mu\) for this local unitary inducing character, including the unramified \(u\). On the units use the compact open vector
\[
                       f_l(wn(x))=1_{\mathbf Z_l^\times}(x)
                                           \delta_{l,\mathfrak l}(x)^{-2}
\]
of the normalized principal series \(I(\mu,\mu^{-1})\). As in R223 (3) it has value one for the required split-torus functional, also after every additional unramified twist. At the inactive old split place take the spherical line. At 5 if \(u\ne1\) use the analogue of \(f_\star\) with unit value \(u(x)^{-2}\) in the same chart; all other old inducing factors are unramified there and the toric character has unit restriction \(u^{-1}\). For \(u=1\) the second representation and its toric character are unramified at 5 and the sphere suffices. The first pair of representations uses \(W\) for \(u=\nu\), \(v\) for \(u=1\). All these tests are spherical at the inert study prime and at the fresh calibration prime 17. Shrink the old compact as needed and use the same finite toric counting conventions within each comparison. Every change of old compact repetitions has index supported on fixed divisors of \(\prod_{s\in\{2,3,5,73,137\}}s(s^2-1)\); at the division place use the projective maximal-order quotient of size dividing \(2(3^2-1)3^h\). Thus these changes are study units, even as the auxiliary 5-conductor increases. The growing study-power quotient itself is always counted without dividing by its cardinality.

## Normalized global factors of the four periods

For each representation we may express a product of a global toric period on its vector and the inverse-character period on its reflected dual by the complete primitive two \(L\)-values, local normalized bilinear factors and a constant. When a pure-tensor presentation is used, take fixed local invariant pairings on each local representation and its dual, with the spherical ones normalized. Equivalently polarize Waldspurger on the finite definite functions; linear extension to a sum of old tensors introduces no division by its self-pairing. Use the right translate by \(j\) at all old nonspherical places for the second definite function in the arithmetic self-dual realization. Rational left multiplication by \(j^{-1}\) turns this inverse-character period into the first one times the unit phase prescribed by the compact torus and the local conductor vertex. At an inert study vertex \(L_r=\mathbf Z_P+P^r\mathcal O_{K_P}\), the element \(j\) acts as \(\tau\) times conjugation with \(\tau\bar\tau=-3\). It sends \(tL_r\) to \(\tau\bar tL_r\). The selected even-radius study vertices have reachable determinant component as well: the original positive-norm projection multiplies their toric points by one since \(\chi_{-4}(P)^{2k}=1\). At an outside split open vertex it acts by \(x\mapsto-3/x\) in the fixed basis. At all unmarked places it fixes the spherical vertex. The phase is thus an actual root of unity times a group monomial in the study variable, with square norm a unit at every chosen study embedding. This permits bilinear comparisons even for the nonreal integral functions in a ramified auxiliary representation.

Here are the old-factor computations at the additional ramified split place \(l\). The R226 open-Bruhat intertwiner computation works with residue cardinality \(l\) and \(h=\operatorname{cond}(\mu^2)=1\), including the boundary annulus. On the dual side \(R(j)f_l\) is a constant times \(1_{\mathbf Z_l^\times}(x)\); the constant comes from \(\mu(3/x^2)\) and the inversion on the open unit orbit, and is independent of the unramified test frequency. For \(m=-v_l(z)>0\),
\[
  \int\mu(x)^2\,1_{\mathbf Z_l^\times}(x+z)\,dx/|x|
       =\mu(-z)^2|z|^{-1}(1-1/l),
\]
as \(x+z\) runs through the units and \(\mu^2\) is constant on \(1+l^m\mathbf Z_l\). For \(m=0\) the \(x\)-units contribute \(-\mu(-z)^2/l\) because the residue class \(-z\bmod l\) is omitted from the full nontrivial character sum. The smaller \(x\)-annuli have zero compact mean. For \(m<0\) the complete unit character sum is zero. With unit group of multiplicative mass one, these three formulas give, up to a fixed nonzero common constant, the opposite torus functional
\[
                 \frac{lt-1}{(l-1)(1-t)},\qquad
  t=\frac{l^{-1/2}}{\mu(l)\,\Omega_{2,u,\mathfrak l}(l)\,X}
   =\frac{1}{\psi_1(\mathfrak l)b_d(\mathfrak l)X},                \tag{3}
\]
where \(X\) is the unramified test frequency. The reciprocal uniformizer coefficient is independent of \(u\), by (2). The denominator and numerator in (3) at \(X=1\) are fixed algebraic numbers of nonzero finite norm, since the chosen \(\psi_1(\mathfrak l)\) has absolute value \(\sqrt l\). Consequently both are units away from fixed study exceptions. On stripping or restoring the local primitive Rankin factor, only the unramified pair from \(\psi_1b_d\) occurs, and its two reciprocal roots also have absolute value \(l^{-1/2}\). Thus its two values at the origin are fixed units outside fixed exceptions, and yield units of the study power series ring. Constants attached only to the representation and the fixed reflected dual at this \(l\) may be retained in its own global normalization: only their quotient relative to the unmarked test of this very representation matters. Multiple representations in (2) are not presumed to have equal adjoint periods.

The same computation at 5 for \(u\ne1\) is literally the \(h\ge2\) calculation of R226, now with \(t=1/(\psi_1(\mathfrak5)b_d(\mathfrak5)X)\) in the second row. Its nonconstant factor is \(t^{h-1}(5t-1)/(4(1-t))\). At \(X=1\) its normalized ratio and the unramified primitive factors have the same unit assertions as (3); \(h\) can vary. For \(u=1\) a genuinely unramified test there has normalized factor one. At 2 and 3 the study frequency never changes the old factors. Everywhere else the second-row tests are spherical. For the first row with \(u=\nu\) all corresponding old relative factors for its actual \(W\), including the two different uniformizer characters at 5, were computed in R226; they are units relative to the \(\Omega_0=\theta/\nu\) calibration. In the fixed first row \(u=1\), R195 and R210 give a fixed old bilinear ratio to its nonzero \(\theta\) calibration, with nonzero denominator and value at \(X=1\). For the reflected first target one may equally apply \(j\) to all its fixed old components; the original \(v\) is fixed there. All the finitely many defining algebraic coefficients and invertible constants of these fixed ratios are integral units after excluding a fixed finite set of places, in the sense that the normalized rational functions of the study group elements have integral coefficients and a unit constant term. These are statements about the old *relative* factors, before comparing any absolute normalization across the four sources.

For the companion \((2,1)\), choose once an algebraic integral toric test with the prescribed old local factors and nonzero unshifted global mass. This is possible by the local tests just computed and the two fixed nonzero central values \(L(1,\psi_1b_d), L(1,\psi_1n_d)\) (E1/E411 or E3/E73). Its unshifted algebraic mass is a study unit away from a fixed finite set after one fixed scaling. For \((2,\nu)\), normalize its unshifted mass to a study unit **on a primitive integral class-space function**, as follows. Use the proof in R226 separately on this representation, testing the *same second-row character of (2)* as its reference. Its unshifted central factors are both units for the specified cofinite set of \(\nu\), by the fixed rank-zero \(b_d\) and Finis Theorem 1.1 at the split five-tower for \(n_d\nu^2\). For the auxiliary primitive 17 test they are \(L(1,\psi_1b_d\eta)\) and \(L(1,\psi_1n_d\nu^2\eta^{-1})\); Finis on this fresh split tower gives units outside finitely many \(\eta\), for each already fixed \(\nu,P\). The signs are positive and unchanged by an odd split tower character, the inert old \(\mu_P\) contributions vanish, and the study place is unramified so the inert \(b_P\) correction vanishes as in R223. The only new old location compared with R226 is the active \(l\). Formula (3) and its local primitive \(L\)-factor show explicitly that at \(\eta=1\) their numerators and denominators are units, while only finitely many \(\eta\)'s are excluded for a fixed \(P\). Indeed the class of a Gaussian prime above \(l\) has infinite order in \(\Gamma_{17}\) and its 17-power values reduce faithfully at \(P\). Apply the same observation at 5. The odd \(17\)-character remains trivial on the nonsplit torus places.

For completeness the geometry in this use is on \(\operatorname{AI}(\psi_1\theta\delta_l\nu)^{D^\times}\) itself. Projecting by \((1+\chi_{-4}\circ\mathrm{nrd})/2\) leaves its true toric periods unchanged and retains its sphere and its two prescribed split open vectors. The representation has that quadratic self-twist and its residual induction is absolutely irreducible, by the order \(P+1\) of the inertia ratio at the inert good study prime; \(\delta_l\nu\) is unramified there. The function scaled primitive on the full class space is therefore nonconstant on a reached norm fiber, by the same residual Hecke argument as in R226. Cornut–Vatsal, Theorem 2.9 and Corollary 2.10, with \(S=\varnothing\), fiber prime 17 and the same two sets of translated tame labels, gives arbitrarily high primitive 17 characters with an actual study-unit raw toric period. All the designated old vectors transform under projective units by the reciprocal old character. The only possible algebraic residual translate of their compact ratio torsion is still the \(1+i\) coset, included in the full old projection. Thus the R226 proof applies with no extra average depending on \(P\). Compare one such high value outside the Finis and local exceptions to the unmarked 17 vertex, with the reflected dual and the normalized open factor \(17^m/\varphi(17^m)^2\). This proves the asserted integral unit calibration on that companion. It uses both distinct complete global central products at their respective conductors.

We now have the following uniform statement for the four sources at the one fixed \(P,\nu\). In each, evaluate its complete unshifted reference identity on a point where the two primitive central values divided by the common CM period \(\Omega_K\) are units and the genuine integral toric mass is a unit. In the first row use respectively the \(\theta/\nu\) or \(\theta\) calibration, and in the second row use its displayed \(b_d/(\theta\delta_l u)\). The study vertex is unshifted, with spherical normalized local factor one. Divide other identities for that same representation by its own unshifted reference identity, absorbing its old relative local factors into the explicitly computed unit functions. This produces a constant \(c_{i,u}\), equal up to a unit phase to the squared actual reference mass divided by its two algebraic central values with their common \(\Omega_K\); it is a study unit. Constants from different representations need not be equal. The periods and eigenvalues used here are those of finite definite class functions in algebraic realizations. The area, volume, adjoint and bilateral identifications cancel within each single-source comparison before this embedding. These four calibrations use two kinds of unshifted integral input. For \(u=1\) each old integral reference is fixed in characteristic zero with a fixed nonzero mass and fixed nonzero algebraic \(L\)-values; only their finitely many nonunit places are removed. For the varying first source this same assertion is R226's primitive-17 comparison, and for the varying second source it is the preceding independent primitive-17 comparison at the actual active \(l\). There is no transfer of the first calibration to the second source's adjoint. The fixed unshifted first-row target with central zero is never used as a divisor.

## Cancellation on the signed branch

For all four rows the inert spherical eigenvalue at \(P\) is zero. The projective toric character of every old label at \(P\) is trivial: it is unramified, and the rational uniformizer already generates the valuation quotient. Moreover both unitary unramified principal series at \(P\) have the same trace zero and determinant one and hence the very same unramified isomorphism class, in all four cases. Thus they have the identical spherical bilinear coefficient on the primitive translated vertex for any one exact study conductor \(P^{2k}\). Normalizing each spherical form to have value one on its spherical vector fixes this identification. The return to a raw sum and the local primitive Rankin factor at conductor \(P^{2k}\) are identical as well. For \(u=1,\nu\) let \(A_{i,u,2k}\) be the actual full old toric sum, unaveraged at \(P\), now with precisely the respective old data of (2). Use the same \(P\)-isogeny tree. The total mass at radius 2 is \(-(P+1)\) times the unshifted mass. At every higher step trace to the preceding level is negative inflation from two steps back. As in R210 (3), for \(P_k(T)=\prod_{j=1}^{k-1}\Phi_{P^{2j}}(1+T)\) the classes
\[
 B_{i,u,k}=(-1)^k A_{i,u,2k}/P_k
      \pmod{\big((1+T)^{P^{2k-1}}-1\big)/P_k}
\]
exist integrally and form a compatible system defining \(\Theta^-_{i,u}\). At every primitive character \(\rho\) of order \(P^{2k-1}\) the factor \((-1)^k/P_k(\rho)\) is the same in all four rows. At zero \(\Theta^-_{i,u}(0)=(P+1)A_{i,u,0}\); in particular both companion signed series have a unit constant term. The target series have mass zero.

Multiply the two polarized toric identities for the indices \((1,\nu),(2,1)\), and also those for \((1,1),(2,\nu)\). At a primitive \(\rho\) of the stated order, the four complete Hecke central values in the two products are the same four numbers, by (2), including their orientations and \(\Omega_K\)'s. The local study norm, the passage from raw to signed, and the reflections at the common study frame cancel pairwise. All finite old relative factors in the quotient are rational functions of study group elements with integral numerator coefficients and invertible constant terms and denominators. The quotient of the four constants \(c_{i,u}\) is a study unit by the separate unshifted calibrations. Hence cross multiplication and bounded Weierstrass preparation give
\[
     (\Theta^-_{1,\nu})^2(\Theta^-_{2,1})^2
       =\mathcal V_{d,\nu}(T)(\Theta^-_{1,1})^2(\Theta^-_{2,\nu})^2,
      \qquad  \mathcal V_{d,\nu}\in\mathcal O[[T]]^\times .         \tag{4}
\]
This equality at characters used multiplication of complete central products only, including at their zeros. Clear the displayed old unit denominators before passing to bounded power series. No signed interpolation for \(\psi_1n_d\nu^2\) was postulated, and no \(P\)-adic comparison of that character's Rubin line with an elliptic-curve line is used.

The two companion series in (4) are units. In a normal power series ring the equality of square ideals gives equality of principal ideals: in the nonzero case the fraction and its reciprocal satisfy monic quadratics with unit constant term, and the zero case is immediate. This gives the first claim in (1). For \(d=137\), the unshifted original \(v\) is real and fixed under the simultaneous \(j\). Inverting just its old character gives \(A_{2k}^{(a\theta)^{-1}}(x)=A_{2k}^{a\theta}(\delta-x)\) with the finite angular center \(\delta=[\tau]\) of R210. The mass is zero. Therefore the first derivative of the raw polynomial changes sign modulo \(P^{2k-1}\) at every \(k\), and the same is true of its signed first derivative modulo \(P^k\) after division by \(P_k(0)=P^{k-1}\). Passing to the inverse limit proves the sign change in the original first derivative. In the other row the old character was unreflected. This proves the stated valuation identity.

There is an integral finite-depth test with no passage to a nonintegral projector. With a consistent integer lift \(\tilde x\) of each angular coordinate \(x\in\mathbf Z/P^{2k-1}\), let \(S_{d,\nu,2k}(W)=\sum_x\tilde x A_{1,\nu,2k}(x)\). The derivative of the modulus of \(B_{1,\nu,k}\) at zero is \(P^k\) and the target mass is zero. Thus
\[
   (\Theta^-_{d,\nu})'(W;0)
       \equiv (-1)^k S_{d,\nu,2k}(W)/P^{k-1}\pmod {P^k}.           \tag{5}
\]
The numerator is divisible by \(P^{k-1}\) and its residue at the displayed precision is independent of the lifts. If for any \(k\) it is not divisible by \(P^{2k-1}\), the original R210 first derivative is nonzero with its original usual Kummer consequence. The balanced vector can be nonreal, and the actual algebraic sum in (5) is retained; there is no replacement by the imaginary part of one shifted coefficient. Formulas (1), (4), (5) preserve the original first-order question at this supersingular prime. They do not prove that either derivative is nonzero for infinitely many study primes.

This argument uses the Cornut–Vatsal and Finis theorems in the separate integral calibration from R226, the toric formula of Cai–Shu–Tian with the exact old normalizations there, and the elementary signed tree division and original usual control of R210. It avoids a change of CM type or a varying Betti-period comparison. The existence of the single quaternionic factorisation into Rubin functions for a general finite \(\nu^2\) is not an assumption. In particular the hypothesis on the associated \(\mathbf Q\)-curve in Burungale–He–Kobayashi–Ota §1.1.4, formulas (1.4)–(1.5), need not be extended to these moving characters.

## Integral interpolation of all global old tests

Fix either a split ordinary study \(P\) in R226 or an inert study \(P\) in (1), an auxiliary \(\nu\) in the cofinite set of R226, and one target \(d\). Work over a finite extension of the study coefficient field carrying the vectors under consideration. Denote by \(W\) the one simultaneous integral test of R226. Let \(f\) be any algebraic function in the same definite \(\pi_\nu\), integral on its full old class set, spherical off \(S=\{2,3,5,73,137\}\) and at \(P\). Its old level can depend on \(f\). Compute both unaveraged toric measures in the same compact quotient: if the common level is shrunk at \(S\), both sides acquire prime-to-\(P\) repetitions. Indeed fixed base compact indices and torus units at the five rational places involve only the primes in \(\prod_{b\in S} b(b^2-1)\), which are excluded. Write \(\Theta\) for the corresponding bounded ordinary series or the negative signed series. There is a power series \(A_{d,\nu,f}\in\mathcal O[[T]]\) with
\[
                  \Theta_{d,\nu}(f)=A_{d,\nu,f}\Theta_{d,\nu}(W).
\]
In particular the ideal of the actual outputs over this entire integral old class-set lattice, at all those old levels, is \((\Theta_{d,\nu}(W))\). The same statement for first coefficients is an equality to \((D_{d,\nu}(W))\), including when the ideal is zero. The proof does not assume an identification of the class-space integral lattice with a restricted tensor product of local integral models.

At the old torus character \(\Omega_d=e_d/\nu\), insert an arbitrary anticyclotomic twist unramified at \(S\). At 2,3 it is identically trivial for both the odd study tower and the odd fresh 17-tower, since it is projectively unramified. At \(b=5,73,137\) denote its unramified value at the oriented prime by a formal variable \(X_b\). In the actual characteristic-zero restricted tensor product use the product of the three open toric functionals of R223 (3), the fixed nonsplit functionals and normalized spherical lines at all other places. This gives a scalar \(l_f(X)\) for the old tensor of \(f\), by linearity for finite sums of elementary tensors. Algebraic local models, or the finite class-space Hecke model, allow one finite extension for the scalars; constant local changes of normalization will cancel. Set \(R_f=l_f/l_W\). For every auxiliary character for which the denominator is nonzero, the ratio of the corresponding two *global* toric periods is \(R_f\), provided that the denominator period is nonzero. This is the uniqueness of each local torus Hom space and factorization of its global tensor functional on the old finite set. It can also be read as the proportionality of the two global linear functionals on the restricted old tensor product with prescribed torus eigencharacter. A common conductor translate away from \(S\), or an identical ordinary stabilization on both vectors, does not change the assertion. Use the undivided linear-functional identity at global zeros. With the fixed normalization of the two nonsplit local functionals, \(l_W(X)\) is nonzero as a rational function and at the unit point by the R226 old tests at zero; this assertion of a nonzero local value does not use a target central value at zero.

Write \(R_f=B_f/G\) for a Laurent polynomial \(B_f\) with algebraic coefficients and a Laurent polynomial \(G\) integral at the study place with \(G(1)\) a unit. Here the numerator coefficients are not yet known to be integral. This choice of \(G\) follows from the actual split model. At a split old prime \(b\) the open part of any smooth section restricted to finitely many annuli yields a Laurent polynomial; near each end its spherical-coordinate trivialization is constant after removal of its inducing factor, with compact integration giving either zero or a geometric tail with ratio \(\mu(b)\chi(b)^{\pm1}/\sqrt b\) times \(X_b^{\pm1}\). At 5 the two endpoints and the canceled character are as in R223: since \(\nu\ne1\), precisely the fixed \(m_d\) endpoint can contribute and its ratio at \(X=1\) is \(\pm\phi/5\); the remaining compact character is ramified. The chosen \(f_\star\) has functional exactly 1 for every \(X_5\). At an unramified split old place use \(\mu,\mu^{-1}\) for the unitary Satake characters and \(\chi\) for the inverse old torus character including \(X_b\). For spherical compact section \(s_0(1)=1\),
\[
 l_\chi(s_0)=\frac{1-\mu(b)^2/b}
       {(1-\mu(b)\chi(b)/\sqrt b)(1-\mu(b)\chi(b)^{-1}/\sqrt b)}
 \quad(\chi\text{ unramified}).
\]
Indeed the inner and outer unit shell ratios are the two displayed fractions subtracted from one. Their product is \(\mu(b)^2/b\). For the primitive Legendre character, the active star selects the translated vertex with lower row coordinate \(x\mapsto(1+x)/b\), up to a fixed inducing multiplier which is a study unit. All shells except the units average to zero. On the units \(x\equiv-1\bmod b\) the translated spherical value is one, and on the remaining units it is \(\mu(b)^2/b\), before that common multiplier. Its Legendre integral is therefore \(({-1}/b)(1-\mu(b)^2/b)/(b-1)\) times that multiplier, independent of \(X_b\). The normalized Legendre projector preserves this value. None of the constants \(1-\mu(b)^2/b\) is zero in characteristic zero, by complex absolute values. Their inverses can be left in the constant coefficients of \(B_f\). On the inactive spherical place \(l_W^{-1}\) contributes a polynomial through the two endpoint denominators in the last display. More generally at that place all the denominators of \(l_f\) are precisely these same two tail factors, which cancel on dividing by \(l_W\); at the active place neither tail can contribute by compact character. The \(2,3\) part of \(l_W\) is a nonzero constant. Thus the only necessary moving denominator for \(R_f\) is the single fixed endpoint at 5, with a unit constant term. One can instead retain the larger common list of R226 denominators and its cofinite conditions; either choice gives \(G\) as asserted. No global integrality of an individual local intertwiner has been assumed.

For every sufficiently deep primitive fresh \(\zeta\) on \(\Gamma_{17}\), the actual *target* period \(Y_{d,\zeta}(W)\) is a study unit. To see this, compare it to \(Y_{0,1}(W)\), a unit by R226, on the same \(\pi_\nu\), taking \(R(j_{\rm old})W\) for the second vector as there. The primitive central factors at the target are \(L(1,\psi_1m_d\zeta)\) and \(L(1,\psi_1n_d\nu^2\zeta^{-1})\). Finis Theorem 1.1 on the fresh split 17-tower makes both algebraic values units outside finitely many \(\zeta\): the two original rank-two fixed twists have sign \(+\), as in the original signed R210 and ordinary R195 inputs; this use of Finis concerns the twisted values and needs no nonzero value of the unshifted target. All old inert local \(\mu_P\)'s still vanish and the 17 twists preserve the signs. The complete matrix coefficient factors are exactly those evaluated in R226, with the 2,3 reciprocal line, the selected Legendre star, the inactive sphere and the 5-factor with sign prescribed by \(d\). The finite exceptional reductions of \(\zeta(\mathfrak5)\) and any imprimitive factors are excluded as there. The 17 norm factor and all raw multiplicities are study units. The actual target period squared is a unit, hence it is a unit at the chosen embedding. In contrast, \(Y_{d,\zeta}(f)\) is simply a sum of integral values of \(f\) with root-of-unity weights; it is always integral. It follows that \(G(X(\zeta))R_f(X(\zeta))\) is integral at every one of these high \(\zeta\)'s.

We spell out why this last property forces every coefficient of \(B_f\) to be integral. The three \(\Gamma_{17}\)-classes \(t_b\) of the oriented primes \(b=5,73,137\) are \(\mathbf Z\)-linearly independent. If their signed product had zero image, the \(17\)-ratio of the product of the corresponding Gaussian generators would be a root of unity, up to a Gaussian unit. The equality is algebraic, so its Gaussian principal ideal has zero valuations. The three pairs of distinct conjugate primes force all the exponents zero. This proof only gives \(\mathbf Z\)-independence and does not require or claim \(\mathbf Z_{17}\)-independence. As a consequence, for any finite set of different Laurent exponent vectors, the associated elements \(\prod t_b^{n_b}\) are pairwise distinct already in one fixed finite quotient of \(\Gamma_{17}\). In fact the reductions of *every* sufficiently deep primitive character detect each such nonzero Laurent polynomial over a finite residue field. Adjoin \(\mu_{17}\) to the field of its finitely many coefficients to get a finite field \(k\), and put \(c=v_{17}(|k|-1)\ge1\). For a primitive root \(z\) of order \(17^t\), \(t>c\), the multiplicative order of \(|k|\) modulo \(17^t\) is \(17^{t-c}\), by the binomial lifting formula. The degree of \(z\) over \(k\) therefore equals \(17^{t-c}\) and \(z^{17^{t-c}}\in k^\times\). Write each label of the polynomial as a power of a generator of \(\Gamma_{17}\). For \(t\) sufficiently large their finitely many unequal exponents are distinct modulo \(17^{t-c}\). After the evaluation, each monomial is a nonzero \(k\)-multiple of a distinct power in the basis \(1,z,\ldots,z^{17^{t-c}-1}\). Their combination is nonzero. In particular the valuation at every sufficiently deep primitive \(\zeta\) of a nonzero Laurent polynomial is the minimum of its coefficient valuations, after like monomials have been collected. If \(B_f\) had a negative coefficient valuation, normalization by a power of a coefficient uniformizer would give a nonzero reduced polynomial vanishing at all the high auxiliary characters by integrality of its evaluations. This proves coefficientwise integrality over the original finite coefficient field.

Substituting \(X_b=(1+T)^{s_b}\), now for the actual \(\Gamma_P\)-classes of the old split primes, gives \(A_{d,\nu,f}=B_f(X(T))/G(X(T))\in\mathcal O[[T]]\). The two different towers have only been used via the same old local functional evaluated in independent variables. There is no identification of a 17-adic Frobenius slope with a study slope. The global linear toric identities at primitive study characters, with the same study normalization for \(f,W\) (the common ordinary scalar in the split case, or exactly the signed division by \(P_k(\rho)\) in the inert case), give the asserted equality of bounded series by Weierstrass preparation. Cross multiplication by \(G\) makes it valid when either toric sum vanishes. Its augmentation is zero on the original target. Differentiation gives \(D_{d,\nu}(f)=A_{d,\nu,f}(0)D_{d,\nu}(W)\); taking \(f=W\) attains the ideal. R223's two integral 5-translate combinations then isolate the two first ideals on the respective coordinate axes. There is no claim that these local algebraic coefficient functions yield a nonzero target at the unshifted study character.


## Root review: signed division, four calibrations, and the full integral lattice

The root read the complete actual 34,209-byte proof blob
\(\texttt{39de0f8cbacba522c2f9238c81e878921e304744}\).
It also directly checked the associated-\(\mathbf Q\)-curve
hypothesis in Burungale--He--Kobayashi--Ota, section 1.1.4,
before reviewing this different four-period argument. That
hypothesis is not extended to the arbitrary moving
characters here. The general source is used only where its
stated hypotheses apply; the new signed comparison is
proved from actual toric periods.

The second representation has a true local transfer at 3:
the extra fourth-root character is trivial over
\(\mathbf Q_3(i)\). At 2 its unramified quadratic determinant
twist is canceled on the torus by the displayed character.
At the active split old prime its conductor is one, so the
unit boundary annulus must be included. The term \(-1/l\)
there, followed by the full outer tail, gives (3). It is
not obtained by deleting the \(h-1\) annulus from R226.
Each of the two moving representations is calibrated on
its own primitive integral definite class function using
17. Their adjoint periods and invariant pairings are never
identified. The two fixed sources instead use their own
fixed nonzero algebraic reference values.

Here is a useful explicit verification of the signed
division, including the companions with nonzero mass.
The unshifted root numbers of the constituent Hecke
factors are positive. At the good Gaussian-inert study
prime their finite old characters are projectively
unramified. The local epsilon calculation in BHKO
section 5.3.1, case I, (5.4), changes the sign at a
primitive twist of conductor \(P^s\) by \((-1)^s\).
Thus the wrong-parity primitive central values vanish
by the functional equation. There is also a direct
tree check for the even shells: at a primitive character
of order \(P^{2j}\), the first descent from
\(A_{s+1}\), \(s=2j+1\), is minus the inflation of
\(A_{s-1}\) and has zero character value. Subsequent
two-step descents multiply this by \(-P\).
Consequently every relevant cyclotomic factor divides
\(A_{2k}\); their product divides integrally by monic
polynomial division. At augmentation the exact formulas
are
\[
 A_2(0)=-(P+1)A_0,\qquad
 A_{2k}(0)=-P A_{2k-2}(0)\ (k\ge2),\qquad
 P_k(0)=P^{k-1}.
\]
They give \(\Theta^-(0)=(P+1)A_0\), without requiring
\(A_0=0\), and without Rubin interpolation.

At each primitive even conductor the rectangular
products use exactly the same four complete central
values. Cross multiplication is performed before any
division by a target value, so the identity remains
valid at zeros. The two companion series are units by
their separately calibrated nonzero masses. The actual
inert spherical representations and the factors \(P_k\)
are the same on all four sides. Boundedness and the
explicit old unit denominators justify passage from
these identities to \(\mathcal O[[T]]\). Normality of
this ring then gives the equality of the unsquared
principal ideals. Reflection of the unshifted 137
row changes its original derivative by a sign; the
zero augmentation removes the additional translation
term. This preserves the original R210 first reading.

The last section treats integral functions on the
actual full old class set, not just a chosen local
tensor lattice. Local torus uniqueness first gives a
rational function in three independent formal old
frequencies. Primitivity of the calibrated target
period at sufficiently high fresh 17 characters
then proves the numerator coefficients are integral.
The proof needs only \(\mathbf Z\)-linear independence
of the three Gaussian Frobenius labels. For a fixed
finite residue field \(k\) containing \(\mu_{17}\),
the degree of a primitive \(17^t\)-root over \(k\) is
\(17^{t-c}\), \(c=v_{17}(|k|-1)\). Distinct finitely
many label exponents are eventually distinct modulo
that degree. This verifies the stated Gauss-norm
detection and does not posit three independent
directions in the one-dimensional \(\mathbf Z_{17}\)
group.

Thus every integral old test in the same source gives
an integral multiple of the calibrated series, and
\(W\) attains that ideal. Reindexing the two actual
5-translates separates the first-coefficient axes as
in R223. These conclusions retain every finite depth
and allow the original derivative to have positive
valuation. They also show exactly why varying these
old tests alone supplies no nonzero derivative: the
entire ideal can have zero first coefficient.
