# R940. A common star center for the complete two-sided normal tube

Let $X$ be a $C^2$ immersion of the two-sphere in Euclidean three-space with a chosen continuous unit normal $N$. Suppose $r>0$, $r\max_i|\kappa_i|<1$ on the whole sphere, and there is a point $c$ for which
$$
 \inf_u (X(u)-c)\cdot N(u)>r.                         \tag{1}
$$
Then the map $(u,s)\mapsto X(u)+sN(u)$ is one-to-one on $S^2\times[-r,r]$, nonsingular in its interior, and $\operatorname{reach}(X(S^2))\ge r$.

Indeed put $X_s=X+sN$. For $-r\le s\le r$ its derivative in the surface is $dX(I-sS)$, where $S$ is the shape operator. The two eigenvalues of $I-sS$ are positive. The oriented normal is still $N$ and $(X_s-c)\cdot N>0$. In particular the projection $P_s=(X_s-c)/|X_s-c|$ to the unit sphere has everywhere positive Jacobian. Each $P_s$ is a local diffeomorphism from a connected compact surface onto the sphere. Its image is open and closed, the map is a covering, and simple connectedness of the target makes this covering one-sheeted. In particular $P_0$ shows that $X$ itself is embedded, and $N$ points outward since it has positive dot product with the radial vector. Every parallel therefore has a single radial function $R(s,\omega)$ about the same center. At fixed $\omega$, differentiating $X_s(P_s^{-1}\omega)=c+R(s,\omega)\omega$ and taking the normal component gives
$$
 R_s=1/(N\cdot\omega)>0.
$$
The movement of $P_s^{-1}\omega$ contributes only tangential velocity. This proves that the different parallels are disjoint. For a point at distance less than $r$ from the compact surface, every nearest point produces a representation in this normal tube, including its sign. Injectivity gives a unique nearest point. This is the asserted reach bound.

For the R940B or R940C family suppose the free image at phase $\beta$ is $Q_{-\beta}X$ and the marked patch is stationary. Material labels may circle around the free part. Test $c_\beta=Q_{-\beta}c$. Every moving constraint in (1) is its phase-zero constraint. On a stationary point $P$ with outward unit normal $n$, minimization over the complete time circle gives the exact support
$$
 P\cdot n-c_z n_z-|c_{xy}|\,|n_{xy}|.
$$
Thus (1) can be evaluated at two sets of spatial labels once for the full time circle. Curvatures are likewise invariant on each physical patch. The radius required by the problem is $.1 D_0$ for the full initial image. Upper rim, planar center and any one-sided charts at the joins belong in the test. The prescribed grip and the actual held displacement have independent verifications.

For a finite set of labels, maximizing the common lower support uses unknowns $(c,\ell,b)$ with $b\ge|c_{xy}|$. Each moving point gives the affine row $c\cdot N+\ell\le X\cdot N$. Each stationary point gives $c_z n_z+|n_{xy}|b+\ell\le P\cdot n$. Eliminating $b$ recovers the displayed full-time inequalities. Any center, including a center found on a finite sample, may be used in a subsequent directed whole-patch check. Success on samples alone gives the values there. Failure to find the sufficient center does not violate either sign of the required normal-ball test.

For a genuine Cartesian perturbation $Y$ at a fixed label with $h_{ij}=X_i\cdot X_j$, differentiate the orthogonality and unit norm of $N$. This gives
$$
 \delta N=-\sum_{ij}X_i h^{ij}(N\cdot Y_j),\qquad
 \delta\big[(X-c)\cdot N\big]
 =N\cdot Y+(X-c)\cdot\delta N-N\cdot\delta c .
$$
Use both Cartesian tangents at the pole. If the diameter chord $P-Q$ is held active in a trial model, its length derivative is $(P-Q)\cdot(Y_P-Y_Q)/|P-Q|$. All competing support and diameter points may become active in the new shape. Repeating the entire support and diameter evaluation at the new state respects these possible changes. A common-center search supplies a sufficient geometric direction even when the shape space also includes candidates outside this star-shaped class.

## Inverse radial spatial changes

Fix a set of material labels on the original physical shape and a center $c$. Put $w=X-c$, $h=w\cdot N>0$, and denote by $w_T$ its tangential component. Let $u$ be a positive $C^2$ function equal to one on the grip and a neighborhood of its join. Move actual material points to $Y=c+w/u$. In the following formulas the gradient, Hessian and unit normal belong to $X$. Define
$$
 B_i=uX_i-wu_i,\qquad
 V=(u-w_T\cdot\nabla u)N+h\nabla u .
$$
Then $Y_i=B_i/u^2$, $V\cdot B_i=0$, and $V\cdot w=uh>0$. The ray projection is unchanged, so $V/|V|$ is the corresponding outward normal. In particular
$$
 (Y-c)\cdot N_Y=h/|V|,\qquad g^Y_{ij}=B_i\cdot B_j/u^4 .
$$
An exact finite-step support condition at this label is the second-order cone $|V|\le h/r_*$, where $r_*>0$ is a chosen radius. For a whole reach bound choose $r_*>.1D_0(Y)$ or keep strict margin in this inequality at the required radius. The complete stationary cap retains its full-time test. This construction only uses the star representation on the region where $h>0$.

With $II^X_{ij}=N\cdot X_{ij}$, differentiating $Y$ a second time gives
$$
 II^Y_{ij}=\frac{C_{ij}}{u|V|},\qquad
 C_{ij}=(u-w_T\cdot\nabla u)II^X_{ij}-h(\mathrm{Hess}_X u)_{ij}.
$$
Indeed $V\cdot X_i=hu_i$, so the two first-derivative product terms cancel the $2w u_i u_j/u^3$ term exactly. Removing the tangential connection of $X_{ij}$ leaves the covariant Hessian displayed above. Both $B$ and $C$ are affine in the scalar field and its first two material derivatives.

To use this in a finite convex shape step, regard $B$ as the matrix with columns $B_i$. At the current field $u=1$ let $B_0=dX$. For positive constants $b,v$ impose $u\le b$ and $V\cdot N\ge v$. Use
$$
 G_{\rm lo}=B_0^TB+B^TB_0-B_0^TB_0,\qquad
 -K(v/b^3)G_{\rm lo}\preceq C\preceq K(v/b^3)G_{\rm lo}.
$$
Since $B^TB-G_{\rm lo}=(B-B_0)^T(B-B_0)\succeq0$ and $|V|/u^3\ge v/b^3$, these affine matrix inequalities imply $-Kg^Y\preceq II^Y\preceq Kg^Y$. Exact pullbacks and new diameter/support values are still evaluated at every proposed spatial state. Enforcing these rows on finite grids certifies those grid labels only.
