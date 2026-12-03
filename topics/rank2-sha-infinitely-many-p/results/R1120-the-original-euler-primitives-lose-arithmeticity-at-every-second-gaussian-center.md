# R1120 — The original Euler primitives lose arithmeticity at every second Gaussian center

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04（Asia/Taipei）。

Work on a fine modular cover of the conductor-800 correspondence in the fixed complex embedding. Let \(J\) be any one of its based Abelian logarithms for which \(dJ=f(\tau)d\tau\) is a nonzero weight-two cusp differential. Fix the original Gaussian point \(\tau=i\) and write
\[
 Z=(\tau-i)/(\tau+i),\qquad X=CZ,\qquad D=X\,d/dX .
\]
Here \(X(t)=t+O(t^3)\) is the period coordinate with algebraic Taylor coefficients. Indeed the period ratio is a fractional linear function of \(\tau\); its zero is \(i\) and the denominator is the period in the conjugate eigenspace, with its zero at \(-i\). In the family \(y^2=x^3-b^2x+t\), \(b=1,3\), one has
\[
 |C|=\frac{4\pi b^3\sqrt{E_4(i)}}{3\sqrt3}.
\]
This follows by differentiating \(t^2=4b^6 E_6^2/(27 E_4^3)\) at the simple zero of \(E_6\) in the unsquared uniformizer, using the Ramanujan identities. Nesterenko's Theorem 1, applied at \(q=e^{-2\pi}\), and \(E_6(i)=0,E_2(i)=3/\pi\), imply algebraic independence of \(e^{-2\pi},\pi,E_4(i)\). Thus \(|C|\) is transcendental, and consequently \(C\) is transcendental.

**Proposition.** For \(e=1,2\), take an analytic continuation of \(Y=D^{-e}J\) to a neighborhood of \(\tau_1=gi\ne i\), \(g\in{\rm GL}_2^+(\mathbf Q)\). For any choice of the local integration constants, at least one positive-degree Taylor coefficient of \(Y\) at \(\tau_1\) in an algebraic uniformizer is transcendental. This also holds for a fixed algebraic linear combination of numerators whose differential is nonzero.

**Proof.** Pull the original formal parameter back through the \(g\)-isogeny correspondence and write \(x=CZ(g^{-1}\tau)\) at \(\tau_1\). This is an algebraic-coefficient formal parameter. On a sufficiently fine isogeny cover both projections are étale at the interior points in characteristic zero; the original \(X\) is an invertible algebraic-coefficient series in an algebraic parameter. Consequently arithmeticity of all positive coefficients is invariant under changing between \(x\) and an algebraic uniformizer. Set \(h= Z\circ g\circ Z^{-1}\), a fractional linear map over \(\overline{\mathbf Q}\). Its derivative at zero is nonzero and \(h(0)\ne0\). In the coordinate \(x\) the operator \(D\) is
\[
 L=C\frac{h(x/C)}{h'(x/C)}\frac d{dx}
   =(AC+Bx+Ex^2/C)\frac d{dx},\quad
 A\in\overline{\mathbf Q}^{\times},\quad B,E\in\overline{\mathbf Q}.
\]
A continued branch satisfies \(L^eY=J_1(x)+c\), where \(J_1'(x)\in\overline{\mathbf Q}[[x]]\) because \(dJ\) pulls back through the algebraic correspondence. The constant \(c\) accommodates the Abelian periods. Local homogeneous solutions at this center are also allowed. If all nonconstant coefficients of \(Y\) were algebraic, subtract its constant and differentiate this equation. Each coefficient of \((L^eY)'\) belongs to \(\overline{\mathbf Q}[C,C^{-1}]\); its \(C^e\) coefficient is the corresponding coefficient of \(A^eY^{(e+1)}\). The differentiated right side is algebraic, so transcendence of \(C\) implies \(Y^{(e+1)}=0\). Hence \(Y\) is a polynomial in \(x\), and the same is true of \(J_1\). Now \(x\) is a fractional linear function of \(\tau\) over \(\mathbf C\), so the nonzero cusp form \(f(\tau)\) agrees locally, and therefore throughout the upper half-plane, with a rational function of \(\tau\). Invariance under translation by a nonzero cusp width makes that rational function constant; decay at infinity makes it zero. This contradiction proves the proposition.

A torsion value of the underlying modular map at \(\tau_1\) can affect the Abelian logarithm's constant. It does not change this proof. Linear combinations with a nonzero differential are covered by the same calculation. A balanced simultaneous-approximation correction generally changes the differential equation and requires independent analysis. Likewise the proposition concerns \(D^{-e}\), whereas a solution defined by a Gaussian difference operator satisfies a different equation.

**Source.** Yu. V. Nesterenko, “Modular functions and transcendence questions,” Theorem 1, [Sbornik Mathematics 187 (1996), 1319–1348](https://doi.org/10.1070/SM1996v187n09ABEH000158). The original period normalization and \(t^2\)-identity are recorded in the conductor-800 and full tame capacity notes. For direct checking of the scale, differentiating at \(i\) gives \(E_6'(i)=-\pi iE_4(i)^2\), while \(d\tau/dZ=2i\). These two identities give the displayed \(|C|\) without replacing the algebraic parameter by an unnormalized period coordinate.

## Consequence for the multipoint approach

The original one-center arithmetic germs retain their established local and global properties. The proposition rules out treating their analytic continuations at a distinct Gaussian CM lift as a second arithmetic germ of the *same* Euler primitive. A new primitive defined using the Euler operator centered at that new point is a different analytic function. Likewise adding a constant or using a torsion value of the modular map only changes the degree-zero term and does not repair the positive coefficients. The algebraic combinations considered here are precisely those whose differential remains nonzero; a combination with zero differential cannot supply the sought nonconstant formal curve.

This is an obstruction to that particular application of the multipoint algebraicity criterion, not a claim that all balanced simultaneous-approximation or difference-operator constructions are impossible. The latter change the differential equation and remain open. For the criterion's arithmetic formal-curve hypotheses see Chambert-Loir–Noûs, [Theorem 2.8](https://arxiv.org/pdf/2305.17210). The original fixed Gaussian *difference* inverse and its exact ordinary local obstacles are [R1113](R1113-the-fixed-gaussian-double-primitive-is-integral-on-the-entire-ordinary-disc.md); they are not identified with the Euler inverse here.
