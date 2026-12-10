# Sort the critical supports for an arbitrary spatial pole

Use the [angular conjugates](./R940-a-conjugate-observable-on-the-actual-collar-gives-the-polar-degree-and-a-complete-order-test-from-only-the-first-jet.md) on a positive disk with $d,\sigma>0$ away from the strictly convex pole and with nonconstant $v$. Suppose the distance to the pole has finitely many critical points on the entrance, all simple. Let $\mathcal L,\mathcal H$ denote its minima and maxima, in equal numbers $n$. At them set
$$
 p_i={CV_i-q(X_i-P)\over (X_i-P)\cdot N_i},\qquad
 \ell_i=p_i\cdot e .
$$
Write $\ell^L_{(j)}$ and $\ell^H_{(j)}$ for the increasing rearrangements in the two lists. Necessary conditions on the **same** unit vector $e$ are
$$
 \ell^L_{(j)}\le\ell^H_{(j)}\quad(1\le j\le n),
 \qquad e\cdot\left(\sum_{\mathcal H}p_i-\sum_{\mathcal L}p_i\right)>0 .
$$
If the loop avoids $(0,-1)$ one must also have
$$
 \#\{\mathcal L:\ell_i<1\}\ \ge\ 2+\#\{\mathcal H:\ell_i<1\}.
$$

Indeed the [critical-point computation](./R940-the-conjugate-pole-value-needs-two-sheets-with-no-mirror-and-every-distance-critical-point-gives-an-affine-test-in-the-polar-normal.md) with target $(0,-t)$ counts the minima with $\ell_i<t$ minus the maxima with $\ell_i<t$ at every $t$ off the two lists. It is nonnegative by positivity of the interior local degrees. This is equivalent to the sorted inequalities, as a strict reverse pair at rank $j$ admits a separating threshold. There is an interval of strictly positive count, even if $(0,-1)$ belongs to the trace. By openness at the pole its image contains a neighborhood of $(0,-1)$, and only finitely many points of that vertical segment can lie on the trace. Integrating the signed count gives the displayed strict linear inequality. The value at $t=1$ uses the local index of at least two.

The linear expression is exactly $\int_{\{v>0\}\cap\partial M} dU$ for this disk, with increasing angular orientation, since each positive interval ends at a minimum and starts at a maximum. It depends on the point $P$ but its vector coefficient is independent of $e$. Moreover for **any** increasing continuous function $f$,
$$
 \sum_{\mathcal H} f(\ell_i)-\sum_{\mathcal L} f(\ell_i)\ge0,
$$
strictly for strictly increasing $f$. One can prune a whole box of normals using the sorted lower bounds for the minima and the sorted upper bounds for the maxima. Coordinatewise order implies the same order of order statistics, so crossings of ranks inside the box are immaterial.

For polygon tests interpolate $\alpha,\sigma,CV-qR,d$ linearly, with the positive denominators kept. Evaluate $p_i$ by taking the quotient **after** interpolation. The ray counts and the flux identity apply literally to this rational trace. Comparing it to the physical disk still requires error bounds. The sorted test uses every height on one line, and does not by itself imply nonnegative winding everywhere.
