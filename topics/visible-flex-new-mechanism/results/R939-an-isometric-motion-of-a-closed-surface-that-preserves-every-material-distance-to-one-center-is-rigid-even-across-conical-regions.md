# A closed isometric motion preserving every material distance to one center is rigid across conical regions

**Proved.** Let M be a compact connected two-dimensional manifold without boundary. Suppose that the C² immersions $F_t:M\to\mathbb R^3$ induce one metric $g$, and depend continuously on t in C¹. Suppose also that centers $c_t$ depend continuously on t and that $|F_t(p)-c_t|$ is independent of t for every material point p. Then there is a single proper orthogonal matrix $Q_t$ at each time with
$$
 F_t(p)-c_t=Q_t\big(F_0(p)-c_0\big)\quad(p\in M).
$$
This includes surfaces whose radial projection has rank one on an open set or whose image contains the center. Neither embeddedness nor a lower bound for reach is necessary. The conclusion concerns an **exactly fixed material radius** throughout the motion. A method that changes the radius and verifies its gradient against the metric can still produce genuine shape changes.

Fix t and put $X=F_0-c_0$, $Y=F_t-c_t$, $f=|X|^2/2=|Y|^2/2$. At each p there is a unique proper orthogonal matrix $Q(p)$ mapping the ordered tangent columns of X to those of Y and their oriented unit normal to the corresponding unit normal. Reversing the local orientation changes both normals' signs and leaves Q unchanged. Thus Q is a global C¹ field, including on a nonorientable immersed surface.

The tangential parts of X and Y are $dX(\nabla_g f)$ and $dY(\nabla_g f)$. Their signed normal parts have the same square $2f-|\nabla_g f|^2$. If this is positive the two signs agree by continuity in time starting with the original immersion. Where it is zero both signed normal parts vanish. It follows that $Y=QX$ and $dY=Q\,dX$ everywhere.

On $X\ne0$, differentiating the first identity using the second gives $(Q^T\partial_i Q)X=0$. A skew matrix annihilating a nonzero vector X is a scalar multiple of the cross-product matrix of X. Write $(Q^T\partial_iQ)v=a_i X\times v$. Equality of the mixed derivatives of Y gives
$$
 X\times(a_1 X_2-a_2 X_1)=0.
$$
If X is transverse to its tangent plane this forces $a_1=a_2=0$, and Q is locally constant there. If X lies in that plane, take a material basis with $X_1=X$. Then $a_1=0$, and the first basis vector is $\nabla_g f$. Consequently $dQ(\nabla_g f)=0$ also at these points. At $X=0$ the gradient vanishes.

The gradient is C¹, so it generates a complete flow on M. Q is constant along this flow. Any positive-f point reaches the open set where X is transverse in finite positive time. Otherwise $dX(\nabla f)=X$ along its entire forward trajectory, whence $df/ds=2f$. This contradicts boundedness of f on M. A neighborhood of the reached point has constant Q. Pulling it back by the flow gives a neighborhood of the original point with the same constant Q. Thus Q is locally constant on $X\ne0$. The preimages of the center form a closed discrete, hence finite, set by immersion and compactness. The complement of finitely many points in a connected surface is connected. Continuity extends its single constant Q over the center preimages. Continuity of the resulting $Q_t$ follows by evaluating at a single regular tangent frame.

The [spherical-map radius determination](R940C-the-radius-determined-by-the-spherical-map-and-the-fixed-metric.md) gives a pointwise reconstruction when the spherical projection has rank two. Here the flow deals with whole conical patches and does not choose a spherical inverse. For example, after stereographic projection of an isometric family in the unit three-sphere, retaining exactly the same material fourth coordinate keeps both the Euclidean induced metric and the Euclidean radius fixed, as long as the family avoids the projection pole. The result above makes that projected motion rigid. Changing the fourth coordinate requires paying for the resulting conformal factor in the shared Euclidean metric.
