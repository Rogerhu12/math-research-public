# Two complete round hemispheres have a transversely matched three-wave infinitesimal bending through a regular mixed-curvature belt

Both entire positive disk metrics are the unit round hemisphere, with the explicit complete-cap position and normal boundary response [derived for the auxiliary Weyl realization](R940-a-thick-smooth-positive-disk-with-a-nonplanar-closed-geodesic-boundary-can-bend-at-one-fixed-metric.md). The adjoining belt passes through both signs of Gaussian curvature. The following construction matches a nonrigid infinitesimal displacement and its complete normal frame on the entire closed surface.

Take a meridional arclength $s\in[0,2L]$ between the two circular equators and set
$$
\alpha(s)=\pi/2+(L/\pi)\sin(\pi s/L),\qquad
P_s=\cos\alpha,\quad P(0)=1,\qquad z_s=-\sin\alpha,\quad z(L)=0 .
$$
Embed the belt by $X=P e_r+z e_z$. Its meridional unit tangent is $E=\cos\alpha\,e_r-\sin\alpha\,e_z$, its outward normal is $N=\sin\alpha\,e_r+\cos\alpha\,e_z$, and its positive-convention principal curvatures are $n=\alpha_s$, $k=\sin\alpha/P$. At either end $\alpha=\pi/2$, $\alpha_s=1$, $\alpha_{ss}=0$. Also $P(2L)=1$ by symmetry. The two whole outward hemispheres join with three continuous position derivatives; the resulting regular sphere encloses the axis. The Gaussian curvature changes sign at $s=L/2,3L/2$. There is no planar opening.

For $1/2\le L\le4/5$, $P\ge1-2L^2/\pi^2>0.87$, $|\cos\alpha|<0.255$ and $\sin\alpha>0.967$. Thus $X\cdot N>0.87(0.967)-0.8(0.255)>0.637$ on the belt and $X\cdot N\ge1$ on the two caps. The absolute principal curvatures are at most $1/0.87$. Every parallel at signed distance $|t|<0.60$ is regular and has positive support, so its radial projection is a covering of $S^2$ and hence a diffeomorphism. Along a fixed ray its radius has derivative $1/(N\cdot\widehat x)>0$ with respect to $t$. The full tube is single-valued, its reach is at least $0.60$, and the initial diameter is at most $2(1+L)\le3.6$.

Let $m$ be a positive integer and write the displacement
$$
V=A(s)\cos(mu)E+B(s)\sin(mu)e_\theta+C(s)\cos(mu)N.
$$
Direct differentiation of the three metric coefficients gives
$$
A_s+nC=0,\qquad PB_s-P_s B=mA,\qquad mB+P_s A+\sin\alpha\, C=0 .
$$
With $U=A/\sin\alpha$ and $W=B/P$ the reduced nonsingular belt equations are
$$
U_s=\frac{mP\alpha_s}{\sin^2\alpha}W,\qquad W_s=\frac{m\sin\alpha}{P^2}U .
$$
The whole smooth northern hemisphere mode $w=\zeta^{m+1}$ gives $U(0)=W(0)=1$, including the required normal trace. Indeed in northern colatitude $\phi$ its meridional and azimuthal components both equal $\sin\phi\,\tan^m(\phi/2)$, and its normal component is $-(m+\cos\phi)\tan^m(\phi/2)$. If $U(L)=0$, uniqueness and the even coefficients give $U(2L-s)=-U(s)$, $W(2L-s)=W(s)$. At the southern equator the true reflected hemisphere gives exactly $U=-1,W=1$. Since $\alpha,\alpha_s,\alpha_{ss}$ and the adjoining radius match, these fields and their complete first derivatives agree, including the induced normal change. Their second derivatives also agree: the only potential $\alpha_{sss}$ term arises through differentiated $C=-(mB+P_s A)/\sin\alpha$, which uses only $\alpha_{ss}$. The scalar ODE solution therefore gives a genuine $C^2$ displacement on the whole closed surface, with zero linearized strain everywhere. At $m=3$ the northern boundary velocity alone excludes an ambient rigid motion.

For $m=3$ a unique transverse zero occurs in $0.600<L<0.620$. In $x=s/L\in[0,1]$ the [complete dyadic interval source](../scripts/r940_certify_the_first_matched_angular_mode_on_a_mixed_curvature_belt_between_two_complete_round_hemispheres.mjs) encloses the three real unknowns $P,U,W$ and all three $L$-derivatives. It verifies a Picard box on every subinterval, advances by the value at the left endpoint plus its first derivative and an enclosed second derivative remainder, and covers the parameter interval by ten closed subintervals for the derivative. All basic operations round outward at $2^{-160}$; the trigonometric evaluations use Taylor remainders and Machin's formula checks the bound on $\pi$. The real endpoint values obey
$$
0.04094681\le U(1;0.600)\le0.04171469,\qquad
-0.03594303\le U(1;0.620)\le-0.03508955 .
$$
On the entire parameter interval $-3.96144308\le\partial_L U(1;L)\le-3.72568613$ and $3.54031612\le W(1;L)\le3.66557205$. Here the first argument is the normalized coordinate $x$. The sign-and-derivative certificate proves the claimed crossing. An ordinary finer evaluation puts it near $L=0.61087449$.

For a nonlinear realization of this radial metric the midpoint remains an intrinsic geodesic. If its spatial curvature stays positive, a planar midpoint curve forces its surface normal into that plane, since its space acceleration is normal to the surface. Its unit conormal is then perpendicular to the plane, and the mixed component of its second fundamental form vanishes there. Reflection produces a $C^2$ closure with the same radial metric on the other half. This reduces the symmetric nonlinear matching question to a whole boundary height function. At the round reference its degree-three derivative is precisely the scalar crossing above. A branch obtained by changing $L$ changes the target metric. The calculation proves an infinitesimal bending at a fixed metric, with no asserted finite bending, one-ppm motion or macroscopic displacement.
