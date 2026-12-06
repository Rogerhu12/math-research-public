# The first Frobenius correction of the two original supersingular Miller units

**Proved intermediate result.** The infinitude target remains open.

For either $d=137,219$, use the actual fixed smoothed, odd Robert unit $f=f_d$ on $E_d$ from [the second local coordinate](R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md) and [its seven pure values](R102-seven-complete-pure-critical-values-for-the-second-integral-coordinate.md). The twelfth power, old translations and norm are included. One may likewise perform the calculation on $E_1$ after the fixed quadratic isomorphism, transforming both the old divisor and the differential. We use the same Néron frame throughout a calculation. Write ${\rm div}(f)=\sum_Q e_Q[Q]$ over a fixed splitting field of the old torsion. The odd normalization gives $e_{-Q}=-e_Q$. The value at $O$ is 1 after the fixed scalar normalization, which disappears from both nontrivial local projectors. All products below use these actual multiplicities.

Take a sufficiently large good $p\equiv3\bmod4$, $q=p^2,\ m=q-1$, away from the old conductors, denominators and ramification. We may work over a finite unramified extension of $\mathbf Q_{p^2}$ containing the old data. Let $\sigma_q$ act on its coefficients by the lift of $q$-power Frobenius, let $\omega$ be the Néron differential, and let $D$ be its dual invariant derivation. Then $[-p]$ lifts ${\rm Fr}_q$, since $a_p(E_d)=0$. In particular $\sigma_qQ=[-p]Q$ for every old point. Indeed the two reductions agree and reduction is injective on prime-to-$p$ torsion.

## Exact division-polynomial identity

Normalize the usual odd division polynomial $\psi_p$ by leading term $p\,\tau^{1-q}$ at $O$, where $\tau=-x/y_E$. It has divisor $[p]^*[O]-q[O]$ and is even. The following identity is in characteristic zero:
$$
 H(P):=\frac{f^{\sigma_q}([-p]P)}{f(P)^q}
       =\prod_Q\psi_p(P-Q)^{e_Q}.                                      \tag{1}
$$
The divisors agree by translation and the formula for $\sigma_qQ$. At $O$, both sides are 1 since the terms indexed by $Q,-Q$ cancel on the right. This also proves the formula with a single explicitly evaluated constant for a source with another normalization. For every $T\in E[p]$, $H(T)=f(T)^{-q}$. Thus the logarithm on the actual first division orbit recovers the two known tame projections of $\log f(T)$ by division by $-q$, with exactly that local cost.

Use the strict Lubin–Tate parameter $t$ for $-pt+t^q$ as in the seven-value result. Its linear coefficient relative to $\tau$ is 1. On the good Weierstrass model, $\psi_p\bmod p=-1$. Here is a proof including the constant. The generic function with the indicated divisor can be scaled first so that it has no vertical divisor, since the special fibre is irreducible. Its relative Cartier divisor then equals $[p]^*[O]-q[O]$. Restriction to the special fibre is zero as a divisor because the reduction of $[-p]$ is ${\rm Fr}_q$. The restricted function is a nonzero constant. At $O$, its quotient by $(-pt+t^q)/t^q$ is a unit of the integral completed local ring by equality of Cartier divisors. Rescale this unit to have value $-1$ at $t=0$. The resulting generic function has leading coefficient $p$, hence is exactly $\psi_p$, and its constant reduction is $-1$. Put
$$
 S(P)=(\psi_p(P)+1)/p\bmod p,\qquad
 L(P)=(H(P)-1)/p\bmod p.
$$
The latter is the first digit of $\log H/p$ on the complement of the old divisor. These are rational functions on the special fibre. From (1) and $\sum e_Q=0$,
$$
             L(P)=-\sum_Q e_Q S(P-Q).                                  \tag{2}
$$
The only possible pole of $S$ is $O$, with entire principal part $t^{1-q}$. In fact, write $\psi_p=u(t)(1-pt^{1-q})$. The preceding proof gives $u(0)=-1$ and $u(t)\equiv-1\bmod p$, which gives the asserted principal part after division by $p$. For each $Q$ whose integer multiplicity survives reduction, $L$ consequently has a pole of exact order $q-1$. The marked reductions are distinct outside the fixed exceptional set.

## Removing one Frobenius from the pole order

All statements in this section are on the special fibre. Choose a strict Honda parameter $s$ with $ds=\omega$ and linear action of $\mu_m$. It is obtained by strict comparison with the same Lubin–Tate group in the Honda coordinate with logarithm $\sum_{j\ge0}(-p)^{-j}s^{q^j}$. Its derivative is 1 modulo $p$. Both parameters have the same automatic Teichmüller action. Thus $t=s+O(s^q)$, and the entire negative part of $S$ in the $s$-parameter is still $s^{1-q}$.

The derivative $DS$ has only the negative term $s^{-q}$, and $D^2S$ has no poles. The normalized $\psi_p$ is invariant under $[i]$, as follows from its divisor and its leading term with $4\mid q-1$. Thus the regular function $D^2S$ has character $-1$ under $[i]$ and is zero. On a smooth geometrically connected curve over a perfect field, the kernel of a nonzero derivation on its function field is the field of $p$-th powers. There is therefore a unique rational $V$ with $DS=V^p$. Its only pole is at $O$, with complete principal part $s^{-p}$. It follows that $DV=c$ is constant and $c\ne0$: otherwise $V$ would be a $p$-th power of a rational function having a single simple pole, impossible on a genus-one curve. Finally $D(c^{-1}V^{p+1}-S)=0$. This gives a unique rational $J$ with
$$
                 S=c^{-1}V^{p+1}-J^p,\qquad
                 {\rm poles}(J)\le(p+1)[O].                           \tag{3}
$$
Indeed the largest possible pole order on the right before taking the root is $p^2+p$. The use of $S$ in (3) fixes the constant of $J$.

Let $b=Df/f$. Directly differentiating (1) before reducing gives
$$
                   dL=-b^q\omega.                                    \tag{4}
$$
The pullback of $\omega$ by $[-p]$ is $-p\omega$, and the reduction of $b^{\sigma_q}([-p]P)$ is $b(P)^q$. Equations (2) and (4) imply $\sum_Q e_Q V(P-Q)^p=b(P)^q$. The residual $p$-th power can now also be recovered with every old shift retained. Write $V_Q=V(P-Q)$, $J_Q=J(P-Q)$, and $G_Q^p=V_Q-V(P)$, which exists since $DV_Q=DV=c$. Then
$$
  L(P)+c^{-1}V(P)b(P)^q
      =\left(\sum_Q e_Q J_Q-c^{-1/p}\sum_Q e_Q V_QG_Q\right)^p .      \tag{5}
$$
Consequently the first digit has a rational root after subtraction of its indicated primitive. Its poles have order at most $p+1$ on the old shifts and $O$, with possible cancellation. Formula (5) keeps the numerator and normalization of the original function. It is computable from one division polynomial and rational roots in the function field.

## Which part the two local coordinates measure

As a fixed rank-two unipotent connection, $d+N\,d\log f$, $N^2=0,\ N\ne0$, has complete $p$-curvature $-b^pN$ in direction $D$. Indeed $D^p={\rm Ha}\,D$, and the conjugacy identity $(D+b)^p=f^{-1}\circ D^p\circ f$ gives $D^{p-1}b={\rm Ha}\,b-b^p$. At $O$, $b(O)=0$ by the true central value. On the full curve $-b^pN$ is nonzero at every sufficiently large good prime. Equations (2) and (4) likewise keep the nonzero global first Frobenius digit. Thus this particular fixed connection does not have vanishing full $p$-curvature. The distinction between its full function and its value at the marked origin is essential; see also [the global-cost calculation](../notes/the-global-cost-of-the-original-supersingular-coordinates.md).

In the strict Honda parameter the first nonzero term of (4) is $-h_3^q s^{2q}ds$ at every sufficiently large eligible prime. Here $h_3$ is the fixed, nonzero degree-three value from the seven-value formula, a nonzero multiple of $L(\bar\psi_d^3,3)$ by the absolutely convergent Euler product. All nonzero exponents in (4) are of the form $qa$ with $a\ge2$. For the genuine characters $\omega,\omega^p$ a term $s^{qa}ds$ requires $a+1\equiv1,p\bmod m$, respectively. Thus the differential of the first digit has no such terms through the whole seven-value window $3q+p-3$. Integration in characteristic $p$ leaves $p$-th powers at those degrees, for which (5) supplies a rational expression. This first digit and the true p-adic measurements $F,R$ have different precision. The calculation gives no cross-prime upper bound on $v_p(R)$.
