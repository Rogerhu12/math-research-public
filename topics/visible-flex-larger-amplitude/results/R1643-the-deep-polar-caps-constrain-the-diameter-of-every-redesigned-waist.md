# R1643. The deep polar caps constrain the diameter of every redesigned waist

The true polar disks of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) are kept at the initial time, all the way down to $x=2$. Allow an arbitrary new metric on $|x|<2$ and an arbitrary new waist. Each initial disk may move outward by the same axial displacement $d$, leaving the centers related by reflection in the waist plane. All lengths use the units of the original disks. The test below concerns only the initial placement. It therefore applies whatever registration or physical deformation is subsequently chosen.

In the upper cap let $r,z,a,b$ be the functions of R1600 and let $e=.332$. For $\sigma=\pm1$ write
$$
 H_\sigma(x,d)^2=(r+\sigma ea)^2+(z+d+\sigma eb)^2.
$$
Then
$$
 \frac{D_0}{2}\ \ge\ R(d)=\sup_{x\ge2,\ \sigma=\pm1}H_\sigma(x,d).
$$
Indeed the two reflected cap points at azimuths $q$ and $q+\pi$ are antipodal, and the squared radius in the frame centered in the waist plane is
$$
 (r+ea c)^2+\tfrac14 e^2a^2(1-c^2)+(z+d+eb c)^2,\qquad c=\cos2q.
$$
This polynomial is convex in $c$. Thus $2R(d)$ is exactly the diameter of the union of the caps, including the polar limits. The arbitrary completion can only raise it. A common rigid motion of the entire initial arrangement does not matter.

For any material initial point with radius of curvature $1/C$ in a principal direction, the tube requirement now gives
$$
                    C R(d)\le 5.                       \tag{1}
$$
In particular one can take $C$ at a single point of the cap and apply this inequality to every possible band. One can also take it on a particular fitted band. The cap point providing $R$ and the point providing $C$ need not be related. If $C>0$, every cap label used as a radius witness imposes
$$
 d\le \sqrt{(5/C)^2-(r+\sigma ea)^2}-z-\sigma eb,
$$
with impossibility if the radicand is negative. A strict violation remains one for a neighborhood in the $C^2$ topology.

There is a position refinement available before solving for any band metric. Let $X,N$ be any cap point and unit normal of any phase. Write $P$ for a point in the waist plane and take $s=.2R(d)$ (or use any positive lower estimate). The two open balls centered at $X\pm sN$ of radius $s$ exclude $P$ from the surface at that phase whenever
$$
        |P-X|^2<2s|(P-X)\cdot N|.
$$
Thus every such cap point gives up to two excluded open disks on the waist plane. Their radii are $\sqrt{s^2-(X_3\pm sN_3)^2}$ when the radicand is positive. The initial $d$ fixes this restriction even for a differently positioned cap at a later time.

For the usual marked quarter interchange, the two opposite axial pairs with waist radii $w_0,w_1$ give material lower bound $|w_0-w_1|$. The difference between the two chord lengths is twice this number. In order for this witness alone to meet the amplitude requirement one needs $|w_0-w_1|\ge .4R(d)$. In particular the contrast must include the entire rim lift as well as any free correction. A smaller contrast does not exclude other witnesses.

## Bounds with the true disks

At $x=365/128,\ q=206\pi/512$ on the unchanged upper disk the larger absolute curvature is greater than $2.85912$. At $x=452/128,\ \sigma=+1,\ d=.20$ the half-diameter is greater than $1.75341$. The unrounded product exceeds $5.01322$. This rules out **every** completion for $d\ge .20$, since the label attaining this last lower estimate has positive shifted height. Indeed $z=\lambda\int_0^x r^2>0$ and $w=g'/g+p/2$ in the field formulas satisfies $w'=p^2-(g'/g)^2$, with $w(0)=0$ and positive derivative at every positive zero. Equivalently $w'+(g'/g-p/2)w=3p^2/4$, hence $b=hw/\lambda\ge0$. No information about the tangle of normals in a new waist is needed.

For the eight initial surfaces fixed in the [joint waist tests](../notes/2026-12-10-r1643-complete-riser-designs-and-frozen-initial-checks.md), the band witnesses alone, paired with a cap radius, exclude words 2, 3, 4, 5 and 7 by (1). For words 0 and 1 the specified axial contrast divided by $D_0$ is below $.19208$ and $.19714$ respectively. Word 6 is inconclusive under both one-sided witness bounds on the initial shape. It fails the common-metric target in the computed connection. None of these tests proves an obstruction to shortening, tilting or replacing the caps, or to a new physical middle.
