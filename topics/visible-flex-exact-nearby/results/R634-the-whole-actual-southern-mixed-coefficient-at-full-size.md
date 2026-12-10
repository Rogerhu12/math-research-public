# A strict integral margin for the full southern mixed curvature

The [original whole-shear theorem](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md) already receives all odd southern mixed rows. Here we establish the numerical gap for the separate scalar potential barriers, using the actual meridian and full-sized trace.

On the original locked R607 metric take a sufficiently close positive cut on the southern wing of the actual spatially closed annulus. There exists a complete regular dihedral positive isometric immersion of the material pole-to-cut disk with the entire incoming mixed second-form entry on its physical boundary. It is unique up to spatial Euclidean registration with the chosen normal convention. Matching the other incoming shape entry at the same cut is still required.

The [scalar Dirichlet comparison](R634-a-scalar-dirichlet-potential-and-rim-barriers-for-the-actual-mixed-data.md) gives this conclusion if
$T_{*,b}>\operatorname{osc} f$, where $f'=w_b^2B$ is the actual incoming mixed primitive and
$$
 T_{*,b}=\int_0^{\ell_b}w\,d(\arccos w') .
$$
The positive slope $w'>0$ holds all the way to the southern cut by $K>0$ and the positive terminal slope. The primitive oscillation is below $.606$ at the true root and remains below $.606$ on sufficiently close positive cuts by its strict margin. Indeed reflection repeats the half-sector range, where its oscillation is at most $(\pi/3)1.004(.57610)<.605704$.

Here is a lower bound for the rotational integral using only material latitudes well before the first join. Write $b=w_b,\ p(w)=w'(\ell(w)),\ q=\sqrt{1-p^2}$. Integration by parts in the increasing radius gives
$$
 T_{*,b}=-b\arcsin p(b)+\int_0^b\arccos q(w)\,dw .
$$
The [sphere and bridge definition](R487-an-exact-smooth-threefold-metric-with-exactly-two-simple-turning-circles.md) gives on the southern side of the join at old radius 1 the reference slope $\sqrt{1-(.998 w_{\rm ref})^2}$. It follows by differentiating the displayed $\operatorname{sech}$ radius there. For a deliberately wide allowance one may use log-radius change $<.000006$ and slope change $<.000063$, adding the $<3.1\,10^{-12},6.03\,10^{-10}$ locked changes to the [R494 geometry comparison](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md). The physical control bounds on $\gamma,\gamma'$ are given in the [locked metric calculation](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md); the compact shell pulse is above $w=1.5814$, and the southern cap of the base rotation control is fixed. Only the radius range $[.02,.65]$, entirely between the southern $e^{-4}$ cutoff and the join, is used in this comparison. There $w_{\rm ref}\le e^{.000006}w$ and $.998e^{.000006}<1$, so
$$
 q(w)^2\le (.998w_{\rm ref})^2+2(.000063)
              <w^2+.000126,\qquad q(w)<w+.012 .
$$
Use $b<1.004,\ 0<p(b)<.065$ from the [actual rim estimate](R634-one-gauss-sheet-between-the-two-actual-folds.md). Integrating just on $[.02,.30],[.30,.50],[.50,.65]$ gives
$$
 T_{*,b}\ge .28\arccos(.312)+.20\arccos(.512)+.15\arccos(.662)
                  -1.004\arcsin(.065)>.618>.606 .
$$
For example $\arccos(.312)>1.253,\ \arccos(.512)>1.033,\ \arccos(.662)>.846,\ \arcsin(.065)<.06505$ by their cosine or sine Taylor series (alternating bounds through degree eight suffice). All true inequalities have strict slack for the nearby positive cut. The scalar comparison now bounds the rim radial slope both below and above along the complete homotopy from zero mixed input to the physical data. Positive-disk continuation and the regular pole in the cited proof complete the assertion.
