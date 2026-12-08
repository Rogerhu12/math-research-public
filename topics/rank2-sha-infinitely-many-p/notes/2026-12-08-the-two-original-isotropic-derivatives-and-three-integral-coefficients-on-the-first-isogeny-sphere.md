# The two physical isotropic derivatives and three integral coefficients on the first isogeny sphere

Let \(p\equiv5\bmod12\) be sufficiently large, \(e=p+1,\ d=e/3\). Use the original two scalar-five degree-360 rows \(s_A,s_B\) on \(E:y^2=x^3+1\) and the fine marking, inverse Gaussian wave and characteristic-zero congruence of [the two-digit isogeny formula](2026-12-08-one-gaussian-u-shell-and-one-complete-supersingular-isogeny-sphere-for-both-digits.md). We express that congruence with both derivatives on the original marked formal elliptic curve. The three integral coefficients at the end suffice for the *two* physical digits. Their first one comes from the original determinant itself.

Write \(K=\mathbf Q(\sqrt{-3})\), \(\tau_0=\omega=(-1+\sqrt{-3})/2,\ y_0=\Im\omega\). We take the common period conventions \(k_0=2\pi i/\Omega,\ S^2=2c y_0,\ c=15,\ u=2y_0\lambda^2,\ s_i(z)=l_i F_i(\lambda z)\) of [the joint bracket](2026-12-08-the-two-physical-hermite-columns-in-a-gaussian-harmonic-theta-form-and-its-integral-cubic-weight-difference.md). The variable \(z\) is the Néron Lie parameter. Write \(N_j=6+j(p-1),\ w_j=N_j+1,\ \alpha=c^{(p-1)/2},\ A=E_{p-1}\). The integral forms \(F_3,H'_j\) below are the ones in (1)–(4) of the two-digit formula. The common inverse tame wave has scalar \(\varpi^{-N_3}\), where \(N\varpi=p\) in \(\mathbf Z[i]\) and the chosen image of \(\varpi\) in \(\mathbf Z_p\) is a unit. The complex and \(p\)-adic embeddings of \(i\) are kept in this order throughout. The letters \(F_i\) in \(s_i=l_i F_i(\lambda z)\) denote the original unary oscillator function, distinct from the divided modular form \(F_3\).

Use the integral projection coefficients \(w_\xi\) for the second old row from the three-cluster construction in the joint bracket. Its normalized half-integral slash at the rational stabilizer \(j(\gamma_\xi,\omega)=\xi\) has Jacobi germ \(l_B^{-1}s_B(\xi^{-1}z)\): the chain of covariant derivatives proves this at every even degree, and parity kills every odd degree. At this stage different rational stabilizers may require different larger old levels. Take a common prime-to-\(p\) lattice cover for them and use their specified phases. Put
\[
 G(z)=\sum_\xi w_\xi s_A(iz)s_B(\xi^{-1}z),\qquad
 L_j=\varpi^{N_j-N_3}\frac{k_0^{w_j}}{l_A l_B u^{N_j/2}},
 \qquad \kappa=\frac{4\pi i c}{S\lambda\Omega}.                    \tag{1}
\]
Each \(L_j\) is a study-prime unit in the algebraic coefficient field since \(k_0/(l_A l_B)\) and \(k_0^2/u\) are such units. The factor \(\kappa\) specifies the physical torsion marking. It is a fixed element of \(K^\times\): the periods of the common oscillator in its \(X\)-variable lie in \(2\pi S\mathbf Q+(2\pi i/S)\mathbf Q\), so \(\lambda\Omega/(2\pi S)\in K^\times\), and \(ic/S^2=i/(2y_0)\in K^\times\). Enlarging a common rational period lattice changes at most the rational choice of lattice in this description. On \(p\)-division the rational denominators are inverted. We exclude their prime divisors.

## The two cyclic-trace factors with the physical marking

For a subgroup \(D\) of order \(p\) put \(E_D=E/D\), \(\varphi_D^*\nu_D=\lambda_D\nu\) for integral generating differentials, and set
\[
 a_D=\lambda_D^{p-1}A(E_D,\nu_D),\qquad
 B_{D,j}=\lambda_D^{w_j}H'_j(E_D,\nu_D).
\]
The physical trace identity for either \(j=0,1\) is
\[
 B_{D,j}=L_j\sum_{P\in[\kappa]D}(\partial_z^{\,N_j}G)(P).
                                                                    \tag{2}
\]
The right side means differentiation of the integral formal germ in (1) by the invariant derivation and evaluation in an integral parameter. In particular a Lie logarithm is never substituted for a division point. We give the normalizations and the convergence proof.

First use the upper quotient associated with \((\omega+b)/p\) in the basis \((\omega,1)\). Choose the integral lift \(b\bmod p\) divisible by the auxiliary tame levels and the squares of the frequency denominators. Its differential on the standard complex uniformization pulls back unchanged. In the characteristic-zero series of \(H'_j((\omega+b)/p)\) change the Gaussian variable to \(\varpi(t+iv)\). The wave away from \(p\) becomes the actual old \(\phi^{(p)}\), with scalar \(\varpi^{N_j-N_3}\). The local lattice is now \(\varpi^{-1}\mathcal O_{\mathbf Q(i),p}\). In the two split coordinates \(z_+=t+iv,\ z_-=t-iv\) it has coset representatives \((0,2h)\), with \(h\in p^{-1}\mathbf Z_p/\mathbf Z_p\). In the \((v,t)\) coordinates these are \((ih,h)\). Their quadratic norm is exactly zero in \(\mathbf Q_p\). Thus in the upper unipotent the only local phase is the linear character attached to pairing the coset and the integral variable. No residual half-quadratic phase is discarded. For a rational realization choose the two shifts congruent to \((ih,h)\) modulo \(p\mathbf Z_p^2\) and divisible at all finite old places to the prescribed precision; changing a lift by \(p\) in a character at denominator \(p\) preserves the Weyl lift, including its central phase. Integral coset representatives can then be changed freely with the Weyl covariance. The old rational frequency factors are just those of the two original unary transforms. In (2) of the preceding paper the reflected first wave can be replaced, even after translation, by the even part of the physical unary wave. The original wave has even parity, preserved under the metaplectic slash. Equivalently retain the two reflected terms and use \(s_A(-z)=s_A(z)\) on their translated germs with direction and point reflected together.

Here is a direct archimedean check which also determines the subgroup, independent of conventions for identifying the residue tangent line. A unary frequency shift by \(h\) introduces the constant and linear terms from \(c(\omega+b)(m+h)^2\) and \(S(m+h)X\) in the Jacobi series, whose real Gaussian prefactor is \(e^{-X^2/(8\pi)}\). Relative to the original Jacobi function at \(X+X_h\), \(X_h=4\pi i c(\omega+b)h/S\), the remaining linear and constant exponents are
\[
 X\big(X_h/(4\pi)+Sh\big)=-\bar X_h X/(4\pi),\qquad
 2\pi i c(\omega+b)h^2+X_h^2/(8\pi)=-|X_h|^2/(8\pi).
\]
These identities use \(S^2=2c y_0\). They give exactly the reduced Weyl translate with its half-phase. The old integral shift by \(b\) is trivial by the tame choice above. Hence the physical subgroup is \([\kappa]D\), with first coordinate \(iP\) and second \(P\) on \(p\)-division using the selected root \(i\in\mathbf Z_p\). When a rational stabilizer is present, the Jacobi variable is transformed in that coordinate by \(\xi^{-1}\), with the same reduced translation on the common cover. The norm of \(\xi\) is one, so its conjugate Gaussian multiplier transforms with the inverse unitary change; there is no new linear exponent. Taking representatives divisible by the denominators of \(\xi\) on the tame cover realizes this statement on the canonical \(p^2\)-labels too.

The remaining quotient is the one with complex parameter \(p\omega\). Its analytic summand is \(p^{w_j}\langle p\rangle H'_j(p\omega)\). In the binary theta realization the diamond at a good \(p\) sends the tame wave \(\psi^{(p)}(z)\) to \(\chi_{-4}(p)\psi^{(p)}(pz)\). Indeed take a rational modular representative with lower-right entry \(p\) modulo the common level and off-diagonal entries zero modulo that level. Its inverse at the old places acts by \({\rm diag}(p,p^{-1})\) on the wave, hence by the binary Weil scaling of the argument by \(p\), with the discriminant character of \(c(t^2+v^2)\). At places dividing the level the absolute values of this unit are one. The product of the local quadratic signs is the discriminant character \(\chi_{-4}(p)=1\). The spherical prime-to-level components are fixed. This is also the usual diamond convention of the \(p^{w_j-1}V\langle p\rangle\) term before multiplying the Hecke trace by \(p\). Substituting \(z=\bar\varpi y\) for the old frequency \(y\) in this summand leaves the scalar \(p\varpi^{N_j-N_3}\) and the entire original wave with local condition \(t+iv=0\bmod p\). The unnormalized sum of \(p\) pure modulations on the line \((ih,h)\) is precisely \(p\) times that indicator. A shift by pure modulation \(e^{4\pi i c h m}\) gives \(X_h=4\pi i c h/S\) and the same reduced Weyl normalization by direct substitution. This gives \([\kappa]D\) also at the last branch. These calculations can be done at the common full tame level with fractional \(q\)-exponents. Pulling back to clear denominators by a prime-to-\(p\) dilation transports both the level frame and the \(p\)-isogenies and gives the same result.

On each translated pair take the derivative in the complex direction \((i,1)\). Its two Gaussian prefactors cancel since \(i^2+1=0\). The remaining \(N_j\)-th derivative yields \((S\lambda)^{N_j}(t+iv)^{N_j}\) on each shifted frequency. Restoring \(c^{N_j/2}\), the two original \(l_i\) and the Néron modular weight gives exactly \(L_j\) in (1). This proves (2) with the reduced translated sections and their true derivatives. We next identify them with the integral formal function in (1).

## Translation on the original connected division labels

Let \(B=S_Z^{360}\) be the common normalized rigidifier at the fixed 2-torsion of the original curve, \(B(0)=1\), and write the original sections as \(B f_A,B f_B\). Their elliptic quotients are integral on the origin disc at every sufficiently large prime. For any fixed \(\xi\), choose algebraic integers \(a_\nu,b_\nu\in\mathcal O_K\) tending at \(p\) to \(i,\xi^{-1}\) respectively, congruent to one on the old rigidifying modulus. The normalized elliptic germs
\[
 R_\nu(z)=s_A(a_\nu z)s_B(b_\nu z)B(z)^{-n_\nu},\qquad
                n_\nu=N a_\nu+N b_\nu,
\]
are integral in an integral parameter at zero. Indeed each \(B(az)/B(z)^{Na}\) is the normalized multiplication function, with integral origin value and horizontal divisor avoiding the good origin, as proved in [the complementary Hermite calculation](2026-12-08-principal-changes-of-the-tangent-frame-and-all-complementary-hermite-coefficients-in-a-self-product.md). The two elliptic quotients after multiplication are integral there as well. Since \(N_{K_p/\mathbf Q_p}(i)=-1\), \(n_\nu\to0\). The coefficients of \(R_\nu\) tend in any fixed degree to those of \(s_A(iz)s_B(\xi^{-1}z)\). This proves integrality of (1), as \(w_\xi\) also are integral. Formal invariant derivatives of every fixed order preserve this integrality.

For clarity this passage to the limit respects *the whole jet* at \(P\). For complex \(a,b\in\mathcal O_K\) and a full Weyl lift \(P\), the reduced translation of \(s_A(a z)s_B(b z)\) equals the product of the two reduced translations at \(aP,bP\), evaluated in Lie directions \(a,b\), using on the left the polarization \(360(Na+Nb)\). This follows by multiplying the two explicit reduced exponents above and using \(\overline{aP}\,a=Na\,\bar P\). It holds with the actual unreduced representatives, hence with the corresponding reduced Weyl lifts. For sufficiently large \(\nu\) these numerator labels have exactly the required classes modulo \(p^2\), including the prime-to-\(p\) labeling on a common cover of the \(\xi\)'s. Divide on the translated side by the \(n_\nu\)-th power of the reduced translate of \(B\). The result is \(R_\nu(P+z)\). Since \(P\) is in the origin disc, the coefficients through any fixed order of this last germ converge to the translated coefficients of \(G_\xi(P+z)\). For example in the integral addition-law parameter this follows by first truncating the integral \(R_\nu\), uniformly on a closed subdisc of radius strictly between \(|t(P)|\) and one. Any finite change of parameter back to the Néron Lie derivative is continuous.

The reduced translate of \(B\) has principal-unit constant at this marked label by the same normalization used for the opposite products. Its remaining finite jets, divided by that constant, are over the local algebraic coefficient field: the first translated logarithmic derivative of the sigma factor is the algebraic reduced zeta value at its nonzero torsion translate, and successive derivatives are the rational Weierstrass derivatives there. The reduced torsion zeta value itself follows from the distribution identity for \(D\log\theta_h\) with an integer \(h\equiv1\) modulo the order of that marked torsion point, \(h\ne0,1\), namely division by \(h^2-h\) in characteristic zero. The rigidifier has no zero at this odd primary label. Consequently the discarded power has constant tending to one and every fixed positive jet tending to zero: take the finite binomial expansion of its nonconstant part with exponent \(n_\nu\to0\). On the other side the reduced translated numerator labels are fixed, so passage to the limit in their finite Lie directions gives the desired derivatives in directions \(i,\xi^{-1}\). This proves (2) with actual formal evaluations, including every term of the translated connection. At \(P=O\) it reduces to ordinary differentiation. In fact this term is zero for both \(j\), since the projected second section has zero jets below \(e\), the first has order six, and \(N_1=e+4<e+6\).

## Three integral coefficients and the common leading column

Let \(F\) be a finite unramified base for the integral old values, the selected \(p\)-adic unit constants and the CM reduction, enlarged unramified as necessary. On the original formal curve choose the integral angular uniformizer
\[
 w(t)=\frac1{p^2-1}\sum_{v\in\mu_{p^2-1}}v^{-1}[v](t).
\]
It satisfies \(w([v]P)=v w(P)\) and \(z=w+O(w^{p^2})\) coefficientwise in characteristic zero. For a nonzero generator \(P\) of \([\kappa]D\) put \(x_D=w(P)^{p-1},\ X_D=x_D^3\). All the \(p-1\) nonzero points in a line differ by unique \(\mu_{p-1}\) multipliers, so \(x_D\) is independent of the generator. Every nonzero division point has valuation \(v_pw(P)=1/(p^2-1)\). Its \(p^2-1\) rotations exhaust the nonzero division, and inertia acts transitively by the CM height-two division field (equivalently the first division Weierstrass polynomial is Eisenstein). Thus
\[
     x_D^e=q_0\in F,\qquad v_p(q_0)=1,\qquad
     \mathcal O_{F(D)}=\mathcal O_F[x_D].
\]
Indeed all \(x_D\) are the \(e\) distinct roots of the Eisenstein equation \(x^e-q_0=0\); the value \(a_D\) below is defined over the very same field, as it was obtained by pulling a modular section back to the specified original marking and differential. The factor \([\kappa]\) commutes with the CM inertia.

We need only a lower bound at the quotient. In an integral generating differential over the field of the subgroup, \(A(E_D,\nu_D)\) reduces to zero, since that quotient still has supersingular reduction. A generating differential over the valuation ring exists by taking the finite flat closure of \(D\) and its good quotient. Its nonzero maximal-ideal elements have valuation at least \(1/e\). Together with \(v_p\lambda_D=1/e\) this gives \(v_p(a_D)\ge(e-1)/e\), including the possibility \(a_D=0\). Therefore \(x_D a_D/p\) is integral. Its conjugates are obtained by moving \(D\), so there is a unique polynomial in \(x_D\) of degree less than \(e\) with coefficients in \(\mathcal O_F\) representing it on the entire sphere. For a rational CM unit \(v\in\mu_6\), \(a_{vD}=v^{-(p-1)}a_D\) by pullback of the level-one weight \(p-1\) form; this also follows by homothety of the quotient lattices. Old data in \(H'_j\) do not enter this weight. Now \(x_{vD}=v^{p-1}x_D\), and these factors fill \(\mu_3\). Uniqueness in the monogenic basis gives a polynomial \(E_*(X)\in\mathcal O_F[X]\) of degree \(<d\) such that
\[
                           a_D=p\,x_D^{-1}E_*(X_D).                 \tag{3}
\]
This polynomial belongs only to the weight \(p-1\) Eisenstein input on the marked isogeny sphere.

Let \(\mathcal D\) denote the invariant derivative in the \(w\) chart. The reductions of \(\mathcal D^p\) on the rational curve and on its completed local ring both vanish. On the rational curve this is supersingularity and the usual identity \(\mathcal D^p={\rm Ha}\,\mathcal D\); on the completed local ring \(\mathcal D^p\) is a continuous derivation in characteristic \(p\) and kills an integral rational uniformizer and the coefficient field. Thus \(\mathcal D^{p+5}G/p\) belongs to \(\mathcal O_F[[w]]\). Define \(T_0,T_1\in\mathcal O_F[[X]]\) by
\[
 \begin{split}
 x^3T_0(x^3)&=\sum_{m\ge0}[w^{m(p-1)}]\mathcal D^6G\,x^m,\\
 x^2T_1(x^3)&=\sum_{m\ge0}[w^{m(p-1)}]\big(\mathcal D^{p+5}G/p\big)\,x^m.
 \end{split}                                                        \tag{4}
\]
Indeed the original \(G\) is \(\mu_6\)-invariant. For the first row this requires \(m\equiv0\bmod3\), and its constant term vanishes. The second requires \(m\equiv2\bmod3\), since \(p-1\equiv4\bmod6,\ p+5\equiv4\bmod6\). Averaging over the \(p-1\) nonzero points of each physical line in (2) takes exactly the coefficients in (4). The origin term was already seen to vanish. Consequently on the original sphere the two factors \(B_{D,0},B_{D,1}\) equal, respectively,
\[
 (p-1)L_0 x_D^3 T_0(X_D),\qquad
 (p-1)L_1\,p\,x_D^2 T_1(X_D).
\]

Expanding \(pF'_1=\alpha^{-1}H'_1-AH'_0\) in the characteristic-zero two-digit formula gives \(p^4F_3(\omega)\equiv\sum_D(3\alpha^{-1}a_D^2 B_{D,1}-2a_D^3 B_{D,0})\bmod p^6\) in the Néron frame. Insert (3)–(4) and put
\[
   P_*(X)=3\alpha^{-1}L_1 E_*(X)^2T_1(X)-2L_0 E_*(X)^3T_0(X).
\]
Since \(X_D\) runs with multiplicity three through the \(d\) roots of \(X^d=q_0\), one obtains
\[
 \boxed{\qquad p F_3(\omega)\equiv
       e(p-1)\sum_{j=0}^2 q_0^j[X^{jd}]P_*(X)\pmod {p^3}.\qquad}    \tag{5}
\]
All coefficients are integral before this last extraction. Each term with \(j\ge3\) is thereby divisible by \(p^3\); the reference has not been removed by evaluating a quotient at an individual branch. The same criterion as in the two-digit formula is that the sum in (5) have valuation strictly below three, which would suffice for the whole usual primary conclusion on one of the two original curves at this \(p\).

There is an exact check on the order-zero term. Put \(g=[z^{3e}]G=-\Delta(e)/(e!(2e)!)\). Only second-slot degrees \(e,2e\) can contribute by the actual integral old projection, the missing top degree multiplying \(s_A(0)=0\); the factors \(i^e=-1\) and \(i^{2e}=1\) fix the displayed sign. Since \(3e<p^2\), one has \(g=[w^{3e}]G\in\mathcal O_F\). The first two surviving Lie orders in (4) are \(3(p-1)+6=3e\) and \(2(p-1)+p+5=3e\). Thus, with falling factorials,
\[
       T_0(0)=(3e)_{\underline 6}\,g,\qquad
       T_1(0)=(3e)_{\underline{p+5}}\,g/p.                           \tag{6}
\]
Both multipliers have valuation one: the first range contains \(3p\) and the second contains \(2p,3p\) before its single division. In particular the order-zero term uses the same physical higher determinant. Controlling it alone yields no upper bound. The \(d\) and \(2d\) coefficients in (5) retain their integral corrections from the full isogeny weight and the two translated Hermite rows; their noncancellation at infinitude of study primes remains open.

## Supplement. The Eisenstein contribution on the original curve and the cancellation of the two higher isogeny coefficients

Keep the curve, finite markings and the progression \(p\equiv5\bmod12\) of [the two actual isotropic derivatives on the isogeny sphere, (1)–(6)](2026-12-08-the-two-original-isotropic-derivatives-and-three-integral-coefficients-on-the-first-isogeny-sphere.md). Assume \(p\) is sufficiently large, in particular \(p>11\). Put \(k=p-1,\ e=p+1,\ M=p^2-1,\ d=e/3\). We give the Eisenstein multiplier in that construction by a Laurent series on the *original* \(E_1\); we also determine which coefficients of the original section actually survive both digits of the trace. The apparent new coefficients at large degree cancel. This calculation explains why nonvanishing of just one such term does not settle the original determinant.

### The universal weight from a single pole

In the fixed Néron uniformization \(\Lambda=\Omega\mathcal O_K\) the quotient subgroup changes the lattice to its superlattice with cosets \(Q+\Lambda,\ Q\in D\). For an even \(k>2\) the weight-\(k\) normalized Eisenstein form in that differential is \(-k!/B_k\) times the absolutely convergent sum of the inverse \(k\)-th powers of the nonzero lattice elements. Indeed the usual normalization divides by \(2\zeta(k)\), and the Néron modular frame contributes \((2\pi i)^k\). The sign follows from \((2\pi i)^k/(2\zeta(k))=-k!/B_k\). For \(Q\ne O\), differentiating the Weierstrass series for \(x=\wp\) gives that coset sum as \(\mathcal D^{k-2}x(Q)/(k-1)!\). The \(O\)-coset contributes zero since \(\Lambda\) has the sixth-root symmetry and \(6\nmid k\). Thus exactly in characteristic zero,
\[
              a_D=-\frac{k}{B_k}\sum_{Q\in D\setminus O}\mathcal D^{k-2}x(Q).
                                                                    \tag{1}
\]
The formula uses the pullback differential in the definition of \(a_D\) and so includes the isogeny factor. The identities for the underlying series are [DLMF 23.2.4](https://dlmf.nist.gov/23.2.E4) and [25.6.2](https://dlmf.nist.gov/25.6.E2).

We take a strict Honda parameter \(Y\) on the original Néron formal group such that \([-p]Y=Y^{p^2}-pY\). To see existence directly, in a rational good parameter the reduction of \([-p]\) is the square of absolute Frobenius on this \(a_p=0\) curve, so its series \(g(t)\in\mathbf Z_p[[t]]\) reduces to \(t^{p^2}\) and has derivative \(-p\). Solve \(Y(g(t))=Y(t)^{p^2}-pY(t)\) successively from \(Y=t+\cdots\). At degree \(n>1\) the linear coefficient is \((-p)^n+p\), of valuation one, and the known error is divisible by \(p\) since the lower polynomial has rational \(p\)-integral coefficients. This gives the strict integral solution and inverse. For each \(v\in\mu_M\) the transferred endomorphism commuting with this series and of derivative \(v\) is uniquely \(vY\), by the same degree-wise uniqueness in characteristic zero. In particular \(Y(P)^M=p\) exactly for a primitive \(P\in E[p]\).

Let \(\gamma\) be the Teichmüller lift in \(\mu_M\) of \(\kappa^{-1}\bmod p\) from the previous paper. For all \(P\in[\kappa]D\), \([\gamma]P=[\kappa^{-1}]P\) because their difference belongs to \(p\mathcal O_{K,p}\). This replacement is made on the *division points*, before choosing a formal interpolation for the rational function in (1). It does not assert that the endomorphisms have identical germs. Define the integral series
\[
 E(X)=-\frac{k^2}{pB_k}
       \sum_{m\ge0} [Y^{(3m-1)k}]
             \big((\mathcal D^{k-2}x)([\gamma]Y)\big)\,X^m.          \tag{2}
\]
The Laurent series before extraction is integral with pole order \(k\) and leading coefficient \((k-1)!\gamma^{-k}\), since \(x=Y^{-2}+\cdots\). Also \(pB_k\equiv-1\bmod p\) by von Staudt–Clausen. Averaging over the \(k\) generators of the marked line in (1) selects exponents divisible by \(k\); the sixth-root character of \(\mathcal D^{k-2}x\) further selects the displayed residue class. With \(x_D=Y(P)^k,\ X_D=x_D^3\) this gives exactly \(a_D=p x_D^{-1}E(X_D)\). Thus the polynomial \(E_*\) in (3) of the preceding note can be replaced throughout its trace by the power series \(E\) of (2). The coefficients of the polynomial and of the series are not asserted to agree prior to reduction by \(X^d-p\). In particular
\[
 b=E(0)=-\frac{k^2(k-1)!}{pB_k}\gamma^{-k}
      \equiv\kappa^k\bmod p.                                         \tag{3}
\]
All traces may now be taken with \(X_D^d=p\).

The second old angular projection can, if desired, be taken exactly in the completed field. Namely in the formulas replace the finite projected graph by
\[
       G(Y)=\frac1e\sum_{\rho\in\mu_e}
                       s_A(iz(Y))s_B(\rho z(Y)).                    \tag{4}
\]
In this expression only the integral *paired* germs are evaluated away from zero. To verify its use in the two-digit geometric formula, approximate each \(\rho^{-1}\) \(p\)-adically by rational norm-one \(\xi\in K^\times\) of prime-to-\(p\) denominator, using the rational parametrization of the norm-one conic (and the point at infinity). In each finite set take the original normalized slashes \(g_\xi\) with coefficient \(1/e\). Each intermediate Gaussian wave still admits the integral binomial cubic and the two-digit isogeny formula: its proof at units, its spherical \(p\)-component and the global integrality of its holomorphic prime-to-\(p\) translates did not use the Lagrange moment identities. The old-level fields used at a finite stage are unramified at \(p\) after the indicated good exclusions. At zero the Gaussian top weight depends on finitely many covariant derivatives, which converge to the projection onto the orders divisible by \(e\). In computing its degree \(3e\) only the orders \(e,2e\) of the second row contribute, by the two zero masses. At every \(p\)-division label the derivatives of the paired germ converge by the integral multiplication-function proof of (2) of the preceding note: the true \(p^2\)-marked translates are fixed once the approximation is sufficiently precise, and their jets are polynomial in the convergent direction. Equivalently the integral paired germs converge coefficientwise, and their values and differentiated values converge uniformly on a closed subdisc containing this finite sphere. These limits are at fixed \(p\) in a complete valued field; the congruences modulo \(p^2\) are closed. The limit therefore gives the original divided determinant with (4), including its higher angular coefficients. Formula (4) removes auxiliary growing tame levels from the final local input. The subsequent calculation applies both to it and to the earlier three-cluster projection.

### Coefficients before the two traces

Write \(T_0,T_1\) for (4) of the previous note in parameter \(Y\). Let
\[
  W=\alpha^{-1} L_1/L_0=(\varpi\kappa/(2c))^k,\qquad
  P(X)=3W E(X)^2 T_1(X)-2E(X)^3 T_0(X).                             \tag{5}
\]
Here \(\kappa^2=4c k_0^2/u\) follows from the explicit period in (1) of that note. Since \(\varpi/(2c)\) is a rational \(p\)-adic unit at the selected Gaussian embedding, \(W\equiv b\bmod p\) and \(\alpha^{-3}L_3/L_0=W^3\). If \(g=[Y^{3e}]G=-\Delta(e)/(e!(2e)!)\), the exact CM value is \(F_3(\omega)=L_0W^3 (3e)!g/p^3\). The two-digit trace becomes
\[
  pW^3(3e)!g/p^3\equiv ek\{P(0)+p[X^d]P+p^2[X^{2d}]P\}
                        \pmod {p^3}.                                 \tag{6}
\]
First, \([X^d]P\in p\mathcal O\). Indeed, from the falling factorials of the preceding note, \(T_0(0)/p\equiv T_1(0)/p\equiv36g\bmod p\). Explicitly the three residues
\[
  (3e)!/p^3,\quad (3e)_{\underline6}/p,\quad
                     (3e)_{\underline{p+5}}/p^2
                  \quad\text{are}\quad -36,\ 36,\ 36 .
\]
For the first split the three full factorial blocks by Wilson; for the third divide also by \((2p-2)!/p\equiv-1\). Thus \(ekP(0)/p\equiv-36W^3g\bmod p\), in agreement with the left side after division by \(p\).

We now show the stronger facts that
\[
 [X^{2d}]P\in p\mathcal O,\qquad
 [X^d]P\bmod p^2\text{ depends only on }g
       \text{ among the coefficients of }G.                         \tag{7}
\]
The second statement includes the coefficient \( [Y^{M+3e}]G\), which might have been expected to survive the first trace. Both parts retain the Eisenstein coefficients and their ordinary first corrections.

Here are details of the required finite Honda differential calculation. With \(z'(Y)=h(Y)\) the invariant differential has integral coefficients, constant one, and further exponents divisible by \(M\). Differentiation of the formal logarithm identity yields
\[
 h(Y)=(1-pY^M)h(Y^{p^2}-pY).
\]
In degrees \(<3M\), the second factor is one modulo \(p^3\): a possible nonconstant term is a multiple of \(Y^{aM}(Y^M-p)^{aM}\) for \(a\ge1\), and the relevant binomial powers have index at most two. Consequently \(\mathcal D=h^{-1}\partial_Y\equiv(1+pY^M)\partial_Y\bmod p^2\) on this truncation. All the extra degrees required by the derivatives below, including the initial Laurent pole of \(x\), stay below \(3M\). For integral series,
\[
          \mathcal D^{p+5}/p\equiv
                \partial_Y^{p+5}/p-Y^{p k}\partial_Y^6
                       \pmod p                                     \tag{8}
\]
in the required range. In fact the first-order term in \(\mathcal D^p\) modulo \(p^2\), after division by \(p\), is
\(\sum_{j=0}^{p-1}\partial_Y^j (Y^M\partial_Y)\partial_Y^{p-1-j}\) modulo \(p\). In characteristic \(p\) this is the iterated commutator \({\rm ad}(\partial_Y)^{p-1}(Y^M\partial_Y)=(\partial_Y^{p-1}Y^M)\partial_Y=-Y^{pk}\partial_Y\). Multiplying by \(\mathcal D^5\) now reduces to \(\partial_Y^5\), which commutes with \(Y^{pk}\bmod p\). The divided ordinary derivative is integral termwise.

For \(0\le m\le2d\), (2) and ordinary differentiation modulo \(p\) imply
\[
           [X^m]E\equiv0\bmod p\quad
                    \text{unless }m=0,\ d,\ 2d-1.                  \tag{9}
\]
Indeed the Laurent input degree for \(\partial_Y^{p-3}\) is \((3m-1)k+p-3\equiv-2-3m\bmod p\). Its falling factorial of length \(p-3\) can survive only in residue degrees \(-3,-2,-1\). Hence \(3m\equiv1,0,-1\bmod p\). The indicated list follows from \(3d=p+1\). Composition by \(\gamma\) only multiplies the extracted coefficient by the corresponding Teichmüller power.

The ordinary derivative part of both coefficients \(T_{0,m},T_{1,m}\) reads the *same* degree \(n_m=3mk+3e\) of \(G\), with the respective multipliers
\((n_m)_{\underline6},(n_m)_{\underline{p+5}}/p\).
The second term in (8) contributes \(-T_{0,m-d}\bmod p\), interpreted as zero below index \(d\), since \(p k= (3d-1)k\). At \(m=0,1,d,2d\), the residues \(n_m\bmod p\) are respectively \(3,0,2,1\). The length-six falling factorial is zero modulo \(p\), and the length-\((p+5)\) one has at least two multiples of \(p\). The possible subtraction for \(m=d,2d\) is also zero. Thus both \(T\)'s vanish at these four indices modulo \(p\). By (9), the coefficient of \(X^{2d}\) in (5) can only use exactly these four \(T\) indices. This proves the first assertion of (7).

For \(0\le m<d\), one has \(T_{1,m}\equiv T_{0,m}\bmod p\). For \(m<d-1\) the ratio between the two ordinary falling factorial multipliers, after factoring the common length-six one, is \((ak)_{\underline{k}}/p\) with \(a=3m+3\), \(3\le a<p\). This is \(1\bmod p\): the interval omits the nonzero residue \(1-a\) and contains the single multiple \((a-1)p\). For \(m=d-1\), \(n_m=p^2+5\); both multipliers vanish modulo \(p\), since the longer interval contains \(p^2\) even after division. There is no contribution from the correction in (8) in this range.

It follows that in \([X^d]P\bmod p^2\) one may replace every \(E\) by its constant \(b\). For indices \(1\le m<d\) this follows by (9) and the linear coefficient \(6b(WT_1-b T_0)\equiv0\bmod p\) below \(d\); terms using two such factors have two powers of \(p\). The possible \(E_d\) occurs only linearly against the constant of that same expression, which is in \(p^2\) by \(T_1(0)/p\equiv T_0(0)/p\) and \(W\equiv b\). We obtain
\[
            [X^d]P\equiv b^2(3W T_{1,d}-2b T_{0,d})\pmod {p^2}.
\]
In characteristic zero \(\mathcal D= h(Y)^{-1}\partial_Y\) has coefficient degrees in \(M\mathbf Z_{\ge0}\). Thus \(T_{j,d}\) can involve only degrees \(M+3e\) and \(3e\) of \(G\); the multipliers on degree \(M+3e\) are exactly the two ordinary falling factorials, with no higher-order corrections. At \(n=M+3e=(p+1)(p+2)\) the length-six one has valuation one. The ratio of the length-\((p+5)\) one divided by \(p\) to it is
\((n-6)_{\underline k}/p\equiv2/3\bmod p\): here \(n-6=(p+4)k\), the omitted residue is \(-3\) and the single multiple of \(p\) is \((p+2)p\). Hence \(3W\cdot(2/3)-2b\equiv0\bmod p\) cancels this degree to precision \(p^2\). The only surviving input is \(g\), proving (7). This is a cancellation in the physical trace, independent of any hypothesis on the two Tate–Shafarevich groups. Inferring a new obstruction to their simultaneous largeness from one of the larger Hermite degrees prior to its inclusion in the full trace would miss this cancellation.
