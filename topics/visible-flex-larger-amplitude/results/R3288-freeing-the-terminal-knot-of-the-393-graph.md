# R3288. Freeing the last position of the marked 393-clock graph

## An endpoint allowance for the actual motion

Take $P=Q_6F+C$ of R3116 and the graph and label construction of R3228. Keep the initial fields zero and retain the R3228 assumptions on $h,V$ at every time, including the two endpoints. **Drop the requirement that the final fields vanish.** The resulting motion $Y$ still has its original material metric at time zero, reach $>.330655>D_0/10$ at every time and the same price transfer
$$
 E(Y)<(p_*+.00067)/.99979
$$
in ppb for a verified global upper bound $p_*$ on the signed degree-nineteen expression. Its final position satisfies
$$
 \|Y_1-P_1\|_\infty<2.1\cdot10^{-7},\qquad
 \delta_{\rm mat}(Y)>.6636541>.2D_0,\qquad
 \delta_{\rm E}(Y)>.0653541.
$$
Here the subscript on a position denotes physical time. In particular a terminal correction need not be removed by fading the fields back to zero in a short final interval.

To prove this, observe that the derivative, support and ray estimates in R3208 and R3228 apply separately at each time. In the layer check replace $I_{392}$ by $[t_{391},t_{392}]$. Thus all the convex combinations still use fields tested in the layer under consideration. The centered distance and label approximations used there can be made arbitrarily close in spatial $C^1$, uniformly on the closed time interval and exact where the corresponding field is identically zero. This fixes time zero and gives the stated regularity and price transfer.

In detail, let $X$ denote the initial map and write $\Psi$ for the spatially $C^2$ approximation of the label map $\pi_X(X+V)$ in initial-surface coordinates. Along $u\mapsto\pi_X(X+uV)$ the projected length is bounded above by
$$
 \frac{10^{-7}}{1-3.025\cdot10^{-7}}.
$$
This follows from the projection derivative on the initial tube, since $|V|\le10^{-7}$. Choose the approximation within $10^{-10}$ in intrinsic distance as well as within its differential allowance. Both $\Psi$ and $\Psi^{-1}$ move every point by less than $1.002\cdot10^{-7}$ intrinsically, by evaluating the forward estimate at the inverse image. R3116 gives length stretch below $1.00001$ for $P$ relative to the initial metric. The graph on the exact rays moves by at most $10^{-7}$ and we can take the centered approximation within $10^{-10}$ in position. Summing the two effects proves the uniform position bound in the **original** labels. The terminal witnesses of R3116 lose at most this amount by the triangle inequality for each rigid alignment, including the Hausdorff comparison when labels are omitted. Use $D_0<3.30655$ as in R2194.

## A terminal test with one common factor

Use the R3264 selected motion up to and including knot 386. All its fields from 386 onwards are zero. Seek fresh vectors at knots 387 through 392 by starting the three R3260 graph iterations at zero and using the combined geometry test of R3264 for each accepted word. Endpoints of a physical time interval now receive the linear weights $1-u,u$ through the final interval. At the terminal knot the field has just the left interval in its support.

On both R3264 evaluation grids locate the largest uncorrected knot price and the largest with meridian coordinate at most $3.15$. For training a given knot add the two sets of coordinates from this knot and its predecessor when available. Thus the validation grids and the training grids share some contact coordinates. The training tensor is the R3260 partition grid with two interior phases and shift $.537$.

Test factors $0,1/4,1/2,3/4,7/8,1$ common to all six new vectors. On each evaluation grid use the largest degree-nineteen control price over the six physical intervals, the largest direct graph price at the five R3204 samples per interval and the direct price at the final knot itself. Disallow any increase compared to zero in any of these six numbers. Among the remaining choices minimize first the larger terminal price, then the larger control price, then the factor. Retain the R3264 prices on its active intervals and its common exterior upper comparison for the unchanged exterior. This gives a comparison over the whole clock without counting a free endpoint as a new isolated motion.

For an independent **lower** bound on the uncorrected terminal price, use the R2300 exact shoulder evaluation at $t=1$. Add the old shoulder maxima and the new terminal contact coordinates if they are on the tested shoulder strip to the fixed contacts $(.023188143078557245,.2630912411596668)$ and $(1.7578591820328242,.7337013809772567)$. Evaluate the original and final squared forms at each exact binary coordinate at 320 bits. Since both times are knots, no enclosure of interpolation in physical time is needed for this lower bound. The tests of the corrected Gram prices remain finite spatial comparisons.

## Old endpoint obstruction and updated positions

The [run](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178998/job/151115193162) at [237c702a](https://github.com/Rogerhu12/math-research-public/commit/237c702aa6ba245ec71e105aea0e882f1669fce9) gives a strict obstruction on the original terminal map. At the exact binary inputs
$$
 (s,q)=(.023134275446070218,.8899652022075586)
$$
the generalized error is between $.62919322006269$ and $.62919322006270$ ppb. In particular **any** method preserving both the initial metric and this old terminal map in its original labels has whole-time price above $.62919322006$ ppb. This includes time refinement alone as well as arbitrary interior changes preserving that endpoint. The obstruction says nothing against changing the endpoint or its labels.

The new proposal takes full strength. The largest direct prices at the terminal knot are given below, rounded up in ppb. For each listed step, the corresponding degree-nineteen and five-sample maxima on the whole of the final six intervals are bounded above by the same respective entries.

Step | Shifted | Partition
---:|---:|---:
0 | .673260 | .733511
.25 | .664851 | .724008
.5 | .656465 | .714843
.75 | .648104 | .705837
.875 | .643932 | .701351
1 | .639767 | .696877

The largest original direct samples occur on the disk near $s=7.11$ and $7.12$. The shoulder lower bound above therefore need not coincide with either observed maximum. The initial Newton proposal at 392 takes the training maximum from $.734187$ down to less than $.505474$ before checking the geometry. The retained update gives $.697384$ rounded up after the geometric test, limited by shoulder root 5 and longitude span 5 of the curvature check. The next two proposals lower the unconstrained training price but fail to produce a further admissible improvement. The highest prices elsewhere on the clock still give the two R3264 comparisons. The entire terminal change also combines with R3296 since their changes to the uncorrected motion have disjoint time supports. This last combination uses the earlier fields of R3296 in place of the earlier fields of R3264.

Artifact 16681860358 contains the new vectors, replay and contact certificate.

* `terminal-393-fit.npz` — `8243a80980ae545c9b5c4b5a74b56fad33c6c38a6a84521949495429f458a243`
* `terminal-393-replay.json` — `050ce92eb30f3c6cb9a76749c7f32e4a44b1a2b33983d438477b142c3c374b34`
* `terminal-393-witness.json` — `37141ab5bed349f2ec34e591bbc762c2843c98a7712452bf2328d1803478982f`
