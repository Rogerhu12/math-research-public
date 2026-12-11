# R2106. Correct the motion between the prescribed time sections

**Exact interpolation identity and numerical evidence.** On the third motion the all-time grid peak drops from about 10.07 to 1.059 ppm. The entire initial surface, both end surfaces and every other original time-node surface are prescribed. The material map between those times changes. This is still above one ppm for the initial metric.

## The complete kernel with a fixed denominator

Let $d$ be the degree-ten denominator of [R2090](R2090-joint-initial-form-elimination-and-the-signed-time-defect.md), with positive Bernstein coefficients. Put $t=(1-\cos\theta)/2$. For the original numerator degree $n$, the original time nodes have $\theta=i\pi/n$. Add to the position
$$
 \frac{\sin(n\theta)}{d(t)}\sum_{j=1}^{k}\sin(j\theta) Z_j
$$
where each $Z_j$ is a spatial position in the same two-jet kernel. Indeed
$$
 \sin(n\theta)\sin(j\theta)=
 \tfrac12\left(T_{n-j}(1-2t)-T_{n+j}(1-2t)\right).
$$
Each numerator vanishes on the whole original grid. The displayed $k$ polynomials have distinct highest degrees $n+1,\ldots,n+k$. They are independent and span the full null space of those evaluations in degree at most $n+k$, since evaluation is onto already in degree $n$. This preserves both marked chords, the reference and the entire material two-jet at every original node. In particular errors there are a lower bound for this correction scheme. At the other times it is the actual position that is corrected, so compatibility of its differential persists.

## Computation

Use [the producer](../scripts/r2106/source.py) at d96f611b3359a9e47a5a97f225afd89f87bba187 in run 48816566672, three BLAS threads, WORD 0, PART waist. The first three sections use the three respective terminal states from R2090. Section 3 takes [R2094](R2094-gaussian-curvature-in-the-shared-initial-form-solve.md) section 0. Fix each original initial form with its own orthonormal frame as in R2054. Use the weighted Frobenius residual there, with curvature penalty starting at 3.017. The Jacobian for $Z_j$ is the spatial Jacobian times the displayed scalar at that time. Assemble all pairwise products before solving. Train on the $2(n+k)+1$ cosine times, omitting endpoints and rows whose basis norm is below $10^{-9}$. Maximal scaled directional discrepancies at step $10^{-10}$ were below $4.15\cdot10^{-8}$.

| Section | $D,M,K$ | Shoulder, disk, quarter | $n,k$ | $\eta$ ppm | Accepted |
|---|---|---|---|---|---|
| 0 | 23,21,11 | 51,34,36 | 14,8 | 3.2 | 11 |
| 1 | 24,21,13 | 54,37,37 | 21,6 | 1.25 | 10 |
| 2 | 28,25,14 | 61,41,42 | 15,6 | .8 | 11 |
| 3 | 25,21,12 | 56,36,37 | 16,7 | 1.25 | 12 |

Every budget finished. Re-expansion at degree $n+k$ reproduces every original control vector at the old nodes to within $1.12\cdot10^{-16}$ in maximum norm. Check the actual analytic positions on 129 shoulder and 65 disk radii over 288 full angles with $32(n+k)+1$ cosine times and $6(n+k)+1$ equally spaced times. The latter grid supplies geometry diagnostics. The validation grid differs from R2090, so even the numerical peaks of a fixed section can differ between the two tables.

In section 2 the largest measured operator error occurs at the final disk at relative radius .997592 and angle 1.287180. The individual radial, mixed and angular peaks are 1.03371, .66821 and 1.03772 ppm. The angular one occurs near time .50935, away from the endpoint. The weighted support minimum in this check exceeds .1315. These tests neither bound the true reach nor exclude another reference metric. The fixed initial metric is suitable for testing time modes which can move the final surface while fixing the entire marked trajectory.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 4.29500 | 4.29500 | 3.3056576 | 1.37513238, 0.71013242 | 3.001886 |
| 1 | 3.36842 | 3.36091 | 3.3054017 | 1.37513237, 0.71013244 | 2.998971 |
| 2 | 1.05892 | 1.05892 | 3.3050361 | 1.37513239, 0.71013241 | 3.015227 |
| 3 | 3.56059 | 3.56106 | 3.3052824 | 1.37513238, 0.71013242 | 2.993705 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16539391789  11  95a552b58a2ef4695873d00d318a4754ba74960614dc6746d8b2adbe9da07fb1
- 16538713493  10  745f15c63a5cfcdd235a34390fe265c19d0f6b380067f6d35eee32fb1894efca
- 16539471788  11  3b557c5ad81404635f5dda00b078f72cef66bd8ea7a102839497063e0d167053
- 16539797182  12  43de5fcef86c57273a450a2e1552c6d306c68e541ed3e7df70616ebc5ed22762
