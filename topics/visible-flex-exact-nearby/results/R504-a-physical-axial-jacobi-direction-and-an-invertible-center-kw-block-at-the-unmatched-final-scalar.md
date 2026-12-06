# R504. A physical axial Jacobi direction and an invertible center–KW block at the unmatched final scalar

Take the 7232-node degree-96 balanced scalar of R497, state hash **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203**, and its two actual R484 caps at the same Dirichlet values. Keep the original two physical metric parameters and the original fixed KW profile. On the annulus use the full physical angle $\theta$, conformal meridian $\tau\in[0,T]$, $T<11.970$, and the $H^1$ norm integrating against $d\tau\,d\theta/(2\pi)$. Write $G(U)=\langle U_S\rangle-\langle U_N\rangle$ for the center gauge. There exists one real even threefold field $U$ on the annulus with
$$
 \|U\|_{H^1}<9.40925,\qquad G(U)>4.20525946,\qquad
 \|\mathcal L_{\rm raw}U\|_{(H^1)^*}<2.838703\,10^{-6}.
$$
The last estimate includes both genuine cap *derivative* graphs expressed in the annular raw-flux convention, the type-fixed R501 field and the stored frozen-KW scalar derivative. With the self-adjoint conormals of the two actual caps, the bound is $2.888503\,10^{-6}$. A unit center increment therefore costs less than $6.750364\,10^{-7}$ in the raw scalar residual. For the full fixed-profile KW column,
$$
 |\langle U,b_\kappa\rangle|>1.13737218 .
$$
In the genuine whole material border, use the normalized inputs $(U/\|U\|,0)$ and $(0,1)$ for the field and KW parameter, the normalized test $U/\|U\|$ on the scalar equation and the unscaled center gauge. This actual two-by-two block has inverse Euclidean norm less than **8.27281**. No matching of the reference normal derivatives is assumed. This pair identifies an invertible physical block before angular projection. It does not identify either of the two possible small singular directions of the separately certified $m=3,7$ material truncations. The amplitude, physical phase, the omitted field directions and their exact Schur feedback remain.

## A connection with controlled curvature and transmission

Put $r=\sqrt{2v}$, $s=\sqrt W$, $g=w^2(d\tau^2+d\theta^2)$, $\gamma=(g-dr^2)/r^2$, $p=v_\tau$, $a=v_\theta$ and $B=\nabla_g^2v-g$. The cone with metric $dR^2+R^2\gamma$ contains the graph $R=r$ with first form $g$. In the metric bundle $E=\mathbb R\oplus T_\gamma\Sigma$, identify $(y,V)$ with $y\partial_R+R^{-1}V$. Parallel transport in $R$ uses the identity under this identification; transport in a surface direction is
$$
 D_X(y,V)=(Xy-\gamma(V,X),\ \nabla_X^\gamma V+yX).
$$
This is an oriented metric connection. Its curvature on a pair of directions is zero on the scalar component and $(K_\gamma-1)[\gamma(V,Y)X-\gamma(V,X)Y]$ on the tangent component, up to the common curvature-sign convention. By R482,
$$
 |K_\gamma-1|\sqrt{\det\gamma}=w^2 r\,|F|/W^{3/2}.
$$
On each true cap the radial map into the sphere has first form $\gamma$, making $D$ flat with trivial holonomy through the included pole.

Use oriented orthonormal frames at each cut consisting of the scalar unit, the $\gamma$-meridian unit perpendicular to the cut (positive bridge time), and the positive angular unit. The isometry identifying these frames is the transmission used for $E$. The angular tangential length is the same on both sides because $v,a,w$ agree; hence the scalar–angular entries of the angular connection agree. Put $x=p/(rw)$, $z=a/(rw)$, $h^2=1-z^2$, $\sigma=\sqrt{1-x^2-z^2}$ and $C=B_{\theta\theta}$ in the orthonormal material frame. The remaining angular connection coefficient, with one common sign, is
$$
 \omega_\theta=-\frac{\sqrt{\det\gamma}}{\gamma_{\theta\theta}}\Gamma^\tau_{\theta\theta}(\gamma)
   =\frac{u\sigma+(p/r^2)C/\sigma}{h^2}. \tag{1}
$$
Indeed for $\widetilde g=g-dr^2$ its connection differs from the $g$ connection by $-r^k(\nabla_g^2r)_{ij}/\sigma^2$. Scaling by $r^{-2}$ adds $\widetilde g_{\theta\theta}(\widetilde\nabla r)^\tau/r$ to $\Gamma^\tau_{\theta\theta}$. Now $r_{\theta\theta}+u r_\tau=w^2(C+h^2)/r$, which gives (1). No angular derivative of the normal-trace discrepancy occurs.

At the two cuts in order let $\delta=|p_b-p_c|$, using the same physical orientation. The signed polar source bounds $\delta<3.212\,10^{-9},2.076\,10^{-10}$. The true cap history gives $|p|/w,|a|/w<.021$ on both sides after adding this discrepancy. Use $r>r_0=2.10$, $|u|\le1$, $\sigma>\sigma_0=.9998$, $h>h_0=.9999$. On both sides $|C|,|B_{\tau\theta}|<b_0=2.20$, by the genuine $1.02H_0$ shape price, $s<2.105$, $H_0<1$ and the measured $\delta p/w^2,\delta p_\theta/w^2$ on the two cuts. One can take $w\in(.01831,.01832),(.0097332,.0097334)$. In particular $|\delta\sigma|\le .021\delta/(r_0^2\sigma_0 w)$ and $|\delta C|\le\delta/w^2$. Equation (1) gives
$$
 |\delta\omega_\theta|\le h_0^{-2}\left[
  |\delta\sigma|\left(1+\frac{w(.021)b_0}{r_0^2\sigma_0^2}\right)+
  \frac{\delta(b_0+.021/w)}{r_0^2\sigma_0}\right].
$$
The two jumps are $<3.274527\,10^{-9},3.068317\,10^{-10}$. The R497 complete angular maximum integrated in $\tau$ is $<1.004317\,10^{-9}$ for $|F|$. With $w^2<2.966,r<2.105,W>.63157593$ the entire annular curvature integral per meridian is $<1.249269\,10^{-8}$. [Nonlinear and derivative polar discrepancies](../notes/2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.md) · [Actual cap bounds](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md) · [Actual two-cap row conversion](../notes/2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.md) · [Complete physical residual](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json)

## Global threefold marking

Begin with the oriented parallel trivialization of $E$ on the southern disk determined by an orthonormal frame at its pole. To every annular point transport that frame along its meridian from the southern boundary, obtaining an isometry $P:\mathbb R^3\to E$. It is periodic in angle. Since $D_\tau P=0$, the $\tau$-derivative of $D_\theta P$ in this parallel frame is the curvature applied to $P$. Consequently $\|D_\theta P\|_{\rm op}<d=1.576721\,10^{-8}$ throughout the annulus. Relative to a fixed true northern parallel frame the cut matrices $M(\theta)\in SO(3)$ satisfy $\|M'(\theta)\|_{\rm op}<d_N=1.607405\,10^{-8}$ including the northern jump. Every part of the construction intertwines the physical threefold action, as well as its meridian reflection when the resulting axial component is taken.

Let $P_N$ be the orthogonal polar factor of the angular mean of $M$, in the same northern trivialization. Since the mean circle-distance to a fixed point is $\pi/2$, the distance of the mean from each $M(\theta)$ is at most $\pi d_N/2$. Its singular values are within $\pi d_N/2$ of one, and its determinant is positive by a straight-line homotopy from any $M(\theta)$. Thus $\|M-P_N\|\le\pi d_N$. The polar factor intertwines the two order-three pole representations. In oriented material coordinates the tangent action is a rotation by $+2\pi/3$ at the southern pole and by $-2\pi/3$ at the north: the coordinates are respectively $e^{\tau+i\theta}$ and a multiple of $e^{-\tau-i\theta}$ near the two poles. An orientation-preserving three-dimensional intertwiner must send the positive scalar axis at the south to the **negative** scalar axis at the north. If it preserved that axis its induced two-plane map would be orientation preserving and could not conjugate the two opposite rotations.

For a global map use outward northern time $t\in[-1,0]$, cut at zero. In the flat northern trivialization put $P=P_N\exp((1+t)\log(P_N^{-1}M(\theta)))$, continuing by $P_N$ further toward the pole. This is continuous and piecewise smooth. The logarithm power series for matrices within $\pi d_N$ of identity gives $\|\log(P_N^{-1}M)\|\le2\pi d_N$ and $\|\partial_\theta\log(P_N^{-1}M)\|\le2d_N$. The exponent is skew, so the differential of its exponential at a skew matrix has operator norm at most one, by the integral product formula with orthogonal factors. On this collar $\|D_tP\|\le2\pi d_N$, $\|D_\theta P\|\le2d_N$. No cutoff is needed on the south.

Define $n=P^{-1}(1,0)$ with image in the unit sphere. On any one of the pieces
$$
 dn(X)=P^{-1}(0,X)-P^{-1}(D_XP)n .
$$
In unit $\gamma$ norm the relative error is less than $.0001$. To check the annulus, its smallest metric length per unit coordinate vector is $w\sqrt W/r^2$. The global bound $|u|<1.001$ and the southern join $w>.99$ at material time in $(4.63,4.64)$ give $w>.0024$ everywhere. On either interval between successive listed points (south cut, southern join, northern cut) use the maximum of the two endpoint logarithmic cones, bounded below by their geometric mean times $e^{-1.001L/2}$ on an interval of length $L$. The two coarse lower bounds are $.01320,.00249$. The annular relative length error is thus $<.000036631$. On the northern interpolation collar $w>w_{\rm cut}/e$, $r<2.15$, $\sqrt W>2.069$ by the true cap estimates. The relative length error is $<.000083077$. On the other cap regions it vanishes. [Metric derivative and true southern clock](R490-a-uniform-optical-chart-on-the-entire-848-node-R487-scalar-annulus.md) · [Final physical radius transfer](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) · [Uniform true end interiors](../notes/2026-12-06-e68bc6c3-R487-low-schur-true-green-polar-support.md)

In each smooth piece $n$ is a positively oriented local diffeomorphism. At a seam the common angular derivative is nonzero and both side Jacobians have the same orientation, so the one-sided inverse function theorems give a local homeomorphism across the seam. In detail, straighten its common image arc by a smooth target chart; each one-sided map covers a neighborhood on its own side of that arc, and the positive determinants place the two interior half-neighborhoods on opposite sides. The same conclusion holds at both regular poles from the flat spherical caps. A local homeomorphism from a compact connected sphere covers its target sphere, and the target is simply connected. This proves $n$ is a global degree-one marking. Write $g_D=n^*g_{\mathbb S^2}$ on the pieces. Its length relative to $\gamma$ is everywhere within $1\pm.0001$, with their matching tangential traces. This round comparison on the unmatched input is separate from R502's smooth uniformization of a truly closed augmented root.

## The full weak Jacobi direction

Take the vector $E=P e_0=(y,V)$ where $e_0$ is the positive scalar pole axis in the original southern frame. Thus $y=e_0\cdot n$ is a round height in the developed coordinates. Put $U=ry$ on the annulus. Define the one-form $\ell(X)$ by taking the cone inner product of $E$ with the graph tangent $T_X=dr(X)\partial_R+X$. For $D_X E=(e_X,G_X)$,
$$
 dU=\ell+r e,\quad \nabla^g_X\ell(Y)=b(X,Y)h+\langle D_XE,T_Y\rangle,\quad
 U-\langle dv,\ell\rangle=s h ,
$$
where $\nu$ is the outward cone unit normal, $h=\langle E,\nu\rangle$, $b$ is the second fundamental form with $B=s b$. Indeed $\operatorname{Hess}_{\rm cone}(R^2/2)=g_{\rm cone}$ and the tangential part of $r\partial_R$ is $\nabla_gv$. These give all three identities. In the pure case $E=(y,\nabla^\gamma y)$ the same cone Hessian calculation gives, for arbitrary $y$,
$$
 D\mathcal N[ry]=rW^{-3/2}\operatorname{cof}_g B:(\nabla_\gamma^2y+y\gamma)-F W^{-2}\nu(Ry).
$$
For the transported field the more useful identity needs only its **first** connection derivative. With $A=W^{-3/2}\operatorname{cof}_gB$ and $V_0=2KW^{-3/2}+3FW^{-5/2}$, $\mathrm{div}_g A=V_0\nabla_gv$ by R476, so
$$
 (\mathrm{div}_g A\nabla-V_0)U
   =\mathrm{div}_g(A r e^\sharp)+ A:\langle DE,T\rangle-FW^{-2}h . \tag{2}
$$
Use $|e_\theta|,\|D_\theta E\|\le d$ and $D_\tau E=0$ on the annulus. Its material coordinate tangents are mutually orthogonal of length $w$, so $|\ell|_{\rm coord}\le w$ and $|A:\langle DE,T\rangle|\,w^2\le\|A\|_{\rm op}w d$. Let $A_0=(8.151067+1.140087)/(.63157593)^{3/2}$, $C_0=(1.885\,10^{-9})/(.38823342(.63157593)^{3/2})$. These bound $\|A\|$ and the corrected angular coefficient, respectively, on the full annulus. Testing (2), integrating the $\ell$ contribution but keeping $re$ and the corrected coefficient in weak form, bounds the volume dual by
$$
 \sqrt{T}\left\{\left[A_0 r_{\max}d+C_0(w_{\max}+r_{\max}d)\right]^2+
       \left[A_0 w_{\max}d+w_{\max}^2 F_{\max}/W_{\min}^2\right]^2\right\}^{1/2}
 <2.821567\,10^{-6}
$$
using the unrounded $d$, $w_{\max}<1.722$, $r_{\max}<2.105$. Also $\|U\|_{H^1}\le\sqrt T(r_{\max}^2+(w_{\max}+r_{\max}d)^2)^{1/2}<9.40925$.

## The actual raw cap equations, and the self-adjoint comparison

At a cut decompose $V$ into its angular tangential and positive normal components $V_t,V_n$ in the orthonormal $\gamma$ frame. The material components of the one-form are
$$
 \ell_\theta=w(z y+h V_t),\qquad
 \ell_\tau=w(xy-xz V_t/h+\sigma V_n/h).
$$
For fixed $E$ identified through the cut, $\ell_\theta$ agrees identically. The change of $\ell_\tau$ is at most $\delta[1+|z|/h+|x|/(\sigma h)]/r$. For the true southern parallel section its exact cap solution has trace $U_c=r y_c$ and derivatives $\ell_c$. In the north use the exact parallel $P_Ne_0$ as comparison. The annular section there is within $\Delta=\pi d_N$ of it, and its angular connection derivative differs by at most $d_N$. Thus
$$
 \|U-U_c\|_{H^{1/2}_\theta}\le \|U-U_c\|_{H^1_\theta}
 \le \sqrt{(r_{\max}\Delta)^2+
        [w_N(1+|z|)\Delta+r_{\max}d_N]^2}<1.117054\,10^{-7}.
$$
The weak angular circle uses $d\theta/(2\pi)$. Each parallel cap $r y_c$ is the variation by translation of the center along its symmetry axis, so it solves both the cap Jacobi equation and the raw linearized Dirichlet graph with the differentiated mean. This also follows from the negative $d_0$ chart's full derivative and its local uniqueness. The northern pole interpolation above was used for the global round marking; the weak estimate here applies the **exact** cap Dirichlet graph to the full actual trace difference.

On a cap-axis solution the raw annular graph uses the annulus coefficients $D_b=C_b/W_b^{3/2}$ and $S_b=-B_{\tau\theta,b}/W_b^{3/2}$ on its true cap derivative $(\partial_\tau U_c,\partial_\theta U_c)$. Hence the conormal jump bounded at either cut is the row $(D_b,S_b)$ times the preceding difference of the two pullback one-forms. In the north include $w_N\Delta$ in that covector difference, and apply the entire northern raw graph to $U-U_c$, using the norm $<.144$ from the rational true cap proof. The row norms are bounded by $4.40/(4.40)^{3/2}$, since $|C_b|,|B_{\tau\theta,b}|<2.20$ and $W_b>4.40$. With outward signs in their own two cap clocks, the absolute weak boundary bounds before trace normalization are $<7.438\,10^{-10},1.636796\,10^{-8}$. The annular trace to either $H^{1/2}$ cut has norm $<1.00001$, by minimizing the $H^1$ energy independently on two intervals of length $>5.9$ abutting the cuts. Adding these bounds to the volume price yields $\|\mathcal L_{\rm raw}U\|<2.838679\,10^{-6}$ before the frozen-KW derivative. The latter costs $<2.655\,10^{-12}\|U\|_{H^1}$, giving the bound in the statement.

If the symmetric form uses the actual cap conormal instead of the annular raw one, add at either cut
$$
 w_{\rm cut}\left[\frac{\delta/w_{\rm cut}^2+\delta_1}{4.40^{3/2}}+
           4.40\frac{3(.021)\delta}{w_{\rm cut}4.40^{5/2}}\right],
 \qquad \delta_1=|\partial_\theta(p_b-p_c)|/w_{\rm cut}^2 .
$$
Indeed these are the changes of the radial and mixed coefficients times a covector of norm at most $w_{\rm cut}$. For the northern remaining trace both the true and raw graphs have norm $<.144$. Use $\delta_1<.000014227,.00000019704$, respectively, with the same trace factors. The resulting full weak cost is $<2.888503\,10^{-6}$ including the frozen-KW derivative. [Full real and complex polar operators](../notes/2026-12-06-e68bc6c3-R487-low-schur-rational-polar-strip.md) · [R501 convention](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [Actual frozen KW derivative](R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md)

## Center gauge and frozen physical KW pairing

The true $\gamma$-distance from either pole to its cut is at most $L_i=w_i/(.9997r_i)$ along a meridian, since $\gamma\le g/r^2$ and $r_i$ is the true cap lower radius. Take $r_S=2.10218586,r_N=2.10317612$. The southern exact height is at least $1-L_S^2/2$, the northern one at most $-(1-L_N^2/2)$; there the transported $y$ differs by at most $\Delta$. This proves $G(U)\ge\sum_i r_i(1-L_i^2/2)-r_{\max}\Delta>4.20525946$.

For the KW source the volume weak pairing reduces exactly, in absolute value, to
$$
 |\langle U,b_\kappa\rangle|
 = \left|\int y Z\,d\mu_\gamma\right|,\qquad
 d\mu_\gamma=\frac{dA_\gamma}{2\pi},\qquad Z=-a_0\chi F_0,\quad a_0>1.99947 .
$$
In fact the physical weak column is $\pm w^2\sqrt W\,Z/r^4$. The corresponding area density is $w^2\sqrt W/r^3$, and $\chi=0$ throughout both caps. Use the **material integral** part of R503: $\operatorname{Var}_\gamma(F_0)>.59809448$ and $\mathcal D_\gamma(F_0)<1.64342564$. Its independent actual scalar and metric boxes and cap integrations include this unmatched joined reference. The R503 conclusion about the multiplier at a true closed root is not used. With $\epsilon=.0001$, $\operatorname{Var}_D(F_0)\ge(1-\epsilon)^2\operatorname{Var}_\gamma(F_0)$ and $\mathcal D_D(F_0)\le(1+\epsilon)(1-\epsilon)^{-1}\mathcal D_\gamma(F_0)$, by the two singular values of the marking. Thus $6\operatorname{Var}_D-\mathcal D_D>1.94409484$. In the exact round metric $g_D$, the only threefold-invariant degree-one component is the height $y$, $\int y^2d\mu_D=2/3$, and spherical degrees at least two have eigenvalues at least six. Their orthogonal expansion gives
$$
 \left|\int F_0 y\,d\mu_D\right|\ge\sqrt{(6\operatorname{Var}_D-\mathcal D_D)/6}>.56922386 .
$$
Since $\int |y|d\mu_D=1$, the change to $d\mu_\gamma$ costs at most $(1-\epsilon)^{-2}-1$. The caps and first/last half-unit of material time have total normalized area $<.000187$ by the R502 cap and taper area bounds. As $|F_0|,|y|\le1$, inserting $\chi$ costs at most that number. Therefore $|\int\chi F_0y\,d\mu_\gamma|>.56883683$, yielding the stated **actual linear** coupling. [Threefold round spectral estimate and taper area](R502-a-uniform-threefold-axial-field-and-two-energy-tests-for-the-physical-border.md) · [Frozen profile material variance and energy](R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md)

The unnormalized block has the form $\left(\begin{smallmatrix}\langle U,\mathcal L_{\rm raw}U\rangle&\langle U,b_\kappa\rangle\\G(U)&0\end{smallmatrix}\right)$ and absolute determinant $>4.78294514$. The two-cut trace estimate gives $|G(U)|<1.415\|U\|_{H^1}$, so $\|U\|>2.97191$. After normalizing $U$ on both sides the two off-diagonal magnitudes exceed $.12087820,.44692864$ and the upper-left magnitude is below $9.552\,10^{-7}$. Inverting this two-by-two matrix and bounding the diagonal correction by its absolute value gives the claimed normalized inverse. This is an available physical Schur pivot. To close an augmented inverse its complementary rows and columns and their feedback must still be controlled. [Low material singular count and gauge residuals](../notes/2026-12-06-e68bc6c3-R487-low-schur-complete-material-border.md) · [Directed complete scalar prices](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-axial-column.mjs) · [Receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-axial-column-receipt.json)

## Adjoint and physical control feedback

For the same tested row, the [full adjoint and physical metric variation](../notes/2026-12-06-e68bc6c3-R487-low-schur-axial-border-feedback.md) gives $\|\mathcal L_{\rm raw}^*U\|<.000050441$, $|\langle U,b_\eta\rangle|<.000512027$ and $|\langle U,b_\lambda\rangle|<.000044018$. These are unscaled amplitude and compact metric parameters at the actual unmatched reference. Thus the KW entry of the invertible two-by-two block gives explicit small feedback on the remaining scalar and physical control directions.

## Signed nonlinear forcing on this direction

With the actual nonlinear polar raw fluxes and zero auxiliary parameter, the full source on this axial test is below $2.105886\,10^{-16}$ including every angular mode. Relative to the unscaled R504 KW column the direct forcing is below $1.851537\,10^{-16}$. The exact cut-spin derivative and the quadratic northern holonomy error give this sharper source price. [Complete signed identity and polar convention](../notes/2026-12-06-e68bc6c3-R487-low-schur-signed-axial-compatibility.md)

## Physical return response of the axial center direction

On the actual measured material section the full raw return derivative of a unit center increment in this direction is below $1.775215\,10^{-6}$ in normalized angular $L^2$ and below $1.502118\,10^{-5}$ in supremum norm. The two-leg transport includes the conjugacy endpoint traces explicitly. [Physical variation, signed itinerary and directed prices](../notes/2026-12-06-e68bc6c3-R487-low-schur-axial-return-response.md)

## Center, KW and measured physical phase in one block

Including the scalar constant as a third physical column gives an actual three-by-three restricted block with absolute determinant above $.04194594$ and inverse below $27.14828$ in its three scalar coordinates. The phase row here is the frozen functional $\langle\delta R/R'\rangle$ evaluated on the complete material return. [Inputs, physical norms and inverse](../notes/2026-12-06-e68bc6c3-R487-low-schur-center-kw-phase-block.md)

## Joint positive metric and actual weak area test

Adding R507's southern collar and the fixed weak test $W_b^{3/2}$ gives a four-dimensional physical restriction at the unmatched scalar. The crossed KW and metric minor has absolute value above $.22457842$, including the multiplier contribution to the area row. The full determinant is above $.00828238$ and the inverse in the four physical coefficient coordinates costs less than $2620.75$. [Complete joint weak and phase block](../notes/2026-12-06-e68bc6c3-R487-low-schur-positive-mean-four-border.md)
