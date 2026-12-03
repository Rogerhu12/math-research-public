# R363. The finite negative belt is an exact sine–Gordon initial-value problem with both material seam traces

**Proved exact reduction.** The whole finite-strength negative belt of R362, including its smooth nonanalytic constant-arc waist, is represented by one semilinear sine–Gordon Cauchy solution in its true material angle. Both physical second-form seam traces are explicitly recovered from this scalar solution. The Duhamel error bounds below compare with the unforced wave at the **same actual mass labels**; they do not assert that a true finite-strength seam is already circular or matched to a cap.

The only special geometric input is $a(s)=\sqrt{1+\kappa^2s^2}$, not a small-$\kappa$ approximation. The general radial Codazzi potential at the end also gives a scalar mixed equation wherever its stated hodograph is regular. It is not used through a point where that hodograph degenerates. No positive shoulder, closed cap, or full closed-family tube is claimed here.


Let the waist radius be one, $a(s)=\sqrt{1+\kappa^2s^2}$, $\tau=\arctan(\kappa s)$, with physical metric $ds^2+a^2d\theta^2$. Use the normalized moving angle $\phi$ and the finite-belt fields of [R362](R362-finite-exact-negative-belt-with-a-fixed-open-grip-and-large-normal-balls.md). Set $g=\kappa^2\sin\tau\cos\tau$, $P=Z_+Z_-<0$, $m=-M>0$. They solve
\[
 (\partial_\tau+[gI(P)\mp m]\partial_\phi) Z_\pm=-gP Z_\pm,
 \qquad m'=-g\langle P\rangle m,
 \qquad I(P)_\phi=P-\langle P\rangle.
\]
Initially $Z_+=-\rho(\phi)$, $Z_-=\rho(\phi)$, for any smooth positive, reflected, half-periodic tangent-angle curvature radius of mean one. This is an identity at the actual positive $\kappa$, not the zero-strength limiting wave.

## Elimination of the angular drift

Set $T=\int_0^\tau m(\sigma)d\sigma$, $p=-Z_+/m$, $q=Z_-/m$ and $v=gI(P)/m$. Both densities are positive, have mean one, and satisfy $p_T+[(v-1)p]_\phi=0$, $q_T+[(v+1)q]_\phi=0$. Take their genuine transported mass lifts $A,B$, initially $A=B=\theta(\phi)=\int_0^\phi\rho$, with $A_\phi=p,B_\phi=q$, characteristic velocities $v-1,v+1$ respectively. Indeed the determinant of the map $(\phi,T)\mapsto(A,B)$ is $-2pq<0$, since $A_T=-(v-1)p$ and $B_T=-(v+1)q$. Thus its local Jacobian never vanishes. The inverse obeys $\phi_A=(v+1)T_A$, $\phi_B=(v-1)T_B$, $p=1/(2T_A)$, $q=-1/(2T_B)$. Since $P=-m^2pq$, equality of mixed angular derivatives gives
\[
 T_{AB}=v_\phi T_AT_B=gm/4+(\log m)_T T_AT_B,
 \qquad \tau_{AB}=g(\tau)/4.
\]
Put $X=(A+B)/2$, $Y=(A-B)/2$. Since $X_\phi=(p+q)/2$ is the physical material-angle derivative and reflection implies $A(0,T)=-B(0,T)$, $X$ is **exactly** $\theta$, with no remaining radial gauge. $A,B$ each gain $\pi$ after the common half-period, hence $Y$ is periodic. The physical optical depth solves
\[
 \boxed{\quad\tau_{YY}-\tau_{\theta\theta}=-\kappa^2\sin\tau\cos\tau,\qquad
 \tau(\theta,0)=0,\quad \tau_Y(\theta,0)=\Phi'(\theta)=1/\rho(\Phi(\theta)).\quad}
\]
Here $\Phi$ is the increasing inverse of the initial arc-length clock. Also $\tau_Y>|\tau_\theta|$ on the genuine chart since both mass densities are positive. On each vertical material line the chart covers a single interval of $Y$ as $\tau$ increases; this follows from the reciprocal derivative identities, and gives the actual global periodic subdomain of this Cauchy solution. Ordinary uniqueness for the displayed semilinear wave identifies it there. Neither analyticity of $\rho$ nor a Fourier truncation is used.

The unforced wave is $\tau_0=[\Phi(\theta+Y)-\Phi(\theta-Y)]/2$. On the entire planar Cauchy evolution the Duhamel formula and $|\sin\tau\cos\tau|\le1/2$ give
\[
 |\tau-\tau_0|\le\kappa^2Y^2/4,\qquad
 |(\tau_Y\pm\tau_\theta)-\Phi'(\theta\pm Y)|\le\kappa^2 |Y|/2.
\]
These are uniform actual errors at the same mass labels and require no bounds on derivatives of the initial curvature. When converting them to traces on $\tau=\tau_*$, use its true level curve $Y=y(\theta,\tau_*)$, not the horizontal line of constant $Y$ or the limiting level. For example, if $0<\rho\le p_0$, then $|y-y_0|\le p_0\kappa^2 y^2/4$ where $\tau_0(\theta,y_0)=\tau_*$. The waveform may change appreciably when sampled at slightly shifted endpoints if its transitions are sharp.

## Both actual seam traces

Write the orthonormal second form in the meridional and angular **unit** directions as $\mathcal A,\mathcal M,\mathcal C$ and put $D=\tau_Y^2-\tau_\theta^2$. The true fields satisfy
\[
 Z_+=-1/(\tau_Y+\tau_\theta),\quad Z_-=1/(\tau_Y-\tau_\theta),\quad
 v_{\rm old}=-a\tau_Y/D,\quad u_{\rm old}=\kappa\tau_\theta/(aD).
\]
Since the original curvature rows are $\mathcal C=1/v_{\rm old}$, $\mathcal M=u_{\rm old}/v_{\rm old}$ and $\mathcal A=(\kappa^2P/a^2)/v_{\rm old}$, the inverse height chart $Y=y(\theta,\tau)$ gives
\[
 \boxed{\ \mathcal A=\frac{\kappa^2}{a^3}y_\tau,\quad
 \mathcal M=\frac{\kappa}{a^2}y_\theta,\quad
 \mathcal C=-\frac{1-y_\theta^2}{a y_\tau}.\ }
\]
Consequently the material coordinate rows are $II_{ss}=\kappa^2y_\tau/a^3$, $II_{s\theta}=\kappa y_\theta/a$, $II_{\theta\theta}=-a(1-y_\theta^2)/y_\tau$. Given an intended cap trace in orthonormal components on a strict negative overlap, its required wave traces are exactly
\[
 y_\theta=a^2\mathcal M/\kappa,\qquad y_\tau=-(1-y_\theta^2)/(a\mathcal C).
\]
The first function has zero mean for any cap with its regular pole or any continuation from a planar waist, by integrated Codazzi. It fixes $y$ up to its additive constant; this constant is fixed once the waist clock $Y=0$ has been chosen, or can be used as the longitudinal translation of a separately built cap chart. Equal metric and equal full second-form traces identify position and frame up to a single rigid motion via the Gauss–Weingarten system along an actual closed seam. Codazzi alone does not identify two unequal trace functions.

## A scalar mixed equation for a redesigned radial shoulder

For any positive radial $a(s)$, $K=-a''/a$, the orthonormal Codazzi equations give $(a^2\mathcal M)_s=a\mathcal A_\theta$ and $(a\mathcal C)_s=\mathcal M_\theta+a'\mathcal A$. When $\mathcal M$ has mean zero, introduce the single-valued potential $W_\theta=a^2\mathcal M$, $W_s=a\mathcal A$ with a suitable additive normalization. On a region where $\mathcal A\ne0$, put $t=\int^s a^{-2}\,ds$, $\mu(t)=K(s)a(s)^4$, $b(t)=a'(s)/a(s)$. Gauss gives $a\mathcal C=(W_\theta^2+\mu)/W_t$. The other Codazzi equality is
\[
 \partial_t[(W_\theta^2+\mu)/W_t]=W_{\theta\theta}+b(t)W_t.
\]
On inverting $t=t(\theta,W)$ the quadratic first-derivative terms cancel exactly and leave
\[
 t_{\theta\theta}+\partial_W[\mu(t)t_W]=b(t).
\]
The preceding negative model is its special case $t=\tau/\kappa$, $W=\kappa Y$, $\mu=-\kappa^2$. For a freely chosen toroidal meridian the nonzero $\mathcal A$ chart can survive a sign change where the angular row itself crosses zero. For instance the circular upper half of a surface of revolution has $a=R-r\cos(s/r)$, $0\le s\le\pi r$, nonzero constant meridional curvature, and the sign change happens at its horizontal tangent plane. Two planar geodesic end orbits would correspond to two constant $W$ walls. To make a reflected closed torus they would additionally have to lie in the same plane (or one must prove a suitable multi-reflection closure), with embeddedness and tube estimates. No such noncircular mixed-boundary solution is established here. For a positive cap meeting a true parabolic curve with $\mathcal C\ne0$ and $\mathcal M=0$ on a symmetry meridian, $\mathcal A$ vanishes by Gauss, so this particular hodograph cannot be used across that point without another chart. The mixed boundary completion and the full global tube remain open.


As a normalization check, an initially constant radius $\rho=p_*$ gives a solution independent of $\theta$ with
$$\tau_Y^2+\kappa^2\sin^2\tau=p_*^{-2}.$$
Consequently $y_\tau=p_*/\sqrt{1-p_*^2\kappa^2\sin^2\tau}$, $y_\theta=0$. The three recovered unit-frame entries are exactly those of the physical rotational patch with radius $p_*a(s)$ and vertical derivative $\sqrt{1-p_*^2a'(s)^2}$, including their signs and powers of $a$. This check also distinguishes the raw row $II_{s\theta}$, the scaled row $II_{\theta\theta}/a$, and the unit-frame entries used at a R353-type physical seam.
