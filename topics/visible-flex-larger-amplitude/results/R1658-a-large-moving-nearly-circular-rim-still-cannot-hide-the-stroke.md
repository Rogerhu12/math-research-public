# R1658. A large moving nearly circular rim still cannot hide the stroke

Fix a lower bound $\rho$ on the reach of the entire connected closed surface in every configuration. In units of $\rho$, in a simultaneous choice of frames, suppose the same material circle stays sufficiently close in $C^1$ to
$$
                      (R\cos u,R\sin u,0),\qquad 1\le R\le R_*<\sqrt3 .
$$
It bounds a material disk whose tangent planes at the rim are close to horizontal and whose inward conormal points into the projected interior. Assume lengths of material curves on the whole surface compare both ways with the initial state within factor $1.01$.

**Then every disk label stays at displacement uniformly below $2\rho$ in these frames.** The allowable errors in the rim and tangent planes depend only on $R_*$. If $\rho=.1D_0$ and the rest of the material has a uniform strict gap in this alignment, the target is impossible. No graph, sign, curvature profile or registration in the interior is assumed.

The radius here can exceed the reach. Compare the [subreach cuff test R1531](R1531-a-flat-tangent-subreach-cuff-bounds-one-graph-with-an-area-budget.md). The argument below handles a moving nonplanar rim and bounds the actual marked displacement. It uses the **opposite** balls of a global orientation even at points far from their rim contacts.

## Projection onto the entire enclosed domain

Choose the unit normal pointing up at the rim. For any two feet the open tangent unit balls on opposite sides are disjoint by separation of the whole closed surface. Thus their centers are at distance at least two. Write a point as $(x,z)$, with $x$ horizontal, and its normal as $(n,q)$. The projected rim bounds a Jordan domain $\Omega$ between disks of radii $R\pm o(1)$. The errors below are uniform as the rim and plane tolerances tend to zero.

On the sheet over $\overline\Omega$ starting at the rim and satisfying $q>0$, $|z|<1$, neither equality can occur even as a limit. Indeed compare the center on the side of the point **towards** the horizontal plane, namely
$$
              (x-\sigma n,z-\sigma q),\qquad \sigma=\operatorname{sign}z,
$$
using either sign at zero, with the opposite center from the rim in direction $x-\sigma n$ (arbitrary when zero). Then
$$
             4\le (R-|x-\sigma n|)^2+(1+q-|z|)^2+o(1).            \tag{1}
$$
Here $|x-\sigma n|\le R+1+o(1)$. If $q=0$ or $|z|=1$, the right side is at most $\max(R_*^2,1)+1+o(1)<4$. The same argument by compactness yields uniform strict margins in both inequalities.

More explicitly take the open part of the disk over $\Omega$ with $q>0$ and $|z|<1$. It projects by a local diffeomorphism, proper over compact subsets by the preceding strict bounds and compactness of the disk. Each component covers $\Omega$, hence maps one-to-one since $\Omega$ is simply connected. The collar on the specified side of the rim lies in one such component. Its inverse therefore coincides near the entire projected rim with the inverse given by this collar. Its closure consists of this sheet and the original rim. The closure is open and closed relative to the material disk, so accounts for the whole disk. This also proves that the chosen orientation was consistent throughout the graph.

## Points with large height are strictly inside a unit ball

Put $h=|z|$. The same argument in (1) gives a uniform positive gap below one for $h$. For $h\ge1/2$, pass first to exact limiting inequalities. Since $1+q-h\le1.5$, the horizontal distance term required in (1) is greater than one. The alternative $|x-\sigma n|\ge R+\sqrt{4-(1+q-h)^2}$ is excluded. Thus
$$
 \begin{split}
 1+q-h &\ge\sqrt{4-R^2}>1,\\
 |x|&\le R-\sqrt{4-(1+q-h)^2}+\sqrt{1-q^2}.
 \end{split}
$$
In particular $q\ge h$. On this range the right side of the second line decreases with $q$, since $(1+q-h)/2\le q$ and $t/\sqrt{1-t^2}$ increases on $[0,1)$. Consequently
$$
                   |x|\le\sqrt{1-h^2}-(\sqrt3-R).
$$
All such points lie strictly inside the unit ball with a common margin by compactness. By (1) the same holds for sufficiently small perturbations, with a reduced margin. In particular two positions of a label with both absolute heights at least $1/2$ have distance uniformly below two.

## A chord shortcut for the remaining labels

We give the horizontal bound separately. Suppose the projected positions $x_0,x_1$ of one label in two configurations differ by $a\ge1.21$. Consider their common line. Let $d_i$ be the remaining distance from $x_i$ to the end of the chord of the radius-$R$ disk **away from the other point** in the exact limiting geometry. The same argument for perturbed data can use the circle of radius $R+o(1)$ enclosing both positions and the same angle labels at its ends. We have $d_0+d_1+a\le2R+o(1)$, hence the smaller $d$ is at most $1.13$ for small errors.

In the configuration with this smaller $d$, the Euclidean distance from the point to the corresponding material rim label is at most $\sqrt{d^2+1}+o(1)<2$. By the [short-chord gradient path](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md), their intrinsic distance on the **whole** surface is at most $2\arcsin(\sqrt{d^2+1}/2)+o(1)$. In the other configuration the projected distance from that same rim label is $d+a+o(1)$. Transferring the length implies
$$
            a\le 2(1.01)\arcsin(\sqrt{d^2+1}/2)-d+o(1)<1.10.
$$
Indeed the exact function of $d$ is convex on $[0,1.13]$ by composition and both endpoint values are below $1.06$. At zero use $1.01\pi/3$. At $1.13$ even $\arcsin(\sqrt{1+1.13^2}/2)<.9$ suffices. This contradicts the supposed separation. The shortcut may go outside the disk and uses only the given whole length comparison.

If one absolute height is below $1/2$, vertical separation is below $1.5$. Thus squared displacement is bounded by $1.21^2+1.5^2<4$. Together with the large-height case this proves the uniform gap.

## Application after interaction

For the $d=3,L=2$ input of [R1657](R1657-an-exact-two-fan-interaction-and-a-wide-opening-after-contact.md) take $\rho=.412$ in the original units. Any successful completion must pay at least this reach by the fixed backing. The marked rim converges in $C^2$ uniformly in the phases to a horizontal circle of radius $e^{-2/3}$, giving a dimensionless radius between one and $1.25$. The conormal for the missing side points into the projection. All displacement on the registered outer disk is uniformly small for sufficiently small positive $\eta$. Thus **no** second disk, even with an unrestricted nonradial interior metric, can supply the required motion in this regime. This also applies to the $d=3$ cut at contact since $e^{-\pi^2/24}/.412<1.62$. The $d=8,L=1.62$ aperture with radius greater than $.846$ is outside this test for $\rho=.412$.
