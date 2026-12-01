# Resolving cubic solvability over the entire interval of meridian widths

Fix the exact even ground at the isolated coefficient $b_*$ of the [twofold quartic](R935-a-unique-twofold-calibration-and-a-second-order-bending-of-the-whole-quartic.md). Write $S=1-z^2$, $R_\ell=\ell\sqrt{b_*+(1-b_*)z^2}$, $\rho_\ell=\sqrt S R_\ell$ and $X_\ell=(\rho_\ell\cos p,\rho_\ell\sin p,z)$. Each positive $\ell$ specifies its own material tensor $g_\ell=dX_\ell^\top dX_\ell$. The [width separation](R935-selecting-a-meridian-width-from-the-full-cubic-response-of-a-closed-bending-mode.md) gives $\mathcal C(\ell)=a/\ell^2+c+d\ell^2$. Its normalization is the same as that of the width-one directed stress.

## The inverse-square coefficient vanishes exactly

Work first at width one, with $P=\operatorname{diag}(1,1,0)$. Consider the auxiliary equation $\mathcal L_X U+dU^\top P\,dU=0$. Put $U=(Y-\rho e_r,H)$ with $Y$ taking values in the horizontal plane. Its three components are
$
 |Y_p|=\rho,\qquad H_p=-Y_z\cdot Y_p,\qquad
 2H_z=\rho'^2-|Y_z|^2 .
$
Compatibility of the last two rows is $Y_{zz}\cdot Y_p=0$. Write $Y_p=\rho T(\theta)$, $T=i e^{i\theta}$, and use the inverse bearing coordinate $p=\Pi(z,\theta)$. With $T_\theta=-e_r$ set $Y_{zz}=\lambda T_\theta$. Differentiation in $p$ gives $\lambda\theta_p=\rho\theta_z^2-\rho''$ and $\lambda_p=\rho\theta_{zz}+2\rho'\theta_z$. Substitution of $\theta_z=-\Pi_z/\Pi_\theta$, $\theta_p=1/\Pi_\theta$ and the ordinary inverse second derivative cancels the quadratic terms, leaving the **linear** equation
$
 \rho\Pi_{zz}+2\rho'\Pi_z=\rho''\Pi_{\theta\theta}.
$
Conversely this equation makes the $p$ derivative of $Y_{zz}-\lambda T_\theta$ vanish. For the construction below both terms transform through a rotation of $2\pi/m$ under the same material shift. The only constant plane vector with that symmetry is zero.

Let $a$ be the exact regular ground of order $m\ge2$, $v=m-1/m$, $g=-va/\rho$ and $c=-(\rho a'+(m^2-1)\rho'a)/m^2$. The original ground equation gives $c'=-\rho'a'$ and $\rho g''+2\rho'g'=-m^2\rho''g$. Thus
$
 \Pi(z,\theta)=\theta+t g(z)\sin(m\theta)
$
is an exact solution, with a positive bearing derivative whenever $|t|m\sup|g|<1$. With its inverse $\theta$ the actual position and height potential are
$
 \begin{aligned}
 Y&=\rho e^{i\theta}+\frac{tm\rho g}{2}
 \left(\frac{e^{i(m+1)\theta}}{m+1}+
             \frac{e^{i(1-m)\theta}}{1-m}\right),\\
 H&=t c\cos(m\theta)+t^2\left[
 -\frac12\int_0^z a'(x)^2\,dx+\frac{mgc}{4}(\cos(2m\theta)-1)\right].
 \end{aligned}
$
Indeed $Y_\theta=\rho T\Pi_\theta$. At a fixed material bearing the tangential component of $Y_z$ is $t[m^2(\rho g)'/(m^2-1)-\rho g']\sin(m\theta)=tmc\sin(m\theta)/\rho$. Integrating $H_\theta=-Y_z\cdot Y_\theta$ fixes both nonzero angular coefficients above. On $\theta=p=0$ one has $Y=\rho+ta$. Hence $H_z=-t\rho'a'-t^2(a')^2/2$ there, fixing the constant of integration. The closed one-form now gives the radial equation at every bearing. At load zero $\partial_t U$ equals the given $V$: differentiating the horizontal tangent gives $-v a\sin(mp)e_r$, the centered horizontal primitive is the prescribed threefold or twofold field, and the vertical velocity is $c\cos(mp)$.

There is no polar singularity. Put $\zeta=n_x+in_y$, $\delta=\theta-p$, $w=\zeta e^{i\delta}$, $G=g/S^{m/2}$ and $C=c/S^{m/2}$. The inverse equation $\delta=-tG\operatorname{Im}(w^m)$ is analytic in the two polar disk coordinates, including their centers, by its strictly positive derivative. In $Y$ the two higher terms use $w^{m+1}$ and $S\bar w^{m-1}$, with analytic radial factors. In $H$ the angular terms use $\operatorname{Re}w^m,\operatorname{Re}w^{2m}$ and $S^m$. Also $a'(z)^2=S^{m-1}[-(m+1)zA+SA']^2$ for $a=S^{(m+1)/2}A$. Its ordinary radial primitive is analytic through both poles. This proves the auxiliary equation to every order within its positive-clock range.

Its cubic Taylor equation is exactly the pure horizontal contraction of the order-three expansion in spatial coordinates. To see the scaling directly, let $L=\operatorname{diag}(\ell,\ell,1)$, $P_\ell=L^{-1}L^{-T}$. The first and second fields used for width $\ell$ are $\ell L^{-T}V$ and $\ell^2 L^{-T}W(P_\ell)$, where $\mathcal L_XW(P_\ell)=-dV^\top P_\ell dV$. The width-$\ell$ stress weight is $\ell^{-1}$ times the original. Therefore the coefficient of $\ell^{-2}$ in that scalar is precisely the order-three solvability functional with $P$ the horizontal projector twice. The displayed all-order solution makes it zero. At the true twofold root the forced fourth channel is invertible; the difference of the axisymmetric gauges is rigid and contributes a term in the range of $\mathcal L_X$. In other possibly resonant secondary channels this argument selects the specific second-order solution just constructed. Consequently the twofold cubic is exactly $c+d\ell^2$. A small nonzero inverse-square coefficient of a finite integration cannot produce a second very narrow positive width.

This calculation also gives a genuine Euclidean trial on the original new material. The closed spatial body $(\ell Y,z+\ell^2 H)$ has
$
 d(\ell Y,z+\ell^2 H)^\top d(\ell Y,z+\ell^2 H)
   =g_\ell+\ell^4 dH\otimes dH .
$
The pointwise relative spectral excess is $\ell^4|dH|_{g_\ell}^2$. A truncated binary ground generally has an additional compatibility error, and the full Euclidean three-component metric must be evaluated on its actual analytic positions.

## A certificate on a compact interval

Put $t=\ell^2/(1+\ell^2)$. The quadratic
$$
 P(t)=a(1-t)^2+c\,t(1-t)+d\,t^2
     =t(1-t)\mathcal C\!\left(\sqrt{t/(1-t)}\right)
$$
has the same sign as the stress for every $0<t<1$. For three distinct rational widths $w_i>0$, $x_i=w_i^2$, the numbers $y_i=x_i\mathcal C(w_i)$ enclose the ordinates of $a+cx+dx^2$. Invert the three rational Lagrange interpolation formulas with interval ordinates to enclose each of $a,c,d$. Every published width measurement, including an independently established enclosure at unity, can be used in any triple. Intersecting all coefficient enclosures retains the exact polynomial. The exact identity $a=0$ additionally reduces the calculation to affine interpolation of $\mathcal C(w_i)$ in $w_i^2$. A negative measurement below and a positive measurement above then isolate the sole positive width if the enclosed slope is positive. The sign of $c+d w^2$ at an intermediate rational $w$ tightens the bracket without resolving another boundary problem.

The Bernstein coefficients on $[0,1]$ are $(a,c/2,d)$. The interval de Casteljau subdivisions enclose every true restricted polynomial and its derivative. A cell with three strictly positive or three strictly negative coefficients has that sign everywhere. At a fixed parameter a sign follows directly from a single Bernstein evaluation. Opposite signs at two interior parameters prove a true zero between them. A signed derivative throughout that cell proves uniqueness there. A finite complete sign cover with one sign excludes the specified first velocity through third order at all positive widths with the regularity of the original [cubic stress theorem](R935-a-signed-continuum-cubic-solvability-test-and-two-physical-third-order-fields.md). An unresolved cell is retained with both interval endpoints. A certified zero supplies a global third-order correction when the signed sixth-mode test in the width result also closes. Neither branch of this test gives a uniform $10^{-6}$ lower bound. It concerns the exact isolated root and the designated first velocity.

## Integrated interval enclosures with varying ground error

The signed integration uses the same polar-regular variables as the width-one test. In the expressions for the regular trial integrand and the fourth-mode error, replace $R$ by $R_\ell$ and $T$ by
$$
 T=-zR_\ell +\ell^2(1-b_*)S z/R_\ell .
$$
The combination $L=(S T'+zT)/R_\ell$ and the signed fourth-mode energy form are unchanged. A valid polynomial trial for the regular fourth field takes the saved two real coefficient lists $W_-,W_+$ as exact binary rationals and combines them as $W_-/w_i+w_iW_+$ in rational arithmetic. Any discrepancy of this trial from the actual fourth solution is charged by its weak residual. No precision in a floating solve is assumed.

Let the exact ground values in a radial cell be $A_0(z)+u(z),B_0(z)+v(z)$, with the independent simultaneous bounds $|u|\le e_A$, $|v|\le e_B$ from the original ground comparison. For the trial integrand $\Phi(z,A,B)$, fix $b_*$ within the already established interval. Along the segment from $(A_0,B_0)$ to $(A_0+u,B_0+v)$ the mean-value formula bounds
$$
 |\Phi(z,A_0+u,B_0+v)-\Phi(z,A_0,B_0)|
 \le\sup |u\,\Phi_A+v\,\Phi_B| .
$$
We enclose this directional derivative with the same cell ranges and the two independent nuisance intervals. No differentiability of the unknown errors $u,v$ is needed. The ordinary midpoint quadrature is applied only to $\phi_0(z)=\Phi(z,A_0(z),B_0(z))$ with $b_*$ held fixed. For a cell with half-width $h$ its true average lies in $\phi_0(z_c)+(h^2/6)\phi_0''(\mathrm{cell})$, using the integral of the first derivative term and the positive second-order Taylor remainder kernel. Adding the nuisance error gives a signed enclosure of the integral of the true-ground trial functional. For the other three quantities the independent whole-cell bounds from the original method apply directly. In particular the missing signed fourth-mode solution contributes at most $16\sup|U|(\sup|Y|+\sup|Z|)$ over the full meridian. These inequalities also hold when a computed field is a poor trial and the final coefficient signs remain unresolved.

## Diameter and the relevant reach condition at a compatible width

An interval of candidate widths may be carried directly into the ordered-ball certificate on the exact ground by interval substitution in the quartic divided differences. The three elementary axial and polar upper bounds for the reach of the middle image are
$$
 \operatorname{reach}(X_\ell)\le\min\left\{\ell^2,\ \ell\sqrt{b_*},\
 \frac{\sqrt{b_*}}{\ell(1-2b_*)}\right\}.
$$
Indeed near either pole $z=\pm(1-r^2/(2\ell^2)+O(r^4))$ in horizontal distance $r$. At the equator the meridian derivative vanishes and the two absolute principal curvatures are $1/(\ell\sqrt{b_*})$ and $\ell(1-2b_*)/\sqrt{b_*}$. The middle image also has $D_{\rm mid}\ge\ell/\sqrt{1-b_*}$ because the largest horizontal diameter of the circular sections has that value. In particular if $\ell^2>10\sqrt{b_*(1-b_*)}/(1-2b_*)$, the equatorial curvature already violates the one-tenth threshold based on the middle diameter. For a motion starting at the middle, use the previously proved exact $D_{\rm mid}$ in its relative reach threshold. For a motion starting at a noncircular endpoint, every phase including the middle uses that endpoint's diameter. The two normalizations can differ.

The separate physical continuation keeps the chosen binary tensor, its actual source fields, and the two complete images of each conjugate trajectory. A sign calculation at the exact $b_*$ does not identify that binary surface. The material registration, curvature, ordered ball gaps and full Gram matrices on a released trajectory must be read from the same physical positions.

## Actual end diameter from support directions and angular interpolation

At fixed $z$ the declared endpoint coordinate functions are finite real Fourier polynomials. On a rational radial slab let $s_{jk}$ bound the absolute values of the already combined sine and cosine coefficients of coordinate $j$, counting each real term once. Then $M_j=\sum k^2s_{jk}$ bounds $|\partial_{pp}X_j|$ with $p$ measured in radians. Between consecutive bearing nodes at distance $\Delta p$ the displacement from their linear interpolation is at most $M_j\Delta p^2/8$ in that coordinate. This follows by integrating the positive Dirichlet Green function on a segment with zero endpoint values. The two polar endpoints also satisfy the bound. Consequently slabs of bounded coordinates at the bearing nodes, expanded by these errors, enclose the support of the entire continuous image in every direction: for each such direction the maximum of the linear interpolant occurs at one of its two endpoints. It suffices to bound the widths of this finite union of boxes. All contributions of the frozen higher polar fields are included before taking the angular derivative bound.

To avoid a quadratic search in these boxes take the signed cube-face direction set $(K,i,j)$, $|i|,|j|\le K$, with all face permutations and symmetries. For any unit direction $n$, scale it onto the corresponding cube face at radius $K$ in the maximum norm. Rounding the two free face components gives a vector $v$ whose distance from that scaled direction is at most $1/\sqrt2$. Their scalar product is positive for $K\ge2$. Since $|v|\ge K$, the sine of the angle between them is at most $1/(\sqrt2 K)$ by orthogonal projection of $v$ onto the line along $n$. For a true diameter chord choose $n$ parallel to it. Its length is therefore at most
$$
 \frac{\max_v \operatorname{width}(v)/|v|}
 {\sqrt{1-1/(2K^2)}} .
$$
Here $\operatorname{width}(v)$ is the range of the unnormalized linear functional $v\cdot X$. This gives an upper bound independent of any sampled longest pair. The actual solver retains the smaller applicable upper enclosure and reevaluates both normal-ball orders and absolute principal curvatures at one tenth of that radius-normalizing diameter. Any interval vertices used to estimate material discrepancy still belong to fixed common end labels.

## A material angle as an additional spatial search variable

Write the second endpoint as $Q_\alpha Y(R_{-\alpha}n)$, with the full common image rotation absorbed in the end registration. For an active end material label let $n'=R_{-\alpha}n$ and $K(n')=-e_z\times n'$. Then $\partial_\alpha Y(R_{-\alpha}n)=dY_{n'}K(n')$. Both real tangent components are taken in the same spherical chart as the sampled position. In a signed chord witness this term is contracted with the terminal chord direction and both endpoints are varied. In a fixed-weight handedness witness the derivative is its weighted centered residual paired with these terminal velocities, using the chosen optimizing registration. A switching optimal rigid pose need not give a differentiable true minimum, so every candidate repeats both actual registrations.

For the full-surface geometric quantities, the second image is a rigid motion of the first image at the corresponding load. A common raw-label set can thus supply the geometric model independently of angle for both legs. In material coordinates those labels on the second leg are $R_\alpha n$. Their Gram eigenvalues remain the same because the frozen $g_\ell$ admits the angular isometry. The angle update is coupled to the actual spatial Cartesian and load columns, and every selected trial is then checked on both fixed material grids at its *new* angle. A separate whole-time polynomial bound at held material points retains the finite spatial scope of that calculation.
