# The actual intercept velocities move both axes of all five segments

**Proved.** Take the exact dyadic coefficients for the [zero-polar corrections](../notes/R940-shared-physical-changes-and-a-continuous-interval-at-the-sixteen-level-ninth-position.md) of the sixteen-level positions. Denote the moving fields by $F_i+sV_i$ for $i=0,9,18$, and use their axis exchanges as well. In particular the exchanged direction of $V_0$ moves the terminal position $F_{36}$. Throughout $|s|\le1$ the terminal marked distance from $F_0$ exceeds $.89644773$. The first interval and its exchanged terminal interval each have two strictly moving, disjoint axial intercept ranges. On any compact embedded subinterval containing the central time, the registered image distance of two times within that interval is bounded below by a positive constant times the time difference. In particular, the terminal image differs from the original image at **every noncentral parameter** in such an interval. This conclusion does not presume an interval width meeting the Gram or tube tests.

## Exact intercept evaluation

[Run 49237030887](https://github.com/Rogerhu12/math-research-public/actions/runs/49237030887), independent rational [intercept test](https://github.com/Rogerhu12/math-research-public/blob/c7bb01c4615e673f3544019cfe32a029716c77c5/topics/visible-flex-new-mechanism/scripts/r940_exact_waist_axis_rates_for_the_five_moving_intervals.py), using [archive 16724918689](https://github.com/Rogerhu12/math-research-public/actions/runs/49232797207) with velocity.npy SHA-256 43e70a86ca40c33b76615c3705e9d20a7c5e659152b88ee006ed6c63f747c718. This test is independent of the seventeen-position midpoint experiment in the same workflow.

The [fixed spline operator](https://github.com/Rogerhu12/math-research-public/blob/5e520b72d99c135b98a11bd85e537f3fa5f49e06/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) with the noncentral flag has 140 radial controls in each horizontal coordinate, 56 angular coefficients each. At the waist the first two positive radial knots are $h_1=.001,h_2=.0021$. The aligned left, middle, right cubic weights are $h_1/[2(h_1+h_2)],h_2/(h_1+h_2),h_1/[2(h_1+h_2)]$ by the cubic knot recursion on the reflected mesh. The first stored block is for the reflected radial index $1$, the second for index $0$. Thus the weights on the two blocks are $10/31,21/31$. In the angular direction the cubic endpoint weights are $1/6,2/3,1/6$. In zero-based indexing, write $a_j$ for the entries in a row of the velocity array. For $k=0,1$ set
$$
 X_k=(2a_{56k+1}+a_{56k})/3,\qquad
 Y_k=(2a_{7840+56k+55}+a_{7840+56k+54})/3.
$$
For the first axis, angular index $1$ is stored before index $0$ because of the reflected leftmost index. For the second axis index zero is suppressed, and angular index $56$ is the last one stored. Hence $x'=(10X_0+21X_1)/31$, $y'=(10Y_0+21Y_1)/31$. The script reads the exact binary64 values and evaluates these expressions as fractions.

| Position | $x'$ | $y'$ |
|---|---|---|
| 0 | $246593331207090207/146393360968959001624576$ | $-231138389136145467/36598340242239750406144$ |
| 9 | $831596521949500657/54897510363359625609216$ | $-815328788951288351/54897510363359625609216$ |
| 18 | $182991664061927357/9149585060559937601536$ | $-548975215081410647/27448755181679812804608$ |

## Simultaneous marked and image changes

By the [static diameter, marked and tube result](./R940-a-second-set-of-five-thick-spheres-from-sixteen-global-corrections.md), the first position has intercepts $x_0-y_0>.89645173269745$ and $D_0<2.98626$. Both intercepts are at least $.298654$ by the normal tube, since the surface normal at each axial endpoint is axial and its opposite is the reflection through the center. Thus the changes of less than $.001$ on either axis keep positivity and disjointness for $|s|\le1$.

For every registration, half the absolute change of distance between any two fixed labels bounds the marked distance from below. Use the two antipodal pairs on the horizontal axes, now with terminal intercepts $y_0+s y'$ and $x_0+s x'$. This gives
$$
 d_{\rm mat}\ge\max(x_0-y_0-s y',\,x_0-y_0+s x')
 \ge x_0-y_0+s(x'-y')/2>.89644773>.3D_0.
$$
Apply the [two-moving-axis result](./R940-two-moving-axes-give-a-uniform-image-distance-on-the-whole-interval.md) separately to the first and terminal intervals. The terminal center is congruent to the original image and every noncentral image differs from it. For $s\to0$ the [first variation](./R940-registration-cannot-reduce-the-first-order-image-change-on-a-three-mirror-interval.md) gives the additional explicit bound
$$
 \lim_{s\to0}\frac{d_{\rm E}(F_{36}+sV_{36},F_0)}{|s|}
 \ \ge |y'| > 6.3155\cdot10^{-6}.
$$
Here $V_{36}$ denotes the exchange of $V_0$. The presence of these directions supplies no interpolation between the distinct centers.
