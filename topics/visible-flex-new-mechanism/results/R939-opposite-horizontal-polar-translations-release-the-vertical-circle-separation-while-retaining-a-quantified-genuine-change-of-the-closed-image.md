# Opposite polar translations give a prescribed diameter gap while allowing a smaller change in height

**已证明。** The wide quarter-turn waist, the two intrinsically displaced nonround spindle disks with $S=1.02$, cut $.71$, their common positive taper and their $.20$ ruled ends admit the following continuous hard-piece placements. Choose a final height $1.34\le H\le1.60$, a pole radius $P>H$, a horizontal direction $e$, and a final additional world yaw $\zeta$. The upper pole moves to $(w\sqrt{P^2-H^2}\,e,\,1.30+(H-1.30)w)$, with $w=\tau^3(10-15\tau+6\tau^2)$. Its lower counterpart is the central inverse. For $P=1.68,1.76,1.82$, respectively, every compact closing surface retained in the original radius $1.4985$ satisfies $\delta_E\ge .1815,.2615,.3215$, while the same two endpoint times satisfy $\delta_{\rm mat}>.9323>.3D_0$. The height $H$ can be chosen independently within its stated range. The full hard-component normal strips and material metrics persist. No fixed metric or tube on a free joining annulus is assumed in these statements about the hard pieces. [Original disk, taper and belt](R939-the-two-continuously-moving-polar-disks-carry-one-exact-metric-through-a-positive-taper-and-a-finite-ruled-belt-with-whole-hard-piece-tubes.md) · [Quarter-turn waist marks](R939-the-true-quarter-shift-of-the-wide-waist-and-a-shorter-polar-translation-pay-the-two-motion-bounds-at-the-same-endpoints.md)

## Whole-space change of the free annulus

Let $H_o=1.30+.57w$ be the height of the previous upper piece. For an upper-world point $(v,z)\in\mathbb R^2\times\mathbb R$, put
$$
 x=\operatorname{clip}_{[0,1]}\frac{z-.112}{H_o-.60-.112},\qquad
 \chi=x^3(10-15x+6x^2),\qquad b=[4x(1-x)]^3.
$$
Take any smooth controls $0\le A\le.86$, $.36\le R\le1.09$, $d\in[-.14,.14]^2$ over the full motion. The finite-surface implementation permits independent initial and final values and interpolates them by $w$. With $s=.06$, write
$$
 V=(1-Ab)v+Ab\left(R\,v/\sqrt{s^2+|v|^2}+d\right),\qquad
 F(v,z)=\left(R_{w\zeta\chi}V+w\sqrt{P^2-H^2}\,\chi e,\quad z+(H-1.87)w\chi\right).
$$

At fixed $z$ the nonlinear radial summand has nonnegative derivative in each horizontal direction. Its tangential derivative is $R/\sqrt{s^2+|v|^2}$ and its radial derivative is $Rs^2/(s^2+|v|^2)^{3/2}$. Before the final rigid motion the whole horizontal map has smallest derivative at least $1-Ab\ge.14$. The height derivative is at least
$$
 1-\frac{15}{8}\frac{(1.87-H)w}{.588+.57w}
 \ \ge\ 1-\frac{15}{8}\frac{.53}{1.158}>.14 .
$$
The height maps onto the entire real line. On each horizontal plane the positive radial derivative and linear growth give a global diffeomorphism before the two translations and the rotation. The cutoffs have zero first and second derivatives at their constant ends. Thus $F$ is a global $C^2$ diffeomorphism. Apply it on the upper half and use $-F(-X)$ on the lower half. They are both the identity near $z=0$.

The upper donor is unchanged below $z=.112$, which contains the entire original shoulder through ring 23, since $z\le .01+.096576$. The polar piece, up through its outward ruling, has $z\ge H_o-1.40(.726)^2/2-.209>H_o-.60$. It therefore undergoes its single rigid motion throughout an open neighborhood, with all physical jets preserved there. Lower material longitude is offset by $\pi$ in its upper donor before central inversion. On the waist, $-\Gamma(u+\pi)=\Gamma(u)$, and the two vertical mirrors of the hard shoulder compose to horizontal half-turn. This identification gives the same true central waist and reflected shoulder through the seam. The changed polar $z$ preserves the earlier rim-to-shoulder normal-strip separation since $1.30+(H-1.30)w\ge1.30$. Horizontal translations and world yaw leave its lower height bound intact. This proves the same disjointness of the entire retained cap, belt, and shoulder tubes at $r=.30$. [Two actual shoulder mirrors, full annular normal strip and diameter control](R938-the-complete-reflected-wide-waist-normal-strip-through-circle-68-has-radius-at-least-0.3005.md)

In the compact frame the horizontal mixture in $V$ uses the original point and a point of horizontal norm at most $1.09+\sqrt2\,.14<1.29$. Where the mixture is active, $0<z<.70$, so this second point at the same height has norm below $1.47$. Convexity of the radius $1.4985$ ball preserves the complete compact bound even when the compact joining image itself changes. The final poles have distance $2P$. For every Euclidean registration the difference of image diameters is at most twice their Hausdorff distance, giving $\delta_E\ge P-1.4985$. The same fixed pair of opposite waist marks reduces its separation by more than $2(.9323)$ at the quarter turn. These arguments compare the same two frames. The material angular shift on the upper polar piece can be chosen as $2\beta$, $\beta=\pi\tau/2$, independently of its world yaw $-\beta+w\zeta$.

## Registered paths across the two sides

Suppose the compact surface meets its required reach. Let $U(i,j)$ be an upper length for an actual path from material longitude $i$ on the upper waist seam to the upper polar mark $j$. The latter marks may include the pole. Under the lower material convention just described an upper path and its centrally inverted copy give
$$
 d_{\rm compact}(j^+,k^-)\le
 \min_i\left(U(i,j)+.02+U(i+\pi,k)\right).
$$
The middle path is an actual vertical segment of the straight waist. At the final time the Euclidean lower bound for this same pair is $|Q_j+Q_k|$. One may likewise use the upper-waist to upper-polar distance bounds on their own. Across two frames satisfying the common relative tolerance $\epsilon$ all these lower and upper lengths have ratio at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. This permits both kinds of motion to be screened together as $H,e,P,\zeta$ and the compact shape vary. It requires neither a rotational symmetry of the free join nor a rotational reference metric. For the tests using sampled join points, all chord upper bounds depend on the reach assumption for the same physical frame.

The explicit changes preserve an existing embedding when applied to that embedding. The bound on the whole free surface's reach, its actual signed curvature, the two ordered normal balls, and the common metric on that surface still require their own checks. [Complete spatial transformation and the two types of paths](../scripts/r939_bend_both_complete_polar_joins_toward_oppositely_shifted_caps_and_transport_the_initial_induced_material_metric.py)
