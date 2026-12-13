# Three snapshots on one pointwise rotation arc

**Proved.** Take three $C^2$ isometric immersions $X,Y,Z$ of a connected closed surface into Euclidean three-space. Mark the material, with no time regularity or intervening poses assumed. At each point consider the unique proper rotations $R_1,R_2$ taking the differential of $X$ to those of $Y,Z$. Suppose the frame of $X$ lies between the other two on a shortest rotation arc, **strictly** in between wherever the two are different. Where the two agree take that same frame. Then all three immersions differ only by ambient proper rigid motions. One may choose the interpolation fraction separately at every point, even on the half-turn locus with either arc choice. The positions themselves need not interpolate on lines.

This applies in particular to integrating one intermediate frame obtained by pointwise rotation interpolation. For a nonrigid pair, even the exact one-forms of such a single intermediate cannot be attained. In a least squares implementation using this seed the projected tangent planes must be allowed to turn away from the assigned arcs. There is no numerical lower bound on the cost here.

More generally, on the open set $\Omega$ of three pairwise distinct frames assume $R_1,R_2$ have a common axis. Set $d_{ij}=\sin(\theta_{ij}/2)$, where $\theta_{ij}$ is the rotation distance between frames $i,j$, using zero for the reference index. If
$$
                r=\frac{d_{01}d_{02}}{d_{12}}                         \tag{1}
$$
has compact inverse images in $\Omega$ of compact subintervals of $(0,\infty)$, then either $\Omega$ is empty or all three immersions differ only by rigid motions. This compactness hypothesis holds in particular if there are no simultaneous triple coincidences. For the shortest-arc assertion $d_{01},d_{02}\le d_{12}$, so $r$ extends by zero where any frames agree. In that assertion $\Omega$ empty implies all frames agree by strictness. In the more general statement with $\Omega$ empty one must allow coincidence of different pairs on different pieces.

## Restoring the local jet from snapshots

The following argument builds rotation data on $\Omega$ only. It requires no global primitive for the interpolated differentials. Use the orientation cover if necessary. Locally choose an oriented unit common axis $n$, and write $k_i$ for the cotangent of half the signed angle about $n$ of $R_i$. These are $C^1$ including at half-turns. For example the quaternion lines of the rotations have representatives $(k_i,n)$ since neither is the identity. Their difference $k_1-k_2$ never vanishes. Put
$$
           V=\frac{n}{k_1-k_2},\qquad \mu=\frac{k_2}{k_1-k_2}.
$$
Axis reversal negates both $k_i$, so both fields are global on $\Omega$. The sine difference identity gives $|V|=r$ from (1). Use the quaternion $Q_t=(1+t\mu,tV)$ acting by normalized rotation $R_t$. At $t=1$ and $t=\infty$ these are precisely the first and second relative rotations respectively. The angular one-form of $R_t^T dR_t$ equals
$$
 \frac{2}{|Q_t|^2}\big[t\,dV+t^2(\mu\,dV-V\,d\mu-V\times dV)\big].
$$
A vector-valued one-form $D$ has $[D]\wedge dX=0$ (brackets denote cross product) exactly when its image is tangent and its tangent trace is zero. This follows by evaluation on an orthonormal pair. Closedness of the differentials of $Y,Z$ gives this condition at the two indicated parameters. At infinity it gives the quadratic coefficient, then the linear coefficient at one. Thus
$$
          A=dV,\qquad V\,d\mu+V\times dV
$$
are both tangent and trace-free. In fact $R_t\,dX$ is closed at every parameter, with no claim about periods.

## The closed-surface step with possible frame collisions

These are the local equations of the [second-jet test](./R940-changing-the-local-rotation-axis-is-necessary-already-in-the-second-isometric-jet.md). Here are the details allowing missing points. Use $S=-dN$ on $X$, $h=V\cdot N$, $W=V-hN$ and $u=|W|$. Where $u>0$ use the tangent basis $W/u,N\times W/u$ and write $A$ by rows as $(a,b),(c,-a)$. Tangency and trace give
$$
 h\mu_1+uc=0,\qquad h\mu_2-ua=0,\qquad u\mu_1+h(b-c)=0 .
$$
Since $(r_1,r_2)=(u/r)(a,b)$, one obtains
$$
 r_1=(h/r)\mu_2,\qquad \mu_1=-(h/r)r_2,\qquad
 dr\wedge d\mu=(h/r)(\mu_2^2+r_2^2)\,dA_g .
$$
At $u=0$, $dr=d\mu=0$. Also $SA$ is symmetric by exterior differentiation of $N\cdot dV=0$. This yields
$$
 (dh\wedge dr)_{12}=-(u h/r)(S_{12}\mu_2-S_{22}\mu_1)
$$
as in the linked proof. In particular $|dh\wedge dr|\le C|h|$ on each compact $r$-band. Integrate the differential of $\chi(r)\sigma_\eta(h)\mu\,dr$, with $\chi$ nonnegative smooth compactly supported in $(0,\infty)$ and $\sigma_\eta$ smoothing the sign inside $|h|<\eta$ with derivative $O(1/\eta)$. Its support is compact in $\Omega$ by hypothesis. The derivative of the sign cutoff costs a term tending to zero by dominated convergence using the preceding bound. Stokes and the displayed nonnegative signed Jacobian imply $dV=dr=d\mu=0$ wherever $uh\ne0$.

On $u>0,h=0$ we have $a=c=\mu_1=0$. Thus $dV(W)=d\mu(W)=0$ throughout $\Omega$. The $C^1$ flow of $W$ in $\Omega$ is complete, since $r$ stays fixed along its trajectories and each such level is compact in $\Omega$. Both $V$ and $\mu$ are invariant. If $W\ne0$ and either differential were nonzero somewhere, both properties would persist all along that trajectory by invertibility of the flow differential. Consequently $h$ would vanish there throughout, and its image under $X$ would run with the constant nonzero velocity $V$. Boundedness of the immersion excludes this. We have proved $dV=d\mu=0$ where $u>0$.

It follows that $dr=d\mu=0$ everywhere in $\Omega$, also at $u=0$. Every nonempty connected component is open and closed in the whole surface: it lies in one compact positive level and its limit points still belong to $\Omega$ and to the same component. Thus if there is any such point $\Omega$ is the entire connected surface, and $r,\mu$ are constants. In particular the two signed angles are constant about the global axis $V/r$. At the identity and these two distinct angles the differentials are exact. All constant angles about that field now give exact differentials. Indeed Rodrigues' formula is linear in $1,\cos\theta,\sin\theta$ and the evaluation matrix is invertible at any three distinct angles modulo $2\pi$, since a line meets the unit circle at most twice. The same scalar linear combinations of $X,Y,Z$ give a continuous family of actual $C^2$ immersions with the original metric. The [finite-dimensional rigidity theorem](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md) makes them all congruent by proper rigid motions: the continuous family meets only finitely many classes, each closed by compactness of rotations after fixing one translation.

In particular for three noncongruent snapshots having common pointwise axes and some point of pairwise distinctness, **each choice of reference** must have a sequence approaching a triple coincidence with (1) bounded above and bounded away from zero. The other two frames then approach each other to second order relative to their distances to the reference. This is a necessary condition without a short-arc assumption. No extension across arbitrary such collisions was used.
