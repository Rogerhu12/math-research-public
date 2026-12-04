# One Smyth pole supplies the large material displacement, and a round receiving cap supplies the change of shape

Retain the single upper Smyth disk $W=.15,h=1.17,0\le a\le1$. Assume the second material pole lies on its vertical axis at distance at least $1.30$ from the upper pole. The four upper rim labels and these two fixed poles give a quarter-turn discrepancy greater than
$$
 M_0=\sqrt{(.996690-.365549)^2+(.9924547-.341536)^2}>.90666
$$
after any one Euclidean registration. In particular this pays $.3D$ for every completion of diameter at most $3.02$. No shape, vertical mirror, quarter exchange, radius clock, or second copy of the Smyth disk is prescribed between these labels.

For a change of the physical image, suppose there is a round lower cap on which the material angle acts by ordinary rotation about that axis. A fixed smooth dent of positive removed volume can distinguish the initial and quarter-shifted images of any such completed static carrier. The construction permits the center of mass to lie on the axis. It uses a two-point volume moment whose order is determined by the actual completed solid. The remaining geometric problem is a single full annulus joining the Smyth outlet to the round cap with the required static rotational metric, diameter and signed normal tube.

## A single strongly curved upper pole

At the unshifted upper rim, write the four points as $(\pm a,0,c),(0,\pm b,d)$. On applying the material quarter turn and undoing the uniform target yaw by $-\pi/2$, the corresponding four targets are $(\pm b,0,d),(0,\pm a,c)$. Both poles remain fixed. The [directed true-rim enclosures](R938-the-fixed-moderate-smyth-poles-exclude-every-quarter-swapped-mirror-bridge-at-one-part-per-million.md) give $a>.3644$, $b>.996690$, $b-a>.996690-.365549$, $d-c>.9924547-.341536$ and $|d-c|<.72$. The last inequality also follows from $d\le1.06$ in the original placement and $c>.34046$. Translation along the axis preserves these differences. In particular $ab>(d-c)^2/2$.

Let $O$ and $l$ be an arbitrary orthogonal map and translation, and $e$ their largest error on the six labels. Centering the four rim-point errors about their mean and expanding gives
$$
 e^2\ge (a-b)^2+ab(2-O_{11}-O_{22})
              +\frac{(c-d)^2}{2}(1+O_{33}).
$$
For $\det O=1$, the horizontal trace is at most $1+O_{33}$, as follows from the unit-quaternion formula for a rotation. The right side is therefore at least $(a-b)^2+(c-d)^2$. For $\det O=-1$ apply the same trace bound to $O\operatorname{diag}(1,1,-1)$. It gives $O_{11}+O_{22}\le1-O_{33}$. For $O_{33}\ge0$, the second and third terms now sum to at least $ab+(c-d)^2/2\ge(c-d)^2$. In the remaining case, the errors on the two fixed poles at separation $L$ differ by $L(Oe_z-e_z)$, so
$$
 e\ge L\sqrt{(1-O_{33})/2}\ge1.30/\sqrt2>M_0 .
$$
These inequalities prove the claimed six-point bound. The data use exact positions on the true disk, not points chosen by an interior fit. A shorter sweep of $1.55$ retains the previous bound $.88586464396026$, since the four upper targets move by at most $\pi/2-1.55$ on the last arc and the poles stay fixed. [True quarter angles and directed endpoint values](../notes/2026-12-04-47367339899-new-polar-heights-clear-the-hard-diameter-and-marking-budgets-but-the-two-meridians-miss-a-common-length.md)

## Locating a genuine physical mark on any open spherical part of the receiving cap

Let $\Omega$ be the bounded solid enclosed by the static carrier and let $R$ be the physical quarter rotation on the round receiving cap, including its axis placement. The upper pole lies on that axis. Its horizontal tangent plane has distinct principal curvatures $h(1\pm e^{-W})$. Consequently $R\Omega\ne\Omega$. In particular, the finite signed measure with density
$$
 d\mu(x)=[1_\Omega(x)-1_{R^{-1}\Omega}(x)]\,dx
$$
is nonzero. For $j\ge0$ define the real polynomial
$$
 P_j(y)=\int |x-y|^{2j}\,d\mu(x).
$$
At least one of them is not identically zero. Otherwise the uniformly convergent exponential series on the compact support would give the convolution of $\mu$ with every Gaussian centered at every $y$ equal to zero. The Gaussian approximate identity would imply $\mu=0$. Since $P_0=0$, the first nonzero $P_j$ has $j\ge1$. The identity $\Delta_y P_j=2j(2j+1)P_{j-1}$ makes it harmonic.

A nonzero harmonic polynomial cannot vanish identically on an open patch of a round sphere. Its analytic restriction would vanish on the entire sphere; uniqueness for the interior Dirichlet problem would make it vanish on an open ball. Thus in any allowed open spherical patch, away from its pole and seam and with its swept support in the round cap, choose a point where $P_j$ has strict sign. A small smooth inward dent removes a fixed positive volume $W$ in a neighborhood where the sign is constant. With a smaller neighborhood one has $|P_j|\ge m>0$ there. For a compact solid define the Euclidean invariant
$$
 J_j(E)=\int_E\int_E |x-y|^{2j}\,dx\,dy .
$$
The self-interaction of $W$ is unchanged by rotation. Provided the dent and its rotated copies are in the solid on the original cap, exact cancellation gives
$$
 J_j(\Omega\setminus RW)-J_j(\Omega\setminus W)
       =2\int_W P_j(y)\,dy,\qquad |\Delta J_j|\ge 2m|W|>0.
$$
This distinguishes the two compact boundary images modulo all Euclidean motions, reflections included. The bounded-solid moments are well defined for any $C^2$ embedded sphere.

For example, if marked surfaces have reach at least $r$, area at most $A$, diameter at most $D_*$ and enclosed volume at most $V$, the [signed tube and symmetric-difference estimate](R938-one-smooth-moving-bump-and-a-uniform-reach-buffer-transfer-a-static-carrier-to-all-refinements.md) gives the explicit implication
$$
 \delta_E\ \ge\ \min\!\left\{r/4,\frac{2m|W|}{(25/4)AV(D_*+r/4)^{2j}}\right\}.
$$
Indeed any matching with boundary Hausdorff distance $h<r/4$ has symmetric-difference volume at most $(25/8)Ah$. Both bounded solids belong to the convex hull of the two boundaries, whose diameter is at most $D_*+h$; the two factors in the double integral each cost at most $V\,|E_0\triangle E_1|(D_*+h)^{2j}$. The constants $j,m,|W|$ must be obtained on a particular completed carrier for a numerical displacement claim.

## A single fixed metric for the whole family

Let $X$ be a full static sphere on a rotational reference $g$, with exact common donor registrations on open neighborhoods of the upper disk and lower round cap. Let $\sigma_t$ be material rotation through $t\pi/2$ and $R_t$ the matching physical rotation on the cap. On a fixed neighborhood of the material dent use $R_t$ applied to its initially dented embedding. On the remainder use $X\circ\sigma_t$. The fields agree on an open seam throughout the sweep. This is one $C^2$-continuous family with fixed reference equal to the original $g$ off the patch and the initial dent's induced metric on it. Any preexisting relative metric bound for the static carrier persists. The untouched upper four labels and two poles give the same material lower bound. With a strict tube and diameter budget one fixed sufficiently small dent preserves both for every time by compactness and normal-map stability. On a sequence of static refinements this treatment applies uniformly when the exact two hard patches, a uniform tube margin, a fixed material buffer, and the same reference are preserved. A lower bound for the image moment along the sequence additionally needs convergence of the original bounded solids to one admitting the chosen mark.

The lower spherical cap can have free radius, latitude cut and vertical placement within these geometric and pole-separation constraints. Its entire hard geometry and both orders of normal balls against the upper disk still need to be paid for any selection. A single bridge replaces the previous two prescribed nonround disks and the separate helical waist. An accurate static common metric and a corresponding resolved family remain open.

## The true round receiver may be shifted and tilted

The lower pole and the rotation axis of its round patch need not coincide with the northern vertical axis. This admits new rigid placements of the complete receiving cap without changing its metric. Let $P,S$ be the fixed material poles, decompose $S-P=l e_z+b$ with $b$ horizontal, and let $L$ denote the actual world axis about which the lower cap's material angle rotates its image. Use the upper Smyth disk and its registered outward extension as in [the single-disk bound](R938-one-smyth-disk-bounds-the-reach-of-every-registered-completion-without-any-spatial-mirror-on-the-free-surface.md). Suppose
$$
 |l|/\sqrt2-|b|>.913,\qquad \operatorname{dist}(P,L)<\sqrt2\,r,
 \qquad r=D/10\le\operatorname{reach}.
$$
The automatic diameter bound $D<3.027$, the material discrepancy $>.913$, and the spherical-patch construction of a genuine change of image all persist. In the axis condition one may use the uniform sufficient bound $\operatorname{dist}(P,L)<.281$ since the retained northern weak diameter gives $r>.199$.

Indeed, undo the target's *northern* material quarter yaw $Q$ about the vertical axis through $P$. The four upper rim estimates and their small outward extensions remain the same. The only separate orthogonal registration to exclude is an improper $O$ with $O_{33}<0$. As both poles stay materially fixed throughout the motion, a largest registration error $e$ on the two poles obeys
$$
 2e\ge |l(Oe_z-e_z)+Ob-Q^{-1}b|
       \ge |l|\sqrt{2(1-O_{33})}-2|b| .
$$
Thus this last registration also costs more than $.913$. There is no requirement that $Q$ agree with the actual quarter motion on the lower round cap.

Let $R$ be the true physical quarter rotation about $L$. If $R\Omega=\Omega$, the point $R P$ lies on the completed surface and has the same Gauss curvature as $P$. Its distance from $P$ is $\sqrt2\operatorname{dist}(P,L)<2r$. The reach distortion inequality therefore gives intrinsic distance less than $\pi r<.951$. Every path from $P$ to the exterior of the retained true upper disk traverses length at least one before it reaches its rim; polar arclength on this disk is exactly the coordinate $a$. Hence $RP$ lies inside this disk. There $w>0$ and
$$
 (q w')'=-q\sinh w<0,\qquad K=h^2(1-e^{-2w}).
$$
The curvature decreases strictly away from its center, so $RP=P$. Any real plane invariant under a right-angle spatial rotation is perpendicular to its axis. The horizontal tangent plane at $P$ must therefore be perpendicular to $L$. But a quarter rotation in that plane cannot preserve its two distinct principal curvatures at the pole. This contradiction proves $R\Omega\ne\Omega$. The signed volume measure, harmonic polynomial on a spherical patch, and body-moment proof above now apply with this actual $R$.

For example, choosing an axial separation above $1.85$, horizontal displacement below $.25$, and a cap axis through $P$ satisfies both displayed inequalities. A whole capped surface has not been obtained from these placement inequalities. Each chosen pose needs its own hard cross-distances, complete bridge, thick tube, and one common material metric.
