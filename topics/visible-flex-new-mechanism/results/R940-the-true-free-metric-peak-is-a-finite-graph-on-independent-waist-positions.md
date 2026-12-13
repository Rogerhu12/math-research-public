# The exact free-metric peak has a finite graph on independent-waist positions

**Proved.** Consider finitely many $C^2$ embeddings of the material sphere. Work on the usual two polar disks with normalized radius from the equator $0\le v\le1$ and angular sectors. Allow finite subdivisions into rectangles. On their closures require the Cartesian formulas to be polynomial in $v$ with real analytic angular coefficients (one-sided formulas analytic past the angular endpoints). Assume the following on each open rectangle.

1. Each pose $i$ has its own nonzero waist from the [waist integral lemma](./R940-detecting-zero-area-spectral-levels-from-the-independent-waist-integrals.md), distinct for all poses on this rectangle. Its horizontal coordinates have the form $b_i(v)L_{i,\pm}+R_{i,\pm}$ with $b_i'$ nowhere zero inside. The two remainders, the vertical coordinate and their first derivatives belong at fixed $v$ to the angular field $K$ in that lemma. No other waist primitive occurs.
2. The horizontal angular derivative of each pose is not identically zero on the rectangle.

For at least two poses the optimal unrestricted common-metric error is positive, and its maximizing material points lie in a finite graph of the kind used in [free-metric descent](./R940-free-common-metric-descent-even-with-networks-of-maximizing-material-arcs.md). Thus there is a strict physical improvement even if all directions, all poses and all material points are priced exactly. Moreover one can improve repeatedly through any finite number of stages while retaining the waist primitives. Distinctness of the waist vectors is enough, with **no** linear independence of their Fourier coefficients required.

## Two free entries of every first form

In the order $(\theta,v)$ write the first forms as
$$
              A_i=\begin{pmatrix}h_i&a_i\\ a_i&b_i^*\end{pmatrix}.
$$
At a generic fixed radial value the $h_i$ are in $K$. The entries $(a_i,b_i^*)_i$ are algebraically independent over $K$. Indeed the two horizontal components of the radial derivative of every pose are affine invertible transformations over $K$ of its two independent primitives. The angular derivative is known in $K$. The Jacobian of the mixed entry and the radial diagonal in the two free components is a nonzero polynomial, since the horizontal angular derivative is nonzero as a germ. The joint block Jacobian is therefore nonsingular over the rational function field of the primitives. To see this implies independence, differentiate a hypothetical nonzero relation of least total degree with respect to the free components. Inverting the Jacobian makes all the evaluated first partials vanish, impossible in characteristic zero by minimality. The radial values used here exist by analyticity and finiteness, excluding those where any horizontal angular derivative vanishes identically as a germ.

In particular two different first forms cannot be identical on any open element. Let $T>1$ be the worst ratio as in the free-metric theorem. Every pair test $TA_k-A_i$ is positive semidefinite everywhere. For $i\ne k$ its determinant is not identically zero even on the chosen slice, by the squared mixed-entry term. We may therefore work off the finite union of their zero loci. There all pair tests are strict.

## Four times do not supply an open set either

Use the [determinant test](./R940-a-common-metric-by-pairwise-determinants-and-one-scalar-test-per-two-pairs.md). On the strict-pair region a worst foot must have equality for some quadruple $A,B,C,D$ with $A,B$ distinct indices and $C,D$ distinct indices. Indices may overlap between the two pairs. With
$$
 p_0=\det(TD-A)\det(TC-B),\quad p_1=\det(TC-A)\det(TD-B),\quad
 q=T^2\det(A-B)\det(C-D)
$$
a necessary equality is
$$
                        (q-p_0-p_1)^2-4p_0p_1=0.                       \tag{1}
$$
The left side is the discriminant of $(1-u)p_0+u p_1-qu(1-u)$.

This discriminant cannot vanish identically. At the chosen radius, specialize all mixed entries to zero and all radial entries to indeterminates $y_i$, one for each distinct index. This specialization is legal by independence. The determinant polynomial then factors as
$$
 [(1-u)H_0+uH_1]\,[(1-u)Y_0+uY_1]
$$
where $H_0=(Th_D-h_A)(Th_C-h_B)$, $H_1=(Th_C-h_A)(Th_D-h_B)$ and $Y_0,Y_1$ have $y$ in place of $h$. The factorization follows by separating the two coordinates in the rotated block matrix of the determinant test, or by multiplying and comparing coefficients. Each $H_j$ is nonzero in $K$, by the strict pair region on the slice. The discriminant is $(H_0Y_1-H_1Y_0)^2$. If the expression inside the square vanished identically, setting every $y_i=1$ would imply $H_0=H_1$. But $Y_1-Y_0$ equals up to sign $T(y_A-y_B)(y_C-y_D)$, a nonzero polynomial even with overlaps. This excludes (1) as an identity.

## Finite graph and stable variation space

The union of the selected determinant zero sets inside each closed rectangle is contained in the zero set of a single nonzero polynomial in $v$ with analytic coefficients in $\theta$, using the product. Include all seams. Here are details ensuring a finite graph even at one-sided boundaries. Work over the field of quotients of real analytic functions on a connected neighborhood of the closed angular interval, shrinking the neighborhood a finite number of times if needed. Remove repeated factors by taking the square-free part in $v$ and remove the two radial boundary factors if present. Except at finitely many angles the interior zero sets are unchanged. Indeed one uses polynomial divisions over this field, discarding zeros of denominators and of nonzero scalar factors. The remaining polynomial, if nonconstant, has nonzero discriminant, nonzero leading coefficient and nonzero evaluations at both boundaries. Exclude the finitely many exceptional angles for those coefficients as well. On each remaining interval the ordered interior roots are regular analytic graphs by the implicit function theorem and compactness of the radial interval. At a discarded endpoint, after clearing denominators and dividing the coefficients by their largest common power of the angular difference there, each bounded root has a unique limit. Its connected cluster set lies among the finitely many roots of a nonzero polynomial. Add the finitely many exceptional vertical lines and subdivide all boundaries at the limiting points. If a whole boundary was a removed factor it was already included. On identifying the polar circle to a single point this gives a finite graph, splitting loops by extra vertices if necessary. The descent theorem requires no derivative limits for the arcs at the vertices.

To keep the hypotheses through additive refits, use polynomials restricted from the following auxiliary $C^2$ embedding. With signed latitude coordinate $s=\pm v$ put
$$
 B=((1-s^2)(5-s^2)\cos\theta,\ (1-s^2)(5-s^2)\sin\theta,\ s(3-s^2)).
$$
The height is strictly increasing in the interior. At a pole the horizontal radius is $8(1-v)+O((1-v)^3)$ and the height has no linear term. The resulting polar chart in $((1-v)\cos\theta,(1-v)\sin\theta)$ is $C^2$ and immersive since cubic radial remainders and their derivatives up to order two vanish at the appropriate orders. Thus polynomials in $B$ are dense as $C^1$ tests by extension and approximation. Their addition preserves the first hypothesis. The last section of the waist lemma guarantees preservation of the second for the stated quintic models. More generally for any particular strict improvement choose its step small enough to keep one nonzero horizontal angular derivative in each of the finitely many elements and poses. Apply the free-metric descent theorem again. Finite symmetries represented orthogonally in $B$ can be kept. This proves the repeated improvement assertion. It does not hold the optimizing metric fixed between applications or prove a vanishing infimum.
