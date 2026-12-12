# A finite complex fiber for fixed material coordinates on any closed immersion

**Proved.** Let $X$ be a connected compact boundaryless $C^2$ real immersion in $\mathbb R^3$ with metric $g$. Fix a finite-dimensional space of $C^2$ complex scalar material functions containing the constants, a material point $o$, and its tangent frame. There are only finitely many maps $Y$ with three coordinates in this space such that
$$
 (dY)^T dY=g,\qquad Y(o)=0,\qquad dY(o)=dX(o).
$$
All complex products use the **bilinear** extension of Euclidean products. This includes all real immersed solutions after rigid alignment. In particular there is no self-intersection exception and no constant-mean-curvature exception in positive genus. In the real embedded case finiteness and the finite-space refinement obstruction are [already established](./R940-the-exact-closed-embeddings-in-one-fixed-finite-dimensional-material-space-are-isolated-up-to-rigid-motion.md). We need the extension to general immersions when dealing with rotation paths and poles of higher order. The argument below does not pass through a classification of compact constant-mean-curvature surfaces.

## A boundedness criterion

The based equations are polynomial in the complex coordinates in a fixed basis. Only finitely many polynomial equations are needed, since all the constraints have degree at most two and one may take a basis of their span. A bounded affine complex algebraic set is finite. Here is an elementary justification of the latter fact. Induct on the ambient dimension. An infinite nontrivial zero set in $\mathbb C^n$ has some nonzero defining polynomial. Make a complex linear change of variables so its top homogeneous term is nonzero on the last coordinate axis, and normalize it to be monic of degree $d$ in the last variable. Projection to the first $n-1$ coordinates now has fibers of size at most $d$. Its image is algebraic. Indeed at a point of the base, take the algebra of univariate polynomials modulo the monic polynomial. A common root exists precisely when the ideal of the remaining equations in this algebra is proper, by the univariate greatest common divisor test. The ideal is spanned by those equations multiplied by powers zero through $d-1$ of the last variable, with all products reduced modulo the monic polynomial. Their coefficient matrix has polynomial entries in the base, and properness is vanishing of all maximal minors of size $d$. Thus an infinite bounded set would project to an infinite bounded algebraic set in smaller dimension, impossible starting in dimension one.

Pass if needed to the connected oriented double cover. For each solution there is a unique $R:M\to SO(3,\mathbb C)$ sending $dX$ to $dY$. In a real oriented $g$-orthonormal frame take the two respective columns and complete by the cross product. The construction is invariant under frame change and $R(o)=I$. Every $R$ belongs to one finite-dimensional subspace of $C^1$ matrix fields. Indeed it is polynomial of degree at most two in the material coefficients of $Y$. The connection $\Omega=R^T dR$ then lies in one finite-dimensional subspace of continuous matrix-valued one-forms.

Suppose the algebraic set were unbounded. Along a sequence the numbers $L_j=\|R_j\|_\infty$ tend to infinity, passing to a subsequence. Otherwise $dY_j$ is bounded and integrating from the base point bounds the coefficients by finite-dimensional norm equivalence. Also $P_j=\|\Omega_j\|_\infty\to\infty$, since $dR_j=R_j\Omega_j$ and integration from the identity on paths of bounded length gives an exponential bound on $L_j$ in terms of $P_j$. Take subsequences with
$$
 R_j/L_j\to A\ \text{in }C^1,\qquad
 \Omega_j/P_j\to W\ \text{uniformly}.
$$
Both limits have sup norm one. We have
$$
 A^TA=AA^T=0,\qquad AW=0 .
 \tag{1}
$$
For the latter divide $dR_j=R_j\Omega_j$ by $L_jP_j$ and use the bounded first derivatives of the normalized fields.

## A traceless Codazzi limit even where the leading field vanishes

Write $W(u)y=w(u)\times y$ and let $\nu$ be the unit normal of $X$. Closure of $dY_j$ gives
$$
 W(u)dX(v)=W(v)dX(u).
$$
On an orthonormal pair it follows that $w$ takes values in the complexified tangent plane. The tensor
$$
 D(u,v)=\nu\cdot(W(u)dX(v))
$$
is symmetric and Codazzi, since it is the uniform limit of $(II_{Y_j}-II_X)/P_j$ in the transported normal frames. Indeed $II_{Y_j}-II_X$ is obtained by replacing $W$ by $\Omega_j$ in this formula. The normal $R_j\nu$ has bilinear norm one. The usual Codazzi differentiation works over $\mathbb C$ since the metric is the same real $g$. At $C^2$ this is distributional: commuting the derivatives of the second derivatives of $Y_j$ cancels the third derivatives, and the products with the normal derivatives use only first and second derivatives. Equivalently one can first smooth the map locally, use the nearby nondegenerate complex metric and local unit normal, then pass to the limit with metrics converging in $C^1$ and second forms converging uniformly. Since $w$ is tangential, $D$ determines it pointwise. Hence $D$ is not identically zero.

At a point of $A\ne0$ write $A=h b^T$ with both generators null by (1). Equation (1) gives $b\times w=0$, so $w$ takes values in the complex line of $b$. If $w\ne0$ there, $b$ must be tangential. In that case $D$ has zero trace: the covector $v\mapsto \nu\cdot(b\times dX(v))$ is null for $g^{-1}$, and by symmetry $D$ is a multiple of its tensor square.

The zero trace extends to the *interior* of the zero set of $A$ as follows. If the trace were nonzero on some open patch, take a compact coordinate disk in the patch with nonempty interior. On this disk $\|R_j\|_\infty$ must tend to infinity. A bounded subsequence there would have bounded derivatives by norm equivalence on the finite-dimensional space of restricted fields, hence bounded connections, contradicting nonvanishing of $W$ there. Renormalize $R_j$ by this disk sup norm and keep $P_j$ unchanged. A subsequence gives a new nonzero local $A$ satisfying exactly (1) on the disk, contradicting nonzero trace throughout. This proves the global trace assertion.

A continuous traceless Codazzi tensor is the sum in local isothermal coordinates of a holomorphic quadratic differential and an antiholomorphic one. For complex coefficients apply the real assertion to its real and imaginary parts. In the real case $D_{11}=-D_{22}$ and $D_{11}-iD_{12}$ satisfies the weak Cauchy–Riemann equations since the conformal connection terms cancel. For the $C^1$ metric one can use the same local $W^{2,p}$ isothermal charts with $p>2$ as in the [closed coframe argument](./R940-a-closed-embedded-exact-isometric-movie-with-any-fixed-finite-temporal-fourier-spectrum-is-rigid.md). Thus the nonzero set of $D$ is dense on the connected cover.

## Harmonicity contradicts growth

The exact forms $dY_j/L_j$ converge in $C^1$ to $A\,dX$, which is exact by vanishing of every period. Write $dZ=A\,dX$. On $A\ne0$ the right generator $b$ is tangential on a dense set by the preceding argument, hence everywhere there. In particular it is a nonzero complex null tangent vector. In an oriented orthonormal tangent frame its two components have ratio $i$ or $-i$, locally constant as a choice of sign. Each component of $dZ=h(b\cdot dX)$ is therefore of one conformal type locally. Closure gives $d(*dZ)=0$ there since $*dZ=\pm i\,dZ$. This holds also on the interior of $A=0$, and everywhere by continuity of the first derivatives of the forms. Each component of $Z$ is thus harmonic, hence constant on the closed surface. Yet at any point of $A\ne0$ the form $A\,dX$ is nonzero since $b$ is nonzero and tangential. This contradiction proves boundedness and the theorem.

The result applies to a family whose **differentials** have finite linear span as well. Choose a basis of the span from among the differentials and integrate from one base point to obtain a finite coordinate space. Continuous motion after aligning the initial frame takes values in the finite based fiber and is constant. This does not bound the error at a finite discretization, and allows increasing spaces under refinement.
