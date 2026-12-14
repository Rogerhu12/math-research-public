# The original forty-span images below 77.25 ppm by moving only the radial material coordinate

**Proved by interval arithmetic.** Keep every physical image in the [forty-span family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), at the same time. There are material diffeomorphisms continuous in spatial $C^2$, equal to the identity at both endpoints and on an open neighborhood of the three mirrors at all times, such that one smooth metric on this sphere has maximum relative spectral error strictly below **77.25 ppm** on the relabeled motion.

This is a strict improvement over the $77.64180913$ ppm lower bound for every metric with the original material alignment. It isolates what can be gained from registration alone. The separate [77 ppm construction](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md) changes physical images. The present proof does not furnish the required one ppm approximation or fixed-parameter refinement.

The initial diameter is less than $2.98646$. The reach is at least $.298749$ at all times. At one time both $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$ hold. Indeed the old embeddings already have these diameter and reach bounds. The reparametrization below preserves every axis label, so the same final half-chord increase, and the selection of a simultaneous time by radial critical values, apply directly.

## Construction and parameters

Use all original physical inputs including the full 72 by 5649 correction array, 123 compact terms, polar lift and 56 cubic links. The binary64 row-major correction array has SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. Write $v,\phi$ for the original coordinates in the octant, $x=480\phi/\pi$, and $v_k$ for the mesh knots. Set $x_0=x$, $x_1=240-x$. With $B$ the centered cubic cardinal spline of integral one, let
$$
   U(v,x)=P(v)\sum_{i=107}^{113}B(x-i),\qquad
   V(v,x)=Q(v)\sum_{i=107}^{113}\frac{i-110}{150}B(x-i).
$$
Here $P=2.25(v-.27245)$ and $Q=1$ on $[v_{76},v_{77}]$. Extend by the unique quintics on $[v_{73},v_{76}]$ and $[v_{77},v_{79}]$ matching the inner jets through order two and having zero jets through order two at the outer endpoints. Both vanish elsewhere.

At vertex $i$ of the first half, replace the radial coordinate by
$$
 v+10^{-10}\sum_{s=0}^1
       \left[A_{si} U(v,x_s)+B_{si} V(v,x_s)\right] .
$$
Leave the angle unchanged. The integer pairs $(A_{si},B_{si})$ are in the output chosen.json, with missing entries interpreted as zero. Only three side-vertex entries are nonzero. Interpolate the shifts affinely on each first-half link. Extend the motion by the original spatial reflections, plus time reversal and horizontal exchange for the second half. There is no change near either endpoint or the middle time. Supports on the two angular sides are disjoint.

[Program](../scripts/r940_active_vertices_for_the_two_radial_material_arguments_across_the_original_four_contact_peak.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/78849d6dfd56e8eb60d2b7163a4111093d8f6398/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 78849d6dfd56e8eb60d2b7163a4111093d8f6398, [run 49285355285](https://github.com/Rogerhu12/math-research-public/actions/runs/49285355285), job 151638469502. The cutting-plane fit uses 16 time steps per link, with the spatial weights, candidate times, magnitude tax .004 and target 75.5 specified in the program. These choices generate the integers. The proof uses only the resulting rounded integers and the independent interval steps.

| Output | SHA-256 |
|---|---|
| Archive 16751366500 | da9afc60e60ced1b0a45d3d4beeb6f39e097ce8c140b66ad70ea5235e5b55a80 |
| chosen.json | c3dc46f374ae559336323c473af7b2678bf4cd475082b64da3e501bc16fb20f7 |
| support.json | f219ec7071b0c033e464980b2b6d473b48679ecd62bfe98387941c85afbd683b |

The interval tests described below include bounds on the shift $u$ at every vertex on every active cell,
$$
          |u|<2\cdot10^{-7},\qquad |u_v|<3\cdot10^{-5},\qquad
          |(L/C)u_\phi|<8\cdot10^{-5}.
$$
They use maxima of the absolute spatial Bernstein controls. These estimates persist between vertices by linear interpolation. Each map is strictly increasing in the radial variable, fixing the two ends of each radial fiber. It is globally a $C^2$ diffeomorphism, since the active region is strictly interior and all patch joins have matching second jets. Thus its composition with the old embeddings is continuous into spatial $C^2$. The shift cannot cross two mesh knots, since all six affected spans have width greater than $10^{-6}$, also checked in the [six-span sweep](../scripts/r940_all_changed_material_cells_for_the_three_true_radial_relabelings_of_the_forty_span_family.py) at b715c72d252bc1b41b80f03a05b37efb22989a18, [run 49284909552](https://github.com/Rogerhu12/math-research-public/actions/runs/49284909552).

## Exact metric evaluation at the shifted material argument

Use the [full tensor enclosure](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion) on panel pairs $j,239-j$ with $0\le j<120$. Work on the representative $j$. The first-half controls use $x_0=x$. At this same label the second half uses the old first-half angle $240-x$ and hence $x_1=x$ in the formula for that first-half shift. Its angular derivative in the common coordinates therefore has the same sign for the two profile functions. The angular column of the old physical map on that side already includes the negative sign from reflection. The Cartesian orthogonal exchange cancels in the metric. The other representative follows by the same exchange and reversal.

Write $G=G_t(v,\phi)$ for the old physical metric in the constant frame with derivatives $\partial_v X/L,\partial_\phi X/C$. The common physical scale cancels. The affected cells are away from the polar span. Write $u$ for the actual time-interpolated shift on this pair. Put
$$
 w=\frac{L}{C}\partial_\phi u,\qquad
 T=\begin{pmatrix}u_v&w\\0&0\end{pmatrix},\qquad
 M=G_t(v+u,\phi),\qquad H=\int_0^1\partial_vG_t(v+s u,\phi)\,ds .
$$
The new pullback is exactly
$$
                (I+T)^T M(I+T)
              = G+uH+T^TM+MT+T^TMT.                                  \tag{1}
$$
In particular the argument in $M$ moves even at a stationary point of $u$.

### Interval verification

The source supplies 313 Cartesian derivative arrays for the reference and two halves. The 142 links give 650 metric controls with time degrees two on the 86 affine links and six on the 56 cubic links. For each time control the metric has an enclosure of radial degree ten and angular degree six. Its radial representation is a polynomial in the actual coordinate, with the angular variable enclosed. For each fixed angle the derivative coefficients have known angular terms through degree three and a tail accounted for by an interval at that angle. Use those same coefficient values throughout the radial span. Products then admit the exact radial Bernstein representation with coefficients in the computed intervals. Consequently $10$ times successive radial control differences divided by the original radial span width enclose the controls of $\partial_v G$. Take the hull over the relevant controls of each link before subtracting the reference.

For a point in span $k$ take the derivative hull for $k$ and its immediate neighbors within the support. The checked size of the shift and strict radial monotonicity ensure that the whole segment in (1) is covered. In particular this hull contains $H$ even on crossing a knot. To enclose $M$ enlarge the current span's box for $G$ by the product of this derivative hull with the binary64 interval with endpoints given in the program as $\pm .00000021$. The latter strictly contains $[-2\cdot10^{-7},2\cdot10^{-7}]$.

Represent $u,u_v,w$ by elevation to the same spatial degrees ten and six. Elevate the affine time dependence to the original link degree by taking the weights $1-i/n,i/n$ for time control $i$ of degree $n$. With $a=M_{11}$ and $b=M_{12}$, the entries of the linear term $T^TM+MT$ are
$$
                      2au_v,\qquad bu_v+aw,\qquad 2bw.
$$
For the quadratic term use $a(u_v^2,u_v w,w^2)$ with each factor bounded by its maximum absolute spatial control over both endpoints of the link. Add these interval-valued corrections and the term $uH$ to the old metric controls. At each point and time, the actual $H,M$ and actual quadratic term may be held fixed throughout the Bernstein expansion. Thus (1) is enclosed pointwise even though its left side need not be a polynomial. The subsequent tests of the two strict matrix signs use only the resulting intervals. Temporal subdivision by nonnegative de Casteljau weights remains valid for the coefficients chosen at each point and time.

The remaining common-center procedure is the two-dimensional cut search and outward matrix tests of the [knot 45 proof](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md#material-and-time-coverage). The search only proposes candidates. Every accepted block uses a single tensor per spatial control through all temporal subdivisions. Positive spatial weights give one common pointwise tensor at the actual label. Strictness and compactness in time give an open neighborhood using fixed local coefficients. A finite smooth partition of unity produces one smooth metric on the whole sphere, since both inequalities are linear in that tensor.

### Coverage

The changed pairs are exactly the rectangle of closed cells
$$
                    105\le j<115,\qquad 73\le k<79 .
$$
The program checks all 60, including their boundaries. The first successful thresholds in ppm are as follows.

| Threshold | 75.75 | 76 | 76.25 | 76.5 | 76.75 | 77 | 77.25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Count | 48 | 5 | 4 | 0 | 1 | 1 | 1 |

For the unchanged exterior use the [unmodified input scan](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md#exterior) at a5929d2fa0641ca54cbda1dcc4faa57cefb28b74, [run 49279578613](https://github.com/Rogerhu12/math-research-public/actions/runs/49279578613). The linked table gives the three jobs, archive numbers and digests. In those three parts the only original pairs not passing at 77 ppm are $(j,76)$ with $j=53,54,55,109,110,111$. The first three have first successful level 77.25 in the scan. The last three are included in the replacement rectangle. Thus every point is covered at 77.25 ppm, with strict tests on the entire time interval.