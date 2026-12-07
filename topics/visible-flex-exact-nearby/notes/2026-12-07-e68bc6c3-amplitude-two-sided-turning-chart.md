# One smooth mixed-type chart on both sides of each actual turning circle

Use the locked R516/R511 parameters in the [physical R520 cap](../results/R520-complete-raw-and-gripped-cap-reflections-at-the-physical-lock.md). The annular equation is the residual-corrected self-adjoint row, including its actual zeroth-order coefficient. The two compact controls leave a full neighborhood of either material turn available. The scalar trial is given there by its local radial polynomials with analytic angular coefficients. All statements below are local in signed radial time at each of the two turns.

The negative and positive sides have the **same complete scalar potential at the turn** after one common change of coordinates and dependent variable. This includes its angular dependence. In a signed normal coordinate $X$ increasing toward the negative band, and an angle $z$ measured in physical radians, the common actual equation is
$$
 Y_{XX}-X Y_{zz}+\mathcal V(X,z)Y=0 .
$$
At the turn,
$$
 \mathcal V(0,z)=(3/2)^{2/3}U_e(z),
$$
where $U_e$ is the signed coefficient priced in the [R523 full root enclosure](2026-12-07-e68bc6c3-amplitude-turn-wave-coefficient.md). Thus the common homogeneous term in the [two-sided finite Airy kernel](2026-12-07-e68bc6c3-amplitude-matched-airy-variation.md) can be subtracted from the actual local form and added back jointly on both sides. The width used for a quantitative remainder, the variation of $\mathcal V$ away from the face, and the far-cap impedance enter separately.

## Common characteristic coordinates

Use the true common drift of [R508](../results/R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md). Its flow starting at the turn gives the angle $y$ on *both sides*. Write $t$ for signed inward material time so that $t>0$ on the hyperbolic side. The actual equation in divergence form, after one overall sign choice, is
$$
 (M u_t)_t-\partial_y(t M b^2u_y)+p u=0.
$$
Here $M>0$ is the radial flux density and $b>0$ is the positive square root of $\varkappa d/M$, with $\varkappa=-k/t$ and $d$ the actual angular coefficient of R508. The simple root of $k$ gives its positive smooth extension through zero. The new $p$ includes the full transformed physical potential and density. The angular analyticity needed here holds after a fixed shrink of the strip because the actual material coefficients have a nonzero radial leading entry there. The compact real turning circle and positivity give a common short neighborhood for both sides. Use the real increasing label $H$ given at this turn by R516, with angle period $2\pi$ and derivative bounded away from zero.

Let $Z_\pm(0,y)=H(y)$ and
$$
 (Z_\pm)_t=\pm\sqrt t\,b(t,y)(Z_\pm)_y .
$$
Take the positive square root for $t>0$ and $i\sqrt{-t}$ for $t<0$. Each equation is solved by composing $H$ with the inverse characteristic flow. To see existence on a short two-sided time interval without radial analyticity, take nested angular strips of positive width on which $b,b_y,H$ are bounded after subtracting the identity from $H$. Complex characteristics move less than $(2/3)\sup|b|\,|t|^{3/2}$. Make this less than one strip gap and $(2/3)\sup|b_y|\,|t|^{3/2}<1/2$. Picard iteration gives the flow, and its backwards equation gives the inverse on the smaller strip. On negative real $t$ the two branches are conjugate.

Set $z=(Z_++Z_-)/2$ and $t\sqrt t\,\Phi=(Z_+-Z_-)/2$. Integration gives the nonsingular identities
$$
 \Phi(t,y)=\int_0^1 r^{1/2} b(tr,y)z_y(tr,y)\,dr,\qquad
 z_t=t^2 b\Phi_y .
$$
Both are real on both sides. Angular derivatives remain continuous on smaller strips. Starting from these two identities, first obtain one more time derivative of $z$, then of $\Phi$ by differentiation under the integral. Induction gives the common radial jets through the required orders, up to the available smoothness of $b$. At zero, $z=H$ and $\Phi=2bH'/3>0$. Define
$$
 X=t(3\Phi/2)^{2/3},\qquad D=X_tz_y-X_yz_t .
$$
At $t=0$, $X_t=(bH')^{2/3}$ and $D=X_t H'>0$. By compactness this gives a full signed collar about the turn. More explicitly, $X_t>0$ there and the map $y\mapsto z$ on each constant-$X$ level has derivative $D/X_t>0$ and degree one. Its image contains $|X|<d$ for some $d>0$.

## The complete transformed row and the actual trace

The characteristic equations give exactly
$$
 X_tz_t-tb^2X_yz_y=0,\qquad z_t^2-tb^2 z_y^2=-X(X_t^2-tb^2X_y^2).
$$
These follow by using the derivative of $(2/3)X^{3/2}=t\sqrt t\,\Phi$ with the same complex square root, or by substitution in the real smooth identities. Put
$$
 A=\frac{M(X_t^2-tb^2X_y^2)}D>0,\qquad f=\sqrt A .
$$
Change variables in the weak form. Its principal part becomes $\partial_X(Au_X)-X\partial_z(Au_z)$ and its potential density becomes $p/D$. With $Y=fu$ the full signed potential is
$$
 \mathcal V=\frac{p}{D A}-\frac{f_{XX}}f+X\frac{f_{zz}}f .
$$
This formula retains the angular derivatives that enter $f_{XX}$ through the change of coordinates. The raw conormal density in $z$ equals $Au_X=fY_X-f_XY$ at $X=0$. Since $f$ and $f_X$ come from the same chart, continuity of the material displacement and conormal is exactly continuity of $Y,Y_X$ when both sides are oriented in increasing $X$. This also fixes the direction of the boundary Wronskian.

On the negative side set $s_e=2X^{3/2}/3$ and $Y_{\rm opt}=X^{1/4}Y$. Determinants of two-dimensional principal **densities** are invariant under this change of variables, hence $X^{1/4}f=(-\det M_{\rm principal})^{1/4}$, precisely the optical half-density. The two real null labels $z\pm s_e$ agree with the physical labels by characteristic uniqueness and the same value $H$ at the turn (with their order reversed at the other end). Direct differentiation gives
$$
 (Y_{\rm opt})_{s_es_e}-(Y_{\rm opt})_{zz}
 +\left[\frac{5}{36s_e^2}+\frac{\mathcal V(X,z)}X\right]Y_{\rm opt}=0.
$$
The R518 reference $5\omega^2\csc^2(\omega s_e)/36$ differs from $5/(36s_e^2)$ by a smooth bounded scalar. This proves the asserted physical coefficient identity. It compares actual local full equations. Replacing the true positive cap outside this collar by a decaying unperturbed Airy solution requires the separate cap estimates, and remains an additional quantitative step.

## The turn value directly in material jets

Let all derivatives in this paragraph be taken at fixed transported $y$ and $t=0$. Set $g=X/t=(3\Phi/2)^{2/3}$ and $g_0=(bH')^{2/3}$. The determinant identity gives $A=M b/\sqrt g$ on both sides. Since $z_t=O(t^2)$, taking two radial derivatives along a fixed $z$ introduces no angular drift term at zero. The integral for $\Phi$ gives
$$
 \Phi_t/\Phi=3b_t/(5b),\qquad \Phi_{tt}/\Phi=3b_{tt}/(7b),\qquad X_{tt}/X_t=4b_t/(5b).
$$
Substitute $f=\sqrt{M b}\,g^{-1/4}$ in the complete potential. The face multiplier and full face potential simplify to
$$
 \left.\frac{f_X}{f}\right|_0=\frac1{g_0}\left(\frac{M_t}{2M}+\frac{2b_t}{5b}\right),\qquad
 g_0^2\mathcal V(0,z)=\frac pM-\frac{M_{tt}}{2M}
 +\frac{M_t^2}{4M^2}-\frac{3b_{tt}}{7b}+\frac{3b_t^2}{5b^2}.
$$
The mixed term $M_t b_t$ cancels. For the purely radial comparator $M=1,b=\sqrt{\varkappa},p=0$, the last two terms become $-3\varkappa_{tt}/(14\varkappa)+9\varkappa_t^2/(35\varkappa^2)$. This uses the sign convention $+\mathcal VY$ on the left. In the actual geometry $M$ and $b$ contain the complete transported angular density. This recovers the earlier R523 numerator from the separate local self-adjoint chart and also specifies how to compare its sign with a potential on the right of a scalar Airy equation.
