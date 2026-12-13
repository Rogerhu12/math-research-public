# R3250. A weighted variation from a projection of the two signed sets

There is a direct test on the marked sets of R3242 that requires **no regularity of their directions and no curvature test**. It gives a field and a quantitative first-order margin even at a specified positive error. It permits a double-contact set with interior. A single projection must work on the entire double set of one frame, but the projection and all the neighborhoods in the construction may vary from frame to frame.

## Test

Use a $C^2$ immersion $X$, the fixed material metric $g$, and any compact set $H$ of signed $g$-unit directions. Write $K$ for the intersection of its two base projections and $z=dX_p v$. Choose a vector $a$ and a positive number $b$, and set
$$
 h(p)=a\cdot X(p)+b|X(p)|^2/2,\qquad A(p)=a+bX(p).
$$
At every $p\in K$ require
$$
 0\notin\operatorname{conv}
 \{\,\sigma(A(p)\cdot z)z:(p,v,\sigma)\in H\,\}. \tag{1}
$$
When $K$ is nonempty one can also test this at $b=0$ and then take a sufficiently small positive $b$. Indeed a strict separating vector continues to work on an open neighborhood of the base point by compactness of the full marked set. A finite subcover of $K$ suffices. When each sign marks one line and the two lines are distinct, (1) holds precisely if neither line is perpendicular to $A$. More than one line for either sign is allowed under (1).

For example, if each double point has two distinct lines and the set of their **world directions** has zero one-dimensional Hausdorff measure, a projection works. The forbidden unit $a$ at $b=0$ lie in a union of great circles of area zero. To see this, cover the directions by balls of arbitrarily small sum of radii and cover the corresponding circles by equatorial bands with area bounded by a constant times the radii. This includes countably many double points and permits arbitrary variation of their directions. It also includes uncountably many points with the same two directions.

## Explicit field

On each of finitely many open patches covering $K$ choose a constant vector $w_i$ and a common $d>0$ such that all marks over that patch satisfy
$$
 \sigma(A\cdot z)(w_i\cdot z)\ge d.
$$
Use smaller patches still covering $K$ so this holds through their closures. Complete the cover by patches whose closures miss one of the two signs, assigning $w_i=\sigma_i A$ there for the only possible sign $\sigma_i$. This uses closedness of the signed projections. Let $\phi_i$ be a smooth subordinate partition of unity with supports inside the chosen patches and put $w=\sum \phi_i w_i$. Write $C$ for the union of the supports of the constant-vector patches.

On marks above $C$ at least one constant-vector test applies, even if the partition weight there is zero. Consequently $|A\cdot z|$ is bounded below there. With $Z=\sup |dXv|$ and $W$ the largest norm of a constant vector, one can use
$$
 \sigma(A\cdot z)(w\cdot z)\ge
 q=\min\{d,(d/(WZ))^2\}>0 .
$$
Indeed every contributing signed patch yields $(A\cdot z)^2$. Off $C$, near a marked point of sign $\sigma$ the field is exactly $w=\sigma A$, as the opposite patches have closed supports disjoint from this point.

Take $M\ge\sup |z\cdot dw(v)|$ on $C$, and $\ell>0$ no larger than the minimum of $|dXv|$ on the fixed unit bundle. Choose a smooth nonnegative scalar $\lambda$ on the height range with
$$
 \lambda\ge (M+b\ell^2)/q\quad\text{on }h(C).
$$
For $C$ empty use zero everywhere. One may localize $\lambda$ to a neighborhood of $h(C)$. Write $T$ for its integral over the height range and take the $C^2$ field
$$
 V(p)=-w(p)\exp\left(-\int_{h(p)}^{\max h}\lambda(s)\,ds\right).
$$
In the signed first variation, removing the factor $-2$ times the exponential leaves
$$
 \sigma z\cdot dw(v)+\lambda(h)\sigma(A\cdot z)(w\cdot z).
$$
This is at least $b\ell^2$ over $C$ by the two bounds. Off $C$ it equals $b|z|^2+\lambda(h)(A\cdot z)^2$. Thus on the entire marked set
$$
 2\sigma z\cdot dV(v)\le -2b\ell^2 e^{-T}.
$$
This argument needs control of the partition only on the patches meeting the double set and their transition regions. Large derivative costs there can still make the guarantee small.

## One fixed positive peak and the limiting test

For a movie with true peak $E>0$ in ordinary units let $H$ be the near set $H_\eta(X,E)$ of R3242 at a specified time. With this **actual** $X$ the bound on $V$ works on a time neighborhood with half its first-order margin, by upper semicontinuity of the closed near sets. At times with no near marks use zero on a neighborhood, in particular near the exact initial map. If the test works at every time, take a finite time cover and a continuous partition, using only zero near time zero. Call the interpolated field $V_t$. Use $Z$ uniformly for the movie, $R$ for an upper bound on all $|dV_t v|$ and $c$ for any common positive lower bound on $b\ell^2 e^{-T}/2$ for the nonempty tests. For
$$
 \tau E R^2\le c,\qquad \tau(2ZR+2c)\le\eta,
$$
the actual fields $X_t+\tau E V_t$ have true peak at most $(1-c\tau)E$. Indeed the signed linear term divided by $E$ is at most $-2c\tau$ on near marks and at most $2ZR\tau$ elsewhere. The quadratic term in either case costs at most $c\tau$. Shrink $\tau$ as necessary for the spatial $C^2$ geometry margins as in R3168. The reference and material labels do not change.

Alternatively apply (1) just on every nonempty Hausdorff limit from R3242, allowing independent $a,b$ per limit. Under its compactness and strict geometry hypotheses the finite-list proof there gives a common relative drop for all sufficiently small errors. This replaces both its marked-line hypotheses and the use of the intrinsic curvature resultant. Only $C^1$ compactness of positions with immersed limits is needed for the metric step alone. In that case the limiting test field is $C^1$ and can first be approximated in that norm by a $C^2$ field with strict margin.

For a fixed numerical movie the first test needs a verified cover of the near sets, including time between the knots. The limiting version alone neither estimates the starting threshold nor guarantees that repeated steps maintain (1). The world directions of the two signs can overlap in a limit even though the two actual extremal lines at a double point are orthogonal.
