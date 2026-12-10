# Horizontal angular rotation at the actual 4.24 mouth

Use the [original 4.24 belt](R940-the-424-seat-and-its-complete-negative-belt-cross-the-terminal-ramp-with-a-regular-Gauss-graph-and-strict-focal-and-flow-margins.md) and the [unit-characteristic development](R940-the-new-424-noncircular-shoulder-closes-to-a-thick-moving-sphere-with-equal-mirror-lengths-by-weighted-flow.md). Let $C_*=P_{\rm waist}/(2\pi)$, use $u$ for waist arclength and $z$ for depth. Then the angular velocity component to be tested on the true parabolic mouth is
$$
 \omega_y=C_*[J(kV_y-mT_y)-J'N_y].
$$
The circumferential and meridional unit vectors are $T,V$. The calculation below is independent of the finite 3072 and 4096 traces.

## Whole constant-depth characteristic cells

For the normalized unit net of the earlier development let $A,B$ be its unit vectors and $P,Q$ its hyperbolic height derivatives, $c=\cos f$, $s=\sin f$. On the level $z=.31$ put $g=(P+Q)/(2cJ)$ and $v=(P-Q)/(2sJ)$. The principal directions are the normalized sum and difference, and $T=v T_p-gV_p$, $V=gT_p+v V_p$. With physical $d=.7$ the shape eigenvalues are $ds/c,-dc/s$. Substitution gives
$$
 \frac{\omega_y}{C_*}
 =\frac{-d(P B_y+Q A_y)+J'(A_z B_x-A_x B_z)}{|A\times B|},\qquad
 (p,q)=\left(\frac{\sqrt{J^2-Q^2}}{-d Q},\frac{\sqrt{J^2-P^2}}{dP}\right).
$$
Indeed $kV-mT=(-dc/s)gT_p+(ds/c)vV_p$; the characteristic radii are $p=(m+d)/(dk), q=(d-m)/(dk)$. Use $sv-cg=-Q/J$, $sv+cg=P/J$ and the two positive complementary square roots, with the signs fixed by $k>0$ and $p,q>0$.

The [directed program](../scripts/r940_enclose_the_smallest_horizontal_angular_rotation_on_every_actual_424_terminal_characteristic.py) takes [these settings](../computations/20261210-physical-424-entire-angular-component-and-terminal-slope-transport.json) and an output directory. It uses the same initializer and midpoint error inequalities. Write $h_s$ for the time step, twice the space step. For every rectangle potentially meeting the level, use both time slices and both spatial endpoints. The scalar level changes by at most $\cosh(t)(3h_s/2)$ from the upper left node by the two first derivative bounds. Bilinear interpolation introduces unit-field error at most $h_s^2(W_2/4+l_2)/8$ in addition to the node error, and scalar-derivative error at most $h_s^2(O_2/4+l_{2o})/8$. These follow by two one-dimensional estimates with convex weights, using the bounds for the directional derivative with zero spatial speed in the time estimate. For the denominator the dot product of the interpolants differs from the interpolated dot product by at most half the product of the two vector diameters, by the symmetric double sum of differences. The denominator uses the true unit lengths. All measured input component intervals are padded before applying the displayed formulas; $10^{-8}$ final slack dominates elementary operations with the checked denominators.

## Local derivative cones

Let $D=\sqrt{-K}$, $h=1/k$, $C=m/k$, $\beta=J'/J$, $R=C+Dh$, $S=C-Dh$. Use the weighted derivatives
$$
 U=2hR_u,\qquad W=2hS_u.
$$
With $L_R=\partial_z-(S/J)\partial_u$ and $\alpha=D'/(2D)$,
$$
 L_R U=\beta[(1-3RS)U-(1+R^2)W]+\alpha(U-W).
$$
Exchange $R,S$ and $U,W$ for the second row. The sign $\alpha\le0$ gives no positive growth in the row maximum. The [global bound](R940-the-424-seat-and-its-complete-negative-belt-cross-the-terminal-ramp-with-a-regular-Gauss-graph-and-strict-focal-and-flow-margins.md) gives 295. We improve it locally on each cone.

Begin at $z=a=.31$ in a specified abscissa cell and follow the common characteristic with speed $-C/J$ through the ramp of width $\delta=1/8192$. For a bound $m_0$ on $|R|,|S|$ in the backwards domain of dependence of the exit, the initial footprint lies within $2m_0\delta$ of this foot, since the common characteristic itself lies in the cone. The starting bound is 4. The physical initial speed $du/dx=2c/(1.4Jv)>.30$, since $d\tan f\le1/.322$. Take the maximum $x_*$ of both upper radii over all possibly covered cells, including the endpoint cells, reflecting the maximum at either mirror. On that entire domain the amplitude is bounded by $.7x_*+.0014$: the two undifferentiated equations have respective right sides $-\beta S(1+R^2)+\alpha(R-S)$ and its exchange, so the noncontractive part costs at most $.154(4)(17)\delta$. Use the smaller speed bound to refine the initial footprint, six times. This does not shrink the true cone by assumption: each speed refinement is proved on the already existing domain.

At the base each radius on its own incoming characteristic grows by at least $.322\log\cosh(.217)>.0074$ from the waist, by the constant-section equations. Set $M=.7x_*$. The initial derivative on this ray has magnitude $2d|\rho_\theta|$. Bound $|\rho_\theta|$ at all initial labels with $\rho\le x_*-.0074$ by $D_1$. On the nontransition part .162 suffices. In the transition the small-radius background is above .340 and the rise is at least $3.89 S_7(t)$ from that background, where $t$ increases from the strong end. Inverting this last lower estimate upwards on steps .0001 up to $t=.5$ bounds the derivative by $.162+3.918\cdot140[t(1-t)]^3/.128$; beyond the midpoint use the global bound 67.

Along the same incoming characteristic its own amplitude is at most $M$; the other row has amplitude at most 4. Use the full time-dependent bound of the belt proof only in the cross term:
$$
 \int_0^a\!\beta G\,dz\le
 2d(67)\frac{\cosh^2(da)-1}{2E(a)}<3.96 .
$$
Here $E=1-d^2(4.24)^2\sinh^2(dz)$. Gronwall with $\int\beta<.024$ gives
$$
 G_0=\min\{295,[1.4D_1+(1+M^2)3.96]\exp(.024(1+12 M))\}.
$$
Both base derivatives obey this. On the cone multiply by 1.0013 by the row bound $\beta(2+4\cdot 4^2)$ for the width $\delta$ and again cap by 295.

## A transported component with cancellation of the frame terms

Set $F=V_y-C T_y-\beta h N_y=h\omega_y/(C_*J)$ and $\mathcal D=\partial_z-(C/J)\partial_u$. Then
$$
 \mathcal D F=-\beta(C^2-D^2h^2)F+
 \frac{(DT_y+\beta N_y)U+(-DT_y+\beta N_y)W}{4J}.
$$
Indeed $\mathcal D T=C\beta V$, $\mathcal D V=D^2hN-C\beta T$ and $\mathcal D N=-D^2hV$. Substitute the two shape equations and $\beta'=D^2-\beta^2$; the surviving derivatives are $(D^2 h h_u T_y+\beta h C_u N_y)/J$. Thus the source is bounded by $.35G$ from the sum of the absolute coefficients, and the homogeneous factor lies in $[.99968,1.00032]$ by $|C^2-D^2h^2|=|RS|\le16$. This argument holds on all truncated cones and passes to the endpoint by continuity.

## Full continuous result

At 196608 normalized nodes and 8396 steps all 49152 first-quadrant cells have level coverage. The initial seminorm bounds are 20.372 and 1132.744. The terminal simulation step has combined unit and scalar interpolation errors below .00004183 and .00017738, respectively. Errors at the earlier crossing steps are evaluated there. The constant-level minimum of the lower bounds for $\omega_y/C_*$ exceeds $-.00008566$. The worst terminal estimate occurs in the first cell. There $h_a$ lies between .3298470 and .3303817, the enlarged local base maximum is below .330382, and $G_0<4.816$. For the final division use $h_b\ge\max(.3106,h_a-.022)$ from the [characteristic wedge](R940-the-424-ramp-keeps-a-two-sided-characteristic-wedge-and-strictly-exposes-every-pair-up-to-arclength-021.md), $C_*<.983$ and $J_b<1.024$.

The whole first quadrant gives $\omega_y>-.000760$, with no unresolved cell. Reflection in the other vertical coordinate plane preserves this component. Thus the full physical positive-$y$ half-mouth satisfies the bound. The saved joint constant-level input for independent terminal bounds has SHA256 02fb0cd276ca67d973d93553af903c5c6e0c06c1ed6f33304f0fe0313be25ef1.

By the [strip contact theorem](R940-a-spherical-strip-contact-estimate-forces-a-strictly-negative-horizontal-rotation-of-quantified-size-on-a-positive-radial-mouth.md) this contradicts the necessary $\min\omega_y<-.0025$ for an exact positive radial cap with the prescribed material mirrors, reflected lower disk and original diameter window. Hence the actual 4.24 mother, despite having an equal-length moving thick closed sphere, cannot acquire the full metric by that positive radial filling. This does **not** exclude a mixed-sign continuation, a reversed long end, a different material mechanism, or a one-ppm trial via a bound on a derivative inferred from metric closeness alone.
