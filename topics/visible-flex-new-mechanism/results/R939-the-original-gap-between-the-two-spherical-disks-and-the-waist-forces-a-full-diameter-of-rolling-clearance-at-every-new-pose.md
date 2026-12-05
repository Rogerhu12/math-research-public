# The original cap-to-waist distance forces a full rolling-ball diameter of clearance at every pose

**已证明。** Use the [closed spindle with shared endpoint jets](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md) as the initial marked sphere. Its [certified diameter](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md) is greater than $2.9627$, so $r=0.29627$ is strictly below the reach required at every time. Let $A$ be the union of the two retained spherical material disks of angular radius $.83$ (the same bound holds up to $.832$ in the adjoining donor). Let $B$ be the entire material cylinder $|z|\le .01$ at the initial waist.

If both the initial and the new material metrics differ relatively by at most one part per million from any one common positive metric, and the new sphere has the required reach, then
\[
 \operatorname{dist}_{\mathbb R^3}\big(F_t(A),F_t(B)\big)\ \ge\ 2r=0.59254 .
\]
This is a clearance condition on the two whole sets. It applies to every time, arbitrary rigid placements of the two caps and any material parametrizations retaining those hard sets.

Indeed the initial northern donor has
\[
 z=H-Sh(1-\cos\eta\cos(v/h)),\qquad
 S=1.10,\ h=.69,\ H=1.44.
\]
Here $\eta,v$ are latitude and longitude of a point at spherical distance at most $\alpha=.832$ from $(0,0)$. In the metric $d\eta^2+\cos^2\eta\,dv^2$, sending $(\eta,v)$ to $(\eta,v/h)$ has operator norm at most $1/h$. Apply this to the minimizing radial great-circle path in the open hemisphere; its longitude lifts continuously from zero and its transformed length is at most $\alpha/h<\pi$. Consequently $\cos\eta\cos(v/h)\ge\cos(\alpha/h)$. Reflecting gives the southern estimate. Every initial material path from either disk to the waist therefore has length at least
\[
 d_* = H-Sh(1-\cos(\alpha/h))-.01
   > \sqrt{(1+10^{-6})/(1-10^{-6})}\,\pi r .
\]
The numerical implementation uses the stored binary64 values for the original donor and waist heights.

Suppose a pair of their new image points has Euclidean distance $d<2r$. The short-chord reach inequality used in the [two-sided material distance shell](R939-the-contracted-spindle-cannot-advance-even-its-first-marked-waist-circle-by-three-sixteenths-with-two-completely-free-terminal-shoulders.md) gives new intrinsic distance at most $2r\arcsin(d/(2r))<\pi r$. Comparing the lengths of its material pullback in the two metrics gives initial intrinsic distance less than $\sqrt{(1+\varepsilon)/(1-\varepsilon)}\pi r$. This contradicts the initial height separation. More quantitatively, a verified upper bound $d\le d_1<2r$ implies the necessary lower bound
\[
 \varepsilon \ge
 \frac{d_*^2-[2r\arcsin(d_1/(2r))]^2}
 {d_*^2+[2r\arcsin(d_1/(2r))]^2}.
\]
Only the lower bound $r<D_0/10$ was used. No reach or near-isometry assertion for a particular terminal candidate is assumed except as the hypothesis to be tested.

## A vertical pose window for an arbitrary strictly convex terminal waist

Let the terminal cylinder have horizontal convex cross section $K$ with support $h$ and heights $[-b,b]$. For a point $c$ in the horizontal plane define
\[
 m(c)=\min_{\phi}\big(h(\phi)-c\cdot n(\phi)\big).
\]
For $c\in K$, this is the largest radius of a disk centered at $c$ contained in $K$, and hence the distance to its boundary. For $c\notin K$, let $w$ be its nearest point in $K$. The supporting normal $(c-w)/|c-w|$ realizes $-m(c)=|c-w|$; every other normal gives at most that support violation. Therefore $|m(c)|$ is the actual Euclidean distance to the boundary in the plane, with either sign of $m$. For any point on an upper cap placed at $(c,P_z+z_{\rm rel})$ above $b$, the squared distance to the full cylinder is exactly $m(c)^2+(P_z+z_{\rm rel}-b)^2$. Every material point with $|m(c)|<2r$ imposes the lower height bound
\[
 P_z\ge b-z_{\rm rel}+\sqrt{4r^2-m(c)^2}.
\]
In the other direction, any previous upper bound $U$ on the length of a true initial material path from $(x_j,b_j)$ on a rim or waist to the cap mark supplies
\[
 P_z \le b_j-z_{\rm rel}+\sqrt{k^2U^2-|x_j-c|^2},
 \qquad k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}.
\]
A negative radicand excludes that placement. These two inequalities optimize the same height; the first is a constraint from the whole unlabelled waist, the second retains the original material endpoints. Their intersection only checks the constraints included in it.


## Directed endpoint witnesses

Run 47559525847, job 145797317635, recovered the three certified waist fields and all six previously fitted positions. The interval lower bound on $d_*$ is $.9419239652779903$ and the upper bound on $k\pi r$ is $.9307605862391690$. Each displayed pair uses the retained true rim $\alpha=.83$, the integer cap longitude $2\pi j/192$ and the indicated member of the stored 192-point material waist. The waist enclosure and the original screw primitives are evaluated at that same pair. The numbers below round the chord upwards and the metric error downwards.

| Waist, phase | Fit | Waist mark | Cap longitude index | Terminal chord upper | Necessary $\varepsilon$ lower |
|---|---:|---:|---:|---:|---:|
| 0, 0 | 0 | 177 | 160 | 0.4322632 | 0.5816044 |
| 0, 0 | 1 | 95 | 110 | 0.3067082 | 0.7902877 |
| 3, 1/4 | 0 | 9 | 188 | 0.1606204 | 0.9420872 |
| 3, 1/4 | 1 | 113 | 127 | 0.5042536 | 0.4184168 |
| 1, 11/60 | 0 | 176 | 159 | 0.3594604 | 0.7121219 |
| 1, 11/60 | 1 | 170 | 152 | 0.5253789 | 0.3603359 |

For the [all-time embedded example with both changing screw caps](R939-two-moving-spherical-screw-disks-and-the-changing-equal-perimeter-waist-fit-one-ambient-isotopy-of-the-certified-spindle.md), the first row forces this obstruction even though its entire three-piece hard locus passes the two ordered rolling-ball tests at every time and a complete embedded extension has both endpoint displacement bounds. Every free bridge retaining those same hard data and the required reach has the same obstruction. The argument allows different hard data to be tested independently.

The verification took 0.05201 seconds. Artifact 15949725929 contains 964 bytes, SHA-256 `58d3e4fd069cd459c96124450aa8a12b4f8e59d0bda11c1ce6afa92b01a1ce2f`. Its 2,931-byte unmodified summary has SHA-256 `9227b6b03bf84fe631fe59249c22da72b2a5b74bd80b1da85a97883c9fda9cd4`.

[Enclosure source](../scripts/r939_test_the_required_reverse_separation_of_the_entire_changed_waist_and_both_material_screw_disks_of_the_certified_initial_sphere.py) · [Recorded inputs](../computations/check_the_reverse_intrinsic_separation_of_two_moving_true_pitched_disks_and_the_whole_new_waist_20261205.json)
