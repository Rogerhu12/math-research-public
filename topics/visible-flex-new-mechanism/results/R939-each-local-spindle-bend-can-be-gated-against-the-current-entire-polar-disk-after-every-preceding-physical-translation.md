# Protecting the complete polar disk within a sequential spatial deformation

Let the material polar disk carry its fixed spherical metric of radius scale $S$, with geodesic polar coordinates $\theta,u$, $0\leq\theta\leq\alpha<\pi/2$. Mark the pole and the $m$ equiangular points of each of $n$ equally spaced positive latitudes through the rim. Each point in the disk lies intrinsically, hence spatially, within

$
 d= S\alpha/(2n)+S\sin(\alpha)\pi/m
$

of a marked point. This bound holds for all the isometric realizations of the entire disk being used here and for every rigid spatial position of it.

A spatial field of order zero, one or two along a fixed direction is supported inside a ball with center $C$ and radius $R$. A height field of translation or compact dilation becomes respectively constant or zero above some height $b$. A smooth time coefficient may be multiplied by a finite product of scalar cutoffs. Use a coefficient which vanishes if any **current** polar sample lies within $R+d+\delta$ of $C$, or below $b+d+\delta$ for a height field. If the resulting coefficient is nonzero the spatial field vanishes, or acts by one specified translation, on the entire current polar disk and an open spatial neighborhood. For each material time induction now gives the exact full polar sample positions for the next field. For a local field no sample moves, for a translation every sample receives that same displacement, and for a compact dilation above its upper cutoff every sample stays fixed. The marked pole receives the same translation. Compactness gives a slightly wider neighborhood whenever the cutoff is active; lower-belt supports are dealt with by their independent strict height separation. The cumulative translations and every coefficient are continuous in time, including zero amplitudes. Thus composition gives a continuous family in the spatial $C^2$ topology.

For the fine spindle computation we keep the previously stored frozen-batch amplitude and multiply it by a second clearance factor at the actual current cap, with padding one quarter of the original padding. Whenever no upper pose has changed since the start of the batch, a positive old factor implies that this second factor is precisely one. This rules out a spurious coefficient change solely from applying the same partial cutoff twice. The complete definition uses every stored field in its original order. Its initial surface and induced reference metric are identical because all the late fields have zero amplitude there.

There is also a sufficient algebraic test that the old single factor already guaranteed exact cap protection throughout a particular complete batch and all material times. Before a localized field, list the upper translations $c_i e_i$ which could already have acted. Their actual multipliers lie in $[0,1]$. Let

$
 D=\max_{b_i\in\{0,1\}}\left|\sum_i b_i c_i e_i\right|.
$

The Euclidean norm of every allowable partial sum is bounded by $D$, by convexity in each variable. If $D\leq\delta$, a positive old factor with padding $\delta$ still leaves strict clearance from the entire moved disk. The squared test uses only rational arithmetic on the saved binary coefficients and axes. Failure of this sufficient padding test calls for the current-cap check. Neither test yields principal-curvature or reach bounds for the free bridge.

[Ordered replay and exact padding calculation](../scripts/r939_protect_the_current_complete_spindle_cap_before_each_spatial_substep_after_any_preceding_horizontal_pose_change.py)
