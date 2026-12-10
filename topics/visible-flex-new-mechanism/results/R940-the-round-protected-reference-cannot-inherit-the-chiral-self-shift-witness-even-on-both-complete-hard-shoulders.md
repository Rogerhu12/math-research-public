# The rotational initial sphere and a chiral self-shift are different displacement tests

**Proved at the finite metric tolerance.** Use the complete
[protected f349 initial sphere](R940-the-protected-analytic-hard-metric-extends-to-one-fixed-C2-initial-sphere-with-a-complete-normal-tube.md).
At a comparison phase assume the exact nominal chiral cylinder of
the [604 position](R940-the-literal-shared-position-hard-shoulder-and-its-cylinder-have-complete-continuous-focal-and-positive-flow-bounds.md),
possibly with a common angular shift, occurs in a closed embedded
$C^2$ surface. Assume both full metrics compare to one common metric
within relative spectral tolerance $10^{-6}$ and the new surface has
reach at least $D_0/10$. Then a **single** rigid alignment gives
material displacement below **.8123** on the whole cylinder and
both registered hard shoulders $0\le\ell\le.282$. But
$$
 .3D_0\ \ge\ .6(1.3580882909)\ >\ .81485
$$
by the two opposite poles of f349. This is an upper bound only on
the indicated pieces in the stated alignment. The remaining soft
caps can change the full alignment problem and are not excluded.

## A shift of the terminal material is absorbed by the rotational reference

Write $R_\alpha$ for the material rotation on the disk coordinates,
extended to the full sphere. The twist of f349 depends only on
latitude, so $F_0 R_\alpha=S_\alpha F_0$ for a spatial rotation
$S_\alpha$. Consequently for any comparison map $X$,
$$
 \min_{A\in E(3)}\|X R_\alpha-A F_0\|_\infty
 =\min_{A\in E(3)}\|X-A F_0\|_\infty .
$$
Change variables in the supremum and absorb $S_{-\alpha}$ in $A$.
In particular the quarter-shift half-chord difference of a nonround
waist compared to **itself** cannot be assigned to this round initial
sphere. For the piecewise estimate align the cylinder axes, heights
and nominal angular origins after absorbing the common shift.

## Exact nominal waist

Let $c(u)=(\cos u,\sin u)$ and let $\Gamma$ be the half-turn centered
unit-speed primitive of the exact nominal tangent in the
[directed angular source](../scripts/r940_bound_the_full_gram_of_every_shared_jet_rectangle_on_the_new_chiral_angular_position.py),
function **tangent**. Since both curves are antipodal,
$$
 |\Gamma(u)-c(u)|\le\frac12\int_0^\pi|\Gamma'(s)-c'(s)|\,ds .
$$
The inclination of the unperturbed tangent relative to the circle
on $[0,\pi/2]$ is bounded between zero and the triangular tent
$\min(1.8s,.75(\pi/2-s))$. Indeed the original sharp switch of
curvature from $2.8$ to $.25$ is at $5\pi/34$. The actual smoothing
is a monotone switch symmetric in its interval of width $.04$, so
the integrated angle is unchanged after the switch and is no larger
during it. Nonnegativity follows from concavity and the endpoint
values. The second half is its reflected negative. The tent height
is $a=9\pi/34$. Integrating the exact tangent chord $2\sin(\psi/2)$
on its two linear sides gives $2\pi(1-\cos(a/2))/a$ after the
half-turn factor. The additional angle
$6.4[e(1-e)]^4$ is supported on an interval of length $.30$ and
$\int_0^1[e(1-e)]^4de=1/630$. The last bump is bounded by $2^{-14}$.
Using the unit Lipschitz bound of the tangent as a function of angle,
$$
 \sup|\Gamma-c|\le
 \frac{2\pi}{a}(1-\cos(a/2))+\frac{.15(6.4)}{630}
       +\frac{\pi}{2(16384)}<.64541 .
$$
For example $1-\cos x\le x^2/2-x^4/24+x^6/720$ and
$3.1415926<\pi<3.1415927$ suffice. The axial cylinder coordinates
agree exactly, so this pays the complete cylinder.

## Both complete hard shoulders without differentiating a metric error

On the upper shoulder let $H$ be the cylinder end and $W$ the point
on the same generator at distance $a_0=.049$ backwards, both inside
the actual cylindrical region including its endpoint. Let $E$ be
the registered meridian point at distance $s\in[0,.282]$ from $H$
in f349. In that reference the arcs $WH,HE,WE$ minimize with lengths
$a_0,s,a_0+s$: a meridian segment realizes the change of the signed
arclength coordinate, whose differential has norm one away from
the poles and whose continuous extension is 1-Lipschitz.
For $s<.07$ the triangle inequality alone gives
$.64541+(2+.0000011).07<.786$.

For the rest put $r=.2716<D_0/10$ and $\eta=1.1\,10^{-6}$.
Use a true minimizing geodesic of the **new** surface from $H$ to
$E$, of length $b$. We have $|b-s|\le\eta s$ and
$d(W,E)\ge(1-\eta)(a_0+s)$ by the two spectral comparisons.
The preserved straight generator $WH$ is minimizing. The earlier
[hard shooting comparison](R940-a-hard-geodesic-controls-the-forward-receiver-direction-at-one-ppm-and-tightens-both-upper-stadium-cap-chords.md)
gives for the initial angle $\delta$ to the forward vertical
$$
 \sin^2(\delta/2)
 \le \frac{\cosh((a_0+b)/r)-\cosh(d(W,E)/r)}
             {2\sinh(a_0/r)\sinh(b/r)}
 <\frac{\eta(.049+2\cdot.282)\,1.55}
           {r\cdot 2(.18)(.257)}<.000042 .
$$
Here $\sinh((a_0+b)/r)<1.55$ and the mean value theorem was used.
Thus $b<.2820004$ and $2b\sin(\delta/2)<.00367$.
Along the true minimizer the spatial unit tangent turns at speed
at most $1/r$. Integration of its chord distance from the initial
tangent yields
$$
 \big|X(E)-X(H)-s e_z\big|
 \le .00367+4r(1-\cos(b/(2r)))+\eta s
 < .00367+.14316+.00000032 .
$$
This step uses no curvature estimate derived from differentiating
the one-ppm error.

For f349, $0\le J'\le.49(1.02)s<.5s$ and $J'<.14$,
so the meridian unit tangent differs from the vertical by
$J'\sqrt{2/(1+\sqrt{1-J'^2})}<.503s$ for $s>0$.
Adding the two tangential estimates and the aligned waist gives
$$
 .64541+.00367+.14316+.00000032+\tfrac12(.503)(.282)^2
 <.8123.
$$
Reflection changes only the sign of the forward vertical. The same
alignment works for the lower shoulder even if its outer cap is not
a reflection. No winding, extra label correspondence, or derivative
control of an approximate isometry was assumed.

## Consequences for the continuing construction

The f349 metric remains a useful fixed target for solving the cap
equations. If f349 is also the physical initial state, a full marked
witness must come from outside these pieces in the indicated
alignment. If a nonround carrier is itself the initial state for
the intrinsic circle action, its **own** initial diameter and
whole-time normal radius must be proved. The separate f349 diameter
and reach do not pay them; a terminal construction ceiling 3.05
does not pay the nonround self-shift budget either. Also a pure
rotation of the material on a fixed image has zero unmarked change.
This corrects a possible normalization transfer, not a no-go theorem
for a cap, a full family, or the problem.
