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

## The fixed-metric third-order compatibility test

Use actual displacement coefficients $X_\varepsilon=X+\varepsilon V+\varepsilon^2W+\varepsilon^3Z$. Put $H_2=-dV\cdot dV/2$ and $H_3=-\operatorname{sym}(dV\cdot dW)$. At each order the new unknown displacement has linearized half-metric $H$. Writing the frequency-$p$ cosine coefficients of $H_{ss},H_{uu}$ and the sine coefficient of $H_{su}$ with the same component names, the forced ODE for the unknown coefficients is
$$
U_s=\frac{pPn}{\sin^2\alpha}W_a+f,\quad (W_a)_s=\frac{p\sin\alpha}{P^2}U+j,\quad
 f=\frac{H_{ss}}{\sin\alpha}-\frac{n H_{uu}}{P\sin^2\alpha},\quad j=\frac{2H_{su}}{P^2}.
$$
Here $W_a=B/P$ is an azimuthal scalar, not the entire second-order displacement. On the northern unit sphere $P=\sin\phi$ and $U-W_a$ solves $(U-W_a)_\phi=-p(U-W_a)/\sin\phi+f-j$. Regularity excludes its singular homogeneous solution at the pole. Thus at positive frequency the whole north cap supplies one forced boundary value, leaving the other homogeneous combination free. In the computation the latter is integrated backwards from the equator, while the regular difference is integrated forwards. This avoids subtracting a spurious polar singularity. At zero frequency an axial rigid translation fixes the height of the reflection plane.

The quadratic forcing has only frequencies zero and six. Both mid-heights vanish to within $1.8\,10^{-8}$ in the finest calculation; the sixth homogeneous midpoint response is $-4.74980453$. Its selected equatorial state $(U,W_a)$ is $(-5.95057516,0.54228199)$. The cap and belt agree in the quadratic position coefficients to $2.14\,10^{-14}$. Across three refinements the largest first derivative seam discrepancy fell from $8.50\,10^{-4}$ to $1.31\,10^{-5}$. The finest quadratic strain residuals were $6.75\,10^{-6}$ on the positive cap and $8.27\,10^{-7}$ on the belt.

At cubic order the forced midpoint coefficient at frequency three was $10.59270275,10.59270455,10.59270512$ at 320, 640 and 1280 intervals per segment. The omitted polar angle also shrank from $.004$ to $.001$. The homogeneous coefficient of the same degree at the selected fixed $L=0.610874488332284$ was $9.44\,10^{-16}$. Consequently the free regular degree-three coefficient cannot remove that residual. These are convergent numerical values rather than directed enclosures of the cubic obstruction. Their interpretation is restricted to the specified time-differentiable branch and fixed initial metric. Varying $L$ at order $\varepsilon^2$ would add $\partial_L U\,L_2$ to this return, changing the prescribed metric. The endpoint degree-nine forcing is not needed to detect the degree-three residual. [Full north-cap and belt spatial coefficients, all three refinements](https://github.com/Rogerhu12/math-research-public/actions/runs/47723769481/artifacts/16018198865) · [Source](../scripts/r940_compute_the_second_and_third_order_whole_cap_obstruction_at_the_mixed_curvature_sphere_mode.py).

## A different prescribed meridian and two complete finite-amplitude solves

On the normalized half-belt replace $\sin t$ in the angle profile by $\sin t+a\sin^3t+b(\sin2t-2\sin t)$, $t=\pi s/L$. At the candidate $a=2.0496544728760147$, $b=-.4$, $L=.30478024049442737$, numerical matching gives a linear root and a cubic projection $-6.46\,10^{-7}$ on the fine radial calculation. The corresponding original closed reference has sampled $B=3.672679$, support $.851401$, diameter $2.593122$. These figures identify a new fixed metric. The calculation does not imply that all the odd nonlinear return coefficients vanish.

The complete physical polar-coordinate finite expansion, with both positive caps and both shoulders included, produced the following independent maximum relative Gram eigenvalue errors. The imposed amplitude is the material equatorial height coefficient. At amplitudes $.005,.02,.05$ the 220-unknown field gave $.00121231,.0154814,.0711019$. All three larger amplitudes $.10,.16,.24$ exceeded $.99$. Changing the basis changed the actual embeddings. [First physical run](https://github.com/Rogerhu12/math-research-public/actions/runs/47725909864), artifact 16019851014, SHA-256 `6dd17986adbe00041d63fb4cd3d887eff2addb71189f76d04fb35f2610d01636`.

A second expansion anchors the complete first and second displacement fields and penalizes both signs of the physical focal constraint. At amplitude $.0005$ the independent coarse and fine fields yielded $1.642052924\,10^{-6}$ and $5.644823674\,10^{-8}$ respectively, with fine maximum absolute curvature $3.7352191$ and support $.8437086$. At amplitude $.002$ the fine error rose to $.000408969$ and curvature $3.861101$. Each row is one sampled field. A continuous macroscopic fixed-metric path is still missing. [Anchored physical run](https://github.com/Rogerhu12/math-research-public/actions/runs/47727019307), artifact 16019753289, SHA-256 `88db92acec48a01d6f6a4bc2ae7d48ba19075109633d35075de2a9fd4c5c4d86`.

### A short mirror half-belt limits equatorial height

Assume the material half-turn between the two copies is realized by reflection in a plane fixing the middle circle, with the embedding regular along it. The conormal to that circle points normally to the plane. Each point of the upper equator has reference intrinsic distance $L$ to the middle circle. Intersections with the upper cap cannot shorten it, since a path from the equator to the middle circle must traverse the radially parametrized shoulder. With relative metric error at most $\epsilon=10^{-6}$ put $\xi=\sqrt{(1-\epsilon)/(1+\epsilon)}$. Each induced distance $d$ is in $[\xi L,L/\xi]$. A minimizing geodesic leaves the middle circle perpendicularly. Its spatial unit tangent turns at speed at most $1/r$ if the normal tube has radius $r$. Thus its final height above the plane is between $r\sin(d/r)$ and $d$ when $d/r<\pi/2$. Take the coherent normal directed into the upper half. This holds even when the minimizing longitudes in the deformed surface differ from the original meridians.

Here $L\in(.303,.306)$ and $a\in(2.04,2.06)$, $b=-.4$ give $|\alpha-\pi/2|<.417$ from the trigonometric triangle inequality. The initial poles are separated by at least $2(1+.303\cos .417)>2.55$. The problem therefore requires $r>.255$. Across the upper equator the height oscillation is at most $L/\xi-r\sin(\xi L/r)<.0735$. Subtracting the midrange and integrating the absolute cosine shows that any real nonconstant Fourier height amplitude is bounded by $2(.0735)/\pi<.047$. This bound applies to the stated short reflection-symmetric geometry at all times. In particular the specific $.05$ to $.24$ prescriptions above cannot meet its normal-tube requirement.
