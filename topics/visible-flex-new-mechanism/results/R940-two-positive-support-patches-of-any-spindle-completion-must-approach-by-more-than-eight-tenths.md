# Two positive support patches of any spindle completion must approach by more than eight tenths

**Necessary condition for the actual round spindle input.** A second moving rigid cap with an everywhere saddle annulus between it and the prescribed disk cannot close this construction. The obstruction also covers arbitrary nonpositive curvature outside these two pieces. It does not rule out a cap bending internally or multiple caps moving relative to each other.

Use the physical units and the two marks of the [inclined-plane movie](./R940-two-physical-inclined-plane-patches-change-both-complete-initial-latitude-belts-on-the-calibrated-thick-sphere.md). Here are the exact hypotheses needed. Two $C^2$ embeddings of a connected closed material surface have metrics $G_0,G_1$ satisfying
$$
              G_1\le (1.000002)^2G_0 .
$$
This follows in particular from one common metric with relative error at most $10^{-6}$. Require only initial reach at least $.2$ and initial diameter at most $2.002$. In the initial image the two marks are
$$
        p_\pm=(\cos1.7,\ \pm\sin1.7,\ 0).
$$
In the terminal image their distance is less than $.708$, as holds for $a=.66$ since the prescribed distance in space is $1.32\sin(1.70/.66)$. Put
$$
 E_\pm=\{(\cos v\cos s,\ \pm\cos v\sin s,\ \sin v)
       \mid 1.710<s<1.715,\quad |v|<.01\}.
$$
Assume that $-e$ is on the initial surface for all $e\in E_+\cup E_-$. These points lie well inside the round spindle disk, at $|s'|=\pi-s<1.432$. In particular the initial diameter is at least $2$ since the disk contains the two equatorial $y$-axis points.

For each sign independently, choose any $e_\pm\in E_\pm$ and **any** maximizer $q_\pm$ of the initial height in that direction. Identify these labels in the terminal position by primes. Then
$$
       |q_+-q_-|>1.791,\qquad |q'_+-q'_-|<.939 .
$$
Thus every such pair of labels shortens its chord by more than $.852$. For just the two equatorial directions $s=1.710$, with the corresponding antipodes included, the shortening exceeds $.884$.

## Localization by the initial diameter and reach

Suppress the sign. Since $q\cdot e\ge p\cdot e=\cos v\cos(s-1.7)>.99983$, the antipodal point gives
$$
 |q-e|^2=|q+e|^2-4q\cdot e\le 2.002^2-4q\cdot e<.094^2.
$$
Also $|e-p|^2<.00034<.019^2$, whence $|q-p|<.113$.

For completeness, for any two points $x,y$ on the initial surface with $d=|x-y|<.113$ their intrinsic distance $l$ is less than $.115$. Indeed, with $R=.2$, nearest projection on the joining segment has Lipschitz constant at most $(1-d/(2R))^{-1}$. To see this, for two points $z,w$ of the segment with feet $a,b$, the two rolling balls give
$$
  (z-a)\cdot(b-a)\le |z-a|\,|a-b|^2/(2R)
$$
and the analogous inequality at $b$. Adding gives the stated bound since both offsets are at most $d/2$. Hence $l\le d/(1-d/(2R))<.158<\pi R$. A minimizing geodesic of that length has ambient curvature at most $1/R$ by the rolling balls. Its tangent at arclength $t$ makes angle at most $|t-l/2|/R$ with its middle tangent. Projection of its chord onto that tangent gives $d\ge 2R\sin(l/(2R))$. This proves the assertion because $.4\sin(.115/.4)>.113$. The argument uses only the initial embedded surface.

The initial separation in the second coordinate is at least
$$
              2\cos(.01)\sin(1.715)-2(.094)>1.791 .
$$
Transport the two short material paths to the final pose. Its chord is at most $.708+2(1.000002)(.115)<.939$. In the two specified equatorial directions one may use $|q-e|<.091$, $d<.101$, $l<.103$, giving
$$
 2\sin(1.710)-2(.091)-.708-2(1.000002)(.103)>.884 .
$$
All the numerical inequalities follow for example from the alternating Taylor series through degree 15 for sine and 16 for cosine, with the next term as error bound.

## Why the moving annulus needs positive curvature or a nonrigid complement

The outward Gauss map is $C^1$ between two-dimensional manifolds. Almost every direction in each open rectangle is a regular value. At any maximizer with such direction the second form is semidefinite and has nonzero determinant, hence $K_0>0$. The Gauss image of the resulting support set for either sign has spherical area at least $.010\sin(.01)>.0000999$. Thus its integrated positive Gaussian curvature is at least that much, by the area formula. The set is measurable, for instance by taking the positive-curvature points with normal in the rectangle where the tangent plane supports the whole body.

For the prescribed initial hard disk its round part has $|s|\le 1.706$ and its thin adjoining collar can be taken with normal change below $.003$ in longitude before the negative annulus. Hence its positive part omits the two rectangles. In general this omission is the only additional hypothesis for placing the forced positive supports outside the hard piece. If every other positive point is on a single piece moving by one rigid motion, then any two of the forced positive supports on opposite sides keep their distance, contradicting the estimate. For any one rigid subset at least one of the two positive support sets must be entirely outside it. No assumption that the two poses extend to a movie was used.
