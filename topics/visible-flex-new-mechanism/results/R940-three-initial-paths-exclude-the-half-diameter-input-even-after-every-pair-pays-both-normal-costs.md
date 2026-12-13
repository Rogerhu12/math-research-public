# Three initial paths exclude the half-diameter input after every pair pays both normal costs

**Proved.** For the [all-direction equator](R940-all-projections-with-both-terminal-normal-costs-on-the-half-diameter-equator.md) the necessary error in a common metric exceeds $6400$ ppm if we retain just three initial path upper bounds and three final first jets as specified below, with final rolling radius at least $.995$. No position or normal at the common junction of those paths needs to be retained. The conclusion persists in an open neighborhood of the data, including the [eighteen controlled patches](R940-eighteen-independently-positioned-patches-and-six-controlled-transverse-geodesics-on-one-thick-sphere.md) when the indicated perturbations are sufficiently small. Thus further work on the two free disks should change the input, for example by increasing the relevant initial distances. The analysis concerns these data only.

## 1. A finite test at an unmarked junction

Let $A$ be any material point and suppose there are initial paths from $A$ to marked labels $i$ of lengths at most $l_i$. In another pose let $P_i,N_i$ be their positions and unit normal lines. Let the rolling radius in this pose be at least $r$. Assume a common metric with relative squared error at most $\epsilon<1$ in the two poses and put $\gamma=\sqrt{(1+\epsilon)/(1-\epsilon)}$.

For each unit vector $e$ put
$$
   \phi_i(e)=\arcsin|e\cdot N_i|,\quad
   \lambda(a)=a-\sin a,\quad
   F_i(e)=\gamma l_i-r\big(\lambda(\phi_i(e))-
                     \lambda((\phi_i(e)-\gamma l_i/r)_+)\big).
$$
A necessary condition is that there be a single $Y\in\mathbb R^3$ satisfying
$$
                e\cdot(Y-P_i)\le F_i(e) \qquad\text{for all } i,e .   \tag{1}
$$
Indeed take $Y$ equal to the unknown final position of $A$. Each path now has length at most $\gamma l_i$. At distance $s$ along it from $P_i$, the angle of the normal to $e^\perp$ is at least $(\phi_i(e)-s/r)_+$ by the principal curvature bound. Integrating the cosine of this lower angle bound gives (1). In particular for $e=\pm N_i$ the allowance at length $d$ is
$$
       \Phi_r(d)=
       \begin{cases}
          r(1-\cos(d/r)),& 0\le d\le\pi r/2,\\
          d-r(\pi/2-1),&d\ge\pi r/2 .
       \end{cases}                                                    \tag{2}
$$
For general $e$ the individual projection bound is sharp for an arc with just the curvature and initial normal constraints. Follow a circular arc of radius $r$ in the plane of the projected tangent and normal, turning toward $e$ until the tangent equals $e$, then a straight line. This can be realized in the product with a perpendicular line. At the change of curvature use a smooth shortening of the constant-curvature portion and a transition to zero to approach the value. This single-path claim concerns the support function only.

Any finite collection of nonnegative weights $a_i$ and directions with $\sum a_i e_i=0$ therefore gives
$$
                    -\sum_i a_i e_i\cdot P_i\le\sum_i a_i F_i(e_i).  \tag{3}
$$
Repeated labels may be used. Conversely, if (1) is infeasible, at most four half spaces already have empty intersection, with three sufficient in a planar test. Indeed adjoining six coordinate half spaces from one label gives a compact bounding box. Compactness reduces an empty intersection to a finite one. Now take the minimum over $Y$ of the largest violation for the finite family including the box. This coercive function attains a positive minimum. At a minimizer, the convex hull of the active directions contains zero, since otherwise a small step along the negative of its nearest point to zero decreases every active term. Write zero as a convex combination of at most four active directions, by eliminating affine dependencies among positive terms. Their combined violation is the positive minimum, proving the assertion. In a plane the identical proof uses four coordinate half spaces and at most three active directions.

## 2. Three particular paths and the terminal data

Use exactly the ideal input of the all-direction result. Its only required dimensions are
$$
 B=2.011,\quad b=1.005,\quad P=1.554,\quad L=3.115,\quad
 F=2.02,\quad G=.90,\quad H=1.765,\quad h=.05.
$$
Write $W=2H+\pi b$, $D=BF$, $S=P+D+L$ and $R=B+b$. The initial diameter is above $9.9659$ by the two reflected axial bend stations at angle $\pi/2$ with opposite height extremes of the core, and ball offsets on their joining line. The separation is $\sqrt{4(P+B)^2+4H^2}+2b$. The stated radius $.995$ is thus conservative even with small perturbations when the required reach is a tenth of initial diameter.

Work on the upper half as in the linked calculation. The junction $A$ is on the initial middle meridian at transverse label $v=W-h-1.30$. One path goes directly to its inner height-$h$ mark $P_0$ with length $1.30$. The other two paths are reflected images, going to the initial height-$h$ outer labels of arclength
$$
                 m=P+RF+2.905=10.55132
$$
from the respective outer middle marks. In the final pose both clocks are $G$. In the horizontal plane let
$$
 \alpha=(m-S)/b,\quad s=\sin\alpha,\quad c=-\cos\alpha,\qquad
 (X,Z)=\big(P+D\sin G/G+L\cos G,\ D(1-\cos G)/G+L\sin G\big).
$$
Here $\pi/2<\alpha<F$, and both far labels have migrated onto their caps. The final planar positions and horizontal unit normals, taking either sign of each normal line as convenient, are
$$
      P_0=(0,b),\quad N_0=(0,1),\qquad
      P_\pm=(\pm X,Z)+bN_\pm,\quad N_\pm=(\pm s,c).
$$
The common height is immaterial. Choose directions $N_0,-N_+,-N_-$ with weights $c,1/2,1/2$ so the sum vanishes. If the two far paths both have length at most $l$ near $8.91$, then for $\epsilon=.0064$ and $r=.995$ inequality (3) becomes
$$
       \gamma l\ \ge\ b+sX+c\big(Z-b-\Phi_r(1.30\gamma)\big)
                           +r(\pi/2-1).                              \tag{4}
$$
This is a constraint on an arbitrary continuation through $A$, including a motion carrying the junction off the plane of reflection.

## 3. A reproducible violation

The [program](../scripts/r940_charge_the_unmarked_junction_of_three_paths_between_equatorial_labels.js) gives one explicit far path. On the central product rectangle of length $P$ linearly interpolate $v$ from the junction to the first entry of `turns`, then linearly interpolate the entries over 16 equal turn angles. Finally interpolate from the last entry to $h$ over the terminal straight of length $2.905$. On the turn the metric is
$$
      dv^2+\big(B+b\cos(\min(\pi,\max(0,(v-H)/b)))\big)^2 d\theta^2 .
$$
All entries decrease, so the 256 right endpoint rectangles on each angular interval give upper sums. The two straight contributions are Euclidean. The V8 output with no arguments is

```
{"upper":89097198,"growth":10064207,"unitNeed":89700050,"expandedNeed":89680857,"margin":11602}
```

All fields are multiplied by $10^7$. The first two round up and the remaining fields round down. The last field is the right side of (4) minus $\gamma$ times the computed upper length. SHA-256 with one LF is `699d618d9f30aff4efedaa93fc844bffa29505a587264e8cccbf1a58553ff710`.

In particular $l=8.90973$ suffices and the right side of (4) is greater than $8.96807$, whereas $\gamma l<8.96695$. The trigonometric polynomials are those of the linked all-direction comparison. The arguments here lie in $[0,\pi]$ and $10^{-10}$ covers the function errors including argument arithmetic. Each nonzero square root in the upper sum exceeds $.00049$, and the squared residual test gives under $5\cdot10^{-11}$ error per term including the inputs. This and ordinary positive summation allow $10^{-6}$ on the path sum. The terminal values and growth have error below $10^{-7}$. The strict violation persists after all allowances.

For perturbed data keep the same three test directions and weights in (3). The support allowances are continuous in the marked normal lines, the lengths and the positions. Thus there is a strict violation also on an open neighborhood. In particular the nearby smooth initial placements admit the three corresponding short competitors by convergence in their first-order charts, and the registered disk interiors can use the inverse registration of these same paths. This establishes the claimed common-metric lower bound despite the success of all two-end comparisons.
