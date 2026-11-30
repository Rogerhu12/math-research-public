# R938. Conditional transfer of the complete swept-mesh bounds to a closed surface with reach

Let $F:M\to\Sigma$ be a homeomorphic parametrization of a compact connected closed embedded surface with reach at least $\tau>0$. Let a triangulation of $M$ represent its moving material disk $M_a$ as a union of faces. Denote the smooth moving image by $A=F(M_a)$, its boundary circle by $\Gamma$, and the whole phase-zero surface by $\Sigma$. On a material face $f$, let $v_i$ be the three exact images of its vertices. In barycentric coordinates $w_i$ the affine interpolant is $P=\sum_iw_i v_i$. Write $P(M)$ and $P(M_a)$ for its complete and moving images. The following bounds do not require a numerical lower bound on a triangle's angles.

## Closest projection of the entire mesh

Suppose each triple $v_i$ lies in a ball of radius at most $a<\tau$; its center need not lie on $\Sigma$. With $p=\sum_i w_i v_i$ the variance satisfies
$$
 V=\sum_i w_i|v_i-p|^2=\sum_{i<j}w_iw_j|v_i-v_j|^2\le a^2 .
$$
Subtract $|p-o|^2$ from the weighted sum of squared distances to a containing ball center $o$. An alternative direct sufficient bound is $V\le e_f^2/3$ when $e_f$ is the greatest edge length: $\sum_{i<j}w_iw_j\le1/3$. Thus any common bound on $\sqrt V$ smaller than $\tau$ may be used in place of $a$.

Some incident vertex has $|p-v_i|\le\sqrt V$, so $p$ has a unique projection $y\in\Sigma$ in the open reach tube. Put $d=|p-y|$. For $d>0$ the open radius-$\tau$ ball centered at $y+\tau(p-y)/d$ is disjoint from $\Sigma$, by the two-sided reach property. At equality of the possible reach and the requested radius take increasing subradii. Apply the corresponding quadratic inequality to each $v_i$, then take the $w_i$-weighted sum. It gives
$$2\tau d\le d^2+V,\qquad d\le\epsilon:=\tau-\sqrt{\tau^2-a^2}.$$
The case $d=0$ satisfies the same result. This is a one-sided bound for the whole PL image, including the interiors of its faces.

For the reverse direction assume the material interpolation has a bound $|F(u)-P(u)|\le h$ with $h+\epsilon<2\tau$. This premise can be checked from the material metric. For instance under $F^*g_{\rm Euc}\le c^2g$, it suffices to majorize $c\sum_i w_i d_g(u,u_i)$ in every cell, where any explicit material path length bounds the corresponding intrinsic distance. On a chart triangle with $g\le L^2 I$, convexity of the chart and the variance identity bound this sum by $cL$ times the largest chart edge divided by $\sqrt3$. A collapsed polar fan can use a regular Cartesian disk chart instead. Any sharper direct bound for a particular material face also applies.

A point at fraction $t$ of the segment from $F(u)$ to $P(u)$ has distance to $\Sigma$ at most $\min(th,(1-t)h+\epsilon)<\tau$. Projection of this entire homotopy is therefore continuous. Its endpoint $\pi P:M\to\Sigma$ is homotopic to $F$, so it has mod-two degree one and is onto. Every point of $\Sigma$ is within $\epsilon$ of $P(M)$. This proves the two-sided whole-image estimate. The argument does not require $P$ itself to be injective.

## The rotating source has a boundary

Assume on $\partial M_a$ that the material interpolation error is at most $b$. In the R938 history the seam is the physical circle of radius $R_b$ with its genuine material azimuth. On a boundary edge of angle width $\Delta\phi$ the error for linear interpolation of the exact circular positions is at most $R_b(\Delta\phi)^2/8$ by the second derivative remainder with Dirichlet endpoints. Every point of the boundary homotopy before projection is within $b$ of the corresponding point of $\Gamma$. Its closest projection is within $2b$ of $\Gamma$, since the closest distance is at most $b$.

Take $y\in A$ with $\operatorname{dist}(y,\Gamma)>2b$. Restrict the homotopy to $M_a$. Its boundary misses $y$ throughout, so the degree modulo two at $y$ is invariant there. The true disk parametrization $F|_{M_a}$ has local degree one at $y$; hence $y\in\pi(P(M_a))$, and its distance to $P(M_a)$ is at most $\epsilon$. For $y\in A$ within $2b$ of $\Gamma$, take a closest boundary point and its matched boundary-interpolant point to obtain distance at most $3b$. Therefore
$$h(A,P(M_a))\le \max(\epsilon,3b).$$
No reverse estimate for the moving disk is needed below.

## A measured PL history and the smooth diameter

Allow every stored vertex to differ from its exact smooth spatial vertex at that material label by at most $\sigma$. Replacing exact vertices by stored ones moves each barycentric point by at most $\sigma$. A measured longest edge requires adding $2\sigma$ before applying the variance bound. Denote the stored complete reference by $S_h$ and its stored moving faces by $A_h$. Suppose $U_h$ bounds $\sup_\beta h(R_\beta A_h,S_h)$ from above. In the R938 constant-positive-amplitude history, assume the height condition in *Constant positive cone amplitude, the one-phase shell and an all-time test for held motion*. This follows from the required uniform $10^{-6}$ Gram condition and the two-ends estimates of that paper. Then the smooth all-time held distance equals $\sup_\beta h(R_\beta A,\Sigma)$. The previous two sections give
$$
 \delta_{\rm hold}\le U_h+2\sigma+\epsilon+\max(\epsilon,3b).
$$
For a forward lower $L_h$ attained by a stored true material vertex at an actual yaw against the entire stored target, the same vertex label is within $\sigma$ after rotation. Surjectivity for the full target gives
$$ \delta_{\rm hold}\ge L_h-2\sigma-\epsilon.$$
This last inequality also holds without the height premise because it uses an actual forward witness. A lower based only on a barycentric point inside a moving PL face does not automatically meet the stated vertex premise.

If $[D_h^-,D_h^+]$ brackets the measured reference PL diameter, then the smooth reference diameter lies in
$$[\max(0,D_h^--2\sigma),\ D_h^++2(\epsilon+\sigma)].$$
For the lower bound a compact finite union of triangles attains its diameter on a pair of vertices, both with genuine smooth material labels. These formulas give explicit normalized bounds whenever the stated reach, mesh, vertex-error and material premises are verified. The original initial shell measurements provide a finite diameter and two swept lower witnesses. They do not themselves verify those independent smooth premises.

## The two measured orders without the height premise

The previous height condition is unnecessary when both ordered swept-mesh distances have been measured. Put $S=F(M\setminus\operatorname{int}M_a)$ and let $S_{s,h}$ denote just its stored static faces. Thus the complete stored reference is $S_h=A_h\cup S_{s,h}$. Assume the actual family of images is
$$\Sigma_\beta=R_\beta A\cup S,$$
with the common circular seam and the unchanged complete static component. The geometric and material premises above still apply to the actual phase-zero surface.

Set $\epsilon_b=\max(\epsilon,3b)$. The restricted degree argument applies to the static material surface with boundary as well as to the moving disk. At every interior point of either component the original embedding has local degree one modulo two; its boundary homotopy stays within $2b$ of $\Gamma$. No assumption that the static component is a disk is needed. Consequently
$$h(A,P(M_a))\le\epsilon_b,\qquad
h(S,P(M\setminus\operatorname{int}M_a))\le\epsilon_b.$$
For the opposite direction on each component separately, the given pointwise material interpolation estimate supplies the bound $h$. If different bounds were used on the two components, take their maximum here. The estimate $\epsilon$ for the entire PL image against $\Sigma$ alone does not prove that a moving face projects to $A$; it must not be rotated as though it gave that stronger conclusion.

Suppose the actual measured upper bounds satisfy
$$
U_+\ge\sup_\beta h(R_\beta A_h,S_h),\qquad
U_-\ge\sup_\beta h(A_h,R_\beta A_h\cup S_{s,h}).
$$
Choose a nearby stored source point using the preceding one-sided component bound. For the forward order, a nearest stored target lies within $\epsilon+\sigma$ of the entire true reference $\Sigma$. For the reverse order, a nearest stored target lies in one of the two components at that phase and its corresponding true material point lies within $h+\sigma$. Thus
$$
\begin{split}
\sup_\beta h(R_\beta A,\Sigma)&\le U_++2\sigma+\epsilon_b+\epsilon,\\
\sup_\beta h(A,\Sigma_\beta)&\le U_-+2\sigma+\epsilon_b+h.
\end{split}
$$
Because the static component $S$ belongs to both complete images, the maximum of these two quantities is exactly the all-time held Hausdorff displacement. The maximum of the two displayed upper bounds therefore bounds $\delta_{\rm hold}$ without the height condition or rotational invariance of $S$.

There is a corresponding reverse lower bound. If $L_-$ is attained by a stored moving material vertex in the unrotated source against the entire stored target $R_\beta A_h\cup S_{s,h}$ at an actual phase, every point of the true target is within $\epsilon_b+\sigma$ of that stored target. The matched true source vertex is within $\sigma$. Therefore
$$\delta_{\rm hold}\ge L_--2\sigma-\epsilon_b.$$
As for the forward lower bound, a generic interior PL source point is not automatically a genuine smooth material vertex. All bounds in this section remain conditional on the stated actual reach, material interpolation and vertex-error estimates. None promotes the current large-Gram candidate to a qualified surface.
