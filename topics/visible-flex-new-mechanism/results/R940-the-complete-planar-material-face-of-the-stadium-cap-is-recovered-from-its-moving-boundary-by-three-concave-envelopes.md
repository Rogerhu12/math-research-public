# The moving boundary determines the entire planar material face of the stadium cap

Consider the original $d=.18$ closed reference with the upper convex cap cut by the plane $.4x+y+.2z=3.77$. Write $P$ for the closed material face that this plane exposes after rounding the core by $R=.996$. In its original Euclidean planar chart the compact set $P$ is convex and has nonempty interior. The material boundary of $P$ lies inside the cap. It differs from the lower receiving rim at $y=1.34$.

Let $Y_t$ be a continuous family in the spatial $C^2$ topology of embeddings with exactly the reference metric and reach at least $r=.94634$. Use the continuous outward normal on the upper cap and the convention $II=N\cdot Y_{ij}$. The established sign theorem on this particular cap gives $II\preceq0$ throughout the upper region, including its original planar face. The reference diameter forces the indicated lower bound on $r$ for a qualifying family. [Sign theorem](https://github.com/Rogerhu12/math-research-public/commit/0a2471f675371c9755187af72247c1b366d60f77). [Reference surface and two regular charts](https://github.com/Rogerhu12/math-research-public/commit/2f53b96d392ca883a3ce60a10e25f60052cab141).

**Finite uniqueness.** Two such families with the same initial oriented face and the same moving pointwise values along its material boundary coincide everywhere on $P$ for every time. At a single frame the same conclusion holds whenever the two normal cones constructed below have an open intersection. These assertions require spatial $C^2$ regularity and temporal continuity in that topology.

**Three boundary material points.** For any actual frame and any $p$ in the interior of $P$, there are at most three boundary points $q_i$ and positive weights $\lambda_i$ summing to one with
$$
p=\sum_i\lambda_iq_i,\qquad Y_t(p)=\sum_i\lambda_iY_t(q_i).
$$
Every segment between selected $q_i$ is a material straight segment whose image is a spatial straight segment of exactly the same length. The convex hull of the selected $q_i$ containing $p$ can be a single chord. This statement gives a constraint on the entire moving boundary with its original material coordinates.

## A common viewing cone over the complete face

Use core coordinates before its parallel displacement by $R$. The normal $\nu=(.4,1,.2)/\sqrt{1.2}$ is constant here, so adding $R\nu$ to the core face preserves all planar distances. The point $c=(1.30,3.25,0)$ satisfies the plane equation. At $c$ the radial stadium gauge is $1.3^2/(A-R)^2<.146$, with $A=1+22\prod_{j=1}^{32}(2j)/(2j+1)>4.4$. The transverse cylinder gauge is $(1.3^2+3.25^2)/3.72^2<.89$. The two smooth maximum widths are $10^{-5}$ and $.002$, hence the planar cut is the sole active branch in a neighborhood of $c$. Write $p_*=c+R\nu$ for its point on the rounded face.

Every core point of this face has $y=3.77-.4x-.2z$, $x^2+y^2\le3.72^2$ and $|z|\le 1+22/65-.996=1113/3250$. Subtracting $c$, expanding the cylinder inequality, and using $1.30=.4(3.25)$ gives
$$
|p-p_*|^2\le 3.72^2-1.30^2-3.25^2+1.30z+z^2
\le \frac{90769051}{42250000}
=\left(\frac{733}{500}\right)^2-\frac{3279}{4225000}.
$$
The line from $p_*$ to $p$ stays in the convex original face. Its intrinsic length equals $|p-p_*|$ and remains the same at every frame. The curvature bound from reach gives
$$
\angle(N_t(p),N_t(p_*))\le\frac{|p-p_*|}{r}
<\frac{73300}{47317}<1.550.
$$
All unit vectors $e$ within $.015$ radians of $N_t(p_*)$ therefore satisfy $e\cdot N_t>0$ on the entire face. The inequality uses $1.550+.015<\pi/2$.

## Reconstruction from boundary values

In the Euclidean material chart the Christoffel symbols vanish. The real scalar $h_e(p)=e\cdot Y_t(p)$ satisfies
$$
D^2h_e=(e\cdot N_t)II_t\preceq0,\qquad \det D^2h_e=0
$$
on $\operatorname{int}P$. The second identity uses the fixed zero Gaussian curvature. Consequently $h_e$ is the smallest concave majorant over $P$ of its given boundary values. For the comparison, let $\ell$ be any affine boundary majorant and $C>\max_P|p|^2$. If $h_e>\ell$ somewhere, then for sufficiently small $\epsilon>0$, $h_e-\ell+\epsilon(|p|^2-C)$ has a positive interior maximum. Its Hessian there would give $D^2h_e\preceq-2\epsilon I$, contradicting zero determinant. Thus $h_e\le\ell$ for every such majorant. Concavity gives the reverse bound against each convex combination of boundary values with barycenter $p$. The upper boundary of the compact convex hull of $(q,h_e(q))$ over $q\in\partial P$ has a supporting affine majorant at every interior $p$ (its height function is finite and concave on the interior). Hence
$$
e\cdot Y_t(p)=
\max_{\substack{q_i\in\partial P,\ \lambda_i\ge0\\
\sum_i\lambda_i=1,\ \sum_i\lambda_iq_i=p}}
\sum_i\lambda_i(e\cdot Y_t(q_i)).
$$
For any fixed interior direction $e_0$ in the viewing cone there is a maximizing combination with at most three boundary points. A supporting affine majorant at $p$ touches the boundary at these points, and the planar convex hull of its contact set contains $p$. Apply planar Carathéodory. Put $v=\sum_i\lambda_iY_t(q_i)$. Every $e$ near $e_0$ satisfies $e\cdot v\le e\cdot Y_t(p)$, with equality at $e_0$. A nonzero vector orthogonal to $e_0$ takes both signs on a spherical neighborhood of $e_0$, so $v=Y_t(p)$.

The supporting affine majorant and concavity agree on the whole convex hull of the chosen contact points. Therefore $D^2 h_{e_0}(T,T)=0$ in the interior of each material segment between them. A segment lying on the boundary can be handled by taking parallel segments toward an interior point of the contact triangle and passing to the limit; if the contact hull is itself a chord through interior $p$, its open part lies in $\operatorname{int}P$. It follows from $e_0\cdot N_t>0$ and $Y_{TT}=II_t(T,T)N_t$ that $Y_t$ takes every such segment to a spatial straight segment with its original material speed. Boundary points $p$ directly have a representation with one point.

Three linearly independent directions in a common viewing cone determine all three Cartesian coordinates. This proves single-frame uniqueness under the stated intersection condition. For two families starting from the same oriented face, the set of times at which the whole oriented face agrees is closed by continuity. At any such time the central normals coincide. Throughout a sufficiently short neighboring time interval the two central normals still have overlapping open $.015$ cones. The shared moving boundary and the preceding single-frame result imply equality on that interval, including the normals by spatial differentiation and orientation. The equality set is open as well, which proves the assertion on a connected time interval.

This argument applies to the indicated face in a smooth exact isometry with the specified curvature and orientation bounds. A finite list of boundary samples cannot in general enumerate the active boundary chords. The estimates do not furnish a cap extension outside $P$ or transfer convexity from sampled polyhedral faces.