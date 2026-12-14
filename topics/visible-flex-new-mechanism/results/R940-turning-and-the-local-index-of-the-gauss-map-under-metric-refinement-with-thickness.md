# Turning and the local index of the Gauss map under metric refinement with thickness

**Proved.** Use the setting of [persistence on a positive patch](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#persistence-on-a-positive-patch-under-uniform-metric-refinement). The prescribed reference induces $H$, has continuous Gaussian curvature $K$, and is $C^{2,1}$ locally on the patches used here. The embeddings under consideration have reach at least $R$ and converge in the relative quadratic-form test to $H$, uniformly in space and the entire time interval. Use the same material and world mirror throughout. Each family is continuous in position in time. On the mirror take arclength for $H$, oriented once and for all, and fix an orientation of its image plane.

Take any sequence of times and any uniform position limit $Y$ after translations. Locally it is a $C^{1,1}$ isometry. Write $N$ for a continuous unit normal and $k$ for the signed turning rate of the limiting unit-speed mirror curve. Then

* Almost everywhere on the mirror,
  $$
                 R|K|\ \le\ |k|\ \le\ 1/R.                           \tag{1}
  $$
* In the open set $K\ne0$ the Gauss map has locally discrete branching. At each point $p$ of that set its absolute local index satisfies
  $$
                 1\le i(p,N)\le \frac{1}{R^2|K(p)|}.                 \tag{2}
  $$
  The sign of $k$ is constant a.e. on each connected mirror interval in that open set avoiding the branch points. Consequently a change of sign inside a negative patch can occur only where $R^2|K|\le1/2$.
* On a connected mirror interval with $K>0$ or $K<-1/(2R^2)$ one obtains the same signed bounds as for exact $C^2$ motions, provided the sign is anchored. For example, require at some time of each approximating family convergence on that interval to the prescribed reference curve, with the given orientation. If its signed curvature is negative, the bounds are $-1/R\le k\le-R|K|$. For positive curvature they are $R|K|\le k\le1/R$.
* Suppose two perpendicular plane reflections are realized, with two transverse material mirrors crossing at $p$. If $K(p)<-1/(3R^2)$, some fixed neighborhood of $p$ is free of branches for **all** the position limits. Thus the anchored sign conclusion holds on both mirror arcs in a sufficiently small fixed neighborhood. This last assertion supplies no numerical width.

The signs refer to limits. No nonzero error tolerance is asserted to preserve the pointwise shape operator.

## Gauss map and index

The [short-chord and midpoint argument](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#persistence-on-a-positive-patch-under-uniform-metric-refinement) gives local $C^{1,1}$ bounds independent of the sequence, $dY^TdY=H$, and the Gauss product equal to $K$ a.e. We also need the two principal curvature bounds a.e. One can pass the two-sided tangent ball inequality to the limit at each point. A converging subsequence of unit normals there has limit perpendicular to $dY$ by that inequality tested against all other points tending to the given point. The sign is irrelevant. At a point of second differentiability, take a second difference along any direction in the resulting inequality to obtain $|\mathrm{II}(v,v)|\le H(v,v)/R$.

Hence, in orthonormal frames, the two singular values $s_1\ge s_2$ of $dN$ obey
$$
          s_1\le1/R,\qquad s_1s_2=|K|,\qquad s_2\ge R|K|
$$
a.e. On a small disk with $|K|$ bounded below by a positive constant, use coordinates in domain and target orthonormal at the respective centers. Choose target orientation to make the Jacobian positive. In these plane coordinates $f=N$ is Lipschitz, has Jacobian bounded below a.e. by a positive constant and bounded distortion. Thus it is a mapping of bounded length distortion. The inner distortion in two dimensions is the essential supremum of the larger to smaller singular value ratio in the coordinates.

Use the following results in their plane case.

* [Ville Tengvall, *A self-contained proof to Martio's conjecture in the class of BLD-maps* (2022), (1.3) and Theorem 1.2](https://arxiv.org/pdf/2208.07072#page=3) gives the analytic criterion above and the index bound of [Aapo Kauranen, Rami Luisto and Ville Tengvall, *On BLD-mappings with small distortion* (2021), Theorem 2](https://arxiv.org/pdf/1909.08860#page=3). Such maps are open and discrete, and their local index is at most their inner distortion.
* [Rami Luisto and Pekka Pankka, *Stoïlow's theorem revisited* (2020), Theorems 1.2 and 1.3](https://arxiv.org/pdf/1701.05726#page=2) gives discreteness of the branch set and the local power model. In particular, index one implies a local homeomorphism.

Shrink the disk at $p$. The two coordinate distortions tend to one and $K$ is continuous, so the upper bound on the inner distortion tends from above to at most $1/(R^2|K(p)|)$. This proves (2).

## The trace on a curve

For clarity, the singular value inequalities were derived off a set of area zero and cannot simply be restricted to the mirror. Away from the discrete branches take a disk of injectivity. If $f$ in the plane charts has least singular value at least $m>0$ a.e. there, then its inverse on a smaller convex target disk is $1/m$-Lipschitz. Here is a direct verification. Put $C=\operatorname{cof}Df$ with rows indexed by target components. Its rows have zero divergence in distributions by the two-dimensional cofactor identity. For a smooth test $\phi$ supported in the smaller target disk the area formula gives
$$
 \int (f^{-1})_j(y)\partial_i\phi(y)\,dy
 =\int x_j C_{i\cdot}(x)\cdot\nabla(\phi\circ f)(x)\,dx
 =-\int C_{ij}(x)\phi(f(x))\,dx .
$$
The last step follows by approximating the compactly supported Lipschitz test in $W^{1,1}$. Changing variables back gives the a.e. inverse matrix as the weak derivative of the inverse. Its operator norm is bounded by $1/m$. Mollification on smaller disks gives the stated Lipschitz bound.

At any point of differentiability of the normal along the mirror away from branching, shrink these charts to orthonormal ones as before. The upper derivative bound for the normal follows by mollifying the forward map, and the lower by the inverse bound. The normal lies in the mirror plane and is a fixed choice of right-angle rotation of its unit tangent. This gives (1) there. The exceptional branch points on the open set $K\ne0$ are countable. At $K=0$ use the original short-chord upper bound. A locally injective continuous map from an interval into the unit circle in the mirror plane has a strictly monotone argument lift locally, with one choice of monotonicity on a connected interval. This proves the sign conclusion off branches.

For $K>0$ the local convexity argument from the cited persistence result already gives a fixed sign on each limiting interval. For $K<-1/(2R^2)$ use (2). Choose a strictly interior ordered triple of total arclength less than $\pi R$. On the short arc strict monotonicity and the turn bound give a nonzero determinant of consecutive chords of the same sign as $k$, by integrating the sines of pairwise angle differences. If that sign failed at another limiting time, continuity in time would give a sequence of intermediate times with determinant zero. Compactness gives a position limit there, contradicting the same argument. This transfers the anchored sign without a uniform time modulus.

## A transverse crossing

The product of the two reflections acts as a half turn on both tangent planes, in the source and at the normal on the target sphere. Indeed the reflection lines are distinct and the normal belongs to both image planes. In a tangent projection chart for $Y$ at the crossing and a tangent chart for the unit sphere, the normal map centered at its value is odd. A sufficiently small centered circle avoids zero in its image by discreteness. The winding of that image is odd, since opposite points have opposite images. Hence the local index at the crossing is odd. Under the last displayed threshold in the statement it is strictly less than three and must be one.

To prove the uniform neighborhood assertion, assume branch points tend to $p$ in a sequence of limiting surfaces. Normalize by translation. Their locally uniform $C^{1,1}$ bounds give a subsequence converging in $C^1$ to another limiting isometry. It can also be obtained by a diagonal choice of the original time slices converging in position. Choose consistent normal signs. Use a fixed small oriented disk about $p$ of injectivity of the limiting normal, with $K$ nonzero throughout its closure. The images of its boundary stay away from a small closed target disk about the limiting center normal. On this target disk the limiting degree has absolute value one. The same holds for the sequence by uniform convergence, and the nearby alleged branch values belong to that target disk. Every preimage has the same local orientation and a branch contributes absolute index at least two. This contradicts degree one.
