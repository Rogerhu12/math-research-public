# A full orthogonal material-displacement certificate from at most six optimal mirror orbits

**Status: proved for two fixed orthogonal spatial mirrors and their marked material action.** The finite trial below uses the original registered material surfaces of R1636. The bounds distinguish a true full-$E(3)$ material lower witness from an upper bound on a finite set of labels. They make no isometry or reach claim for those trial surfaces.

## A finite reduction for all material labels

Align the two perpendicular mirror planes of each physical placement with $x=0$ and $y=0$. Translation along their common line remains free. The known material action has the four reflections and products
$$
G=\{\operatorname{diag}(\epsilon_1,\epsilon_2,1):\epsilon_1,\epsilon_2\in\{-1,1\}\}.
$$
This alignment uses a separate allowed Euclidean pose for each placement and preserves the full comparison. Write $A_i,B_i$ for corresponding representatives of any selected orbits. For each probability weight $w_i$ put equal weight $w_i/4$ on their four corresponding material labels. Coinciding copies on a mirror are counted with their multiplicities. Let $L(w)$ be the minimum weighted root-mean-square displacement under *all* Euclidean motions, with reflections allowed.

For a diagonal sign vector $s\in\{-1,1\}^3$, write $d_i(s)=B_{iz}-s_zA_{iz}$ and
$$
c_i(s,b)=(B_{ix}-s_xA_{ix})^2+(B_{iy}-s_yA_{iy})^2+(d_i(s)-b)^2.
$$
Then
$$
L(w)^2=\min_{s,b}\sum_i w_i c_i(s,b)
=\min_s\left\{\sum_i w_i|B_i-s A_i|^2-
                            \left(\sum_i w_i d_i(s)\right)^2\right\}.
$$
Indeed centering first optimizes the translation. Orbit averaging makes the centered cross-covariance diagonal; its entries are $\sum w_iA_{ix}B_{ix}$, $\sum w_iA_{iy}B_{iy}$ and $\sum w_iA_{iz}B_{iz}-(\sum w_iA_{iz})(\sum w_iB_{iz})$. For an arbitrary orthogonal $O$, its trace pairing with this matrix is at most the sum of the three absolute entries, and diagonal signs attain that sum. The optimizing diagonal pose translates only along the common mirror line. This establishes the formula over the full Euclidean group.

The following six real moments determine the squared value.
$$
\mathbb E_w\big(|A|^2+|B|^2,\ A_xB_x,\ A_yB_y,\ A_zB_z,\ A_z,\ B_z\big).
$$
On any compact set of material orbit representatives the attainable moment vectors form the compact convex hull of these six-coordinate vectors. The expression above is continuous on that hull. Its maximum is attained, and Carathéodory's theorem represents an optimizer with at most seven original orbits. For explicit compression, take eight current moment vectors and find affine coefficients of sum zero that annihilate all six moments. Moving the positive weight vector a maximal distance in this null direction preserves every moment and drops at least one site. Compactness and the finite-dimensional convex hull give the same conclusion for continuous material data. An optimal weight has an additional reduction. Keep normalization and just the last five moments fixed. The displayed objective is strictly increasing in the first moment when the others are held fixed. With seven positive sites choose a nonzero dependence preserving those six affine constraints and give it the sign that makes the first moment nondecreasing. Move until a weight vanishes. Thus the strongest certificate on the whole compact surface uses at most six actual orbits, or 24 actual labels. The same operation reduces any explicit finite weight to at most six without lowering its ideal squared bound.

Let $\Delta_{\rm mat}$ be the infimum over full Euclidean motions of the maximum material displacement on the entire surface. For every such weight,
$$
\Delta_{\rm mat}\ge L(w).
$$
This follows because the supremum dominates the weighted mean square before minimizing the motion. A below-threshold $L(w)$ cannot rule out another set of labels reaching the target. If each initial and final position of the finite supporting set is enclosed with Euclidean radii $\epsilon_0,\epsilon_1$ respectively, its computed weighted RMS lower bound loses at most $\epsilon_0+\epsilon_1$ by the triangle inequality. The diameter used to form any lower ratio must be an upper bound on the same initial whole-body diameter.

## Finite computation and the opposite bound

For a finite search grid, $L(w)^2$ is the pointwise infimum of the linear forms $\sum w_i c_i(s,b)$, so it is concave on the probability simplex. For each sign use a finite set of translations and maximize a free scalar below the resulting linear forms. This linear program gives an upper bound on the *strongest weighted-RMS lower certificate* for the chosen grid. Recompute the true minimum in the displayed formula at its returned weights to get a feasible lower value, then add the minimizing translations $\sum w_i d_i(s)$ as new constraints. Any finite number of such steps leaves a valid lower certificate. Positivity and normalization of the final weights are sufficient; optimality of the numerical linear program is unnecessary.

In the other direction, every explicit diagonal pose gives an upper bound on the full-orthogonal minimax displacement of the finite sampled labels. Its best attainable value within those poses is
$$
U_{\rm sample}=\min_{s,b}\max_i\sqrt{c_i(s,b)} .
$$
At a putative radius $R$, a sign choice is feasible precisely when $R^2$ exceeds or equals each horizontal squared error and all intervals
$$
[d_i(s)-\sqrt{R^2-(B_{ix}-s_xA_{ix})^2-(B_{iy}-s_yA_{iy})^2},\
 d_i(s)+\sqrt{R^2-(B_{ix}-s_xA_{ix})^2-(B_{iy}-s_yA_{iy})^2}]
$$
have a common point. This gives a scalar bisection for each of the eight signs. Extending such an upper bound to the whole surface additionally requires a uniform covering and variation bound between sampled labels.

There is a case in which two orbits give the exact uniform comparison on the full compact material set. Suppose $A_xB_x$ and $A_yB_y$ each have constant weak sign and $(A_{iz}-A_{jz})(B_{iz}-B_{jz})$ has constant weak sign over every pair. Since the covariance equals half the expectation of this last product for two independent draws, one sign vector $s_*$ realizes the weighted-RMS minimum for every probability weight. Minimize $\max_i c_i(s_*,b)$ over $b$. At a minimizer the active derivatives $2(b-d_i(s_*))$ straddle zero; compactness permits a convex combination of at most two of them with mean zero. The corresponding weights have optimum translation $b$ and their RMS squared equals this maximum. Comparing their full-orthogonal lower certificate to the same explicit diagonal upper pose gives equality for the entire marked material set under the stated sign hypotheses. The seven-orbit result needs no such ordering of the registered heights.

## The original physical comparisons

For the three already registered R1636 trial surfaces two newly weighted orbits give numerical full-orthogonal ratios $.17203493$, $.16873915$ and $.17633090$ against the same sampled initial diameter. A single explicit diagonal pose for each separately gives an upper within $3.0\times10^{-8}$ of the respective lower on all 8000 sampled labels. The original eight-mark values therefore understated the available numerical witnesses. The [physical input, labels and whole-shape trials](../notes/2026-12-10-r1641-original-and-analytic-mirror-material-orbits.md) also evaluate four new analytic two-mirror families, co-designing their initial and terminal positions. The first gives a sampled weighted ratio $.28004052$ with terminal Gram error $.59399434$ and curvature $3.728349$ at initial sampled diameter $3.269036$. This separates the marked-motion budget from the remaining whole-metric and reach requirements.

The exact theorem uses the two fixed material clocks of each initial/terminal comparison. Choosing a different set of weights does not change either surface, the registration or the reference metric. A material lower witness by itself gives no unlabelled image discrepancy.
