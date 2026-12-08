# R1397 — 原有理平方根的两个固定 unary theta 截面与同一代数微分递推

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)。以下保留全部证明正文。

# Two fixed unary theta sections and a rational choice of the square root in every weight

Put \(K=\mathbf Q(\sqrt{-3})\), \(T=\ker(N_{K/\mathbf Q})\), \(D_0:y^2=x^3+81\), \(D:y^2=x^3-648\). Write \(u=\phi_{D_0}N^{-1/2}\) for the unitary character in the orientation in which its infinity component is \(|z|/z\), and \(q=\chi_{-8}\circ N\). Then \(\phi_DN^{-1/2}=uq\). Fix \(\delta=\sqrt{-3}\) with positive imaginary part. Use the [rational square root on the discriminant-fifteen curve](../notes/2026-12-08-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md). In its notation a rational number \(b_n\) is defined for each \(12\mid n\), \(n\ge0\), for which the reference high central value is nonzero. Its square is a fixed positive constant times
\[
 \frac{L(1/2,(uq)^{2n+1})}{L(1/2,u^{2n+1})}.
\]
These are finite-part unitary \(L\)-values, equivalently the two primitive arithmetic central values in the cited identity. In particular \(b_0=0\). At the normalization weight below it suffices to use any fixed positive multiple \(n_*\) of twelve at which both central values are nonzero. Such weights exist by the auxiliary-prime interpolation in the cited work. No comparison between unrelated orders of vanishing is used.

We construct polynomials \(P_1,P_0\) over one number field and an even integer \(d>0\). Put
\[
 \mathcal L=2y\partial_x+3x^2\partial_y-x\partial_Z+dZ,\qquad
 u_{i,n}=(\mathcal L^nP_i)(-1,0,0),\quad y^2=x^3+1.                \tag{1}
\]
Then, at all the weights indicated above,
\[
 b_n^2=
 \left(b_{n_*}
 \frac{u_{1,n}\,u_{0,n_*}}{u_{0,n}\,u_{1,n_*}}\right)^2.          \tag{2}
\]
The number in parentheses itself belongs to \(\mathbf Q\). Formula (2) gives a fixed choice of signs and preserves the exact valuations of the original \(b_n\); it does not assert equality of the two sign conventions separately in every weight. The polynomials, the base point, the differential operator and the calibration in (2) are independent of the study prime and of \(n\). This is a polynomial differential system of fixed size; its iterates do not lie, by this argument, in a fixed-dimensional vector space over the constants.

## The same Hermitian line and both finite vectors

Use [Tonghai Yang, J. reine angew. Math. 485 (1997), Theorems 1.11, 2.6, 2.15, formulas (2.12)–(2.19), Corollaries 2.4 and 2.14](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). These results apply to a quadratic CM extension with the two one-dimensional unitary groups. At every place the splitting character is \(u\), whose restriction to the rational ideles is \(\epsilon_K\). Define \(\vartheta\) on \(T(\mathbf A)\) by
\[
 \vartheta(z/\bar z)=\chi_{-8}(Nz).
\]
This is well-defined by local Hilbert 90 and quadratic triviality on the squares of rational ideles, and is trivial on \(T(\mathbf Q)\) by the same representation with \(z\in K^\times\). The two lifting characters are
\(\eta_{0,n}=(u|_T)^n\) and \(\eta_{1,n}=\vartheta\eta_{0,n}\).
Writing \(\widetilde\eta(z)=\eta(z/\bar z)\) gives \(u\widetilde\eta_{i,n}=u^{2n+1}q^i\). At the finite nonsplit places the first character \(\eta_{0,n}\) is trivial for \(12\mid n\). Indeed the norm-one subgroup there consists of units, and the original CM finite unit character takes sixth roots of unity. At split places its restriction to the compact norm-one units is trivial. It need not be trivial on a split uniformizer. The local component of \(\vartheta\) is trivial at \(3\), where \(\chi_{-8}(3)=1\); it is trivial on all finite compact norm-one units away from 2. At infinity it is trivial, since \(N\mathbf C^\times\) is positive. At 2 it gives a genuine second toric character.

Yang's local dichotomy selects \(\alpha\) by
\(\epsilon_v(\alpha)=\epsilon(1/2,\lambda_v,\psi_{K_v}/2)\lambda_v(\delta)\), where \(\lambda=u\widetilde\eta_{i,n}\) and the rational additive character has the usual self-dual conductor at each finite place. In both rows one can use **\(\alpha=1\)**. Here is an explicit check at two. The restriction of \(u_2\) to residue units in \(\mathbf F_4^\times\) is a nontrivial cubic, \(u_2(2)=-1\), and \(u_2(\delta)=1\) since \(\delta\equiv1\bmod2\). These are the conductor-one untwisted dyadic data of \(D_0\). The tame cubic Gauss sum for the trace character on \(\mathbf F_4\) is \(1-\omega-\omega^2=2\), so the local root number \(w(u_2,\psi_{K_2})\) is \(-1\). The norm lift \(\theta=\chi_{-8,2}\circ N\) has conductor exponent three: on \(1+4v\) it equals \((-1)^{\operatorname{Tr}(\bar v)}\), and it is trivial on \(1+8\mathcal O\). Inductivity of the epsilon factor gives
\[
 w(\theta,\psi_{K_2})
  =w(\chi_{-8,2},\psi_2)\,w(\chi_{-8,2}\epsilon_{K,2},\psi_2)
  =\chi_{-8,2}(-1)\epsilon_{K,2}(2)^3=1 .
\]
The lambda constant for the unramified extension and the conductor-zero \(\psi_2\) is one. In the conductor-three Gauss sum, summing the last unit coset \(a(1+4v)\) first introduces the additive factor \((-1)^{\operatorname{Tr}((1+\bar a)\bar v)}\). Hence only \(\bar a=1\) contributes. The tame cubic in \(u_2\) is one on every such term. Its unramified contribution \(u_2(2)^3=-1\) gives \(w(u_2\theta,\psi_{K_2})=-1\). Also \(\theta(\delta)=\chi_{-8,2}(3)=1\). Changing the additive character to \(\psi_{K_2}/2\) multiplies both local root numbers by \(-1\). This proves the two positive dichotomy signs at 2, including the full ramified character in the second line.

At every other good nonsplit finite place the unramified data and the unit \(\delta\) give sign \(+1\). At a split place there is no choice of Hermitian line. At infinity \(m=n\ge0\) gives \(\operatorname{Im}(\delta\alpha)>0\). This is the real local formula (0.8) in [Rodriguez Villegas–Yang, Duke Math. J. 98 (1999), §0](https://people.math.wisc.edu/~tonghaiyang/center.pdf). Only its real oscillator computation, also given in (0.10)–(0.16), is used here; its global explicit conductor hypotheses would exclude our dyadic data. Both global root numbers are \(+1\) on this progression: the finite bad characters are fixed, the good unramified epsilon factors are fixed, and the infinity root number for exponent \(2n+1\) is constant for even \(n\). At zero both signs are \(+1\) for these two curves. The product of the dichotomy signs is the global root number. Thus the remaining sign at the ramified prime 3 is \(+1\) too. This checks the chosen rational representative \(\alpha=1\) at all places.

Take the same polarization \(X=\mathbf Q\delta\) and the same splitting for both lifts. At each finite nonsplit place take Yang's unit vector in the \(\overline\eta_{i,n,v}\) eigenspace. At every good place the standard vector is \({\bf1}_{\mathbf Z_v}\). In particular at split good places Yang's changes of polarization send this vector to itself, independently of the value of the unramified character at a uniformizer (Corollary 2.14). Hence the complete finite Schwartz functions \(\varphi_i\) are fixed; they agree outside 2 after a common normalization. The primitive finite \(L\) factors remain as in Yang's formula. The correction \(c(0)\) in Theorem 1.11 is the same for both rows: the sole ramified inert place is 2 in each, there are no ramified split places, and its inert correction depends on the residue cardinality. Alternatively one may retain its two explicit positive constants, which cancel after calibration at \(n_*\).

The fixed vectors may be chosen real with algebraic values. For a nonsplit finite place the symplectic matrix for multiplication by a norm-one element in the indicated \((\delta,1/(\delta^2\alpha))\) basis has two equal diagonal entries. Apart from the two elements \(\pm1\), the Schrödinger kernel of its Weil operator is a nonzero constant times the additive character of a quadratic form in its two arguments having equal diagonal coefficients. The kernel is symmetric in the two arguments. For \(\pm1\) the operators are scalar multiples of identity or parity and are likewise symmetric. Consequently complex conjugation conjugates the unitary Weil operator to its adjoint, its inverse. Each of its simultaneous character lines is stable under complex conjugation, including the \(\vartheta_2\) line. At finite level the operator on a Schwartz vector with algebraic values has algebraic values: Fourier transformation is a finite sum with additive roots of unity, a rational Haar volume and algebraic Weil factors. The local splitting uses finite-order values of \(u\) modulo the rational norm powers on this compact group. Average over the compact torus with the prescribed algebraic character. Smoothness reduces every such average to a finite sum. The nonzero line contains an algebraic vector since the locally constant indicator functions span the Schwartz space and projection onto the line is nonzero. Real or imaginary part gives a real algebraic vector, and its positive norm has algebraic square. This also specifies a terminating finite choice: enumerate the characteristic functions of the cosets between \(v^{-a}\mathbf Z_v\) and \(v^{a}\mathbf Z_v\) in increasing \(a\) and project until the first nonzero vector is reached. The same fixed local choices are used at every weight. One need not identify the 2-vector with a characteristic function for a split old prime.

## The actual Jacobi coefficients

The norm-one torus has just one finite ideal class modulo all compact norm-one units. Indeed an anti-ideal has an ideal generator since \(h_K=1\). Its rational absolute norm is one, so any generator has complex norm one and lies in \(T(\mathbf Q)\). Thus the global norm-one quotient is represented by \(T(\mathbf R)\) and the compact finite norm-one units, up to diagonal roots of unity. In the theta integral (2.14), the chosen Schwartz function is an eigenfunction of each of these compact groups with character \(\overline\eta_{i,n}\). The two characters cancel before the integral is taken. The factors from Haar volume and from the finite diagonal kernel are common and independent of \(n\). Evaluation of the theta lift at the identity is the resulting fixed volume times its lattice sum over \(\mathbf Q\). By Yang (2.15), the squared norm of the lift is a fixed volume times the squared modulus of that evaluation.

Put \(s=\sqrt{3\sqrt3}\), the positive scale \(\sqrt{|\delta|^3\alpha}\) for both rows. Use the real Hermite functions
\[
 \phi^n(x)=H_n(x)e^{-\pi x^2},\quad
 H_0=1,\ H_1=x,\quad H_{n+1}=xH_n-\frac{n}{4\pi}H_{n-1}.
\]
The real eigenvector has index exactly \(n\), and in the common unit norm convention it is a fixed constant times \((4\pi)^{n/2}\phi^n(sx)/\sqrt{n!}\). This is the local real calculation (0.8)–(0.16) just cited. Write \(a_i(t)=\varphi_i(t)\) at the finite rational adele. There are fixed positive integers \(M,B\) such that both functions vanish outside \(M^{-1}\mathbf Z\) on \(\mathbf Q\) and are periodic there modulo \(B\mathbf Z\). Define the entire functions
\[
 F_i(X)=e^{-X^2/(8\pi)}
  \sum_{t\in M^{-1}\mathbf Z} a_i(t)
                  \exp(-\pi s^2 t^2+st X).                          \tag{3}
\]
The Hermite generating function shows that \(F_i^{(n)}(0)=\sum_t a_i(t)\phi^n(st)\). Its value is real. Equations (2.12)–(2.19) of Yang and Theorem 2.15 now identify the original high central values with fixed positive constants times
\((4\pi)^n\,F_i^{(n)}(0)^2/n!\). In particular (2) follows in analytic form by taking the ratio at \(n\) and at \(n_*\). No Hecke eigenvalue projector or new period is chosen in each weight. The sequence uses a ratio of **two coefficients in equal degree** in (3).

## The two fixed polynomials

Let \(P=2\pi sB,\ Q=2\pi iM/s,\ h=MB\) and \(\Lambda=\mathbf ZP+\mathbf ZQ\). Formula (3) gives on each generator \(\lambda=P,Q\) the same multiplier
\[
 F_i(X+\lambda)
 =\exp\!\left(\frac{\bar\lambda X+|\lambda|^2/2}{4\pi}\right)F_i(X).
                                                                    \tag{4}
\]
For \(P\) this is a shift of the summation index by \(B\), and for \(Q\) it uses \(Mt\in\mathbf Z\). The area is \(4\pi^2h\). Both sections therefore lie in the same degree-\(h\) symmetric theta line of the elliptic curve \(\mathbf C/\Lambda\). The ratio of its periods is \(iM/(3\sqrt3 B)\in K\), so this is a CM elliptic curve isogenous to the equianharmonic curve.

Here is the simultaneous field of definition, to justify (1) for the two different old vectors. For the \(h\) residue classes \(j/M+B\mathbf Z\), let \(F^{[j]}\) be (3) with that one coefficient function. The reduced translations by \(P/h,Q/h\), including the factor in (4) inverted, cyclically permute these sections and act on them by the diagonal characters \(\exp(2\pi i j/h)\), respectively. This follows by the same two shifts; these are the usual shift and clock matrices. The \(h\) sections are linearly independent by their distinct periodic Fourier supports, hence a basis by Riemann–Roch. Since \(\Lambda\) is CM this elliptic curve has an algebraic model over \(\overline{\mathbf Q}\). Its symmetric degree-\(h\) line is algebraic: in \({\rm Pic}^h\) its translate by the class of \(-h[0]\) is of order dividing two. The two torsion translations have algebraic lifts to the theta group, since each acts trivially on the isomorphism class of the line. Rescale the lifts algebraically so their \(h\)-th powers are identity. After any identification with the analytic line their possible ratios to the reduced translations are \(h\)-th roots of unity. Both reduced translations are thus algebraic operators in the same coherent model. Cut out the eigenline for eigenvalue 1 of the clock and apply the shift successively. It follows that the entire displayed basis differs from an algebraic basis by one common scalar. Since the \(a_i(j/M)\) are algebraic, both \(F_i\) become algebraic sections after division by that one scalar.

Let \(E:y^2=x^3+1\), with invariant differential \(dz=dx/(2y)\) and lattice \(\Lambda_E=\Omega\mathcal O_K\). Choose a complex scale \(c\) with \(c\Lambda_E\subset\Lambda\), which exists by isogeny. One may multiply \(c\) by a positive even integer until the pulled-back degree \(d=h[\Lambda:c\Lambda_E]\) is even and the semicharacter on \(c\Lambda_E\) in (4) is trivial. Indeed the only extra signs in composing the two displayed generators are powers of \((-1)^h\), so passing to twice the lattice suffices. In algebraic models this complex isogeny is defined over \(\overline{\mathbf Q}\) (one can take the quotient by its finite torsion kernel and an isomorphism of the two CM elliptic curves). Put \(A=\operatorname{area}(\Lambda_E)/\pi\). Then \(|c|^2/(4\pi)=d/A\). Let \(\sigma_E,\zeta_E\) be the Weierstrass functions in the indicated invariant coordinate. The quasi-periods of \(\zeta_E\) are exactly \(\bar\lambda/A\), since the order-three automorphism eliminates the holomorphic part and the Legendre relation fixes the remaining coefficient.

Take \(Q_0=(-1,0)\) and a lift \(z_0\) with \(2z_0\in\Lambda_E\). The function
\[
 S(z)=\frac{\sigma_E(z+z_0)}{\sigma_E(z_0)}
         \exp(-\bar z_0z/A)
\]
has \(S(0)=1\). Its multiplier to the power \(d\) is the same as that of \(F_i(cz)\) on \(\Lambda_E\). Indeed the sigma signs are killed by even \(d\); the extra factor \(\exp((z_0\bar\lambda-\bar z_0\lambda)/A)\) is a sign as \(2z_0\in\Lambda_E\). Hence \(F_i(cz)/S(z)^d\) is an elliptic function with only possible pole at \(-Q_0\) and order at most \(d\). Translation by \(Q_0\) expresses it as a polynomial in \(x(z+z_0),y(z+z_0)\) of weighted degree at most \(d\) (weights 2 and 3). To justify a *common* algebraic normalization, \(S^d\) is the section with divisor \(d[-Q_0]\) in the pulled-back line. The line and that divisor are algebraic, and the section with that divisor is unique up to scalar. Divide by an algebraic generator of this one-dimensional space after applying the common normalization of the two \(F_i\). This gives simultaneous polynomials \(P_i\) over one fixed number field and a single complex nonzero factor \(C\), so that \(F_i(cz)=C S(z)^d P_i(x(z+z_0),y(z+z_0))\) for \(i=0,1\).

Writing \(Z=S'/S\) gives \(Z'=-x(z+z_0)\); moreover \(Z(0)=0\), since the oddness and quasi-periods of \(\zeta_E\) give \(\zeta_E(z_0)=\bar z_0/A\). The usual differential identities \(x'=2y,\ y'=3x^2\) now give
\[
 F_i^{(n)}(0)= Cc^{-n}(\mathcal L^nP_i)(-1,0,0).
\]
Both constants cancel in the same-degree ratio. This proves (2). Since \(b_n\in\mathbf Q\) in the original fixed normalization, each choice of the square root on the right of (2) is rational as well. Neither the source sequence nor its denominators are obtained by taking Taylor coefficients of the elliptic rational function \(P_1/P_0\).

## Heights and the first restricted iterate

Multiply both \(P_i\) by the same algebraic integer denominator. Formula (1) then shows all \(u_{i,n}\) are algebraic integers in one fixed field, since the vector field, the multiplication term and the initial point are integral. At each complex embedding the conjugate polynomial still has weighted degree at most \(d\). Consequently \(S(z)^dP_i^\nu(x(z+z_0),y(z+z_0))\) is an **entire** theta section. A compact fundamental parallelogram and its multipliers give the bound \(C_1\exp(C_2|z|^2+C_3|z|)\) with fixed constants for all embeddings. Cauchy's inequality for its \(n\)-th derivative, on a circle of radius proportional to \(\sqrt{n+1}\), gives
\[
 \max_{\nu,i}|\nu(u_{i,n})|\ \le C_4^{n+1}\sqrt{n!}.
\]
The projective height of their ratio therefore gives \(h(b_n)\le\tfrac12\log(n!)+O(n+1)\), including the fixed calibration at \(n_*\). This bound controls the full numerator and denominator of the actual rational square root. At a single index the forced divisors from primes \(p\) satisfying \(2(p-\epsilon_K(p))\mid n\) do not beat this upper bound.

For each sufficiently large good prime reduce (1) in the residue field. Let \(\partial=2y\partial_x+3x^2\partial_y\) and write \(\partial^p=H\partial\) on the elliptic function field, where \(H\) is the Hasse scalar in this frame. The expression \(c_p=Hx-\partial^{p-1}x\) is constant. To see this, \(\partial c_p=0\), so it is a \(p\)-th power over a perfect residue field. Its only possible pole is the origin and the pole order is at most \(p+1\). A nonconstant \(p\)-th root would have a single pole of order at most one on the elliptic curve, which is impossible. On the polynomial ring with \(Z\) let \(\mathscr D=\partial-x\partial_Z\), so \(\mathscr D^p=H\mathscr D+c_p\partial_Z\). The scalar-plus-derivation restricted power gives
\[
 \mathcal L^p=H\mathcal L+c_p\partial_Z
               + d\,(Z^p-HZ-\partial^{p-2}x).
\]
At \((-1,0,0)\) the final multiplication term vanishes: \(\partial^{p-2}x\) is odd and regular at the nonzero two-torsion point. Also \([\partial_Z,\mathcal L]=d\) and \(P_i\) is independent of \(Z\). Thus the two complete rows satisfy the same first restricted identity
\[
 u_{i,n+p}\equiv H u_{i,n+1}+c_p\,d\,n u_{i,n-1}\pmod p
 \qquad(n\ge0),                                                     \tag{5}
\]
where the second summand is zero at \(n=0\). The congruence includes their distinct finite dyadic vectors in the initial data. It supplies no upper bound for the divided original coefficients at infinitely many different primes. In particular the fixed nonlinear differential system in (1) does not by itself yield a solution to the usual Shafarevich–Tate question.


The two scalars in (5) admit simultaneous elementary formulas. For the invariant differential \(\omega=dx/(2y)\) and the Cartier operator \({\cal C}\) one has
\[
 ({\cal C}(f\omega)/\omega)^p=Hf-\partial^{p-1}f .
\]
For example this follows by multiplying through by the invariant frame in a separating coordinate and using the usual extraction of the \(p-1\) residue class for Cartier on one-forms. For \(f=1,x\), the form is \(f(x)(x^3+1)^{(p-1)/2}dx/(2y^p)\). The numerator has degree below \(2p-1\), so only the coefficient of \(x^{p-1}\) contributes. Consequently
\[
 (H,c_p)=
 \begin{cases}
 (\binom{(p-1)/2}{(p-1)/3},0),&p\equiv1\pmod6,\\
 (0,\binom{(p-1)/2}{(p-2)/3}),&p\equiv5\pmod6 .
 \end{cases}
\]
Each displayed nonzero binomial coefficient is a unit. In particular the entire common inert leading sequence is
\[
 u_{i,k(p+1)}\equiv k!(c_p d)^k u_{i,0}\pmod p,\qquad 0\le k<p .
\]
Indeed the index \(n\) in (5) is \((k-1)p+k\), hence has residue \(k\), and the term on the right uses \((k-1)(p+1)\). The numerator has \(u_{1,0}=0\) because its original weight-two central value vanishes. The first divided coefficient on that row still requires information beyond this restricted-power calculation.
