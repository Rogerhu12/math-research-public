# One Gaussian \(U\)-shell for the joint first residue and one complete supersingular isogeny sphere for both digits

This continues [the joint physical Gaussian bracket, (5)–(8)](2026-12-08-the-two-physical-hermite-columns-in-a-gaussian-harmonic-theta-form-and-its-integral-cubic-weight-difference.md). Use its actual two degree-360 old rows on \(E:y^2=x^3+1\), the same projected finite input, and a sufficiently large \(p\equiv5\bmod12\). Set \(e=p+1,\ A=E_{p-1},\ c=15,\ \alpha=c^{(p-1)/2}\). The study place is split in the Gaussian plane \(\mathbf Q(i)\) and supersingular on the marked elliptic curve \(E\). For \(0\le j\le3\), let \(H_j\) be the old Gaussian harmonic form of exponent \(N_j=6+j(p-1)\) and weight \(w_j=N_j+1\) in that construction. Define
\[
 F_t=\frac1{p^t}\sum_{j=0}^t(-1)^{t-j}\binom tj A^{t-j}\alpha^{-j}H_j
 \quad(0\le t\le3),\qquad w=w_3=3e+1.
                                                                    \tag{1}
\]
Each is integral and holomorphic of weight \(w_t\) on the prime-to-\(p\) fine level. The original divided form is \(\mathcal K=\alpha^3 F_3\). Its value at the specified CM point, in the Néron frame, is a unit times \(\Delta(e)/p^3\). In particular a value of \(F_3\) nonzero modulo \(p^2\) certifies the usual-primary finiteness conclusion for at least one of the two original curves at this \(p\).

We use the usual \(q\)-coefficient convention \(U(\sum a_nq^n)=\sum a_{pn}q^n,\ V(\sum a_nq^n)=\sum a_nq^{pn}\). One may first replace \(\tau\) by \(M^2\tau\) for a common prime-to-\(p\) multiple of the frequency denominators and take a \(\Gamma_1\) level supporting the resulting integral \(q\)-parameters. Every modular form in the construction is pulled back, including \(A\); the old CM evaluation is now at \(\omega/M^2\) with the transported differential and marking. The degeneration of degree prime to \(p\) preserves the true evaluation and commutes with the \(p\)-isogenies below. Equivalently use the \(q^{1/M'}\) expansions on the common tame full level with compatible cusp and its Hecke action. In the pullback convention the variable \(q\) in \(A,E_{p+1}\) below is replaced throughout by \(q^{M^2}\), and the operator \(\theta\) inside a pullback means the operator before that substitution. All levels and the unramified coefficient rings may depend on \(p\).

## The inverse Gaussian translate of the actual wave

Choose the embedding \(\mathbf Q(i)\hookrightarrow\mathbf Q_p\) used for the harmonic expansion. The Gaussian integers are principal. Let \(\varpi\in\mathbf Z[i]\) have norm \(p\) and map to a unit in this embedding, so that \(\bar\varpi\) has positive valuation. Combine the two complete orientations into one finite tame wave \(\phi(z)\) by the identity
\[
 \frac12\sum_{v,t} b_A(v)b_*(t)\big((t+iv)^N+(t-iv)^N\big)q^{c(t^2+v^2)}
       =\sum_{z\in\mathbf Q(i)}\phi^{(p)}(z)
                     {\bf1}_{\mathcal O_{L,p}}(z)\,z^Nq^{cN_{L/\mathbf Q}(z)},
          \qquad L=\mathbf Q(i).
                                                                    \tag{2}
\]
The tame factor is the half-sum of the wave in \(t,v\) and its conjugated argument in the Gaussian plane. Both coefficients, their phases and their supports are carried along; this change of variable does not conjugate their external algebraic scalars. A possible common unramified Weil unit at \(p\) is absorbed in the tame scalars of the full sum. Thus \(H_j\) has \emph{also} the scalar \(c^{N_j/2}\) times the right side of (2). In particular it is \(c^3\alpha^j\) times that sum.

Define one inverse tame wave, the same for all four exponents,
\[
             \psi^{(p)}(z)=\varpi^{-N_3}\phi^{(p)}(\varpi^{-1}z).
\]
Here the argument is changed only away from \(p\); at \(p\) the factor remains the entire integral spherical lattice. This is again an integral tame binary Schwartz function. Enlarge the common tame level if needed. Denote by \(H'_j\) the harmonic form defined by (2) with \(\psi\), retaining the factor \(c^{N_j/2}\). Define \(F'_t\) by (1) using \(H'_j\). Each \(F'_t\) is integral by the same coefficient proof: at units the difference \(z^{p-1}-A(q)\) contains a factor \(p\), and at a nonunit the factor \(z^6\) contains \(p^6\). Its weight is still \(w_t\). Only \(H'_3\) is being inverted under \(U\) with its own weight normalization. If one instead normalizes each \(H'_j\) by \(\varpi^{-N_j}\), it must be multiplied by \(\varpi^{-(3-j)(p-1)}\) to recover the wave here.

At the top weight we have
\[
                           U H'_3\equiv H_3\pmod {p^{N_3}}.           \tag{3}
\]
In a term whose norm is divisible by \(p\) but whose evaluation \(z\) is a unit, write \(z=\varpi z'\). This is a bijection onto the unit-oriented lattice summands at norm divided by \(p\), and \(\varpi^{N_3}\) cancels the scalar in \(\psi\). The nonunit terms on either side are divisible by \(p^{N_3}\) even when both Gaussian primes divide the original norm. The tame wave, being a rational lattice test invertible at \(p\), has not imposed an extra restriction. The standard tame Hecke operator of weight \(w\) has the additional \(p^{w-1}V\langle p\rangle H'_3\) term on \(q\)-expansions, which is integral times \(p^{N_3}\). Thus (3) holds with \(T_{p,w}\), as a congruence of integral modular forms of the same weight by the expansion principle. This identifies the diamond and its size before CM evaluation. It does not claim an isomorphism of ordinary directions between the original Eisenstein and the auxiliary Gaussian CM fields.

## The second digit in characteristic zero

Let \(x\) denote the marked characteristic-zero CM lift with its chosen integral invariant differential \(\nu\). For every order-\(p\) cyclic subgroup \(D\subset E_x[p]\) let \(\varphi_D:E_x\to E_D=E_x/D\), transport the entire old marking, and choose an integral generating differential \(\nu_D\) on the good quotient. Write \(\varphi_D^*\nu_D=\lambda_D\nu\). Fine-level pullbacks use their corresponding prime-to-\(p\) isogenous curve as above. Then
\[
\boxed{\quad
 F_3(x,\nu)\ \equiv\
 \frac{1}{p^4}\sum_{|D|=p}\lambda_D^{\,3e+1}
 \left(A(E_D,\nu_D)^3 H'_0(E_D,\nu_D)
           +3p\, A(E_D,\nu_D)^2 F'_1(E_D,\nu_D)\right)
                       \pmod{p^2}. \quad}                            \tag{4}
\]
The two displayed sums are separately invariant under the choice of each \(\nu_D\). The complete sum lies in the local unramified ring. In particular divisions in (4) are after the full trace; individual first summands need not be integral.

Here are the valuation and normalization details. The integral CM formal group at \(x\) is unramified of height two with \([p](t)\) reducing to order \(p^2\). Its \(p^2-1\) nonzero \(p\)-torsion parameters all have valuation \(1/(p^2-1)\): the linear coefficient is \(p\), every other coefficient below degree \(p^2\) is in \(p\mathcal O\), and the degree-\(p^2\) coefficient is a unit. Quotients by prime-to-\(p\) maps preserve this assertion in an integral parameter. Over the splitting field the \(p\)-quotient map has special fiber purely inseparable of degree \(p\). Its Weierstrass polynomial on the formal disc has precisely the roots belonging to \(D\); its analytic prefactor is a unit at zero. Differentiating at zero gives
\[
                          v_p\lambda_D=\frac{p-1}{p^2-1}=\frac1e .
\]
The geometric formula for \(T_{p,w}\) on the specified marked component is \(p^{-1}\sum_D\lambda_D^w H'_3(E_D,\nu_D)\). Indeed the differential whose pullback is \(\nu\) equals \(\lambda_D^{-1}\nu_D\); scaling the differential contributes \(\lambda_D^w\). The point \(x\) and coefficients are over an unramified local extension after all tame markings and the indicated roots of p-units have been chosen. As \(A(x)=0\) exactly, \(\alpha^3 F_3(x)=H_3(x)/p^3\). Formula (3) has much higher precision than \(p^5\). Binomial inversion of (1) gives the exact identity
\[
           \alpha^{-3} H'_3=\sum_{a=0}^3 \binom3a p^a A^{3-a}F'_a.
\]
After substituting in the geometric \(T_p\) formula and dividing by \(p^3\), the terms for a given \(a\) have valuation at least \(a-1+1/e\), by integrality of *each* input form on each good quotient. The whole trace for that \(a\) belongs to the unramified coefficient field. For \(a=2,3\), its valuation is therefore at least \(2,3\) respectively, proving (4). The \(a=1\) contribution is in \(p\mathcal O\) after summation and can affect the second digit. The \(a=0\) sum has integral valuation at least zero after summation. Keeping just the original sphere in characteristic zero and these two lower inputs pays the second digit without any assertion about lifting a mod-\(p\) filtration bound to mod \(p^2\).

## The first digit on a single characteristic-\(p\) shell

There is also a separate mod-\(p\) formula requiring only the low Gaussian weight-seven row. We give the filtration argument to specify which of the apparent shells survive. All identities in this section are in the residue field. Set
\[
 E^\circ=(A(q)-1)/p\bmod p,\qquad
 C=E^\circ-VE^\circ=\theta^{p-2}E_{p+1}/12,\qquad
 \theta=q\,d/dq.
\]
The equality for \(C\) is a Fourier identity. The normalized Eisenstein expansions and the usual Bernoulli congruence give
\(E^\circ=-2\sum_{n\ge1}\sum_{d\mid n,\ p\nmid d} d^{-1}q^n\bmod p\), so \(U E^\circ=E^\circ\). Also \(E_{p+1}\equiv E_2\bmod p\) on \(q\)-expansions, and \(n^{-1}\sigma_1(n)=\sum_{d\mid n}1/d\) for \(p\nmid n\), while \(\theta^{p-2}\) removes all the other \(n\). Thus \(C\) is a genuine modular form of natural weight \(p^2-1\) over the residue field, even though \(E^\circ\) alone was specified as a divided Fourier series.

At unit orientations put \(d(z)=(z^{p-1}-1)/p\bmod p\) and let \(D_j\) be the Fourier sum with the weight \(c^3\phi(z)z^6 d(z)^j\). Then
\[
              F_t(q)=\sum_{j=0}^t\binom tj(-E^\circ)^{t-j}D_j,
                \qquad D_0=F_0=H_0 .
\]
The omitted nonunits vanish after every one of the at most three divisions. The Gaussian prime \(\varpi\) acts invertibly on the finitely many tame frequency cosets, including their fixed denominators. Choose \(s\ge2\) divisible by their period and by \(p(p-1)\), enlarged for the common wave as necessary. Then \(\phi^{(p)}(\varpi^s z)=\phi^{(p)}(z)\), \(\varpi^{s(p-1)}\equiv1\bmod p^2\) and \(U^sD_j=uD_j\) with the same \(u=\varpi^{6s}\ne0\bmod p\). Indeed the unit orientation bijection in (3) applies to every power and \(d(\varpi^s z)=d(z)\). This also defines \(U_{\rm ord}^{-1}H_0=u^{-1}U^{s-1}H_0\) independently of such an \(s\) on this finite orbit. More explicitly it is \(\varpi^{-6}\) times the weight-seven sum with tame argument \(\varpi^{-1}z\) and unit orientation, with coefficient \(c^3\). Thus the low row needed here includes the inverse on its *actual* marked wave.

Write \(C_s=E^\circ-V^sE^\circ=\sum_{j=0}^{s-1}V^jC\). By \(U^s((V^s b)a)=b U^s(a)\) coefficientwise and the binomial identity,
\[
              uF_3=\sum_{a=0}^3\binom3a U^s(C_s^a F_{3-a}).          \tag{5}
\]
We evaluate this identity in weight \(w=3p+4\) at \(x\) modulo \(p\). For a form of filtration \(k\), that is, represented in weight \(k\) with the chosen tame character, \(U\) has a representative of weight at most \(p+(k-1)/p\), congruent to \(k\bmod(p-1)\). One proof uses \(VUf=f-\theta^{p-1}f\) on Fourier expansions, aligning the first term by \(A^{p+1}\) in weight \(k+p^2-1\) and undoing the coefficient Frobenius and the standard cusp diamond in the geometric convention. The filtration of \(Vg\) is \(p\) times the minimal filtration of \(g\), because the Hasse zeros on the smooth tame curve are simple, and a \(p\)-th power section at a point multiplies all orders by \(p\). Multiplication by \(A\) restores the specified larger weight without changing the Fourier expansion. A lower-weight representative congruent in weight to \(w\) consequently evaluates to zero *in weight \(w\)* at the supersingular point. These familiar filtration facts are also valid after the stated prime-to-\(p\) degeneracy.

Expand each term of (5) using \(C_s=\sum V^j C\) and move the \(V\)-shifts past \(U\) in increasing order of their indices. At each time \(j\) one multiplies the current Fourier series by \(C^l\) if exactly \(l\) of the chosen indices equal \(j\), then applies one \(U\). Starting from \(F_{3-a}\), suppose the weight before such a step is at most \(7+b(p-1)\), where \(b\) counts the initial \(3-a\) plus the previously used copies of \(C\). One has \(b+l\le3\), and the bound just proved gives after the step
\[
        w_{\min}\ \le\ (l+1)p+b+(6-b-l)/p .
\]
The residue class of the weight is always \(7\bmod(p-1)\). For \(0\le l\le3,\ b+l\le3\), the bound is strictly less than \(7+(l+1)(p-1)\), so the new weight is at most \(7+l(p-1)\). This proves the induction and also deals with every empty time step. A term contributes at \(x\) in weight \(7+3(p-1)\) only if exactly three copies occur at the last time \(s-1\). This requires \(a=3\), and there is one such term. We have proved
\[
       F_3(x)\bmod p=
       \left.U\!\left(C^3\,U_{\rm ord}^{-1}H_0\right)\right|_{w}(x).
                                                                    \tag{6}
\]
The input before this \(U\) has a representative of weight \(3(p^2-1)+7=3p^2+4\); the notation on the right means its representative restored to the displayed target weight. Equations (4) and (6) are different statements: (6) computes the first digit; (4) retains the possible second-digit contribution from \(F'_1\) and the complete characteristic-zero traces. The actual low marked Gaussian row need not be unchanged by the inverse operator. In particular the CM vanishing of an unshifted low row cannot be substituted for the right side. Neither formula yet proves that this marked two-digit value is nonzero for infinitely many study primes.
