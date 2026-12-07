# A direction bound survives the complete flat cylinder above the mixed smoothing layer

The initial crown uses the $261125/262144$ longitude, a spherical core of radius $S=3.991$, rounding $R=.998$ and center height $O_z=3.1212$. Its defining function is $d+\chi(y)(\eta*d-d)$, where $d=\operatorname{dist}(\cdot,E)-R$. The radial convolution kernel is supported on the $10^{-9}$-ball. The cutoff vanishes for $|y|\le .38$ and equals one for $|y|\ge .42$. The raw and smooth surfaces are within $\delta=2\times10^{-18}$. The central material cylinder through $|y|=.30$ is prescribed by its actual moving longitude and the fixed vertical direction $e_y$.

Let $D$ be the horizontal core domain with inner edge $Q=C+.998(-T_z,T_x)$. Its lowest upper exit height is
$$
 b_* = \min_{Q\in\partial D}\sqrt{S^2-Q_x^2-(Q_z-O_z)^2}.
$$
The maximum of the squared horizontal radius on $D$ occurs on its boundary. Thus $E$ has the same sections as $D\times\mathbb R$ for $|y|<b_*$. In an open subslab more than the kernel radius from the two extreme sections, $d$ and $\eta*d$ near the cylindrical surface are independent of $y$. One may prove this directly by projecting to $D\times\mathbb R$: the horizontal nearest point at the same height belongs to $E$. In particular the smoothed physical surface is a true vertical extrusion throughout $.4201\le y\le.905$ once $b_*>.9052$. Use the arclength of its smoothed planar section, which need not coincide with the raw meridian label.

## Propagating the direction under an exact isometry

For a periodic $C^2$ isometric immersion of a complete Euclidean product annulus $(\mathbb R/L\mathbb Z)\times[a,b]$, every value of the differential in its interior is attained as a value of the differential on the lower circle. To prove it, work in the universal covering strip. Through a point with no affine neighborhood the developability theorem gives a line with constant full differential across its entire connected intersection with the strip. Apply the bounded-domain theorem on growing rectangles. At the selected point the ruling direction is unique, so these lines agree. A horizontal ruling is impossible: integrating its constant nonzero unit derivative for a whole period contradicts periodicity of the map. Every other such line reaches the lower horizontal boundary. On a connected component of the open locally affine set, the differential is constant and equals its limit at any non-affine interior boundary point. Such a point exists unless the entire annulus is affine; the periodicity rules out the latter case as well. Compactness of the lower circle and continuity cover both edges of the strip. The relevant complete-line statement is Definition 1.1, Remark 1.2 and Theorem 1.3 in De Lellis and Pakzad, *The geometry of $C^{1,\alpha}$ flat isometric immersions*, DOI 10.1017/prm.2024.55. The argument uses a constant-height annulus. A line with both ends on an irregular upper edge may occur higher on the same crown.

First apply this lemma from the known central cylinder to $y=.38$, still on the literal raw flat wall. All resulting vertical tangents equal $e_y$. At a given original meridian $l$ let $p_0=(C(l),.38)$ and use $p_1$ on the actual outer cylinder at $y_1=.4201$, with horizontal foot within $2\delta$ of $C(l)$. Such a foot is available from the two-sided Hausdorff bound and extrusion. Conversely, each point of the entire outer lower circle is within the same horizontal error of some raw meridian at this height. Thus the frame estimate covers the whole lower circle in both selections. The initial surface has reach $R_0>.9979996$, and the true intrinsic length between them has upper bound
$$
 U=2(.9979996)\arcsin\frac{.0401+2\delta}{2(.9979996)}.
$$
At $p_0$ a rotation about $e_y$ identifies the two ambient tangent frames and their normals. Parallel transport an orthonormal material frame along an initial minimizing path to $p_1$. Under an exact common metric the intrinsic connection is the same. The two ambient frame rotations differ by at most $\alpha=(1/R_0+1/r)U$, because their normal angular velocities are the respective shape operators evaluated on the curve tangent. Here $r=D_0/10$ is a lower bound for the required terminal reach. On the initial surface $p_1$'s vertical tangent is $e_y$. Consequently its terminal value is within angle $\alpha$ of $e_y$. The same estimate integrates along the joining geodesic from zero initial differential error, giving an endpoint displacement error at most
$$
 e_1=(1/R_0+1/r)U^2/2+2\delta
$$
relative to the expected point $C_\lambda(l)+y_1 e_y$. This proof compares complete frames, so it bounds the terminal differential of the specified material tangent at $p_1$ even if the minimizing path is not itself a vertical coordinate curve.

The complete-line lemma now transfers the direction cone from the entire new lower circle to the uniform outer annulus. On each actual material vertical line through $p_1$, the position uncertainty at a higher station $y$ is at most
$$
 e_1+2(y-y_1)\sin(\alpha/2).
$$
The horizontal component is at most $e_1+(y-y_1)\sin\alpha$, and the vertical component is at most $e_1+(y-y_1)(1-\cos\alpha)$. No ruling was continued through the non-flat mixed layer.

## A separate finite metric-error estimate

For $\epsilon=10^{-6}$ put $\xi=\sqrt{(1-\epsilon)/(1+\epsilon)}$. Use two exactly prescribed positions at heights $.05$ and $.30$ on the same central longitude, with separation $a=.25$. Let $P$ be the specified upper-cylinder material point and $\ell=y-.30$. The initial Euclidean separations from the two fixed points bound the respective initial distances below; the vertical wall segments plus the short mixed-layer path bound the second one above. Thus in the terminal metric the distances $b=d(H,P)$ and $c=d(H_-,P)$ obey
$$
 b_- =\xi(\ell-2\delta)\le b\le b_+=(\ell+U-.0401)/\xi,\qquad
 c\ge c_-=\xi(a+\ell-2\delta).
$$
The terminal geodesic from $H$ to $H_-$ is the fixed straight segment. Toponogov comparison with sectional curvature bounded below by $-1/r^2$ gives for the angle $\gamma$ between $e_y$ and a minimizing forward tangent from $H$ to $P$
$$
 \sin^2(\gamma/2)\le
 \frac{\cosh((a+b_+)/r)-\cosh(c_-/r)}
 {2\sinh(a/r)\sinh(b_-/r)}.
$$
Integration of the terminal geodesic curvature bound in space gives the location error $b_+^2/(2r)+2b_+\sin(\gamma/2)+\max(b_+-\ell,\ell-b_-)$. This estimate uses lengths at both times and the final normal radius. It requires neither equal intrinsic connections nor exact developability at the terminal time.

## Directed bounds on this crown

The complete domain subdivision retained 2,472 leaves across all 13 generating pieces. Their disjoint rational parameter lengths sum to exactly 13. The resulting inequalities are
$$
 b_*>.905213,\quad U<.0401026980,\quad
 \alpha<.080374199,\quad e_1<.001611612.
$$
At height $.905$ the exact horizontal, vertical and total position bounds are $.040543113$, $.003176998$ and $.040574571$ respectively. For the separate one-ppm test the total position bounds at heights $.60,.75,.905$ are $.047296,.104651,.187673$. For two stations at the same height the terminal horizontal projection gives a sharper bound. If $\gamma+b_+/r<\pi/2$, one station has horizontal uncertainty at most
$$
 e_H=r[\cos\gamma-\cos(\gamma+b_+/r)].
$$
Indeed, at arclength $t$ its tangent makes angle at most $\gamma+t/r$ with $e_y$. Integration bounds the horizontal component directly. Both endpoint allowances are subtracted when testing a horizontal chord. At $.905$ each allowance is below $.18187$.

Three independently retained paths at this height were reconstructed with 140-bit directed arithmetic. For each new hard material label the true terminal meridian is evaluated at exactly the same developed arclength as its initial station. A nearby tag selects a true point on the terminal curve. The directed arclength mismatch is then subtracted using unit speed. Each original spherical material station was checked against the inner meridian, and nearest projection to the smoothed initial surface was paid at both ends of each short chord. Every edge uses the metric distortion bound with the verified initial reach. The resulting comparisons in the table include the full factor $1/\xi$ on the initial path and both finite horizontal allowances. All displayed lengths are rounded out.

| Terminal phase | Upper bound on an actual initial path | Lower bound on the bare prescribed horizontal chord | Remaining excess after both one-ppm allowances |
|---|---:|---:|---:|
| $.8000$ | $11.158432$ | $11.753250$ | $>.231095$ |
| $.8100$ | $11.265860$ | $11.708368$ | $>.078785$ |
| $.8125$ | $11.265860$ | $11.671182$ | $>.041598$ |
| $.8150$ | $11.265860$ | $11.633370$ | $>.003787$ |

The two retained material paths cover the **whole closed phase interval $[.76,.815]$** in 52 interval boxes with minimum certified positive excess of $.000100$. At $\lambda=.8$ these upper-wall labels are different from the two zero-height pairs which [separately have sufficient intrinsic separation](R940-the-actual-initial-crown-has-enough-intrinsic-length-for-both-new-four-fifths-marked-and-diameter-witnesses.md). The one-ppm exclusion uses the terminal hard cylinder and the initial crown with $S=3.991$. Changing the initial cap changes the path and requires a fresh calculation.

The [uniform wall and hinge evaluator](../scripts/r940_verify_the_complete_outer_cylindrical_collar_and_price_its_transported_vertical_cone_against_actual_upper_crown_paths.py) is commit `8630a1824e90d1952106f905c284736d11af21b8`, blob `888e86ccc37cbe9ea448a1867fefad13959efde0`. Run 47736607359, job 146358006254, saved artifact 16024376677, 6,814,042 bytes, SHA-256 `1465cf5dcdc708b9ca5e75972419fe7254dfa4e8eff31ef6ef882e3b32a18f90`. The [independent directed path and phase certificate](../scripts/r940_prove_the_new_high_crown_path_against_the_four_fifths_moving_hard_longitude_with_the_full_one_ppm_distance_hinge.py) is commit `515114af82ad3e5574e5f8a3914f76a7bee10ba3`, blob `1fc4fcf8df5b60672e5bdb222767bd1ef91fe179`. Run 47737112090, job 146359628859, saved artifact 16024791081, 16,824 bytes, SHA-256 `ba900cb269d204060c5a0096a3a5452df377a1de5f3fc7b8c36f7620183496be`.
