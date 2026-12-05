# A compact radial expansion gives a thick initial sphere whose complete open native shoulder has negative Gauss curvature

**已证明。** Let $X_0$ be the [original closed shared-jet initial sphere](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). The [.2979 reach proof](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md) applies to that particular Cartesian surface. On it the exact native biquintic metric has a genuine positive-curvature region next to the waist, witnessed at [all 960 angular nodes of the first cell](R939-the-new-equal-perimeter-fejer-waist-continues-across-the-actual-finite-native-shoulder-metric-by-its-relative-second-form.md). The following explicit change of the initial sphere removes that region. Its induced reference metric is a new choice.

Write $z_c$ for the common stored Cartesian height of the top of the short straight waist, the binary64 value displayed as $.01$. Set $H=1/512$, $\gamma=1/32$, $v=|z|-z_c$, and
\[
 f(v)=
 \begin{cases}\gamma v^3(1-v/H)^3,&0<v<H,\\0,&\text{elsewhere}.\end{cases}
 \qquad \Phi(X_h,z)=((1+f(v))X_h,z).
\]
This map and its inverse, which divides the horizontal coordinate by $1+f$, are $C^2$. The entire straight waist, both polar caps and their hard openings retain their original Cartesian data. At the endpoint of the straight waist, $f=f'=f''=0$ gives the original two-jet. The support occupies the two open horizontal slabs and is symmetric under the original horizontal reflection.

### The complete negative-curvature band of the new metric

In a native cell let $s$ be its actual radial material coordinate and $u$ its angular material coordinate. In the first radial interval let $t=(s-s_0)/(s_1-s_0)$. The original six derivative fields come from the exact binary nodal tensor Hermite source. The entire first angular edge has $X_s=e_z$, $X_{ss}=X_{su}=0$ and constant height $z_c$. Deleting the zero initial Bernstein control of a degree-$d$ polynomial and multiplying the successive controls by $d/(k+1)$ gives its exact quotient by $t$. This gives the fields
\[
 A=X_{ss}/t,\qquad M=X_{su}/t,\qquad V=(z-z_c)/t .
\]
Their endpoint values are limits. Directed enclosures on the tested cells also give $V>0$. For $q=\min(1,v/H)$, on the positive-height side the factored derivatives are
\[
 f'/t=3\gamma Vv(1-q)^2(1-2q),\qquad
 f''/t=6\gamma V(1-q)(1-5q+5q^2).
\]
Both formulas give zero above the upper cutoff. Apply the product rule to the horizontal part of $\Phi X_0$ using these factors. For the resulting $\widetilde X$, form $\widetilde n=\widetilde X_u\times \widetilde X_s$. The quantity enclosed on each box is
\[
 J=(\widetilde n\cdot\widetilde X_{ss}/t)(\widetilde n\cdot\widetilde X_{uu})
      -t(\widetilde n\cdot\widetilde X_{su}/t)^2 .
\]
The new actual Gauss curvature equals $tJ/|\widetilde n|^4$. All 960 first-interval angular cells were covered with 9,404 accepted boxes. The exact parameter mass is one and the list of unresolved boxes is empty. Over these boxes,
\[
 J<-4.46170\,10^{-7},\qquad
 |\widetilde n\cdot \widetilde X_{uu}|>.2098731,\qquad
 |\widetilde n|^2>.9788904.
\]
Every retained native cell of radial intervals 1–22 has $z-z_c>.00459883>H$. It therefore agrees with the old actual surface on those cells, whose directed curvature sign, regularity and nonzero angular second form were [already established](R939-the-new-equal-perimeter-fejer-waist-continues-across-the-actual-finite-native-shoulder-metric-by-its-relative-second-form.md). Thus the entire actual open shoulder from $s_0$ to station 23 has strictly negative Gauss curvature and a nonzero angular second form. The straight entry itself has zero Gauss curvature.

### Diameter, reach and the change of reference metric

The convex hull of the original sphere lies in $|X_h|<3/2$ by its existing world-coordinate bound. On that convex set let $\alpha$ bound $\|D\Phi-I\|$ and $\beta$ bound the bilinear operator norm of $D^2\Phi$. With $P=3/2$ one may use
\[
 |f|\le\gamma H^3/64,\quad |f'|\le(3/50)\gamma H^2,\quad
 |f''|\le(3/2)\gamma H,\qquad
 \alpha=\gamma H^3/64+P(3/50)\gamma H^2,\quad
 \beta=2(3/50)\gamma H^2+P(3/2)\gamma H.
\]
Indeed $|f'|/(\gamma H^2)=3q^2(1-q)^2|1-2q|$ has maximum $3/(25\sqrt5)<3/50$. The second-derivative bound follows from $6q(1-q)|1-5q+5q^2|\le3/2$. The resulting rational values are $\alpha=73753/6871947673600$, $\beta=28803/209715200$.

For any two points of the old surface write $d=X_j-X_i$ and let $N'$ be either new unit normal at $\Phi X_i$. The row $N'^TD\Phi_i$ is a scalar multiple of the old normal covector, with absolute multiplier at most $1+\alpha$. Taylor's formula along the old straight chord and the two old rolling-ball inequalities at radius $R=.2979$ yield
\[
 |N'\cdot(\Phi X_j-\Phi X_i)|\le
 \tfrac12\bigl[(1+\alpha)/R+\beta\bigr]|d|^2 .
\]
On the same chord $|\Phi X_j-\Phi X_i|\ge(1-\alpha)|d|$. Both ordered rolling-ball inequalities therefore hold for the new embedded sphere at radius
\[
 R'=\frac{(1-\alpha)^2 R}{1+\alpha+R\beta}
   =\frac{140679294505012930278547335411}{472255974729203091429235097600}
   >.29788780244 .
\]
They imply uniqueness of the nearest point at distances strictly below $R'$ by applying the inequality at either putative foot. The existing $D_0<2.962799$ gives $D'\le(1+\alpha)2.962799<2.962799032$. In particular the actual new initial sphere has $\operatorname{reach}>D'/10$. Its induced metric $\widetilde I_0$ differs from the original $I_0$ by at most $2\alpha+\alpha^2<2.147\,10^{-8}$ in the original uniform relative operator norm.

Run 47565729220, job 145816947926, verified the complete first cell on this new initial sphere in 1.469 seconds. The receipt is in artifact 15951897530 (1,257 bytes, SHA-256 `4574992a1b93a7e8ee68309847061ec32f4e49b58e25a6d93dfade326684f304`). This gives a thick initial metric with the required open-band sign. Physical developments three-quarters or all the way across the original shoulder, and any subsequent free bridge to a moving disk, have their own space-time metric and reach checks. [Directed source](../scripts/r939_remove_the_exact_positive_first_shoulder_cells_by_a_compact_spatial_radial_expansion_and_certify_its_new_metric_and_reach.py)
