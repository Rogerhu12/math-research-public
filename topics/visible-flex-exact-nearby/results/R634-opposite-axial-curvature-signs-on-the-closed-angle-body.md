# Opposite axial curvature signs on the same spatially closed two-turn immersion

Use the [actual angular-period correction](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) at the original R607 metric. Let $Q=w\,II(e_\theta,e_\theta)$ in the positive angular convention of that construction, $u=w'/w$ and $q_0=\sqrt{1-u^2}$. The following strict inequalities hold pointwise for this *one exact solution*. They hold also on some adjoining positive collars in the first and third rows by continuity.

| Latitude | $Q(0)-q_0$ exceeds | $Q(\pi/3)-q_0$ is below |
|---|---:|---:|
| True south turn | 1.157 | $-.233$ |
| Middle | 1.685 | $-.423$ |
| True north turn | .182 | $-.166$ |

In particular, sufficiently near each turn on its strictly positive side, with $S$ the radial entry and $k_+=w^2 K>0$, the two meridians have **opposite** radial inequalities $S(0)<k_+/q_0<S(\pi/3)$. Indeed reflection gives $P=0$ on both, hence $S=k_+/Q$. The meridional reversal in the northern disk changes neither of the two diagonal entries. These are data for the [two genuine positive receivers](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md).

## Exact two-axis evaluations

The test uses both axes of the [same underlying physical scalar](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) in the reference comparison. In the notation of the physical speed enclosure,
$$
 Q_A=-w C_A/\sqrt{W_A},\qquad C_A=(v_{\theta\theta}+u v_t)/w^2-1,\qquad
 W_A=2v-(v_t^2+v_\theta^2)/w^2 .
$$
The balanced angular substitution preserves the two endpoints of the reflection sector, mapping them to $y=0,\pi$. Thus the $j$th cosine there is $1,(-1)^j$ respectively. Its first and third derivatives vanish. Its second physical derivative is $-j^2\cos(jy)J^2$, where
$$
 J=3(1+a^2+2a\cos y)/(1-a^2)
$$
for the original dyadic warp $a$. Use these exact endpoint data in the [full slope enclosure](../notes/r508_physical_material_integral/r634_original_physical_curvature_slopes.py), keeping the original interval time integrations, metric widening, Hessian allowances and support allowances. The $W$ and $C$ intervals used here already include the passage from the balanced field to the locked scalar. The following bounds on $Q_A-q_0$ round outwards. Each row takes all whole material cells intersecting the respective center plus or minus $2.1\,10^{-12}$, covering the physical root boxes and both sides of the middle knot.

| Physical center | $0$ | $\pi/3$ |
|---|---:|---:|
| 4.671418214845624 | $[1.2134878,1.2258932]$ | $[-.2967849,-.2899916]$ |
| 5.45176731631273 | $[1.6858513,1.7202749]$ | $[-.4314302,-.4236433]$ |
| 6.230920331077978 | $[.1901396,.1971122]$ | $[-.1845309,-.1739843]$ |

At the middle the change in $Q$ is less than $10^{-8}$. For the south and north turns the [equal-angle real shape comparison](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) gives errors below $.055993$ and $.007641$ respectively. Subtracting or adding these bounds proves the first table. The test requires no extension of an angular phase estimate to a singular turning coordinate.

The [reader](../notes/r508_physical_material_integral/r634_two_actual_axis_entries.py) takes the original scalar directory and clock. Use the same physical jets from the [preserved fourth-jet inputs](../notes/2026-12-09-e68bc6c3-R624-original-physical-root-fourth-jets.md), archive 16274223312, ZIP SHA256 fcbc5e8f216686ef5726bab573c31e71e134ef3aed68591a1a2de18e9b5b0650. Both internal members and the original clock have the same hashes as in the physical slope comparison. With CPython 3.12 and NumPy 2.3.5, run 48632143222 job 149458628975 gives standard output including final LF with SHA256 3a511e2417ab930044fe09af200ea8699a4fb56dd9923c8253ad6256e8609e34.

These inequalities distinguish the two reflection axes from the rotational values at both physical turns. They leave the full angular Cauchy match to be solved on the same pair of disks.
