# Two unequal round caps match a two-wave field on both edges of a finite cylinder

The initial closed sphere below has certified diameter in $(3.46027,3.46124)$ and reach at least $.60$. The linearized isometry equations match on both complete mixed-curvature shoulders and both positive caps. The intervening cylinder admits an explicit nonlinear family on its entire material domain. A complete nonlinear family on the two caps and shoulders still requires matching the new terminal cylinder data.

## A single prescribed metric

Start each cap with the unit hemisphere. Beyond its equator let $\sigma$ be meridional arclength on a shoulder of length $L$. Define $t=\pi\sigma/L$ and
$$
H(t)=\tfrac12\sin t(1+\cos t)+a\sin^3t,\quad
\alpha=\tfrac{\pi}{2}+(L/\pi)H(t),\quad
P'=\cos\alpha,\quad Z'=\sin\alpha,\quad P(0)=1,\ Z(0)=0.
$$
The two shoulders use $(L_1,a_1)=(6/5,4/5)$ and $(L_2,a_2)=(9/20,0)$. At the cap join $\alpha'=1$ matches the unit hemisphere. At its far end $\alpha'=0$ matches a circular cylinder. The planes of the cap equators and the ends of the intervening cylinder are normal to the same axis. Scale the second cap and its whole shoulder by $R=P_1(L_1)/P_2(L_2)$ and orient it with pole down. Write $p=P_1(L_1)$.

On either unscaled piece use the orthonormal meridional vector $E$, angular vector $e_\theta$ and outward normal $N$. For mode $m=2$ put
$$
V=(A E+C N)\cos(m\theta)+B e_\theta\sin(m\theta),\quad
A=U\sin\alpha,\quad B=PW,\quad
C=\frac{-mB-P'A}{\sin\alpha}.
$$
The regular positive cap field has $U=W=\tan^m(\sigma/2)$ when $\sigma$ runs from the pole, hence both have equator value one. The full first-order Gram equations on each shoulder give
$$
U'=mP\alpha'W/\sin^2\alpha,\qquad W'=m(\sin\alpha)U/P^2.
$$
Use $U_i,W_i$ for the far-end values. Relative to the north-to-south material meridian the lower unscaled expression has $U=-U_2,\ W=W_2/R$ times an arbitrary multiplier. The intervening cylinder has $U'=0,\ W'=mU/p^2$. Thus the positive length
$$
\ell=-\frac{p^2}{m}\left(\frac{W_1}{U_1}+\frac{W_2}{R U_2}\right)
$$
matches the position and both tangential derivatives at its far edge with lower multiplier $-U_1/U_2$. The endpoint values of $\alpha'$ and its first derivative agree with those of the hemisphere and cylinder at the relevant joins. Differentiating the displayed equations therefore matches the full second jet of the linear field. At the poles the complex modes $1\pm m$ have their corresponding regular Cartesian powers. This proves a nonrigid globally defined infinitesimal isometry of this one explicitly specified sphere.

The interval program integrates $P,U,W,Z$ with second-order Taylor enclosures and validates the complete intermediate Picard boxes. With 2,048 cells on each shoulder its enclosures are
$$
p\in[.70651531,.70651782],\quad U_1\in[-1.00485702,-1.00423056],\quad
W_1\in[4.13286610,4.13407064],
$$
$$
R\in[.72130110,.72130375],\quad \ell\in[.27145260,.27240748].
$$
Center at the midpoint of the two poles. The shoulder positions stay strictly inside the sphere having the poles as a diameter. The center of each hemispherical piece has the sign in height of its own pole, so its farthest point is the pole itself. The cylinder fits in the same ball by convexity. Thus the two poles realize the full diameter. Directly on the complete shoulder boxes the support exceeds $.62696$ and $|\kappa|<1.41739$, including the two hemispheres and the cylinder. For every signed offset of magnitude below $.60$ its support stays positive and its differential is nonsingular. Radial projection is a covering of the sphere, hence a diffeomorphism. The radial coordinate of the offset on every fixed ray strictly increases with signed distance. These facts give a globally one-to-one normal bundle for the initial closed surface.

## Nonlinear central cylinder with both complete material traces

Let $w=p\theta$ be arclength round its top edge. Define the top curve $\Gamma$ by its height $h=-a_* U_1\cos(m\theta)$ and unit tangent
$$
T=\sqrt{1-h_w^2}\big[\cos d\,e_\theta-\sin d\,e_r\big]+h_w e_z,\qquad
d=-(m^2-1)W_1 b_*\sin(m\theta).
$$
Choose the mean horizontal center zero. The horizontal tangent reverses at $\theta+\pi$ and the vertical component integrates to zero. The resulting curve is closed with the exact prescribed material length. We consider $b_*=a_*$ and $b_*=a_*/(1+4096a_*^2)$. Both give the complete first variation at the cylinder edge from the preceding formula, including the angular change: the radial and tangential components of $\dot\Gamma$ are $-mpW_1\cos(m\theta)$ and $pW_1\sin(m\theta)$.

Let $n$ be its principal normal, $\mathcal B=T\times n$, $\kappa=|T_w|$, $q=\tau/\kappa$. For material $(v,u)$ with $0\le v\le\ell$, solve $u=w-vq(w)$ and set
$$
Y=\Gamma(w)-v\big[\mathcal B(w)+q(w)T(w)\big].
$$
Here $u$ is material arclength, with period $2\pi p$. If $J=1-vq'>0$ throughout, this inverse exists on the entire material circle. Direct differentiation gives $Y_u=T,\ Y_v=-\mathcal B$ and
$$
Y_{uu}=\kappa n/J,\qquad Y_{vu}=q\kappa n/J,\qquad Y_{vv}=q^2\kappa n/J.
$$
Thus the full metric is $du^2+dv^2$ at every amplitude throughout the actual cylinder. Its one nonzero principal curvature has magnitude $\kappa(1+q^2)/J$. Both boundary circles carry explicit positions, tangents, mixed and pure second derivatives; the bottom is allowed to move out of its original plane.

The interval program encloses the first three derivatives of the unit tangent, including the rotating horizontal frame. It uses
$$
q=\det(T,T_\theta,T_{\theta\theta})/|T_\theta|^3,\qquad
q'=\frac{1}{p}\left[
\frac{\det(T,T_\theta,T_{\theta\theta\theta})}{|T_\theta|^3}
-\frac{3q\,T_\theta\cdot T_{\theta\theta}}{|T_\theta|^2}\right].
$$
For the first law all angles, all widths and every $0\le a_*\le.016$ have $J>.39034$ and $|\kappa_{\rm surf}|<2.30709$. At $a_*=.020$ the upper bound for $J$ at the far edge in the first angular cell is negative. The proposed material ruling chart then reaches a focal point before the opposite seam. This checks an actual nonlinear limitation on that particular continuation.

For the second law the continuous amplitude intervals $[0,.016]$, $[0,.030]$, $[0,.045]$, $[0,.060]$ have lower $J$ bounds $.74812,.62686,.57348,.55042$ and upper curvature bounds $1.71566,1.95399,2.27346,2.64096$. At $.06$ the local focal estimate permits radius $.37$, greater than $.1D_0$. This assertion concerns the central cylinder's curvature. Ordered nonlocal normal balls on a completed surface and a nonlinear solution for each attached cap require separate verification.

[Exact interval source](../scripts/r940_certify_two_unequal_round_caps_two_mixed_shoulders_and_a_finite_isometric_cylinder.js)

## Two full cap fits with both signs of the focal constraint

The finite experiment attached both actual shoulders and positive caps to their respective moving cylinder edges. It fixed the measured material value and first two meridional derivatives at each seam with a quintic Hermite extension, and used regular polar Cartesian angular powers and quintic radial splines for the remaining variables. Each fit used all three material Gram components and the positive part of the largest eigenvalue of both signed second forms minus $(1/.35)I_F$. The position basis and fixed seam lifts define each complete field; the two sides are independent conditional on the same entire cylinder.

| Cylinder height amplitude | Fine north Gram error | Fine south Gram error | Fine north maximum absolute curvature | Fine south maximum absolute curvature |
|---:|---:|---:|---:|---:|
| 0.0005 | 0.0004869150 | 0.00003047019 | 1.434126 | 1.428431 |
| 0.002 | 0.002021430 | 0.0002681307 | 1.491468 | 1.468522 |
| 0.008 | 0.01038400 | 0.007867406 | 1.674720 | 1.594498 |
| 0.016 | 0.02719508 | 0.03859052 | 1.861106 | 2.990075 |
| 0.035 | 0.07154794 | 0.1578189 | 2.378914 | 3.525092 |
| 0.06 | 0.1124630 | 0.3002568 | 2.922870 | 4.365248 |

Each error is the largest absolute relative Gram eigenvalue deviation on the independent grid. The stored numerical lift uses a periodic cubic interpolation and Fourier evaluation of the implicit material inverse. Its reported discarded-coefficient sum only accounts for the finite Fourier truncation; numerical interpolation has its own discretization error. The continuous cylinder definition and its interval proof above do not use this numerical lift.

[Physical cap source](../scripts/r940_fit_both_complete_unequal_positive_caps_to_the_actual_edges_of_the_finite_developable_cylinder.py) · [Run 47730883166, job 146339731614, all 24 physical fields and both complete rim jets](https://github.com/Rogerhu12/math-research-public/actions/runs/47730883166/artifacts/16021787141). Archive size 20,028,637 bytes, SHA-256 `2796252f22d7b013033e60fe68c1ee7b1e13f1e4f7e1e6aadf0f18397131910e`.

### Varying the entire upper curve with both cap fields

A second solve uses the analytic complete $V$ itself, its exact angular derivatives and both meridional derivatives throughout the two caps and shoulders. At the top cylinder edge it keeps the prescribed two-wave height amplitude but varies three even higher height coefficients and four horizontal tangent-angle coefficients. Each trial rebuilds the conserved-speed centerline, recomputes torsion and reverses its material ruling map to obtain the other edge. The same seven controls enter both cap equations. The accepted nonzero fields were independently evaluated on six actual angular and radial derivative arrays on each side.

| Amplitude | North maximum relative Gram error | South maximum relative Gram error | Maximum of the two cap curvatures | Maximum cylinder curvature |
|---:|---:|---:|---:|
| 0.0005 | 0.000005721726 | 3.001837e-7 | 1.434511 | 1.433234 |
| 0.002 | 0.00009112085 | 0.000004885138 | 1.498294 | 1.489876 |
| 0.008 | 0.001813019 | 0.0001475162 | 1.821889 | 1.753977 |
| 0.016 | 0.008600715 | 0.001942252 | 2.361061 | 2.155194 |
| 0.035 | 0.08528801 | 0.1170165 | 3.117808 | 2.852567 |
| 0.06 | 0.1183021 | 0.2015662 | 4.398199 | 3.127273 |

These rows use the finer of two spaces. The true cylinder remains exactly isometric in its analytic formulation; its new-control table above is sampled. The fitted cap fields at the smallest positive amplitude still exceed the whole-sphere tolerance on the north. [Coupled source](../scripts/r940_match_the_cylinder_shape_and_the_two_complete_positive_caps_together_from_the_actual_analytic_linear_field.py) · [Both resolutions at all six amplitudes](https://github.com/Rogerhu12/math-research-public/actions/runs/47731939910/artifacts/16022366441), job 146343097670, 18,311,911 bytes, SHA-256 `b51a9b3f3a118f7a9fd3492b348b281455da66d118f152740a25c535a7810dde`.

## The full two-pole third-order compatibility test on this fixed metric

Write $Y=X_0+tV+t^2Z+t^3T+\cdots$. In a material meridional/angular basis the six quadratic and cubic strain right-hand sides are the coefficients of $-\tfrac12 dV^{\mathsf T}dV$ and $-\operatorname{sym}(dV^{\mathsf T}dZ)$. In the degree $j$ row write $f_{ss},f_{s\theta},f_{\theta\theta}$ for the respective cosine, sine, cosine coefficients. The original homogeneous transport acquires the two source functions
$$
f=f_{ss}/\sin\alpha-\alpha'f_{\theta\theta}/(P\sin^2\alpha),\qquad
g=2f_{s\theta}/P^2 .
$$
The recovered normal displacement uses $C=(f_{\theta\theta}/P-jPW-P'U\sin\alpha)/\sin\alpha$. Northern polar regularity fixes $D_N=U-W$ at its equator. Southern polar regularity, in the same north-to-south meridional coordinate and with the lower cap of radius $R$, fixes $S_S=U+RW$ at the southern equator. In the positive caps these two combinations have decaying integrating factors when propagated from their own pole to their equator. The complementary combination is propagated backwards to that pole after solving the global match.

The quadratic modes $0,4$ match. For degree four the north homogeneous initial pair $(1,1)$ has southern return $U+RW=-47.95178251$. This removes the nonconstant quadratic mismatch. A common vertical translation normalizes degree zero. Adding the resonant degree-two solution at quadratic order cannot affect the degree-two cubic price because its product with the first degree-two field has degrees zero and four.

For degree two the homogeneous return is zero by the exact choice of $\ell$. Propagate the polar admissible northern state $(D_N/2,-D_N/2)$ through the entire northern shoulder, flat cylinder and lower shoulder. Its southern return minus $S_S$ must vanish for a time-$C^3$ fixed-metric curve with this specified first derivative. The four radial refinements gave the following values.

| Cells per shoulder | Omitted polar angular radius | Cubic return minus $S_S$ |
|---:|---:|---:|
| 256 | 0.004 | -47.87701412 |
| 512 | 0.002 | -47.87702298 |
| 1024 | 0.001 | -47.87701943 |
| 1536 | 0.0006 | -47.87701932 |

On the finest grid the computed homogeneous degree-two return is $3.74\,10^{-11}$ in absolute value, the maximum checked quadratic strain coefficient is $5.40\,10^{-7}$, and the largest position mismatch among the four joins is $7.89\,10^{-10}$. The cubic value is a numerical obstruction for this fixed reference and specified regular tangent. The directed certificate in the first section applies to the linear match and physical cylinder. No directed enclosure of the cubic return or classification of arbitrary continuous paths is asserted.

[Complete asymmetric polar test](../scripts/r940_compute_the_two_full_polar_regularity_conditions_and_the_cubic_projection_for_the_unequal_caps_and_flat_cylinder.py) · [Run 47732892213, job 146346106506, complete first and second spatial fields](https://github.com/Rogerhu12/math-research-public/actions/runs/47732892213/artifacts/16022247343), 7,893,617 bytes, SHA-256 `c57596d72e229569b1ea2a938100ed9975b78b0e39d577b46633754926b4a840`.
