# Thirteen compact position changes strictly lower the whole closed motion below 100 ppm

**Proved by interval arithmetic.** Use the material sphere, time intervals and true middle metric $g$ of the [original 142-piece motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). In the time units below $0\le t\le142$ and the middle is 71. Let
$$
 \epsilon(Y)=10^6\sup_{p,t}\|g^{-1/2}(Y_t^*e-g)g^{-1/2}\|_{\rm op}.
$$
For that original motion $X$ and the new motion $Y$,
$$
 102.474<\epsilon(X)<106,\qquad 99.623<\epsilon(Y)<100.
$$
The two motions coincide at the initial, middle and final times. The change in position is everywhere below $9.97\cdot10^{-7}$ in the original physical units. The new motion remains a continuous family in spatial $C^2$ of $C^2$ embeddings. It satisfies
$$
 D_0<2.986650,\qquad
 \operatorname{reach}(Y_t)\ge .2986651>.1D_0
$$
and has $\delta_{\rm mat}>.30008D_0$ and $\delta_{\rm E}>0$ at a common time. All 56 cubic links keep their strict bound of 96 ppm.

This proves a reduction of the actual maximum on the same complete surface and full time interval. The one ppm and convergence requirements remain open.

## Actual positions

All [native inputs and script pins](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md) are in the public repository's workflow at the cited commits. Use the first 43 affine links with their existing repairs as in the [first chord certificate](./R940-the-repaired-first-and-last-43-pieces-are-within-106-ppm-of-the-frozen-middle.md). On the fundamental octant write $\phi$ for the material angle, $v$ for the radial coordinate increasing from the waist, $(v_0,\ldots,v_{102})$ for the same joint radial mesh, and $j=0,\ldots,239$ for the angular cell index measured in units $\pi/480$.

Use the 13 nonzero terms from [the three-window fit](https://github.com/Rogerhu12/math-research-public/blob/64921b99d62cadba7a12a150cec8a6b5d4c920a3/topics/visible-flex-new-mechanism/scripts/r940_compact_cartesian_pulses_over_the_active_material_cells_of_the_43_affine_links.py). The producing run is 49228887613. The file compact-pulses.json has SHA-256 7343a10088f49df696a7457993d51c9b37bb906e92460626f14a84fcb0b137aa. Read the decimal amplitudes as exact. Each term adds to the physical position
$$
 10^{-9} a\,e_i\,\lambda(t)\,B(480\phi/\pi)\,R(v).
$$
Here $e_i$ is a coordinate vector. The time factor with integers $l<m\le n<r$ is 1 on $[m,n]$, 0 off $[l,r]$, linear between adjacent specified values. Thus all pieces stay affine. The three time supports are $[24,40]$, $[35,41]$, $[1,7]$. The angular factor $B$ is the unit B-spline basis function of degree three on five specified increasing knots strictly inside $(0,240)$. Use one of three radial factors.

* For a bump, use the cubic basis function on the five specified $v_i$, all interior.
* For a flat term in a horizontal component, use 1 up to $v_h$, then $1-10z^3+15z^4-6z^5$ with $z=(v-v_h)/(v_k-v_h)$ up to $v_k$, then zero.
* For an odd term in the vertical component, use $z(1-z)^3(1+3z)$ with $z=v/v_k$ up to $v_k$, then zero.

The horizontal terms have zero first derivative at the waist. The vertical terms have zero value and second derivative there. All cutoffs away from the waist vanish through order two at their outer ends. None meets a meridian mirror or a pole. The prescribed reflections therefore extend the changes in $C^2$. The unmodified time links from 43 to 71 remain unchanged, and the second half is obtained by the original time reversal and exchange of the two horizontal axes. The middle metric has that exchange symmetry. It suffices to test the first 43 links on one octant.

## Interval partition

The [four-sector check](https://github.com/Rogerhu12/math-research-public/blob/51f74c28a7e30a16c61cbfc1498f8b4ff7f3ff05/topics/visible-flex-new-mechanism/scripts/r940_ceiling_on_each_original_angular_and_radial_cell_before_compact_corrections.py) runs the original [chord calculation](https://github.com/Rogerhu12/math-research-public/blob/c2e4c4d4e0121ecda5107a8783a4bd980c9c97e7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) with its own [parameters](https://github.com/Rogerhu12/math-research-public/blob/c2e4c4d4e0121ecda5107a8783a4bd980c9c97e7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json), testing 90, 94, 96, 98, 100 ppm at refinement parameter 2 and maximum angular depth 6. Sector $i$ uses $60i\le j<60(i+1)$ and all 102 radial spans. It checks the list of indices against the full rectangle. A zero ceiling signifies a cell requiring a fresh check. Run 49228144433 produced these files.

| Sector | Job | Passing original cells | Native archive | SHA-256 of bounds file |
|---:|---:|---:|---:|---|
| 0 | 151445391690 | 6113 | 16725585012 | 8388ede425b8f915015ea6f093596fcc2581c156882bf7da961f4a5669ae376c |
| 1 | 151445391802 | 6117 | 16724583705 | c030638fb1063531cc047f50d173d30bc4bb42fe07278c00b6f77c6c81d67175 |
| 2 | 151445391305 | 6120 | 16724579484 | 998d960ccb60a6a6ae597fa1d44681a9084743feb8ca8c2b09696d904250953e |
| 3 | 151445391675 | 6120 | 16725196243 | a626519e5964185d576df054a98bf4acef9965d58bf7b3a5d67cbd791ac209c7 |

The [coverage test](https://github.com/Rogerhu12/math-research-public/blob/f11cdfb62e60e9c6a40f60b6c04b4b78fa4208c3/topics/visible-flex-new-mechanism/scripts/r940_verify_frozen_material_ceilings_after_each_accumulated_physical_update.py) checks all four files and the repaired list, verifies their indices and their union, and verifies that all 10 zero ceilings are among the 436 replacements. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/f11cdfb62e60e9c6a40f60b6c04b4b78fa4208c3/.github/workflows/angular-projection-at-seventeen-spheres.yml) verifies all six archive and file digests, including the physical terms. Run 49232489685 gives a merged 24480-cell digest 1a721ac7b0703a6eda095b0d3596afec4fd216c6943cfbde1a473f9ea007f7f7. The counts by ceiling in ppm are 14608 at 90, 8059 at 94, 1216 at 96, 348 at 98, 6 at 99, 243 at 100. Thus every material cell is certified throughout all 43 links.


Use [the interval test of accumulated position changes](https://github.com/Rogerhu12/math-research-public/blob/34e898ec1cb8cbaffd25ecb392da2487b36a0671/topics/visible-flex-new-mechanism/scripts/r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links.py), run 49229518770 job 151449892809. Its list updated-cells.json has SHA-256 199362d84518c4947c782eea699fd0ec28780520f36e35f718a6e124a15bcad7. It constructs the exact union of the rectangular supports from the term definitions, recomputes all 43 links in each such cell, and checks that each changed cell occurs exactly once. The 436 new ceilings are 399 at 96, 10 at 98, 6 at 99 and 21 at 100 ppm. No failures occurred.

### Derivatives and Gram

The test works directly with the positions at the vertices. It retains the two earlier one-vertex repairs by reading the first three position entries of the original field update. For each new term it evaluates the radial polynomial at $(2i+1)/12$, $0\le i\le5$, within the radial span, using an enclosing inverse of the degree-five Bernstein evaluation matrix to recover all six coefficients. Every radial break is a mesh node. The angular polynomial is obtained by the cubic recurrence in $x=2(480\phi/\pi-j)-1$ on $[-1,1]$. The positions before physical scaling receive the new physical terms divided by the original common scale. Angular differentiation and radial Bernstein differences give the true derivatives. For the nonpolynomial original terms the last angular coefficient encloses the corresponding scaled derivative throughout the panel, valid also for the Taylor formula of each derivative through order two. The original polar treatment is needed only outside the new supports.

In the coordinates scaled by the constants $L,C$ of the original verifier, let $W$ be the true middle Gram matrix, $E_i$ the difference from $W$ at vertex $i$, and $A_i$ that vertex's spatial differential. The three time controls are
$$
 E_i,\quad \tfrac12\left(E_i+E_{i+1}-(A_{i+1}-A_i)^T(A_{i+1}-A_i)\right),\quad E_{i+1}.
$$
All products are formed before evaluating angular intervals. The same common scale cancels in the comparison. Elevate each radial coefficient array to degree ten. Use exactly the original subdivided Bernstein positivity check of $W$ and $\epsilon W\pm E$ with $\epsilon$ the tested ceiling times $10^{-6}$. Its only comparison correction is zero. Strictly positive controls after subdivision suffice everywhere by convexity. For the 436 cells the deepest Gram splits in angle, radius, time were 5, 5, 6 respectively.

### Focal test and global geometry

For the 5376 cell-link pairs touching a time support over one of these cells, use the actual physical scale on the five derivative vectors $U,V,P,Q,D$ in the two constant rescaled material coordinates, in order $1,2,11,12,22$. Each is at most quintic in radius and affine in time. Enclose all components by hulls of the degree-five elevated radial controls at the two time endpoints, with angular interval evaluation. Write
$$
 n=U\times V,\quad
 G=\begin{pmatrix}U\cdot U&U\cdot V\\U\cdot V&V\cdot V\end{pmatrix},\quad
 H=\begin{pmatrix}n\cdot P&n\cdot Q\\n\cdot Q&n\cdot D\end{pmatrix}.
$$
The tests
$$
 n\cdot n>0,\qquad \sqrt{n\cdot n}\,G\pm .2986652\,H>0
$$
give both absolute curvature bounds. The interval kernel first tries radial and time subdivision and, on failure, bisects the angle and starts afresh. Only successful leaves count. It accepted 1002996 boxes, at maximum depths 8, 11, 8 in angle, radius, time. The control and derivative formation uses Arb at 184 bits. Both endpoints of every exported binary64 interval are checked against the actual Arb enclosure. The additional C++ kernel uses the same interval operations as the pinned Gram test, compiled without fast math or contraction. The padding $2^{-49}\max(|l|,|h|)+2^{-1000}$ dominates roundoff in the computed endpoint operations including subnormal rounding, with finite bounds asserted. The choice of subdivision from approximate widths affects only where the tests are tried.

Elsewhere the old reach bound $.298773$ supplies the curvature bound. Each basis factor is at most 1 in absolute value except that the odd factor is bounded by 4. Summing the resulting absolute term bounds gives less than $.000000997$. The [one-sided displacement and focal theorem](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) now gives the stated embedding, reach, diameter and simultaneous displacement conclusions.

## Strict physical improvement

Finally [run 49230220764](https://github.com/Rogerhu12/math-research-public/actions/runs/49230220764), job 151452156335, uses [the point verifier](https://github.com/Rogerhu12/math-research-public/blob/87a7f4f8316320e795543cbaf8f4e8083c749dfc/topics/visible-flex-new-mechanism/scripts/r940_two_enclosed_point_values_before_and_after_the_first_compact_pulses.py) on radial span 76 of length $.0238$ beginning at $.2665$. The radial fraction, angular cell units and absolute link time give the following enclosures in ppm.

| Motion | Radial fraction | $480\phi/\pi$ | $t$ | Strict interval |
|---|---:|---:|---:|---:|
| Original | $4/5$ | $86.5$ | $37+47/64$ | $(102.474,102.475)$ |
| New | $7/9$ | $87.375$ | $40+63/64$ | $(99.623,99.624)$ |

At each lower endpoint the determinant of the Gram difference plus that tolerance times $W$ is negative. At each upper endpoint both sign tests are positive definite. The pointwise lower bounds and whole-motion upper bounds yield the two stated strict intervals.
