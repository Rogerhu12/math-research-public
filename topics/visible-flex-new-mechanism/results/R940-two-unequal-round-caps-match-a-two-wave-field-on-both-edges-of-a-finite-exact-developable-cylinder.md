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
