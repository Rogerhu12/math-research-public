# A polar jet test for refinement of a fixed comparison with a tube

**Proved.** The particular frozen Hermite comparison specified below cannot have uniform relative metric error tending to zero on closed embedded surfaces with reach at least a tenth of their diameter. This applies even if the diameter is allowed to vary and the second derivatives have no common modulus of continuity. The test does not give a lower bound of one ppm. Other comparisons, including the smooth ones in the global certificates, are unaffected.

## A local necessary condition on the comparison

Let $H$ be a fixed continuous positive metric on a compact surface. Suppose $C^2$ embeddings have induced metrics $G_j$ with
$$
        (1-\epsilon_j)H\preceq G_j\preceq(1+\epsilon_j)H,
        \qquad \epsilon_j\longrightarrow0,
$$
and reach at least $D_j/10$, where $D_j$ is the diameter. Then $K_H$ is uniformly bounded on the union of **all** smooth open sets of $H$.

Here are details to allow the charts where $H$ is smooth to be arbitrarily small. Write $A>0$ for the $H$-area of any fixed coordinate disk. The image of that disk has area at least $A/2$ for large $j$. On the two-sided normal interval of half width $D_j/20$ the image of the disk sweeps volume at least $A D_j/80$. Indeed the normal coordinates are injective and each principal factor in their Jacobian is at least $1/2$, by reach. This swept region lies in a box of side $1.1D_j$, so
$$
              D_j^2\ge A/(80\cdot1.1^3).
$$
Consequently $|K_{G_j}|\le 100/D_j^2$ by the principal curvature bound. For local comparisons below we can take a constant $L>8000\cdot1.1^3/A$ and work with smooth local parametrizations having $|K_{G_j}|<L$. In fact on a compact chart one may smooth each immersion in $C^2$, making the error in its metric arbitrarily small and changing its extrinsic Gauss curvature uniformly by an arbitrarily small amount. The Gauss equation gives the bound on the smooth induced metrics. We keep the notation $G_j,\epsilon_j$ with $\epsilon_j$ increased by a sequence tending to zero.

Fix a point in a smooth patch of $H$. Shrink a coordinate disk about it so that all its $G_j$-areas are less than $\pi/L$ for large $j$. All these metrics are uniformly comparable to the coordinate Euclidean metric. For a sufficiently small radius $s>0$ independent of $j$, the exponential maps at the center are injective and nonsingular up to distance $s$. We recall the short argument. Choose $s<\pi/\sqrt L$ so small that every radial segment of length at most $2s$ stays in a compact subdisk. The scalar Jacobi factor $J$ with initial data $0,1$ satisfies $J''+KJ=0$. Comparison with $S_L(t)=\sin(\sqrt L t)/\sqrt L$ gives $J\ge S_L$ until $s$, by differentiating $J'S_L-JS_L'$. There are no conjugate points. If a first cut occurs by distance $s$, two minimizing arcs end there with opposite terminal tangents. To see this, before the first cut all shorter vectors are minimizing and give unique endpoints in the sense of the inverse exponential map. At the cut, nonsingularity and compactness force another minimizing arc, since otherwise the local inverse would continue to give the unique minimum just beyond it. Two distinct terminal tangents that were not opposite would allow both branches of the local inverse to shorten by moving in the negative sum direction, contradicting first cut distance. The first radius exists if there is a cut by $s$, by compactness of the unit circle and the same local inverse argument. The two arcs are simple and disjoint apart from their endpoints by minimality and uniqueness before that distance. They bound a disk within the chart, with one angle $\pi$. Gauss–Bonnet gives integrated curvature equal to the sum of the two interior angles, impossible for area below $\pi/L$.

The same Jacobi comparison, now also with $S_{-L}(t)=\sinh(\sqrt L t)/\sqrt L$, gives the area bounds
$$
 V_L(t)\le |B_{G_j}(t)|_{G_j}\le V_{-L}(t),\qquad
             V_k(t)=2\pi\int_0^t S_k(u)\,du,\quad t<s.
$$
For fixed $r<s$ the $H$-disk of radius $r$ about the chosen point lies between the $G_j$-disks of radii $\sqrt{1-\epsilon_j}r$ and $\sqrt{1+\epsilon_j}r$. Work within the coordinate disk, decreasing $s$ if needed. Area densities differ by factors between $1-\epsilon_j$ and $1+\epsilon_j$. Taking $j\to\infty$ first puts the true $H$-area between $V_L(r)$ and $V_{-L}(r)$. Its small-radius expansion, from the same Jacobi equation for $H$, is $\pi r^2(1-K_H r^2/12+o(r^2))$. Hence $|K_H|\le L$. The constant is independent of the disk where the argument was made. Only the permissible radius $s$ varies.

For movies one needs this argument only at the initial pose. A fixed positive lower bound on the reach already suffices, without the volume step.

## Test at a spherical pole

On an open angular interval let $\rho$ be the round distance from the north pole and $p$ the angle. Use the orthonormal coframe $(-d\rho,\sin\rho\,dp)$ with the first vector pointing north. Suppose that the three entries of $H$ in this frame have expansions
$$
     \alpha+\rho a(p)+O(\rho^2),\qquad
     \rho b(p)+O(\rho^2),\qquad
     \alpha+\rho c(p)+O(\rho^2)
$$
with $\alpha>0$ constant and smooth coefficients up to the edge $\rho=0$ of this parameter strip. A necessary condition for refinement with the tube is
$$
                      a-a''-4b'-2c=0.                                 \tag{1}
$$
In the coordinate basis the entries are
$$
 E=\alpha+\rho a+O(\rho^2),\quad
 F=-\rho^2 b+O(\rho^3),\quad
 G=\alpha\rho^2+\rho^3 c+O(\rho^4).
$$
Write $A,B,C$ for the first-kind Christoffel covectors with index pairs $\rho\rho,pp,\rho p$. Up to the first two orders the curvature numerator has terms
$$
 \begin{split}
 F_{\rho p}-(G_{\rho\rho}+E_{pp})/2
    &=-\alpha+\rho(-2b'-3c-a''/2)+O(\rho^2),\\
 \langle C,C\rangle_{H^{-1}}&=\alpha+2\rho c+O(\rho^2),\\
 -\langle A,B\rangle_{H^{-1}}&=\rho a/2+O(\rho^2).
 \end{split}
$$
Indeed $C=(E_p/2,G_\rho/2)$, $A=(E_\rho/2,F_\rho-E_p/2)$ and $B=(F_p-G_\rho/2,G_p/2)$. Division by $EG-F^2=\alpha^2\rho^2+O(\rho^3)$ gives
$$
             \lim_{\rho\downarrow0}\rho K_H
                     =\frac{a-a''-4b'-2c}{2\alpha^2}.                \tag{2}
$$
The previous local result forces (1) on every such interval. No differentiability at the pole is required.

## Exact evaluation on the output of the three-pose construction

Take the [fixed comparison used in the dense Cartesian position solve](../notes/R940-physical-height-solves-and-independent-retests-on-the-same-hermite-comparison.md#twelve-grids-and-a-new-line-search-on-the-same-fixed-hermite-tensor). Here we specify the exact frozen entries to avoid identifying two close numerical targets for a limiting argument.

The [source](https://github.com/Rogerhu12/math-research-public/blob/a0f07c7d1be9b1bd29f431c815ba71946f068070/topics/visible-flex-new-mechanism/scripts/r940_check_the_first_polar_coefficient_of_the_frozen_hermite_metric_and_the_cost_of_smoothing_it.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/a0f07c7d1be9b1bd29f431c815ba71946f068070/.github/workflows/angular-projection-at-seventeen-spheres.yml) at a0f07c7d1be9b1bd29f431c815ba71946f068070 call the same common_tensor on pose 142 with seven radial stations per span and angular parameter 1200. The [assembly](https://github.com/Rogerhu12/math-research-public/blob/a0f07c7d1be9b1bd29f431c815ba71946f068070/topics/visible-flex-new-mechanism/scripts/r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target.py) calls the [Metric constructor](https://github.com/Rogerhu12/math-research-public/blob/a0f07c7d1be9b1bd29f431c815ba71946f068070/topics/visible-flex-new-mechanism/scripts/r940_fix_the_symmetric_cubics_with_zero_center_derivatives_and_reprice_each_material_chord.py). The [run 49375215107](https://github.com/Rogerhu12/math-research-public/actions/runs/49375215107) used job 151958555169. The archive 16800164081 has SHA-256 74b9cb1458b4a3f1cef711c2dda00d2e4881e08a12062133ec84fb96d845f2b4. The file frozen.npz has SHA-256 e468581d2633ae6cff821916fcb25c4dd20222a9dc061ebcdf0cb74fa44f0d54. The concatenation of its arrays $r,p,A,X,Y,Z$ in that order, each in row-major little-endian binary64, has SHA-256 ceca73cf251afd7fde79a8fe29b7e39eadccac1d34351c18f1a704b79edf6614. The two knot vectors have 715 and 1201 entries. Each of the other four arrays has shape $(3,715,1201)$.

Interpret these finite entries as exact dyadic rationals. Use the tensor-product cubic Hermite interpolants with value $A$, derivatives $X,Y$ in $v,p$ and mixed derivative $Z$ at the knots. The radial knot vector is called $r$ in the file, with the final knot $v=1$. These are the orthonormal spherical entries, as is also seen by undoing the coframe conversion in Part. We need only the last radial cell and an interior angular cell. Thus the proof applies to **any** positive continuous completion retaining the specified strip, independently of details at the outer angular endpoint. The same conclusion holds if the angular knots are instead set to exact multiples of $\pi/2400$ with the stored jets unchanged.

At the final knot the values are $(\alpha,0,\alpha)$ with $\alpha=8289296846896831/4503599627370496$, and $Y=0$. The angular interpolation is therefore constant there. Let $X_a,X_b,X_c$ denote the last-row $v$-derivative functions interpolated in angle using $Z$ as their slopes. Since $\rho=\pi(1-v)/2$, the functions $(a,b,c)$ in (2) are $-2/\pi$ times these three functions. At the midpoint of a cell of width $d$, the Hermite value and its first two angular derivatives, given endpoint data $u,v_1$ with slopes $m,n$, are
$$
 \frac{u+v_1}{2}+\frac d8(m-n),\qquad
 \frac{3(v_1-u)}{2d}-\frac{m+n}{4},\qquad
 \frac{n-m}{d}.
$$
Consequently $S=X_a-X_a''-4X_b'-2X_c$ is a rational combination of $1/d,1,d$. The output in zero-based angular cell 527 is exactly
$$
 S=\frac{72557511264521915240085998052154595644199085833}
          {3826202339206935490283038071421062087008321536}.
$$
The limit (2) is $-S/(\pi\alpha^2)$, in $(-1.782,-1.781)$ by outward arithmetic, also in that interval for $d=\pi/2400$. At cell 808 it lies in $(3.128,3.129)$ under both conventions. For the stored knot widths all 1200 midpoints give a nonzero coefficient, 530 with positive and 670 with negative curvature sign. Either displayed witness suffices. The check uses fractions on the frozen output itself. It needs no interval enclosure of the computations that originally selected those entries.

The contradiction uses a separate smooth neighborhood at each positive $\rho$ inside a single angular cell. Merely shrinking the support of a pole modification to zero in a uniformly converging sequence of targets cannot remove it. If modified targets converge uniformly in relative metric to this frozen one and the immersions approach those modified targets too, their errors against the frozen one also tend to zero by multiplying the two relative inequalities. A replacement for a convergent branch must make a fixed change. The finite-mesh comparisons and the independent entire-motion upper bounds remain valid at their own stated tolerances.
