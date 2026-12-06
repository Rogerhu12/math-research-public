# Convex two-sided Gauss steps and the solid angle of the hard boundary constrain the squared radial distance

Let $f=|Y|^2/2$, $r=\sqrt{2f}$, $p=\nabla f$, and $w=\sqrt{2f-|p|_g^2}$. In a $g$-orthonormal frame write $A=\nabla^2 f-I$, $j=\operatorname{tr}A$ and $d=(A_{11}-A_{22},2A_{12})$. The virtual second form is $A/w$ and the squared radial-distance equation is $\det A=K w^2$. The target support and absolute-curvature limits below are $\rho=.955$ and $B=1/\rho$. Actual curvatures must still be measured on the final physical map.

## The whole virtual curvature window is convex in the scalar unknown

The inequalities $w\ge\rho$ and $\|A\|_{\rm op}\le Bw$ are equivalent to the existence of $t$ with

$$
t\ge\rho,\qquad t^2+|p|^2\le2f,\qquad |j|+|d|\le2Bt.
$$

These are second-order cone constraints on the zero-, first- and second-order scalar data and $t$. If $\det(A/w)=K$, the two principal curvatures also give $|j|\le(B+K/B)t$ and $|d|\le(B-K/B)t$ for the choice $t=w$. At a positive-curvature point let $\sigma$ be the sign of the sum of the two initial signed principal curvatures. A continuous exact isometry preserves that sign. Its data satisfy $\sigma j\ge\sqrt{|d|^2+4Kt^2}$. These three additional inequalities are necessary relaxations when $t$ is allowed to vary. The shape constraints apply to an exact isometry of this fixed $g$, or to its convergent fixed-metric limit with the needed connection control. A tolerance on the three Gram entries alone does not bound their derivatives. A constrained solve that finds only such a $t$ has not established the scalar Gauss equality at the true $w$.

## Two-sided true Gauss error from a cone step

At an actual positive base $(f_*,p_*)$ take its support $w_*>0$. Concavity of the square root and the quadratic term gives $t\le w\le W$, where

$$
W=w_*+\frac{f-f_*-p_*\cdot(p-p_*)}{w_*}.
$$

For $K\ge0$ put $L=\sigma j$ and $R=|(d,2\sqrt K\,w)|$. At $K=0$ choose the sign of the current trace. For any unit vector $a=(a_h,a_v)$ with $a_v\ge0$, the pair of convex conditions

$$
|(d,2\sqrt K\,W)|\le\sigma j+e,
\qquad \sigma j\le a_h\cdot d+2a_v\sqrt K\,t+e
$$

gives $|L-R|\le e$. One can use the direction of the current vector $(d_*,2\sqrt K\,w_*)$ for $a$. For $K<0$ put $L=|d|$ and $R=|(j,2\sqrt{|K|}\,w)|$. With a unit two-dimensional direction $b$ and a unit vector $(a_h,a_v)$ having $a_v\ge0$, require

$$
|(j,2\sqrt{|K|}\,W)|\le b\cdot d+e,
\qquad |d|\le a_hj+2a_v\sqrt{|K|}\,t+e.
$$

Again $|L-R|\le e$. In both cases the resulting true determinant residual obeys $|\det A-Kw^2|\le e(|L|+R)/4$. The choices of direction can change at the next step. These inequalities are sufficient for each evaluated material point. Certification between samples requires bounds on those same continuous derivatives.

## A necessary global area budget can be read before recovering the sphere map

Put $\lambda=1-|\nabla r|_g^2$ and $U=Y/r$. For a positive-support upper disk with the fixed hard radial boundary, its oriented spherical area $\Omega$ is determined by the boundary and its degree. On the branch avoiding the negative vertical pole this is the absolute value of

$$
\oint_{\partial D} \frac{U_x\,dU_z-U_z\,dU_x}{1+U_y}.
$$

For an exact realization $\Omega=\int_D r^{-2}\sqrt\lambda\,dA_g$. More generally suppose $(1-\epsilon)g\preccurlyeq dY^T dY\preccurlyeq(1+\epsilon)g$. Subtract $dr\otimes dr$ and use $r^2 dU^TdU=dY^TdY-dr\otimes dr$. Comparing determinants in an orthonormal frame gives

$$
\int_D \frac{\sqrt{(1-\epsilon)_+(\lambda-\epsilon)_+}}{r^2}\,dA_g
\le\Omega\le
\int_D \frac{\sqrt{(1+\epsilon)(\lambda+\epsilon)}}{r^2}\,dA_g .
$$

Where the lower comparison matrix is indefinite its stated lower bound is zero. The positive-support and degree assumptions fix the unsigned spherical area; a different branch of boundary solid angle must be accounted for if a boundary loop encloses the omitted pole.

The central area functional $\mathcal A(r)=\int r^{-2}\sqrt\lambda\,dA_g$ has a convenient derivative for a compactly supported change $\eta$ of $r$. Write $v=\nabla r$. Differentiation followed by integration by parts gives

$$
\mathcal A'(r)[\eta]=\int_D \frac{\eta}{r^2}\left[\operatorname{tr}_g b+\frac{b(v,v)}\lambda\right]dA_g,
\quad b=\frac{r\nabla^2r+dr\otimes dr-g}{r\sqrt\lambda}.
$$

For an outward-oriented convex region where $b$ is negative semidefinite, a positive compact perturbation decreases this area strictly if its support intersects a region of strict negative trace. This sensitivity uses the current scalar and its two-jet and preserves an unchanged hard neighborhood.

The same derivative yields a finite stability estimate. Suppose two squared radial fields have the same boundary values and both satisfy the support and virtual-curvature window. Their linear interpolation in $f$ satisfies the same window by convexity. The corresponding $r=\sqrt{2f}$ is monotone in the interpolation parameter at every material point. Along the segment the absolute coefficient of $\eta$ in the integrated area derivative is at most $B(r^{-2}+w^{-2})\le2B/\rho^2$. Integrating and using the identical boundary values gives

$$
|\mathcal A(r_1)-\mathcal A(r_0)|\le \frac{2B}{\rho^2}\int_D|r_1-r_0|\,dA_g .
$$

This bound puts an integrated lower price on a change of radii needed to repair a known area discrepancy while remaining within the support and curvature window.

[Physical scalar field, cone systems and solid-angle comparison](../scripts/r940_constrain_the_complete_hessian_and_support_of_the_actual_radial_scalar_before_reconstructing_the_tenth_and_terminal_stadium_worlds.py)

## Two fixed-reference scalar and physical tests

Run 47710055382 restored the previously admissible support fields at $.10$ and $.95$. The lower hard two-jets are fixed. Every upper radius is free, including the original polyhedral cap targets. The complete layout contains 139699 material samples. For the area diagnostic the quadrature integrates the difference from the original density and adds the original hard solid angle. The uncorrected zero-phase quadrature gives $5.35250719$ against the boundary value $5.35450115$. The estimates below use a finite area quadrature without a certified error bound.

At $.95$ the prescribed spherical rim has solid angle $5.43109617$. The retained smooth scalar gives area $8.03678561$. At one part per million the two integrated area bounds are $8.03677492$ and $8.03679630$. Bisection of the same sampled bounds first admits the boundary value near relative Gram error $.234227$. The initial virtual curvature is $12.0722$. Neither the focal step nor the tighter two-sided Gauss step gave an accepted new positive-support terminal field. The previously measured terminal physical map therefore remains the reference result for this run.

At $.10$ the prescribed solid angle is $5.49227795$. For the input field the corrected scalar area is $5.43799665$, and the sampled integral gate admits the prescribed area only from relative Gram error approximately $.006494$. Fourteen focal trial fields were priced. The selected field reduces the maximum virtual curvature from $4.38822$ to $4.33796$ and its support square stays above $1.66867$. Its scalar area is $5.41334673$, moving its sampled area threshold to $.009560$. The two-sided step found no accepted further change. Physical reconstruction of this changed field gives the following results.

| Boundary lift | Relative Gram | Maximum absolute curvature | Minimum physical support | Opposite ball gap |
| --- | ---: | ---: | ---: | ---: |
| Position | .408605 | 3.002777 | 1.356956 | −.056363 |
| Two-jet | .410500 | 8.302764 | 1.344881 | −.182983 |

The actual four upper receiving marks on the $.10$ two-jet field have opposite distances $3.00573$ and $8.35053$. Their vertical width is $.05284$. The tube and isometry thresholds fail for both reconstructed fields. A repaired area target and accurate virtual curvature still require an independent physical metric and thickness check.

The tenth-phase fields and histories are in artifact 16013200765, 93857468 bytes, SHA-256 `4c2d19b1fd8cc0abc77b477889d1143ce4e2fd41af08637d039621703ce7e54c`. The terminal trial and its area measurements are in artifact 16012567422, 6441461 bytes, SHA-256 `1074f7238bc153569c05c63fd8db1233d6722efdbb7745e0ad3f5cc262ef3051`.

## Smooth distance envelopes of the true hard boundary

At the same 512 uniformly spaced material labels take original spatial points $q_i=X_0(s_i,.30)$ and the true perturbed values $c_i=\psi_H(s_i)$. For rounding length $h>0$, put $d_i(x)=\sqrt{|X_0(x)-q_i|^2+h^2}-h$. The triangle inequality gives $0\le d_i(x)\le|X_0(x)-q_i|$. Its intrinsic gradient on the original first fundamental form has length at most one, since its ambient gradient has length $|X_0-q_i|/\sqrt{|X_0-q_i|^2+h^2}$. No inverse angle map is required at the pole.

For $0<L\le1$, $\beta>0$ and $m=.085$, define

$$
u=-\beta\log\sum_i\exp[-(c_i+L d_i)/\beta]-m,\qquad
l=\beta\log\sum_i\exp[(c_i-Ld_i)/\beta]+m .
$$

Both fields have intrinsic gradient of length at most $L$: their derivatives are convex combinations of signed $L\nabla d_i$. At each hard material point the nearest station in boundary arclength is at distance at most $d=\cosh(.18\cdot.30)\operatorname{Perimeter}/1024<.01959$. The boundary value $\psi_H$ is one-Lipschitz in the true material metric when its support exceeds $.955$. It follows that $u\le\psi_H-(m-2d)$ and $l\ge\psi_H+(m-2d)$ on the entire hard circle. The strict gap exceeds $.0458$.

Join a positive initial $\psi$ upward to $u$ by $\psi+P(u-\psi)$, or downward to $l$ by $\psi-P(\psi-l)$. The compact smoothing $P$ is zero below $-.028$, equals its argument above $.028$, and has derivative between zero and one. Its first two derivatives agree at both ends. A positive floor of $.60$ for the downward envelope is made with the same smooth maximum. Thus the new fields agree with $\psi$ on a hard open collar if $\psi$ has the exact boundary trace. Their gradients are convex combinations of the joined fields' gradients. Convex interpolation with the incoming $\psi$ preserves its strict sampled gradient bound where that bound and the envelope bound are strict. The weights and all true first and second spatial derivatives are evaluated from the same smooth scalar. The code searches its interpolation parameter for the prescribed spherical area, then evaluates both physical sphere maps on all material pieces.

Run 47710776468 evaluated twelve upward, downward and centered interpolations per phase and solved for the actual parameter when an area bracket changed sign. At $.95$ three curves crossed the prescribed value. The selected upward field used $L=.995$, $\beta=h=.035$ and interpolation parameter $.5476812256858448$. Its corrected area quadrature is $5.431096166398241$, versus $5.431096166398239$ from the true hard boundary trace. It has maximum sampled gradient $.99994726$ and minimum sampled support square $.91247300$. Its maximum virtual curvature increased to $19.89441$. These last digits check the one-dimensional root using the same finite quadrature, and carry no interval guarantee for the corresponding continuous integral.

At $.10$, eight of the twelve curves crossed. The centered field with the lowest maximum virtual curvature used the same $L,\beta,h$ and parameter $.0194570422295938$. Its corrected area is $5.492277954971781$, matching the hard solid-angle quadrature. Its maximum sampled gradient is $.96135982$ and its maximum virtual curvature is $4.25253$.

| Phase | Boundary lift | Relative Gram | Maximum absolute curvature | Actual minimum support | Opposite ball gap |
| --- | --- | ---: | ---: | ---: | ---: |
| .10 | Position | .365949 | 3.059381 | 1.396780 | −.054135 |
| .10 | Two-jet | .408104 | 8.576128 | 1.387117 | −.178743 |
| .95 | Position | 2.100655 | 12.122758 | .769837 | −.452418 |
| .95 | Two-jet | 2.113813 | 146.536675 | .032135 | −1.128661 |

The macro two-jet field gives material-opposite receiver distances $8.068499$ and $4.164499$. Its four axial receiver points span $.605481$ in the vertical direction. The necessity of the area constraint and the absence of sufficient metric and focal control are visible on the same realized fields.

The full macro field and original material jets are in artifact 16013855143, 100429681 bytes, SHA-256 `da662aa09fbbf057f9d5e87b65e61bd242ad7d195fa30e4d936eede41ae8eb14`. The corresponding near-phase data are in artifact 16012214736, 100228242 bytes, SHA-256 `a24abb3beb9ca074b25fdb6ef94da6de301d114813944599af6efac0e22dcaab`.

[Smooth hard-rim cone fields and spherical aperture root](../scripts/r940_transfer_the_actual_hard_rim_scalar_by_smooth_unit_lipschitz_physical_distance_envelopes_and_match_the_full_prescribed_solid_angle.py)

## The solid-angle deficit is the signed integral of the actual scalar Gauss defect

Let $k=g-dr\otimes dr$, $v=\nabla_g r$, $H=\nabla_g^2r$ and $\gamma=k/r^2$. The graph Gauss equation and the connection change for $k$ give
$K_k=K_g/\lambda-\det_g H/\lambda^2$ and $\nabla_k^2r=H/\lambda$. In two dimensions $K_\gamma=r^2(K_k+\Delta_k\log r)$. Expanding the determinant of $rH+dr\otimes dr-g$ now yields the pointwise identity

$$
K_\gamma-1=\frac{r^2}{\lambda}(K_g-\det_g b),
\qquad (1-K_\gamma)dA_\gamma=\frac{r}{w}(\det_g b-K_g)dA_g .
$$

If the full hard two-jet matches a genuine spherical boundary collar, $\gamma$ and its first derivatives give precisely its boundary geodesic curvature. For the positive-support disk and the same degree branch as above, Gauss–Bonnet therefore gives

$$
\mathcal A(r)-\Omega_H=\int_D \frac{r}{w}(\det_g b-K_g)\,dA_g .
$$

Its absolute value bounds the total absolute frame-curvature defect from below. A cancellation of the signed integral can coexist with large positive and negative local Gauss defects.

There is a test on each real receiving ring which requires only the current radial two-jet. Along a smooth material boundary choose a $g$-unit tangent $T$ and the inward $g$-unit conormal $E$. Put $a=dr(T)$, $c=dr(E)$, and $k_g=\langle\nabla^g_T T,E\rangle_g$. In this frame the oriented area factor of $\gamma$ is $\sqrt\lambda/r^2$ and its squared tangential factor is $(1-a^2)/r^2$. In the inward component the connection change is

$$
\langle\nabla^\gamma_T T,E\rangle_g
=k_g+\frac c\lambda\left(\frac{1-a^2}r-H(T,T)\right)
=k_g-\frac{c\,b(T,T)}{\sqrt\lambda}.
$$

Consequently the boundary geodesic-curvature density is
$k_\gamma\,ds_\gamma=(\sqrt\lambda k_g-c\,b(T,T))\,ds_g/(1-a^2)$.
On the true cylindrical receiver at $y=1.34$, $k_g=0$ and the inward conormal to the cap is $+e_y$. The signed integral on the entire upper cap is its spherical area minus $2\pi$ plus this boundary integral. Subtracting it from the complete-disk deficit yields the separate signed return integral. Their sum of absolute values is a lower bound for the integral of the absolute Gauss defect, even when the total solid-angle mismatch is zero.

## A wide smooth replacement of the terminal interior preserves the area root

A second terminal family changes the scalar throughout the interior. Construct lower and upper fields $L\le U$ by applying a one-sided smooth positive part to the hard-rim envelopes. The positive-part derivative increases smoothly from zero to one over widths between $.21$ and $.89$ and vanishes identically on the negative half-line. Thus $L=U=\psi_H$ on the same protected hard collar. For a smooth background $B$ put

$$
T(L,B,U)=L+P(B-L)-P(B-U).
$$

Here $P'$ increases from zero to one. The derivatives of $T$ with respect to $L,B,U$ are $1-P'(B-L)$, $P'(B-L)-P'(B-U)$ and $P'(B-U)$. They are nonnegative and have sum one. The measured gradient budget of the full field is consequently inherited from the three inputs, and $T$ equals their common hard value wherever $L=U$. A constant translation of $B$ varies the entire free field without changing its hard two-jet.

All twenty tested backgrounds and envelope widths crossed the terminal boundary solid-angle target. The least sampled virtual curvature at a root was $6.239676$, compared with $19.89441$ for the earlier narrow join. It uses the original reference $\psi_0$ plus $.0140588005$, a one-sided width of $.89$ and an interior smoothing width of $.9175$. Its corrected area is $5.4310961663982384$. The differences of all six radial-scalar data at the original hard ring stayed below $4.45\times10^{-16}$ on the sampled labels.

The position-only physical map has maximum relative Gram error $4.795738$ and maximum curvature $13.438633$. The hard two-jet version yields $5.609267$ and $12.327340$, with minimum support $.662849$ and opposite rolling gap $-.888256$. Its marked opposed diameters on the upper receiving ring are $6.701797$ and $4.033220$, with vertical width $.509074$. The worst actual Gram defect lies in the return near initial physical point $(.41827,.52281,-1.40339)$, while its curvature peak is in a cap transition near $(2.73766,3.54094,-.83436)$. The reduction from the preceding hard two-jet curvature $146.536675$ is accompanied by a larger actual metric defect.

Run 47711538201, job 146278125937, saved the exact selected scalar coefficients and analytic two-jets as well as both physical maps in artifact 16013921760, 99425767 bytes, SHA-256 `9a42af6d29c990de6d072b7e2a99fa099fa3143a2bda57ea6f3ba3e58071dad4`.

[Complete width, background and physical coordinates](../scripts/r940_replace_the_entire_terminal_scalar_by_a_smooth_clamp_between_two_real_hard_distance_envelopes_and_preserve_its_prescribed_aperture.py)


## The terminal area cancellation changes sign on individual material annuli

For each terminal field we used the same original material circles at the nearest stored stations to $y=.30,.34,.46,.62,.79,.96,1.11,1.22,1.34$. The region after the last circle is the entire asymmetric upper cap, including both transitions and the regular pole. Subtracting adjacent signed tail integrals gives eight signed return contributions. The boundary integral was also evaluated on 192 and 96 of the 384 angular sites. The arithmetic below uses the 384-site rule and the stored surface quadrature.

| Terminal scalar | Full area minus hard aperture | Eight return annuli combined | Upper cap | Sum of absolute values on all nine regions |
| --- | ---: | ---: | ---: | ---: |
| Original | 2.605689 | .997368 | 1.608277 | 28.795243 |
| Narrow area correction | $<3\times10^{-14}$ in magnitude | −.857853 | .857808 | 8.599641 |
| Wide clamp | $<3\times10^{-14}$ in magnitude | 2.353125 | −2.353171 | 29.508415 |

For the narrow correction the eight successive contributions were $.437284,2.103996,-2.416809,.753963,.146747,-.746037,-.443228,-.693769$. Two adjacent annuli in the wide correction contributed $7.105962$ and $-9.459400$. The corrected hard boundary leaves a common numerical boundary term of about $-4.52\,10^{-5}$. Directly summing the signed area integrand $(\det_g b-K)/\sqrt\lambda$ gave $-1.961071,-1.140365,.049457$ for the three fields. Those direct sums disagree with the contour-and-area evaluation. The archive preserves the angular refinements, the surface rule and the separate positive and negative sums so that interpolation and integration error can be checked. These numbers have no certified continuum error bars.

There is an explicit expression for varying each ring price. Write $A=1-a^2$ and $C=1/r-T(a)/A$, where $T(a)=\nabla_g^2r(T,T)+k_gc$. Then
$$
G(y)=\oint_{C_y}\frac{k_g+cC}{\sqrt{A-c^2}}\,ds_g,\qquad
\left.\partial_c\frac{k_g+cC}{\sqrt{A-c^2}}\right|_{r,a,T(a)}
=\frac{AC+k_gc}{(A-c^2)^{3/2}}.
$$
For an actual spherical development with positive Jacobian, Stokes' form of Gauss–Bonnet on the annulus gives $G(y_2)-G(y_1)=\int_{y_1}^{y_2}\int\sqrt{\lambda}\,J_g/r^2\,ds\,dy>0$. The cap side has $G=2\pi-\mathcal A_{\rm cap}$. These equalities constrain the intermediate scalar, including both its tangential and its inward derivative. The derivative displayed above holds at fixed $T(a)$; if the covariant Hessian is held fixed, its variation must also include $\delta T(a)=\delta[\nabla_g^2 r(T,T)]+k_g\delta c$.

Run 47712073099, job 146279843542, saved all three angular rules on each circle in artifact 16014200333, 3934 bytes, SHA-256 `79d18d271d3e3b6581983406e62cde0125d8a3ffa6ff5bfdbd8dbaa30e537da5`.

[The nine material regions and their finite evaluations](../scripts/r940_read_nine_true_material_circle_prices_from_three_retained_terminal_radial_scalars_and_compare_the_signed_gauss_volume_to_the_boundary_identity.py)

## Simultaneous corrections on the nested material circles

We varied $\psi=\sqrt{r^2-.955^2}$ in one smooth field on the reference disk. Its 225 coefficient directions are functions of the regular stereographic material chart. The hard boundary mask vanishes to order three. Each step uses the analytic derivatives of the boundary integrals, each intervening spherical area and the area enclosed by the upper receiving circle. The area on the return is integrated in the original $(y,s)$ coordinates. This rule and the earlier triangulated whole-disk area give different finite area estimates.

The 69 stations in the least-squares problem are every fourth one of the 273 available receiving circles. Every circle has 384 angular sites. The solve also penalizes negative finite increments of $G$ and values of $G>2\pi$. An independent two-sided perturbation checked the derivative of all 273 nested quantities to $1.58\,10^{-9}$ and the cap row to $1.89\,10^{-9}$. The whole sampled gradient of $\psi$ remained within its unit limit to the acceptance tolerance.

| Actual radial test | Incoming narrow field | After thirteen accepted corrections |
| --- | ---: | ---: |
| Maximum nested curvature–area mismatch | 2.549360 | .051426 |
| Upper-cap signed residual | .857808 | −.002469 |
| Decreasing pairs among the 272 consecutive boundaries | 82 | 14 |
| Sum of absolute signed contributions on the 68 fitted return intervals and the cap | 8.944536 | .470637 |
| Sampled scalar support | .955235 | .955089 |

The fourteenth correction was also retained and used for both three-dimensional reconstructions. With the position trace, the maximum relative Gram error was $2.451815$, maximum principal curvature $11.64848$ and minimum support $.755043$. With the full hard two-jet these values were $2.738059$, $85.282206$ and $-.075300$. The smallest sampled spherical-chart orientation factor was $-.00014226$ on that second map. The opposed upper material chords had lengths $8.261039$ and $4.227068$, with vertical width $.536605$. The largest curvature of that map was on an asymmetric cap transition. The reduced nested residuals coexist with both a folded region in the reconstructed spherical chart and order-one physical metric errors.

Run 47713032819, job 146282899216, retained all scalar coefficients, all nested prices and both physical maps in artifact 16014700053, 113406193 bytes, SHA-256 `363b66b501c114f4b93ff7af1b95a8f94155b9689a1c7cffa566579a18a3e62d`.

[Nested curvature and area solver using a single scalar and the fixed hard two-jet](../scripts/r940_fit_the_angular_geodesic_curvature_and_spherical_area_of_a_whole_family_of_nested_stadium_circles_inside_one_terminal_radial_scalar.py)
