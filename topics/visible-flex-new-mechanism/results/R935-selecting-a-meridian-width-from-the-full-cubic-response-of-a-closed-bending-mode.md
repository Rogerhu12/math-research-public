# Selecting a meridian width from the full cubic response of a closed bending mode

Fix a meridian $\rho(z)=\sqrt{(1-z^2)[b+(1-b)z^2]}$ and the even first bending of angular order $m\ge2$. This construction keeps the height variable $z$ fixed. It replaces the physical waist and the rest of the meridian by $\ell\rho$ once, before computing the time-dependent surface. Its fixed first form is $[1+\ell^2\rho'^2]\,dz^2+\ell^2\rho^2\,dp^2$, with both regular polar disks. Different values of $\ell>0$ specify different material tensors.

## The cubic over all widths

The [ground equation](R935-the-higher-angular-ground-modes-of-a-closed-quartic-and-its-threefold-bending.md) depends on $\rho$ through $\rho''/\rho$. Thus its exact calibration, normalized radial solution $a$ and singular exponents are the same for every $\ell$. In the moving frame the radial and azimuthal components of $V$ are unchanged and its vertical component $c_0\cos(mp)$ is multiplied by $\ell$. For $k=2m$, the bearing source $A_k=[(m-1/m)^2 a^2+m^2\ell^2 c_0^2]/(4\ell\rho)$ has the form $A_-/\ell+\ell A_+$. The mixed source $D_k=[(m-1/m)aa'+m\ell^2 c_0c_0']/2$ and radial source $B_k=-[(1-1/m^2)a'^2+\ell^2c_0'^2]/4$ each have a constant part and an $\ell^2$ part.

In the weak meridian equation its left side is the unchanged form
$$
 Q_k(v,w)=\int v'w'-(k^2-1)(\rho''/\rho)vw .
$$
In the right side, $A_k'$ and $(\rho''/\rho)A_k$ occur with width-independent weights. The mixed and radial terms are $-k\int (v/(\ell\rho))'D_k$ and $k^2\int vB_k/(\ell\rho)$. Each term is therefore of the form $L_-/\ell+\ell L_+$. On an invertible signed channel the regular solution has exactly the form $w=w_-/\ell+\ell w_+$. The same statement holds on an arbitrary fixed finite trial space with invertible signed matrix. The reconstructed radial and azimuthal functions $f=-A_k/(k-1)+w$, $q=(A_k-f)/k$ have this same separation. So does the axisymmetric radial component $-A_k$. The $k$-th vertical component is given by
$$
 k^2h=\ell\rho A_k'-\ell\rho'A_k-kD_k-\ell\rho f'-(k^2-1)\ell\rho'f .
$$
This and the integrated axisymmetric vertical component are each a constant field plus $\ell^2$ times a fixed field, when the additive integration constant is fixed.

In any of the three components of $dV^\top dW_2+dW_2^\top dV$, horizontal products have widths $\ell^{-1},\ell$, and vertical products have widths $\ell,\ell^3$. All three meridian stress weights $-m^2a/(2\ell\rho)$, $m(a/(\ell\rho))'$ and $-m^2a\rho''/(2\ell\rho^2)$ scale by $\ell^{-1}$. The whole surviving scalar cubic at any width is
$$
 \mathcal C(\ell)=c_{-2}/\ell^2+c_0+c_2\ell^2 .
$$
The reflection-odd channel vanishes for the chosen phase. The coefficients of this scalar formula are determined by three evaluations. Only two solves of the forced meridian equation are needed. More explicitly take $w_+=(2w(2)-w(1))/3$ and $w_-=w(1)-w_+$. Then evaluate the three stresses using these same two fields. For numerically retained $A,W$ and a fixed quadrature the separation holds algebraically for the corresponding finite functional. A positive root of the measured quadratic in $\ell^2$ proposes a new static width. A continuum root requires the corresponding directed signs or an independent exact argument. The occurrence of a true zero removes a third-order necessary condition and does not establish a finite flexible branch.

For the exact twofold root the signed fourth-mode inverse is already established. The remaining third-order channel has order six. A simple additional certificate for its invertibility uses $t_0=1/8$. On the codimension-one even-half form subspace $u(t_0)=0$, $|u(z)|^2\le |z-t_0|\int_{\text{same side}}|u'|^2$. If the two integrals $35\int_{\mathrm{side}} |z-t_0|(\rho''/\rho)_+$ are each less than one, the form is positive on this entire subspace with a uniform lower bound. Testing on the exact order-two ground $a$ gives a strictly negative value. The signed even sixth-mode operator is therefore invertible. The source integrates rational upper steps using the actual isolated $b_*$ interval and the monotonic decrease of $\rho''/\rho$ for $z\ge0$. When the cubic vanishes at a true width and this sixth-mode test passes, the twofold Fredholm condition holds, the sixth mode is solvable, and the [regular-pole reconstruction](R935-a-unique-twofold-calibration-and-a-second-order-bending-of-the-whole-quartic.md) gives a global spatial $W_3$. In the resonant twofold channel one can use the solution perpendicular to its ground state. Local analytic graph solutions with angular projection remove the pole forcing before the global inverse on that complement. The exact polynomial trajectory then has fixed-metric defect $O(t^4)$ on a short interval. Neither the width split nor the inversion establishes macroscopic amplitude.

## The diameters and the two ordered ball tests

The undeformed middle body is centrally symmetric. Its diameter is twice its maximum radius, hence
$$
 D_{\rm mid}^2/4=\max_{0\le v\le1}
   \{\ell^2 b+[1+\ell^2(1-2b)]v-\ell^2(1-b)v^2\},\qquad v=z^2 .
$$
For the calibrated $0<b<1/2$ the derivative at zero is positive and the derivative at one is $1-\ell^2$. Thus $D_{\rm mid}=2$ if $\ell\le1$. If $\ell>1$ the maximum is $\ell^2 b+[1+\ell^2(1-2b)]^2/[4\ell^2(1-b)]$. This formula supplies the radius of a fresh ordered-ball test on the scaled model. For the two-leg motion starting on a noncircular shape the diameter must be bounded again on that actual initial shape.

For clarity, set $P=(\ell\rho)^2$, $g=(4P+P'^2)^{1/2}$ and $h=2\tau$. For source height $z$, target $w$, set $A=[P(w)-P(z)-P'(z)(w-z)]/(w-z)^2$. If $g>h$, the two ball signs reduce to the nonnegativity of
$$
 (g-h)u+g+hA,\qquad (g+h)u+g-hA,
$$
where $u=|\sqrt{P(z)}e^{ip}-\sqrt{P(w)}e^{iq}|^2/(w-z)^2$. This follows by substituting the outward normal $(2\sqrt{P(z)}e^{ip},-P'(z))/g$ into the tangent-ball inequalities. The least possible $u$ is the square of the divided difference of $P$ divided by $(\sqrt{P(z)}+\sqrt{P(w)})^2$. All numerator divided differences are polynomials for these quartics and extend to the diagonal. The same-height chords are controlled by $g>h$. The source tests both signs even when $A$ exceeds one at the wider widths. Opposite poles with a vanishing denominator are covered by continuity from the regular chords. Positive full-sphere conclusions require a completed subdivision.

The centered moment derivative retains the bracket $1-\ell^2 P_1''/(2m^2)+\ell^2(m-2)(m+1)\rho'^2/m^2$ inside the positive weight $\pi(\ell\rho)^{m+1}a$. Here $P_1=\rho^2$. Its sufficient positivity test uses the new width. For $m=2$ rotation symmetry of the middle gives two equal transverse inertia moments and their splitting under the specified twofold field. For $m=3$ central symmetry makes the entire centered third tensor vanish at the middle. Each gives positive image discrepancy somewhere on the two-leg motion when the respective moment derivative is certified and the chosen first coefficient is nonzero.

The numerical computation restores the four-step and eleven-step twofold trajectories from the complete cubic continuation, including all nine Cartesian placements of the two signed third-order polar fields. The earlier source supplies the radial weak coefficients needed to split the forced fourth mode by width. It restores the cubic polynomials themselves without solving for them again. These are trial position fields on each new tensor. It also restores the separate threefold path from its own actual parent. Their orders, starting materials and counts are kept separate. For each order it compares proposed widths with true complete spatial path evaluations, including compared starting diameters, curvature, both ball signs, relative metric, cubic signal and both material registrations. It then freezes one binary width descriptor. All subsequent changes are to a single spatial polynomial on that frozen tensor, including a genuine change of its load interval. The load column at a phase $s$ is $\sum_j j s^j q_j$ for a dilation of all coefficients $q_j\mapsto(1+d)^j q_j$. Its effects on the actual initial diameter and the two end registrations enter the same physical update. Final labels and times are independent. Outward initial-diameter bounds use the entire noncircular initial body, and the two handedness witnesses are rechecked at the same declared material coordinates.
