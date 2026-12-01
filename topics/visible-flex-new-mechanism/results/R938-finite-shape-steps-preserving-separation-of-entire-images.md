# Finite shape changes that preserve separation of entire images

Let $A(c),B(c)$ be two complete compact images. Their positions are affine in one vector of free control coefficients $c$ relative to a fixed, already evaluated shape. Neither endpoint is required to stay fixed. The geometric displacement $d_E$ infimizes the symmetric Hausdorff distance over translations and both components of $O(3)$. We give a convex finite-step condition for a positive lower bound using complete endpoint fields, and a second test that removes the rigid pose by integrating over the sphere of directions. Both apply to nonconvex embedded images because support separation of the convex hulls suffices.

## 1. Whole supports and rotation cells in a common shape step

Fix a finite cover of both components by closed quaternion chart cells. For each cell $C$, retain any one finite balanced comparison from [the entire-image support lemma](R938-entire-image-rigid-separation-from-balanced-support-planes-and-unpaired-material-points.md). Write its actual source points as $x_i(c)$, its fixed target normals as $v_j$, and its nonnegative weights as $w_{ij}$, with $\sum w_{ij}v_j=0$ and $a_C=\sum w_{ij}|v_j|>0$. We use the comparison directed from $A$ to $B$; either choice of source is valid for a separate complete pose cover. Introduce auxiliary scalars $u_j$. Require
$$
v_j\cdot Y(c,z)\le u_j\quad\text{for all target labels }z,\qquad
\sum_{ij}w_{ij}\big[v_j\cdot Qx_i(c)-u_j\big]\ge a_C s
\quad(Q\in C).
$$
For any shape and any translation, the weighted sum eliminates that translation. Thus simultaneously satisfying all cells proves $d_E(A(c),B(c))\ge s$ for that very finite step. All displayed inequalities are affine in $(c,u,s)$ for fixed $Q,z$. They can include a desired $s>0$ even if the starting shape has failed to prove it. Different active points and weights can be chosen at the next step. Other physical constraints concern the actual closed surfaces throughout their motion.

Here are finite inner constraints. On each material box $V$ obtain upper bounds on $v_j\cdot Y(0,z)$ and bounds $L_{jkV}\le v_j\cdot\partial_{c_k}Y\le U_{jkV}$ from the declared position field. Write $c=c^+-c^-$ with $c^\pm\ge0$. The upper bound
$$
u_j\ge u^0_{jV}+\sum_k(U_{jkV}c_k^+-L_{jkV}c_k^-)
$$
suffices simultaneously on $V$. Subtracting a common translation from a *complete* endpoint before enclosing it is allowed. Such a subtraction comes from a single vector for every material label. For a pose cell insert its chart vector $q$ into the rotation numerator and clear $|q|^2>0$. All tensor Bernstein coefficients of the resulting quadratic on the cell are affine in shape, $u$ and $s$. Requiring each coefficient to be nonnegative suffices throughout the cell. With interval source values and shape columns, form coefficientwise lower bounds using the same positive/negative split. Rounded intervals must enclose the actual position functions. With exact affine data and a strictly feasible trial, arbitrarily fine material and pose subdivision recovers feasibility whenever the enclosures converge. Indeed the finitely many compact domains have a common positive margin, and the enclosure and quadratic Bernstein excesses tend uniformly to zero on subdivision. Headroom in $u$ may be inserted between strict whole-support and pose inequalities. No exact old active pattern or tangent contact is required in this sufficiency direction.

## 2. An orientation-independent statistic of the entire image

For $n\in S^2$ let $w_A(n)=h_A(n)+h_A(-n)$. Let $Q_A(p)$ denote the lower quantile, $0<p<1$, of $w_A(n)$ under uniform spherical area divided by $4\pi$. Then
$$
2d_E(A,B)\ \ge\ \sup_{0<p<1}|Q_A(p)-Q_B(p)|.
$$
If a pose has Hausdorff error at most $d$, then all unit directional supports of its two images differ by at most $d$. Adding opposite directions removes the translation and gives $|w_A(Q^Tn)-w_B(n)|\le2d$ pointwise. Spherical area is invariant under every orthogonal $Q$. The two cumulative distributions therefore bound one another after horizontal shift $2d$. Taking their generalized inverses, then the infimum over poses, proves the result including ties. The mean-support difference gives another lower bound, $d_E\ge|(4\pi)^{-1}\int_{S^2}(h_A-h_B)\,d\Omega|$, because the mean of a linear translation is zero. These formulas can separate equal diameters. Equal width distributions alone do not identify images.

A convenient strict form avoids quantile inversion. If the spherical area of directions with $w_A\ge a$ exceeds the area of directions where $w_B>b$ for $a>b$, then $d_E\ge(a-b)/2$. Indeed every pose with error less than $(a-b)/2$ must map the former set into the latter. The reverse ordering yields another valid lower bound. The two tests allow independent actual material labels at the endpoints.

## 3. Whole cells in the width comparison

Take a face of a positive ray fan on the unit sphere, with unit vertices $n_i$. Choose a unit vector $m$ with $m\cdot n_i\ge c_V>0$ throughout the set of vertices. For every $n$ in the spherical face there are nonnegative $a_i$ with $n=\sum a_i n_i$ and $1\le\sum a_i\le1/c_V$. The lower bound follows from the triangle inequality, and the upper bound follows by dotting with $m$. For any one genuine chord $d$ of $A$, and any upper bounds $b_i\ge w_B(n_i)$,
$$
w_A(n)\ge\max(0,\min_i n_i\cdot d),\qquad
w_B(n)\le (\max_i b_i)/c_V .
$$
The first inequality uses the same actual chord at all vertices of this face; it may vary from face to face. The second uses subadditivity and positive homogeneity of width. An unmatched vertex direction can be written as a nonnegative linear combination of available raw support normals by an exact three-column solve. Upper support then follows by subadditivity, independently for the two signs. A finite point cloud may select witnesses, but each used upper support must enclose the complete other image. Comparing the sums of spherical areas of guaranteed high source faces against *all possibly high* target faces gives a rigorous lower bound from §2. The same sphere partition can be used in both sums. Shared contributions cancel algebraically, without requiring that an unknown orthogonal map preserves a face.

For example the six dominant cubical faces use rays $(1,x,y)$ and their signed coordinate permutations. Each rectangle has area element $(1+x^2+y^2)^{-3/2}dx\,dy$, giving an elementary outward area interval by subdivision. For a triangular face oriented counterclockwise with short edges, its vector area is
$$
M_V=\int_V n\,d\Omega=\tfrac12\sum_{(i,j)\in\partial V}
\operatorname{acos}(n_i\cdot n_j)\,\frac{n_i\times n_j}{|n_i\times n_j|}.
$$
Indeed for each constant vector $b$ apply Stokes to $\tfrac12(b\times x)\cdot dx$ on the spherical patch; along an oriented great-circle edge $x\times dx$ is its constant unit binormal times arclength. For a nondegenerate triangle write $M_V=\sum_i A_i n_i$ by solving the three-column system; $A_i=\int_V a_i\,d\Omega\ge0$. Thus an actual point $p$ gives the lower integral bound $p\cdot M_V$, and whole upper supports $u_i$ give the upper bound $\sum_i A_i u_i$. This can be used for mean support without an angular Lipschitz estimate.

Finally, once high source faces, low target faces and their chords are fixed, keeping their inequalities in a finite shape step is convex in the same sense as §1. Each required source chord projection is affine in its two moving material positions. Each target upper uses the whole affine enclosure above. The area comparison is between fixed spherical regions and is unchanged by the shape coefficients. A successful step can therefore preserve or create a strictly positive image bound while all material and spatial controls act together. If the current support or area bounds have not closed, the same inequalities still supply actual proposed shape directions, and the measured or certified outcome must be reported separately.
