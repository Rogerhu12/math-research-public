# R3991 — A Frobenius-normalized Coleman connection for the primitive division shells and exact unit deletion of the entire high-Frobenius remainder

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-frobenius-normalized-coleman-connection-for-the-primitive-division-shells-and-exact-unit-deletion-of-the-entire-high-frobenius-remainder.md)。以下保留全部证明正文。

# A Frobenius-normalized Coleman connection for the primitive division shells and exact unit deletion of the entire high-Frobenius remainder

Take $E:y^2=x^3+225$, $\omega=dx/(2y)$, $D=d/dz$ and $\Phi=[\pi]$ at a sufficiently large ordinary prime. Set $h=\bar\pi$, $e=p-1$, and retain the [actual primitive division shell](../notes/2026-12-14-one-primitive-division-shell-at-every-weight-approaching-the-origin-and-exact-cancellation-against-the-repeated-first-shell.md) $X_b=f_b/f_{b-1}$, $m=ep^{b-1}$. Work on the tube of the good affine curve $E\setminus O$. The function $f_1=\pi\psi_\pi(x)$ is an integral unit there, with constant nonzero reduction. The same holds for all $f_b$ by the division composition law. Put
$$
             g=\frac{D\log f_1}{\pi},\qquad
             L_b=\frac{D\log X_b}{m}.
$$
A logarithmic derivative here is algebraic. Fix one $p$-adic logarithm for the expressions involving actual logarithms.

## Exact curvature and failure of uniform convergence

One has $Dg=h x-\pi(x\circ\Phi)$ and $g$ is integral on the affine tube. For example $g=D\psi_\pi/f_1$, and the nonconstant coefficients of $\psi_\pi$ are integral. The curvature identity follows from the invariant uniformization $D^2\log f_1=p x-\pi^2(x\circ\Phi)$ on the hexagonal curve. The higher division composition law gives
$$
   \frac{D\log f_b}{\pi^b}
       =\sum_{i=0}^{b-1} h^{b-1-i}g\circ\Phi^i .
$$
In particular all $L_b$ are integral, and on the full tube one has exactly
$$
 \begin{aligned}
     L_b &=
        h^{-1}\sum_{i=0}^{b-2}h^{-i}g\circ\Phi^i
                  +(\pi/e)h^{1-b}g\circ\Phi^{b-1},\\
     D L_b&=x-
        \frac{\pi^{2b}}m x\circ\Phi^b+
        \frac{\pi^{2b-2}}m x\circ\Phi^{b-1}.                           \tag{1}
 \end{aligned}
$$
The empty sum is zero. Consequently $D^{j+1}L_b-D^jx$ is divisible by $p^{(j+1)(b-1)}$ in the integral affine completion for every $j\ge0$. Good affine reduction makes each $D^jx$ and its Frobenius pullbacks integral on this tube.

In contrast the reductions of $L_b$ have strictly increasing degrees for $b\ge2$. Write $\bar g$ for reduction. The function $\bar g$ has its only pole at $O$, of order exactly $p$: it is $2y$ times the reduction of $\psi_\pi'(x)$ divided by the nonzero constant reduction of $f_1$. The leading coefficient of $\psi_\pi'$ is $(p-1)/2$. The coefficients of $g$ at the split marked completion reduce to $\mathbf F_p$ and $\Phi$ reduces to Frobenius, so (1) gives
$$
             \bar L_b=\bar h^{-1}\sum_{i=0}^{b-2}
                                \bar h^{-i}\bar g^{\,p^i}.
$$
Its pole order is exactly $p^{b-1}$. Thus the integral affinoid norm of $L_b-L_c$ is one whenever $b,c\ge2$ are distinct. No subsequence converges on the whole affine tube, even though their differentiated sequence does.

## A fixed rank-three system with an explicit remainder

Consider the unipotent differential equations
$$
                 dF=x\omega,\qquad dJ=F\omega .
$$
Use Coleman integration and its uniqueness up to one global constant at each integration step. The original sources for this continuation and for its relation to the CM Eisenstein–Kronecker functions are [Besser](https://arxiv.org/abs/math/0011269) and [Bannai, Furusho and Kobayashi](https://arxiv.org/abs/0807.4007). With the logarithm chosen above a unique calibration satisfies
$$
                  F\circ\Phi=hF-g,\qquad
                  J\circ\Phi=pJ-\log f_1.                              \tag{2}
$$
Indeed the difference in the first equation is constant by $Dg=h x-\pi x\circ\Phi$, and $h\ne1$ fixes the integration constant. After this choice the derivative of the second difference vanishes by $D\log f_1=\pi g$, and $p\ne1$ fixes the second constant. This gives the explicit triangular Frobenius transformation on $(1,F,J)$, with nonzero determinant $hp$. Its coefficients are overconvergent on a neighborhood of the good affine tube: the only poles and zeros excluded from the logarithm are in the origin tube, and $f_1$ divided by a unit constant is congruent to one there on the affine reduction. Its logarithm converges on a slightly larger strict neighborhood for each fixed $p$. These equations specify the continuation between discs and the constants simultaneously.

Iteration of (2) and the division composition law give the exact characteristic-zero identities on this domain
$$
 \begin{aligned}
    L_b&=F+h^{1-b}(L_1-F)\circ\Phi^{b-1},\\
    \frac{\log X_b}{m}
       &=J+p^{1-b}\left(\frac{\log f_1}{e}-J\right)\circ\Phi^{b-1}.    \tag{3}
 \end{aligned}
$$
For the second identity, first telescope $\log f_b=p^bJ-J\circ\Phi^b$. The first follows by differentiation, or from (1). The Frobenius remainder in (3) is essential to the global equality.

At each old torsion mark, $F(U)=-E_1^*(U)$. In fact $g(U)=E_1^*(\Phi U)-hE_1^*(U)$, and the finite orbit under $\Phi$ in (2) determines its initial value uniquely since $h$ has infinite multiplicative order. Also $J(U)-J(U_*)=-\log W_U$ for the phase-free old ratios used in the linked shell identity. To verify this, iterate the second equality in (2) to an exponent $b$ fixing both old marks and the old field. The ratio $f_b(U)/f_b(U_*)=W_U^{1-p^b}$ gives the assertion by division by $p^b-1$. Thus the constants are the actual marked torsion values.

## Returning to the full original unit measure

Write $G(P)=\sum_U a_U E_1^*(P+U)$ with the actual primitive translation marking $a_U$; here the pole of a summand is at $-U$. Put $G_i(P)=\sum_U a_U E_1^*(P+\Phi^i U)$, so $G_0=G$. The old permutation takes the primitive row to a unit multiple of itself. In particular $G_i$ is a good rational source, regular on the entire origin disc. The equality $\sum_U a_U F(P+U)=-G(P)$ follows by differentiating and using the known constants at $P=O$. The same argument applies after the old permutation. Directly, the algebraic logarithmic derivative $D\log X_b$ from its sigma quotient now gives
$$
  \sum_U a_U L_b(P+U)
      =-G(P)+\frac{h^{1-b}}e
              \left\{\pi G_b(\Phi^b P)-G_{b-1}(\Phi^{b-1}P)\right\}.   \tag{4}
$$
The scalar on $G(P)$ is exactly $-1$ for all $b$, including at primes where the old Frobenius is nontrivial.

Use the physically marked connected formal isomorphism from the multiplicative formal group and the additive Amice measure of each good source at the origin. Composition with $[\pi]^i$ pushes its measure forward by multiplication by $\pi^i$ on $\mathbf Z_p$: this follows from evaluating $(1+T)^u$ at $[\pi^i](T)=(1+T)^{\pi^i}-1$. For $b\ge2$ both remainder terms in (4) have measure supported on $p\mathbf Z_p$. Their restrictions to $\mathbf Z_p^\times$ therefore vanish exactly. The negative of the translated row of $L_b$ has the full original unit measure, simultaneously on every tame branch and to every order in its wild Mellin variable.

This identifies the actual primitive-shell logarithmic derivative with the native unit measure after the indicated physical operations. The operation taking the quadratic unit-Mellin coefficient in (4) still weights that measure by a nonconstant logarithmic weight; it is not evaluation of $F$ or $J$ at finitely many old points. The known nonzero old logarithmic reading of the complete convolution thus does not by itself give the central coefficient.
