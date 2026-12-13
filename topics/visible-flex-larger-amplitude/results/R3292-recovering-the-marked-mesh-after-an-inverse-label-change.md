# R3292. Recovering the marked mesh after an inverse label change

Let $w$ be a prescribed initial material point of the sphere $X$ and let $p$ be the unknown point at which the R3288 normal graph will be evaluated. All quantities in this note use ordinary length units. For the exact projected change of labels the equation to solve is
$$
 \pi_X(X(p)+V(p))=X(w).
$$
Consequently the mesh of the moving graph at **fixed material labels** requires an inverse calculation, even when the auxiliary field used for that calculation has no effect on the set occupied by the moving surface.

## Residual test

Write $D=X(p)+V(p)-X(w)$ and $r=|\Pi_w D|$ for the magnitude of its component in the tangent plane at $X(w)$. Suppose $|D|\le10^{-6}$. Then the exact label at $p$ is within intrinsic distance
$$
 \frac{r}{1-3.025\cdot10^{-6}}
$$
of $w$. Indeed the straight segment from $X(w)+(I-\Pi_w)D$ to $X(w)+D$ stays in this tube. Its first endpoint projects to $X(w)$ by the initial reach. Project the entire segment and bound its length by the projection differential as in R3288. In particular the local equation $r=0$ is sufficient.

One can compare the raw position $P(p)+h(p)n(p)$ with the regular motion at $w$. Take the R3288 smooth label approximation within $\eta$ intrinsically of the projected label and its centered distance parametrization within $\eta$ in position of the exact rays, both uniformly. The smooth motion has length stretch below $1.001$. In fact its ray numerator has speed below
$$
 \sqrt{1+2.035\cdot10^{-9}}\,(1+3.025\cdot10^{-7}+2.001\cdot10^{-5})
$$
by R3116 and R3228, up to an arbitrarily small approximation error. The label denominator has speed at least $\sqrt{(1-10^{-4})^2-4.7\cdot10^{-13}}$ by R3220. At the approximated label corresponding to $p$ the R3228 ball average changes the position by at most $2.1\cdot10^{-16}$ from the raw graph before the centered approximation. The uniform positional discrepancy at $w$ is thus bounded by
$$
 2.1\cdot10^{-16}+\eta+1.001\left(\eta+\frac{r}{1-3.025\cdot10^{-6}}\right).
$$
These statements apply to exact evaluations. A floating-point mesh with small measured residuals still has its own evaluation errors. No small Gram bound follows from small pointwise discrepancies alone.

## Generator

Use the R3264 selection and the R3288 last six fields in their common level-two R3140 basis with the R3212 polar supplements. For a nonpolar vertex let $A$ have the two rows $X_s(w),X_q(w)$. Start the unknown coordinates at $w$. In each of four updates subtract $(AA^T)^{-1}AD$ from the current coordinate pair. Clip to the closed quadrant, fixing seam coordinates on their symmetry lines. Re-evaluate the raw graph at the resulting point. Record $|D|$ and the norm of $A^T(AA^T)^{-1}AD$ after the last update. At a pole the tangent correction vanishes by reflection, the normal is vertical and the height is the constant term of the scalar polar supplement.

Choose $n=96$ and $m=160$. Use the signed meridian labels $jE/n$ with $-n<j<n$ and longitudes $2\pi i/m$ for $0\le i<m$, followed by the identification of each polar circle to its single vertex. Compute the first quadrant of one half including its waist and complete by reflection of the three Cartesian coordinates. At an axis set the corresponding Cartesian component to zero. Each file starts at the negative pole, continues through complete rings with increasing signed meridian and then increasing longitude within each ring, and ends at the positive pole. Each rectangle uses the diagonal from $(j,i)$ to $(j+1,i+1)$ with cyclic longitude. Omit the collapsed triangles at the two poles.

The checks on the combinatorics require each directed edge once, each unoriented edge twice and Euler characteristic two. The orientation chosen for positive volume in the first position is retained for every later position. Each file requires positive signed volume and nonzero areas. The binary PLY vertex coordinates are doubles. The mesh represents samples of the motion, and its planar triangles do not have the certified reach of the smooth sphere.

## A lower comparison in the actual marked metric

The residual calculation above is for drawing the mesh. For testing the actual terminal metric at isolated contacts it is preferable to stay in the preimage coordinates. Take $U=X+V$ and $Z=P+hn$ before label projection and ray averaging. Let $p$ be the operator norm in ppb of the difference of their squared forms relative to $U^*e$. At this point the corrected motion has relative error at least
$$
 \max\left(0,\frac{p(1-10^{-4})^2-.00056}{1.00021}\right)
$$
in ppb at its corresponding material label. To see this, take the direction attaining $p$ and normalize that direction instead in $g_*$. Its $U$ squared speed is at least $(1-10^{-4})^2$. The R3220 label and R3228 ray errors together cost at most $(4.7+.9)10^{-13}$ in squared speed. The final reference denominator is at most $(1+10^{-4})^2+4.7\cdot10^{-13}<1.00021$. The calculation includes the spatial $C^2$ approximations within the reserves of those tests.

At the R3288 shoulder contacts evaluate both derivatives and all three second derivatives of $X$ and $P$ using 320-bit balls, differentiating the radial basis recurrence a second time. For either map put $c=Y_s\times Y_q$ and $n=c/|c|$. Use $n_i=(c_i-(n\cdot c_i)n)/|c|$. Evaluate the spline values and first derivatives of $h,W$ with the exact compressed controls of R3212. There is no polar supplement on these contacts. Differentiate $V=W-(W\cdot n_X)n_X$ including both normal terms, and differentiate $Z$ using the moving normal. Solve the relative two-by-two eigenvalue problem directly with these two first forms and apply the lower comparison. This test is independent of the floating-point mesh.

## A true change in both directions and six reconstructed frames

The [generator](https://github.com/Rogerhu12/math-research-public/commit/78d5f4373ec8917e954ec007df3e8e595967f55b) in [job 151124292386](https://github.com/Rogerhu12/math-research-public/actions/runs/49128026592/job/151124292386) gives the following strict comparisons for the R3288 terminal position. The old column gives the original $P$ error, the raw column encloses the $Z$ versus $U$ price, and the last column gives a lower bound after averaging, projection and regularization, all in ppb.

$(s,q)$ | Old | Raw | Regularized, lower
---|---:|---:|---:
$(.023134275446070218,.8884035735707169)$ | $.62900184$–$.62900185$ | $.60372630$–$.60372631$ | $.60291895$
$(.023134275446070218,.8899652022075586)$ | $.62919322$–$.62919323$ | $.60441007$–$.60441008$ | $.60360244$
$(.023188143078557245,.2630912411596668)$ | $.30284149$–$.30284150$ | $.29637159$–$.29637160$ | $.29569023$
$(1.7578591820328242,.7337013809772567)$ | $.19997430$–$.19997431$ | $.20225826$–$.20225827$ | $.20161547$

The same comparison in the other direction gives a regularized upper bound
$$
               \frac{p(1+10^{-4})^2+.00056}{.99979}.
$$
Thus the second row goes below $.6053$ even after all regularizations. The fourth row increases strictly. The comparison relates a preimage point to its corresponding label on the corrected motion. Although errors at individual contacts move in both directions, the second row proves that this corrected terminal map still forces a whole-time error **above $.60360244$ ppb**. This excludes the target for that particular choice regardless of further changes at interior times.

The six matching meshes contain 30,562 vertices and 61,120 faces each and have 1,528,228 bytes each. For all six generated files the final measured tangential residual is below $8.1\cdot10^{-16}$ and the smallest measured triangle area exceeds $5.70\cdot10^{-6}$. The largest observed change from $P$ in the terminal frame is below $4.58\cdot10^{-9}$. These are numerical checks of the generator.

To reproduce use the workflow's inputs and the default list of knots $0,19,174,386,390,392$. In the restored data directory `python mesh.py --knots 0 392` emits just the endpoints. The parameters `--rings 96 --longitudes 160` may be changed, keeping the second count divisible by four. The computation uses the R3264 choice before the final six intervals and the R3288 choice thereafter.

[Artifact 16681598810](https://github.com/Rogerhu12/math-research-public/actions/runs/49128026592/artifacts/16681598810) contains the following files and SHA-256 values.

* `marked-393-000.ply` — `2468b7380166842a9a6017330101529e2c7014dd58d767a5c11d1e891e145f27`
* `marked-393-392.ply` — `75791dfda8dbc938d695ff29d2540e62997b34a1015a31ae6c9e6df9fb553d1b`
* `marked-393-list.json` with hashes of all six meshes — `9c98ba10fcb82fc06bb848309fb4e6ca8f478b05a79cedad9de4e9a1f71bf5a5`
* `marked-393-true-graph.json` — `26bd64ea9d562efb05f23711a100d61604b43d7681bc8c32566b99079e43aec5`
