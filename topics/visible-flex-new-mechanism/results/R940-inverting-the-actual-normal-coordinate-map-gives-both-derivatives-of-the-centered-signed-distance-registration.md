# Two derivatives of the centered signed-distance registration

The physical torus uses the unit centered-difference direction of the signed distance to its actual raw surface. Its material displacement depends on the registered label. Consequently, principal curvatures of the underlying parallel surface alone do not give the curvatures of the updated world. The following evaluation keeps the actual registered direction and its two derivatives.

Use local patch coordinates $p$ on the reference torus and let $Y(q,s)=X(q)+s n(q)$. In the certified normal tube, a solution of $Y(q,s)=y$ gives the genuine signed distance $s$ and its gradient $n(q)$. The derivative matrix has columns $X_1+s n_1,X_2+s n_2,n$. An interval Krawczyk inclusion strictly inside a dyadic box, with the weighted row norm of $I-C DY$ below one, encloses the solution for every target $y$ in its input interval. Here $C$ is a fixed dyadic approximate inverse. The world Hessian of the signed distance is $[n_1,n_2,0](DY)^{-1}$. This uses two derivatives of the raw surface. A radius below its already verified normal radius excludes a different nearest foot elsewhere.

Apply these formulas at the six distinct points $X(p)\pm h e_i$ with $h=1/512$. Ordinary two-jet arithmetic forms their centered differences and their unit normalization $u(p)$. The actual registered point has the form $G=X+lu$ with signed distance $17/625$. Its earlier signed-ray residual bound encloses $l$. A fresh normal-coordinate inclusion at $G$ encloses $n$ and the signed-distance Hessian $S$. Write $a_i=X_i+l u_i$. Direct differentiation of the level equation gives

$$l_i=-\frac{n\cdot a_i}{n\cdot u},\qquad G_i=a_i+l_i u,$$

$$l_{ij}=-\frac{n\cdot(X_{ij}+l u_{ij}+l_i u_j+l_j u_i)+G_i^T S G_j}{n\cdot u}.$$

The previously proved transversality and a fresh point enclosure keep the denominator positive. All ambient corrections are evaluated on these actual two-jets. The integer material atlas, its periodic Fourier registration and the saved material displacement splines use their own true derivatives. Both sides of a quintic cardinal knot use the $C^2$ positive-part powers of degree five, so no finite difference of a registration derivative is needed. An interval change to an orthonormal tangent frame gives genuine principal curvature bounds. A verified lower curvature magnitude $b>0$ implies an upper reach bound $1/b$ for the same surface.

The implementation checks fifteen selected material sites at the middle time. Only completed, identified enclosures support a numerical assertion about those sites. A point test cannot certify the entire time interval, both-sided rolling, or agreement of the complete induced metrics.
