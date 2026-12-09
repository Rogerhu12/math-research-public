# A new complete reference covering the angular flux bounds at both ends

The [third radial metric](R940-an-angular-interval-of-the-actual-waist-controls-every-later-positive-latitude-through-the-two-sided-codazzi-flux.md) cannot be realized with the prescribed nonround elliptic waist at the required reach. The fourth metric retains the same cylinder, actual elliptic waist circumference, quartic negative shoulder of meridional width $.08$, free meridian length $L$, normalized material coordinate and entire Euclidean polar component of radius $R_f=.30+L(1-k_{-7})\simeq.56963431361659$. Here $k_{-7}$ denotes the seventh knot from the end, the actual dyadic start of the final affine span. Only the interior circumference profile changes. Its sampled supremum difference from the previous profile was $.219789$. The actual nonround worlds remain available for a new comparison.

Write $R$ for the elliptic perimeter divided by $2\pi$, $r=.95$, $\rho_{\max}=26/25+(73/20)^2/(3/5)$, and $T=-r^2C''$. Choose the new physical arclength profile subject to
$$
T+C\le R+rR/\rho_{\max},\qquad
T-C\le-R_f
$$
on the free annulus through the start of the flat component. The first inequality also holds on the affine polar extension. Recover the dependent first three controls from the common quartic shoulder and the final six from the exact affine polar formula. The new selection minimized the sampled uniform change to the old profile among the linear constraints, including the earlier unit-speed surface-of-revolution conditions. Exact interval de Boor and rational Bernstein conversion paid the two new bounds on every subinterval. The upper excess at the waist end was below $-9.99970\,10^{-6}$. At the polar end the exact upper excess was zero, including equality at the affine join. The displayed machine interval upper endpoint $5\,10^{-324}$ is the outward display of zero. On the negative shoulder there is no terminal positive latitude.

With the meridional arclength and shoulder end fixed as in [the earlier reference](R940-the-frozen-elliptic-target-has-one-exact-thick-closed-revolution-sphere-and-a-separate-nonround-physical-realization-problem.md), set $Y'=\sqrt{1-(C')^2}$. The complete two focal inequalities and regular knots were certified, with regular speed margin above $.00072969$. The same meridian and polar gluing yield an exact closed $C^2$ sphere of revolution inducing the new $g$. Directed integration on 1920 free intervals gives its diameter below $8.412366$, isotropic inner support above $2.4593157$, pole height in $[3.6559802,3.7193378]$, and full reach at least $.95$. This reference has a circular waist. A marked nonround realization of its metric still requires an actual isometric annulus.

## The trace-weighted flux

The new affine inequalities imply the [angular Codazzi flux condition](R940-an-angular-interval-of-the-actual-waist-controls-every-later-positive-latitude-through-the-two-sided-codazzi-flux.md) for every angular interval, both from the initial waist and from the outer boundary of the flat disk. They also suffice for the trace-weighted version. In the same frame, put $Y_I=C^2\int_I k$ and $B=(C^2/r-r(C')^2)/2$. Then
$$
Y_I'=C[m]_{\partial I}+CC'\int_I(k+n).
$$
The two focal inequalities give $|k+n|\le 1/r+rK$. Consequently $|CC'\int_I(k+n)|\le\Theta |B'|$. The omitted side allowance is nonnegative when estimated by absolute values. On any positive latitude $r|Y_I|\ge\Theta CT$. It suffices to show $CT\le r|Y_I(0)|/\Theta+r\operatorname{TV} B$ from either end.

At the waist write $u=rR/\rho_{\max}$. The nonround waist provides $r|Y_I(0)|/\Theta\ge Ru$. If $C\ge R$, $CT\le C(R-C+u)\le Ru$, using $u<R$. For $C\le R$,
$$
C(R-C+u)\le Ru+\tfrac12[R^2-C^2+r^2(C')^2].
$$
The last term equals $r|B-B(0)|$. From the polar end put $d=C-R_f$ and $s=r\sqrt{1-(C')^2}$. On a positive latitude $T\le d$ by the new polar bound, and $T\le s$ by the certified generating-curve curvature inequality. Then $2C\min(d,s)\le C^2-R_f^2+s^2$. For $d\le s$ this follows by subtracting $2Cd$; for $s\le d$ the difference is $(d-s)(2C-d-s)\ge0$. The right side is $2r|B-B_{\rm polar}|$ there. This end does not require a stated initial angular curvature of the developable donor. These are transfer conditions on the prescribed metric. They do not give the missing Codazzi data, an isometry on the free annulus or the tube of a changed nonround body.

[Selection and directed all-angle certificate](../scripts/r940_select_a_rotational_reference_with_both_all_angle_transfer_bounds_for_the_real_elliptic_waist_and_flat_polar_component.py), source c3621b49c4a748e0d0ab1c6652efbdc7a3dd73c4, trigger 782864cfbb4ecbde3efe4a3b72d8a5548ca99687, run 48271604551/job 148190592016. Artifact 16268360131 (4299 bytes, SHA-256 1f6a46ba15b4302a3a02a34342dbd019b87a8834006177fb024ea6cc9d05f2fa) contains the defining interior controls in all-angular-compatible-radial-reference-with-the-same-complete-flat-component.npz. The construction world and material registration are separate from this comparison metric.
