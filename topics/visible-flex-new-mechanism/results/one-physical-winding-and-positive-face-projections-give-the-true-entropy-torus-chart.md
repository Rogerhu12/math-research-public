# One physical winding and positive face projections give a global chart on the true entropy torus

Let $\Sigma=\{S_\tau=0\}$ be the oriented, compact, connected analytic embedded torus of the returned corrected entropic geometry. Its outward normal is $\nabla S_\tau/|\nabla S_\tau|$, its reach is at least $\rho>0$, and $\operatorname{Lip}(\nabla S_\tau)\le2$. Write $S$ for the sharp corrected finite level function. On all of space the addressed estimates give $S-\delta\le S_\tau\le S$, $|\nabla S_\tau-\nabla S|\le\sqrt{8\delta}$ and $\operatorname{Lip}(\nabla S)\le2$. For the actual first skin, $\delta=7/10^8$; use the stored rational lower for $\rho$.

Let $X:K\to\mathbb R^3$ be the facewise affine map of a finite connected, closed, coherently oriented abstract triangle surface, including cyclic links at vertices. All spatial triangles are noncollapsed. No assumption that different faces have disjoint images is needed. The following gives an a posteriori global parameterization of $\Sigma$ from this material mesh. It does not identify its metric with the polyhedral metric. It uses the actual mesh connectivity, world vertices and the new regular weights.

## Local quantitative hypotheses

For each face $f$ let $n_f$ be its oriented unit normal, $d$ its largest edge length. At its three spatial vertices $p_i$ have true upper bounds $|S_\tau(p_i)|\le e_i$ and lower bounds $\nabla S_\tau(p_i)\cdot n_f\ge m_i$. Put
$$
 E=\max e_i+d^2/3,\qquad g=\min m_i-2d/\sqrt3 .
$$
Require $g>0$, $g^2>4E$, and
$$
 b=\frac{2E}{g+\sqrt{g^2-4E}}<\rho
$$
on every face. These bounds can be obtained from one exact sharp-field evaluation at any anchor $v$ near a vertex: at $p=v+h$,
$$
 |S_\tau(p)|\le|S(v)+\nabla S(v)\cdot h|+|h|^2+\delta,\qquad
 \nabla S_\tau(p)\cdot n_f\ge \nabla S(v)\cdot n_f-2|h|-\sqrt{8\delta}.
$$
Different face vertices may use different anchors, including themselves. On any active simplex of the corrected regular complex the sharp value and gradient at a dyadic anchor are rational. Face or nearest-site proposals can be floating if the final barycentric and adjacent affine inequalities are all checked as exact rational inequalities on the certified regular complex.

For any $x=\sum_i\lambda_ip_i$ in the face let $V=\sum_i\lambda_i|p_i-x|^2=\sum_{i<j}\lambda_i\lambda_j|p_i-p_j|^2\le d^2/3$. The affine combination of the three Taylor formulas about $x$ gives $|S_\tau(x)|\le E$. Some vertex is within $\sqrt V$ of $x$, hence $\nabla S_\tau(x)\cdot n_f\ge g$. At $x\pm t n_f$ the quadratic Taylor remainders are bounded by $t^2$; at $t=b$ the respective values have opposite weak signs because $gb-b^2=E$. Every face point is consequently within distance $b$ of $\Sigma$, and its nearest point $q=\pi(x)$ satisfies
$$
 \nabla S_\tau(q)\cdot n_f\ge g-2b=\sqrt{g^2-4E}>0 .
$$
All these estimates also apply to the closed edges and vertices. The surface $\Sigma$ is smooth, and the nearest projection is smooth in its open reach tube. At $x=q+d_0n_\Sigma(q)$ its derivative is the orthogonal projection to $T_q\Sigma$ followed by the tangent inverse of $I+d_0Dn_\Sigma(q)$. This inverse has positive determinant: its two eigenvalues are positive under $|d_0|<\rho$ and $|\kappa|\le1/\rho$.

## Positive local degrees without assuming spatial embeddedness

Put $F=\pi\circ X$. At every point in a face interior $F$ has positive nonsingular derivative. At a point $z$ on an edge or at a material vertex, subdivide its finite incident faces if necessary to give it a triangular star. In an oriented chart on $T_{F(z)}\Sigma$, first orthogonally project the physical edges of this star to the tangent plane. Each incident oriented face has positive normal pairing there by the previous section. In particular the consecutive projected rays turn counterclockwise by angles strictly between zero and $\pi$, without collapsing. The cyclic link of the material star closes, giving a total turn of $2\pi m$ for a positive integer $m$. This step allows a multiply covered projected link.

Now take a sufficiently small homothetic link in the material star centered at $z$. The piecewise linear tangent projections along this link stay at distance at least a positive constant times its scale from zero, since there are finitely many nondegenerate triangle sectors and no consecutive angular gap of $\pi$. On composing with the orientation-preserving tangent inverse above, their winding still equals $m$. The differentiability of $\pi$ at the single spatial point $X(z)$ and of a target coordinate chart gives an error $o(\text{scale})$, uniformly along this finite link. The same nonvanishing lower bound works on every smaller link. Thus $z$ is isolated in its fiber, and the actual local degree of $F$ at $z$ is $m\ge1$. This argument also covers a subdivided edge point. It uses no preexisting disjointness of the incident spatial sectors.

Each fiber of $F$ is finite because it is discrete and compact. Its global degree equals the sum of these positive local degrees at any target point; the sum is zero if there is no material preimage. In particular, once $\deg F=1$, each target point has exactly one preimage of local degree one. A continuous bijection from the compact material surface to the Hausdorff target is a homeomorphism. Moreover $X$ is then itself injective, since equal spatial images have equal projections. This also establishes embedding of this particular PL map after the gates pass.

## A single exact spatial winding establishes the degree

For any sharp site $(c_i,q_i^2)$, the primal trial selecting this one site gives $S_\tau(x)\le S(x)\le|x-c_i|^2-q_i^2$. Thus the open ball $B(c_i,q_i)$ lies in the true body $\{S_\tau<0\}$, and $\operatorname{dist}(c_i,\Sigma)\ge q_i$. Choose a site with $q_i>\max_f b_f$; the simpler $q_i>\rho$ also suffices. The homotopy joining $X(z)$ to $\pi X(z)$ along its normal fiber lies at distance at most $\max b_f$ from $\Sigma$ and therefore avoids $c_i$.

Compute the integer winding of the oriented PL cycle about $c_i$, for example using a rational ray $c_i+tv$ for $t>0$ and exact oriented face crossings. Reject a direction that yields a nontransverse positive intersection, an edge or vertex hit, or a coincident face interval; if needed another generic rational direction is available by avoiding finitely many planes and lower-dimensional sets. Parallel noncoplanar faces cannot meet the ray. Since the site lies in the body bounded by the connected oriented analytic level, its winding under the inclusion $\Sigma\hookrightarrow\mathbb R^3\setminus\{c_i\}$ equals $+1$. Functoriality of degree in $H_2(\mathbb R^3\setminus\{c_i\};\mathbb Z)$ and the avoiding homotopy show that the computed winding of $X$ equals $\deg F$. Requiring the reported signed winding to equal $+1$ therefore gives the preceding conclusion. Every vertex of the PL map and $c_i$ is dyadic in the actual input, so this winding requires no transcendental evaluation. Previous floating contact checks are unnecessary to the implication.

## Two true shoulder interfaces for the complete exterior

Suppose the narrow graft has its proved entire root in each genuine Frenet column. Let $Q_\tau(s,u)=P(s,u)+z_\tau(s,u)N(s)$ be the unique old entropy root there. The proved graph homotopy from the entropy torus to its graft identifies old and new roots with the same $(s,u)$, and equals the identity outside its chart. In particular the old preimage of a true protected shoulder point $P(s,\pm w)$ is $Q_\tau(s,\pm w)$ when $w$ is the protected width. Under a passed degree-one normal projection, its material address on the parent mesh is uniquely the intersection with the line $Q_\tau+t n_\Sigma(Q_\tau)$ in $|t|\le\max b_f$. Membership in the reach tube makes the nearest point of every such normal-line point exactly $Q_\tau$. Exact shared-edge or vertex hits represent the same material address. The two resulting loops give actual boundaries for the exterior elliptic solve with the analytical half-strip energy operators. No longitudinal graph in an old Tutte coordinate is assumed. Numerical samples of these loops alone cannot certify continuous label order or a common metric. Genuine through-time shape deformations must preserve and reverify their own quantitative margins.

For the actual first carrier, the scientific inputs for this test exist as the corrected regular state and saved Cartesian native mesh. The projection, spanning degree, inherited PL spatial embedding and future metric comparison only become actual conclusions if the corresponding exact checks on that input pass.
