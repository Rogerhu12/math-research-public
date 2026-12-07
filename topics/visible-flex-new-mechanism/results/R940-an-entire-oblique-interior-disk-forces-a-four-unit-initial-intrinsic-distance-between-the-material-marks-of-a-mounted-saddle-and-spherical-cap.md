# An oblique interior disk enforces a marked intrinsic distance on a new mounted saddle and cap

The lower bending disk uses the diagonal domain $x=s+v$, $y=s-v$, $-1.35\le s\le.84$ and $|v|\le.05$ in the mounted frame of the [positive-width material strip](R940-a-plane-quadrant-carries-an-entire-positive-width-material-band-from-a-bending-saddle-across-a-rounding-and-onto-a-spherical-cap.md). The two marked material points are $P=F_{10}(-1.35,-1.35)$ and $Q=c_{\rm old}+2.315W$. The new static spherical patch has outer radius $2.18$ and center $Q-2.18W$. Working ball radius is $R=.49$. The prescribed strip crosses the planar approach and its full normal rounding in the azimuth range $.977802\pm.003$, then continues along the spherical arc to $W$. The upper and lower patches inherit their full common metric on this connected disk. The complementary surface remains free.

## A constraint on every intrinsic path

Let $m=(P+Q)/2$, $e=(Q-P)/d$ and $d=|Q-P|$. The spheroid with foci $P,Q$ and distance sum $4.055$ has squared semiaxes $a^2$ and $b^2=a^2-d^2/4$, with $2a=4.055$. Set $S=b^2I+(d^2/4)ee^T$, $n=(957932,-110852,264724)/|(957932,-110852,264724)|$, $h=-.15$ and $z=n^TSn$. Both foci lie strictly on opposite sides of the plane $n\cdot(X-m)=h$. Completing the square places the center of its elliptical section at $m+hSn/z$. On the plane the major semiaxis is $ab\sqrt{(1-h^2/z)/z}$ and the other is $b\sqrt{1-h^2/z}$.

Put a closed disk of centers normal to $n$ at $O=m+hSn/z+.125n$ with radius

$$
r_c=ab\sqrt{(1-h^2/z)/z}-\sqrt{R^2-.125^2}.
$$

The union of its closed $R$-balls contains the entire elliptical section, since its section by the original plane contains the circumscribed circle. If an embedded completion contains those balls in the enclosed body, every path on its boundary from $P$ to $Q$ has length **at least $4.055$**. Any path crosses the plane, and an intersection strictly inside the ellipse belongs to the interior of the ball union. The Euclidean lengths of the two legs from that intersection therefore sum to at least $4.055$. The argument allows any topology of the complementary surface.

## Checks against the entire prescribed material

For all points $X$ on the initial hard patch with its physical outward normal $N$, the distance from $X+RN$ to the disk of centers exceeds $.9801$. Every distance from $X-RN$ to the disk of centers is below $4.79-2R$. The hard inward centers also fit the box $[-.6,.6]\times[-2.2,.3]\times[.25,1.65]$. Checking the box diameter, the disk diameter, and their cross distances gives an upper bound $4.79$ for the diameter of the convex hull of all the prescribed inward balls. This leaves room for the material displacement. At the opposite endpoint the marked Euclidean distance is less than $4.05$, and half its change exceeds $.3(4.79)$. The initial path bound exceeds the terminal chord multiplied by $1.000002$ by more than $.0035$. This establishes the two-mark length budget conditional on filling the separator.

The Arb computation covered the diagonal saddle strip, planar strip, entire rounding, first spherical strip and the narrow spherical arc in respectively 151, 1, 117, 1 and 81 processed boxes. The earlier mounted sphere has a separate two-ball lens witness more than $.09$ above the upper supporting plane and more than $.25$ outside its circumsphere. Those two inequalities were verified directly for that earlier body. [Directed source](../scripts/r940_certify_a_complete_oblique_interior_separator_for_the_mounted_saddle_landmarks_against_all_continuous_upper_and_lower_tangent_balls.py) · [Seven successful jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/47904972838)

## Two complete finite initial surfaces

The extremal tangent-ball extension with 2,160 sampled hard inward centers and 4,308 sampled separator centers produced one connected finite boundary component. Its computed minimum gradient radius was $.3132251$. Adding 16,192 admissible centers inside their convex hull raised this value to $.4181874$ at the same diameter budget $4.7670951$. Both alpha complexes had $b_0=1$ and $b_1=b_2=0$. The intermediate spacing $.12$ hit a singular floating-point circumcenter solve. The finer surface's radius still falls below its target $.4767095$. The finite tests do not certify a suitable smooth completion or equality of the metric on the complementary disk. Other cross-patch pairs can require additional interior regions to control their distances. [Finite source](../scripts/r940_build_the_whole_free_initial_saddle_cap_around_the_oblique_separator_and_verify_every_finite_skin_cell.py) · [Original computations](https://github.com/Rogerhu12/math-research-public/actions/runs/47905475908)
