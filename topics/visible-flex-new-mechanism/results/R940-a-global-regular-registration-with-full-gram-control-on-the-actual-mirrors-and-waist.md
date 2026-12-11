# A global regular registration with all three relative metric components controlled along both mirrors and the entire waist

**Proved on the actual sixteen-slab physical family.** Use the [corrected physical support fields, complete convexity cover and whole-time length enclosures](./R940-swept-material-reflections-and-the-endpoint-meridian-swap-test-every-common-comparison-tensor.md). The material domain is one closed sphere, with upper cap coordinates $0\le s\le L$, angle $\phi$ modulo $2\pi$, and the upper boundary $s=L$ identified to a single point. Reflect across $s=0$ for the lower cap. Here $L$ is the actual corrected initial long meridian length. It lies above $2.25632979916$. Put $C$ equal to the prescribed waist perimeter divided by $2\pi$.

For the two actual mirror lengths $L_i(t)$, $i=0,1$, the earlier enclosure gives
\[
 \max_{i,t}|L_i(t)-L|<1.224787\cdot10^{-7}.
\]
There is a single smooth comparison metric and a common regular material registration on the whole sphere for which **the full two-dimensional relative Gram error is below $2.036\cdot10^{-7}$ at every point of the two physical mirror meridians at every time**. The Gram error also vanishes on the whole waist and at the poles. The assertion does not cover the open regions between those curves.

## One fixed metric

Set $x=\pi s/(2L)$ and
\[
 J(s)=C\cos x\left[1+\left(\frac{2L}{\pi C}-1\right)\sin^2x\right],
 \qquad g_*=ds^2+J(s)^2d\phi^2 .
\]
The bracket is positive. At the waist $J$ is even and $J(0)=C$. At the pole, writing $r=L-s$, $J(L-r)$ is odd analytic in $r$ with derivative one at zero as a function of $r$. Thus the polar metric is smooth and nondegenerate in its Cartesian chart.

## Stretch adjustment and a global height graph

For $a_0=0,a_1=\pi/2$ let
\[
 A_i(u,t)=\int_0^u\sqrt{h_u(a_i,v,t)^2+z'(v)^2}\,dv,\qquad
 \chi(y)=10y^3-15y^4+6y^5 .
\]
Write $u_i(s,t)$ for the inverse defined by
\[
 A_i(u_i(s,t),t)=s+(L_i(t)-L)\chi(s/L).
\]
Both sides are strictly increasing in their own variables. In particular $0\le\chi'\le15/8$ and the length errors are as bounded above. At the waist $u_i=s/D+O(s^3)$ with $D=H\pi/2$. At the pole
\[
 1-u_i=\frac{r}{P\pi/2}+O(r^3),
\]
since the physical speed is $P\pi/2+O((1-u)^2)$ there and both first and second derivatives of the endpoint adjustment vanish. All expansions have the corresponding differentiated estimates through order two. Define
\[
 u(s,a,t)=u_0(s,t)\cos^2a+u_1(s,t)\sin^2a .
\]
It has $u_s>0$, $u_a=0$ on the mirrors, the same leading terms at the two ends, and maps every fixed normal angle diffeomorphically onto the full height interval.

## An angle with both desired derivatives on the actual mirrors

With the prescribed waist arc function $S_t(a)$, $S_t(0)=0$, $S_t'=\rho_t$, define
\[
 \Theta_b(s,a,t)=a+(1-\chi(s/L))(S_t(a)/C-a).
\]
This is an increasing angle lift at every $s$ and agrees with $a$ on both mirrors. For each mirror set
\[
 d_i(s,t)=\frac{(h+h_{aa})(a_i,u_i(s,t),t)}
 {J(s)\,\partial_a\Theta_b(s,a_i,t)},\qquad \lambda_i=\log d_i .
\]
All quotients are positive by the actual full-domain cover. At $s=0$ the quotients are one with no linear term. Near the pole they equal $1+O_2(r^2)$, since the true horizontal radius is $r+O_2(r^3)$ at both selected normal angles and the baseline angle differs from $a$ by $O_2(r^3)$.

For each $(s,t)$ take the time-one circle diffeomorphism $\Psi_{s,t}$ of the auxiliary smooth vector field
\[
 V(\xi)=\tfrac12\sin(2\xi)\,
       [\lambda_0(s,t)\cos^2\xi-\lambda_1(s,t)\sin^2\xi].
\]
This fixes both axes and their opposite directions. The derivative of $V$ at the two positive axes is $\lambda_i$. The derivative of the flow there is therefore $d_i$. The field is odd about both axes, and the flow preserves those reflection symmetries. Put
\[
 \Theta(s,a,t)=\Psi_{s,t}(\Theta_b(s,a,t)),\qquad
 \Theta(s,a,t)=\phi+\pi t/2
\]
where the latter equation uniquely determines $a$ as a function of the material variables. Evaluate the physical support immersion at this $a$ and the height parameter $u(s,a,t)$.

The maps $(s,a)\mapsto(u,a)$ and $(s,a)\mapsto(s,\Theta)$ have strictly positive Jacobians on the punctured cap, and both are globally one-to-one onto their coordinate ranges. Their composition gives a single material registration. At the waist the angle has vanishing first $s$ derivative and $u$ has vanishing second $s$ derivative. The reflected position is $C^2$. Near the pole $\Theta=a+O_2(r^2)$, so its horizontal position is
\[
 r n(\phi+\pi t/2)+O_2(r^3).
\]
The height has a constant and an isotropic quadratic term plus $O_2(r^4)$. The remainder estimates in polar coordinates imply a $C^2$ extension at the identified point. All inverses and flows vary continuously with the physical coefficient interpolation in the spatial $C^2$ topology. The actual images are the full closed embedded surfaces already enclosed, with the same unmarked difference of endpoint images.

## The entire relative Gram on the tested loci

On either material mirror $\phi=a_i-\pi t/2$, the corresponding normal angle is $a_i$ at every $s$, so $a_s=0$. Also $u_a=h_a=h_{au}=0$ there. The longitudinal velocity and transverse velocity are perpendicular. The longitudinal length factor is
\[
 1+(L_i(t)-L)\chi'(s/L)/L,
\]
and the transverse length factor is
\[
 \frac{(h+h_{aa})(a_i,u_i,t)}{\Theta_a(s,a_i,t)}=J(s).
\]
In the orthonormal comparison frame the relative Gram is exactly diagonal with the square of the first factor and one as its entries. For
\[
 \eta=\frac{15}{8}\,\frac{1.224787\cdot10^{-7}}{2.25632979916}
\]
its spectral error is at most $2\eta+\eta^2<2.036\cdot10^{-7}$. The opposite axes and lower cap follow by reflection. At the waist the exact identities $\Theta_a=\rho_t/C$, $\Theta_s=0$, $u_s=1/D$, $u_a=0$ give the comparison tensor everywhere. The limiting linear maps at the poles are planar rotations.

The actual waist arc positions at the endpoint are interchanged by a quarter period. Their antipodal chord differences give $\delta_{\rm mat}\ge p-q=.895$ for both orthogonal signs as in the original waist proof. The initial diameter and full normal tube must still be checked on these same physical fields. The finite mirror result controls the complete differential there, while the off-axis residual remains an independent two-dimensional problem.
