# A hard-anchored triangle net encloses every possible thick carrier and transfers certified boundary distances

Let $\Sigma\subset\mathbb R^3$ be a compact embedded $C^2$ sphere with reach at least $r>0$. Let $Y$ be a continuous map of a closed oriented triangulated sphere, affine on each of its free faces. All free vertices are points of $\Sigma$. Protected regions may map by their given exact embedding. The two definitions must agree on their common boundary. A nonpolygonal hard rim can be joined by faces ruled from an exact boundary arc to one sampled vertex. Include the entire arc in the diameter bound for such a face.

Suppose a protected open patch is mapped identically. Choose a point $p$ in that patch at which it has just its one protected preimage. Require that the **images of the entire other faces**, including the free convex hulls, stay at distance greater than $d$ from $p$. This condition is only needed for faces outside the fixed neighborhood. Here $d<r$ is a common bound for the diameters of free triangles and connecting arc faces.

## Enclosure under the reach hypothesis

For a free face of diameter $d_T$, define

$$
 e_T=r-\sqrt{r^2-d_T^2/3}.
$$

Every one of its points $Y$ has distance to $\Sigma$ at most $e_T$. For a face joining a single vertex to an exact arc one can use $d_T^2/4$ in place of $d_T^2/3$. Exact protected regions have $e_T=0$. Conversely every point of $\Sigma$ is at most $\max_T e_T$ from this closed image.

Indeed take any barycentric expression $Y=\sum_{i=1}^3w_i X_i$ in a free triangle. Since the distance to any vertex is at most $d_T<r$, $P=\pi(Y)$, the nearest point, is unique. Write $Y-P=eN(P)$. Both tangent balls of radius $r$ are empty. Therefore

$$
 2r |e|\le \sum_i w_i|X_i-P|^2
          =e^2+\sum_i w_i|X_i-Y|^2,
 \qquad
 \sum_i w_i|X_i-Y|^2
  =\tfrac12\sum_{i,j}w_iw_j|X_i-X_j|^2
  \le d_T^2/3 .
$$

The last inequality uses $\sum w_i^2\ge1/3$. Since $|e|<r$, the small root applies. On a ruled face the same calculation uses its two actual points and $w(1-w)\le1/4$. Projection is continuous on every face. The composite map $\pi Y$ is the identity near the distinguished preimage, and the other faces cannot project to $p$. It has degree one in the corresponding orientation and is onto. This proves both Hausdorff directions without a derivative bound for an unknown parameterization between the supplied vertices.

If the stored vertices have position uncertainty $\eta_i$, apply the lemma to their actual positions. An outward bound for each $d_T$ must include the pairwise errors. The pointwise discrepancy between the stored affine image and the true affine image is at most $\max_i\eta_i$. The separation at the protected point must cover these errors as well. A finite point cloud alone provides neither the degree anchor nor the reach hypothesis.

## Intrinsic comparison when oriented faces also resolve the normals

On an affine face let $n_T$ denote its oriented unit normal. An actual vertex of that face is within $d_T/\sqrt3$ of any specified point $Y$ in it, by the variance bound above. Suppose the face makes angle at most $\alpha_T$ with each of its three consistently oriented vertex normals. Define

$$
 \theta_T=\alpha_T+2\arcsin\!\left(\frac{d_T/\sqrt3+e_T}{2r}\right),
 \qquad c_T=\cos\theta_T .
$$

Use this formula when its argument is less than one and $\theta_T<\pi/2$. The positive-reach intrinsic chord comparison gives a path from that vertex to $P$ of length at most $2r\arcsin((d_T/\sqrt3+e_T)/(2r))$. Since $|dN|\le1/r$, the oriented face normal and $N(P)$ then make an angle at most $\theta_T$. For any tangent vector $v$ in the face,

$$
 \frac{c_T}{1+e_T/r}|v|
      \le |d\pi_Y v| \le \frac{1}{1-e_T/r}|v|.
$$

This follows by projecting $v$ onto $T_P\Sigma$ and applying the inverse of $I+e\,dN_P$. Hard arc connectors need their own oriented tangent estimates, or can be kept as exact protected pieces. All angular and position errors in these estimates must be enclosed.

For the distance statement, additionally verify that the glued projection gives a homeomorphism on the part being calibrated, with the designated boundary labels. Sufficient checks are positive local orientation on every face, agreement on shared edges, and an orientation-preserving single-turn link at every vertex, together with the hard degree-one anchor. These give a local homeomorphism of the glued sphere and a one-sheeted covering. If a hard boundary arc is present only as a sampled polygon, its distance to the projected boundary must be accounted for separately.

A continuous piecewise-affine scalar $b$ on the free faces, with
$|\nabla_T b|\le c_T/(1+e_T/r)$, pulls through the inverse projection to a 1-Lipschitz potential for the intrinsic path metric. Impose the corresponding true Lipschitz bound on the remaining faces and hard pieces used in the domain. For an annulus with the true lower circle $C$ fixed pointwise by the correspondence, any upper point $A$ satisfies

$$
 d_\Sigma^{\rm ann}(A,C)\ge b(A)-\sup_C b .
$$

Suppose a feasible annular path from a second registered upper point to $C$ has certified length at most $U$, and the first lower bound is $V>U$. A rotational metric $g=ds^2+P(s)^2du^2$ with both boundary circles at constant $s$ gives the same restricted distance $L$ for every upper label. Thus $(1-\epsilon)g\le I\le(1+\epsilon)g$ requires
$V/ U\le\sqrt{(1+\epsilon)/(1-\epsilon)}$. A quotient exceeding this value excludes that captured carrier under the hypothesized reach, for the specified hard registrations. No path outside the annulus is used in this comparison. Conversely, small face diameters and favorable potential readings alone do not establish reach, a rotational metric, or a realizing family.
