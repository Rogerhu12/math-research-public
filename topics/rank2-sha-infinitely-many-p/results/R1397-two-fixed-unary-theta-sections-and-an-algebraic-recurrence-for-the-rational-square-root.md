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


---

## 补证：绝对中心值的相位与固定有理平方类

完整原稿见[相位恢复补证](../notes/2026-12-08-phase-recovery-for-the-absolute-primitive-central-values-on-the-fixed-cubic-curve.md)。本补证确定所有正整数 k 的 H_D(6k)=2r_k²（r_k 为非零有理数），以及正规化分子仅有一条有理 Galois 线；未证明无穷多个原研究素数上的首导数非零。以下保留全部证明。

# Phase recovery for the absolute primitive central values on the fixed cubic curve

Let \(D:y^2=x^3-648\). Use the primitive row \(H_D(n)\) in [the certified two-curve jets](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md), formula (3), and the [fixed unary theta sections](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md). For every integer \(k\ge1\),
\[
                H_D(6k)=2r_k^2,\qquad r_k\in\mathbf Q^\times .       \tag{1}
\]
The value \(r_1\) can be taken to be \(136080\). A single theta section, in one rational normalization and one fixed differential system, specifies a coherent choice of all \(r_k\). This is a statement about each absolute primitive value, including its valuations away from the study prime. It is stronger than a squareclass statement over an unspecified algebraic number field, or a quotient by a second central value. We give the phase determination, since taking square roots of algebraic Dirichlet values individually would not suffice.

## The first nonvanishing jet and its period

Write \(\delta=\sqrt{-3}\), \(K=\mathbf Q(\delta)\), \(\mathcal O=\mathcal O_K\), \(s^2=3\sqrt3\), and \(\phi_D\) for the original Hecke character. In this note \(u_n\) denotes the numerator row \(u_{1,n}=(\mathcal L^nP)(-1,0,0)\) of the linked unary construction. One can choose its full finite function \(a\) with spherical components \({\bf1}_{\mathbf Z_v}\) outside 2 and 3. The denominator of the support \(M\) and the period \(B\) of \(a\) may thus be taken to have no other prime factors. Write
\[
 F_a(X)=e^{-X^2/(8\pi)}\sum_{t\in M^{-1}\mathbf Z}
               a(t)e^{-\pi s^2t^2+stX}.
\]
The sum uses precisely the primitive dyadic row and the ramified triadic vector; the values \(a(t)\) can be chosen real.

The same two finite vectors and the same Yang normalization in the cited result work for \(6\mid n\). The original splitting character \(u=\phi_{D_0}/\sqrt N\) has sixth-root values on compact finite units. At 3 its value on the uniformizer satisfies \(u_3(\delta)^2=u_3(-3)=\epsilon_{K,3}(-3)\), so \(u_3^{12}=1\) there. At 2 its uniformizer value is \(-1\), and the dyadic primitive twist is unchanged in the odd power \(2n+1\). At good inert places the character is unramified with uniformizer value \(-1\). At split places the standard finite vector works for all unramified values. The infinity sign in the local dichotomy is unchanged for the even \(n\) in question. The archimedean norm and index are still \((4\pi)^{n/2}/\sqrt{n!}\) times the \(n\)-th Hermite function. Thus the same constant \(C_D>0\) gives
\[
 L_K(\phi_D^{2n+1},n+1)=C_D(4\pi)^n F_a^{(n)}(0)^2/n!
                       \quad (6\mid n).
\]
Here all finite Euler factors and the source normalization are as in the linked paper, and \(F_a^{(n)}(0)\) is real.

In fact \(F_a^{(n)}(0)=0\) for \(6\nmid n\). For a rational unit \(\gamma\in\mu_6\), the global theta functional is invariant under its rational Weil action. On the finite vector the compact torus acts by the same character as at \(n=0\). On the archimedean Hermite eigenvectors the ratio to the \(n=0\) eigencharacter is \(\gamma^n\) or \(\gamma^{-n}\), according to orientation. At zero the product of the *characters*, independent of the vanishing of the evaluated theta sum, is one since the character used in the lift is automorphic. Orthogonality under \(\mu_6\) gives the assertion. The original weight-two value is zero and the certified original \(H_D(6)=37035532800\) is nonzero. Thus \(F_a\) has exact order six at \(X=0\).

Take \(\Omega_D>0\) in \(\Lambda_D=\Omega_D\mathcal O\), for \(dx/(2y)\), as in the primitive row. For \(E:y^2=x^3+1\) choose \(\tau^6=-648\); scaling coordinates by \(\tau^2,\tau^3\) gives \(\Lambda_E=\tau\Omega_D\mathcal O\). In the notation of the unary construction write \(P_{\rm per}=2\pi sB,\ Q_{\rm per}=2\pi i M/s\). The ratio \(Q_{\rm per}/P_{\rm per}=M\delta/(9B)\) has denominators supported at 2 and 3. We may therefore take the scale of the cover to be
\[
       c=\frac{h_0P_{\rm per}}{\tau\Omega_D},
\]
where \(h_0\) is a positive integer supported at 2 and 3, chosen sufficiently divisible that \(c\Lambda_E\) is a sublattice with even line degree and trivial semicharacter, as in the unary construction. Indeed \(h_0\mathcal O\subset2(\mathbf Z+\mathbf Z M\delta/(9B))\) for such a choice. The index of the sublattice is supported at 2 and 3. The polynomial \(P\) over \(\overline{\mathbf Q}\) and the common sigma section \(S\) then give \(F_a(cz)=C S(z)^d P(x(z+z_0),y(z+z_0))\) and \(F_a^{(n)}(0)=C c^{-n}u_n\).

For \(6\mid n\) the primitive normalization is
\[
 H_D(n)=6n!(2\pi/\sqrt3)^n\, f_D\Omega_D^{-2n-1}
                    L_K(\phi_D^{2n+1},n+1),\qquad f_D=72 .
\]
Consequently the power per index in \(H_D(n)/u_n^2\) is \(8\pi^2/(\sqrt3\Omega_D^2 c^2)=2\tau^2/(9h_0^2 B^2)\). Its sixth power is the square of a nonzero *rational* number
\[
       b=-648\left(\frac{2}{9h_0^2B^2}\right)^3,\qquad
 \frac{H_D(6k)}{H_D(6)}
    =b^{2(k-1)}\left(\frac{u_{6k}}{u_6}\right)^2.                  \tag{2}
\]
The actual \(H_D(6k)\) are rational, and formula (2) of the cited two-curve result R1380 gives \(v_{13}H_D(12j)=2(1+v_{13}j)\) for \(j\ge1\) and \(v_{13}H_D(12j+6)=0\) for \(j\ge0\). These are the two required progressions and prove nonvanishing for every positive \(k\). Up to this point (2) only shows that the squares of the normalized algebraic coefficients are rational. Determining the coefficient field itself requires the following argument.

## Recovery of a finite vector from the squares of its Hermite coefficients

Let \(a,b'\) be real finite Schwartz functions whose spherical factors outside 2,3 are \({\bf1}_{\mathbf Z_v}\). They need not factor separately at 2 and 3. We evaluate them on \(\mathbf Q\subset\mathbf A_f\). Suppose the Hermite coefficients of both corresponding functions \(F\) vanish off \(6\mathbf Z\), and
\[
          F_a^{(n)}(0)^2=F_{b'}^{(n)}(0)^2\quad(n\ge0).
\]
We show \(b'=a\) or \(b'=-a\). All Fourier transforms here use one rational global additive character, with archimedean factor \(e^{2\pi i t}\), and the corresponding self-dual measures. For the finite Wigner transform use
\[
 W_a(x,z)=\int_{\mathbf A_f}a(x+y)\overline{a(x-y)}\,
                                 \psi_f(zy)\,dy .
\]
Changing the sign of the second argument in both transforms has no effect on this argument. The reality of \(a\) makes this transform unchanged under \(z\mapsto-z\). At any \(v\nmid6\) its factor is \({\bf1}_{\mathbf Z_v^2}(x,z)\), since 2 is a unit. It is Schwartz at 2 and 3. Use the identification \(\alpha=x+\delta z/18\in K\); then
\[
                       N\alpha=x^2+z^2/108 .
\]
Outside 2 and 3 the displayed coordinate lattice is exactly \(\mathcal O_v\).

First, \(W_a(\gamma\alpha)=W_a(\alpha)\) for \(\gamma\in\mu_6\). One can see the claim at the level of the *finite vectors*, without inferring local equivariance from equality of a single theta value. For the rational rotation \(\gamma\), apply the invariant global theta functional to every archimedean Hermite eigenvector. It shows that the generating function of the finite vector \(\omega_f(\gamma)a\) has coefficients multiplied by the inverses of the respective archimedean eigencharacters. On \(6\mathbf Z\) these are a single scalar of absolute value one; all other coefficients are zero. The map \(a\mapsto F_a\) is injective: after multiplying by \(e^{X^2/(8\pi)}\), imaginary \(X\) gives a convergent Fourier series separating every rational index \(t\), and the rationals are dense in \(\mathbf A_f\). Hence \(\omega_f(\gamma)a\) is that scalar times \(a\). The Wigner transform is unchanged by such a scalar. Its covariance under the linear symplectic action follows from the Schrödinger translation and modulation relations (or by applying these relations to the matrix coefficient of a Weyl operator). With the convention above the momentum corresponding to displacement \(x\) and frequency \(z\) is \(z/2\); a simultaneous reversal of its sign conjugates the rotation. In the rational CM basis the corresponding element is \(\delta x+(-1/3)z/2=\delta\alpha\), giving exactly the indicated \(\mu_6\) action. Since \(\mu_6\) is stable under conjugation the orientation does not affect the invariance. The same argument applies to \(W_{b'}\).

For \(-1<r<1\) combine the squares of the Hermite coefficients with \((4\pi r)^n/n!\). The Mehler sum for the normalization \(H_{n+1}(t)=tH_n(t)-nH_{n-1}(t)/(4\pi)\) gives, up to \((1-r^2)^{-1/2}\), the sum over \(l,m\in\mathbf Q\) of
\[
 a(l)a(m)\exp\big[-2\pi s^2(Tx^2+T^{-1}y^2)\big],
 \qquad x=(l+m)/2,\quad y=(l-m)/2,\quad T=(1-r)/(1+r).
\]
The individual summands with absolute values of the Hermite products are controlled on \(|r|<1\) by Cauchy–Schwarz and the diagonal positive Mehler kernel. The finite rational lattices and Gaussian decay therefore justify the summations. Apply Poisson summation in the rational variable \(y\). The transform at infinity of the Gaussian is \(\sqrt{T/(2s^2)}\exp[-\pi T z^2/(2s^2)]\). The result, after a nonzero factor independent of the finite vector, is
\[
                 \sum_{\alpha\in K} W_a(\alpha)
                                 e^{-2\pi s^2 T\,N\alpha}.          \tag{3}
\]
This argument is equivalently a finite Fourier transform in each period of \(y\) and the ordinary Gaussian Poisson formula. In particular equality of the componentwise squares implies equality in (3) for every \(T>0\). After a common integer dilation supported at 2,3, both supports lie in \(\mathcal O\). By uniqueness of power series in \(e^{-cT}\), their sums over every integral norm shell agree.

In this setting the norm-shell sums recover the entire finite Wigner transforms, including the old nonunit strata. Lay out the argument for their difference \(W\), incorporating the common dilation. At the old places \(W\) is locally constant on \(K_2\times K_3\), and at other places it has the factor \({\bf1}_{\mathcal O_v}\). It is invariant under multiplication by all six global units and under conjugation. Fix any old pair \((x_2,x_3)\) of local integers of respective valuations \(A,B_3\), both finite. The rational prime 2 is inert and the prime 3 is ramified. Multiplying by \(2^{-A}\delta^{-B_3}\) gives two local units (the factor from the other old prime is a unit). In the following argument the periods of local constancy can be arbitrarily fine. Choose a residue class of generators modulo a \(2,3\)-primary modulus which approaches these two units as closely as needed, simultaneously by the Chinese remainder theorem. By the ray class theorem (or Chebotarev), this class contains a prime ideal of residue degree one, lying over a rational split prime \(\ell\nmid6\). More explicitly apply the theorem to the ray class of an integral lift of those two units, discard the zero-density degree-two primes, and use \(h_K=1\) to choose a generator \(v\) with the prescribed residues up to a common global unit. The integer \(2^A\delta^{B_3}v\) now approaches the original two coordinates for \(W\). Every integral element of norm \(2^{2A}3^{B_3}\ell\) belongs to its orbit under conjugation and multiplication by \(\mu_6\): the two old prime ideals are unique, and at \(\ell\) exactly one of the two conjugate prime ideals occurs. Every element of the shell therefore has the same value of \(W\). Its sum being zero, that value is zero. Old pairs with a zero local coordinate follow by local constancy. Values outside the support vanish by construction. This proves \(W_a=W_{b'}\) on the full finite phase space. It uses both nonsplitting statements; at an old split prime a fixed norm could have several inequivalent distributions between its two valuations.

Inverse Fourier transformation in \(z\), then the invertible linear change \((x,y)\mapsto(x+y,x-y)\) on \(\mathbf A_f^2\), recovers
\(a(l)\overline{a(m)}=b'(l)\overline{b'(m)}\) everywhere. Choosing one nonzero value proves the asserted common sign. The argument has not transported a \(p\)-adic valuation across distinct coefficient places.

## The rational line and the fixed squareclass

Let \(\sigma\in G_{\mathbf Q}\). Replace \(P\) by its coefficient conjugate \(P^\sigma\), keeping the complex sigma function, variable, fixed rational differential system and the point \((-1,0)\). Thus the new derivatives in the invariant \(z\) coordinate are exactly \(\sigma(u_n)\). At degree six normalize the new section by a scalar so that its \(X\)-derivative equals \(F_a^{(6)}(0)\); the scale exists by the nonzero certified value. By (2), by the rationality of \(b\), and by the vanishing off \(6\mathbf Z\) (including degree zero on this row), the new section in \(X\) has real derivatives and their squares are equal to \(F_a^{(n)}(0)^2\) at every degree. The two sections transform under the same reduced elliptic multiplier on \(c\Lambda_E\): the replacement of \(P\) only changes the elliptic numerator.

For completeness the normalized conjugate is itself \(F_{b'}(X)\) with real finite \(b'\) and spherical components outside 2,3. Choose a rectangular sublattice of \(c\Lambda_E\) with periods \(P',Q'\) given by positive \(2,3\)-smooth multiples of \(P_{\rm per},Q_{\rm per}\). This is possible from the support of the preceding lattice index. Write \(P'=2\pi s B'\), \(Q'=2\pi i M'/s\), \(B',M'\) positive \(2,3\)-smooth integers. The semicharacter on this sublattice is trivial. Multiplying a section by \(e^{X^2/(8\pi)}\) makes it \(Q'\)-periodic. Its Fourier coefficients, indexed by \(t\in (M')^{-1}\mathbf Z\), have the form \(b'(t)e^{-\pi s^2 t^2}\); translating by \(P'\) forces \(b'\) to be periodic with period \(B'\), precisely as in the shift-and-clock construction. The reality of the derivatives implies \(F(\bar X)=\overline{F(X)}\); uniqueness of the Fourier expansion then gives real \(b'\). Extend the finite table to \(\mathbf A_f\) via the old residue function and the spherical factors elsewhere. The result just proved applies and gives \(b'=a\) or \(b'=-a\). The already equal nonzero sixth derivatives fix the positive sign. It follows that every \(\sigma\) fixes every \(u_{6k}/u_6\).

In fact \(P/u_6\), as a function on \(E\), is defined over \(\mathbf Q\): equality of the entire conjugate sections, divided by their degree-six normalizations, implies equality of the rational functions after cancelling \(S^d\). Thus the Galois orbit of this normalized global numerator spans one rational line. Its underlying section has zero mass, so passage to the Galois span supplies no rank-zero mass. Evaluating (2) and using \(37035532800=2\cdot136080^2\) proves (1), with the rational choice
\[
                 r_k=136080\,b^{k-1}\,u_{6k}/u_6.
\]
Away from finitely many denominator primes this choice is integral, since the coefficient derivation, the base point, and the normalized polynomial are defined over fixed localizations of \(\mathbf Z\). In particular for **every** rational prime \(q\),
\(v_q H_D(6k)\equiv v_q(2)\pmod2\), including primes at which a chosen presentation of the polynomial or of \(b\) has a denominator. The identity determines the parity, not the size of \(v_p(r_{(p-\epsilon_K(p))/6})\) at infinitely many study primes.
