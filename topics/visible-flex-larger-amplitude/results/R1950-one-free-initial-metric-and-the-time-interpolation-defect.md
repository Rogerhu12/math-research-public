# R1950. Joint initial metric and time interpolation in the closed Cartesian space

**Numerical evidence of failure, with exact interpolation identities.** The field on each entire sphere uses the two-jet space of [R1942](R1942-cartesian-displacements-through-the-whole-disk-and-the-actual-shoulder.md). Release both endpoint positions and the intervening positions. Only the material charts and the linear gluing conditions are kept. A single time interpolation defines a film, with its own initial metric as reference. This changes the metric from the balanced problem. The endpoint and reach proofs for that problem cannot be used for this new object.

For equally spaced times $t_i=i/(n-1)$ let $c_i$ denote the corrections, $\ell_i$ the Lagrange polynomials and $U$ the R1942 linear position basis. With initial numerical seeds $P_0,P_1$ define
$$
     X(t)=(1-t)P_0+tP_1+U\sum_i \ell_i(t)c_i .
$$
The linear constraints apply to the whole sum and give the spatial seam conditions for every time, including the inverted waist seam and the pole regularity. At each material point, each component of the induced Gram minus its initial value is a polynomial of degree at most $2(n-1)$. In fact with $A_i$ the spatial derivative matrices at the nodes,
$$
  (dX)^T dX=\sum_i \ell_i A_i^TA_i
     -\sum_{i<j}\ell_i\ell_j(A_i-A_j)^T(A_i-A_j).
$$
This follows by expansion and $\sum_i\ell_i=1$. In particular the second sum must also be controlled. A data fit involving only $n$ instantaneous Grams cannot estimate that sum merely by interpolating the values of the errors at those nodes.

## Joint fit and independent measurements

Use run 48769030121, WORD=0, PART=waist, SECTION 0–3. Generate the program with `python scripts/r1950/source.py > coupled.py` using [the edit](../scripts/r1950/source.py), the R1942 source and the same dependencies. Use the half-time field of R1942 section 0 after all 48 updates, in the original space for section 3, and in sections 0–2 project its correction onto the indicated space by fitting its six jets on a $49+28$ by 64 grid with weights $(.5,1,1,.006,.006,.006)$. Seed the correction at every node by multiplying it by $4t_i(1-t_i)$.

For optimization measure the Gram differences to the actual unknown first state in the fixed diagonal units of the R1942 metric, with the mixed scale the geometric mean. Use $e\sqrt{1+(e/.00085)^2}$ per difference. In the normal equations the first-state columns therefore occur with a minus sign in all noninitial blocks. Add soft upper penalties on both signed extremes of curvature at 2.925, the initial position norm at 1.654, the absolute componentwise deviation from the old reference at .21, and a lower penalty on $(W(X-.333N))\cdot N$ at .02 with $W=\operatorname{diag}(1,1,.12)$. Use residual $.64(m-(1-t)1.3335-t\cdot .6665)$ for the half-distance of the actual waist marks $0,\pi$. The extra fit terms constrain the geometry only at the fitted times. The last directional check at step $10^{-8}$ on the objective gradient and normal matrix had scaled discrepancies below $7.4\cdot10^{-8}$ for all sections.

| Section | $D,M,k$ | Two radial counts and half-angle count | $n$ | Accepted | Sampled $2\max\Vert X(0)\Vert$ |
|---|---|---|---|---|---|
| 0 | 14,11,5 | 31,17,39 | 3 | 58 | 3.23069 |
| 1 | 18,15,6 | 39,21,49 | 3 | 52 | 3.30324 |
| 2 | 14,11,5 | 31,17,39 | 5 | 72 | 3.30556 |
| 3 | 22,18,7 | 47,24,61 | 3 | 50 | 3.29572 |

All updates were accepted. Validate with 103 shoulder radii, 56 disk radii, 236 angles around the full circle and $4n-3$ equally spaced times. Here the normalization uses the diagonal entries of the **new initial Gram**, not the optimizer units. The table gives sampled maxima, with one explicit offending time between nodes in each section. The last column uses the full temporal test set.

| Section | Largest node error | Last node error | Between time | Angular error there | Max absolute curvature |
|---|---|---|---|---|---|
| 0 | .00054513 | .00029620 | .75 | .0900130 | 2.93613 |
| 1 | .00038525 | .00022800 | .75 | .1085655 | 2.95763 |
| 2 | .00075525 | .00067661 | .9375 | .0174388 | 2.96042 |
| 3 | .00025146 | .00012540 | .75 | .1196005 | 3.13818 |

The half-distances at the two ends are within $.000002$ of the two targets. These are sample diagnostics. In particular section 3 has the lowest node errors but the largest indicated off-node error, even with quite accurate seam matching. Section 2 has a smaller intervening error and a substantially different terminal geometry. Its full time polynomial supplies an initial condition for fitting the Gram at twice the degree of the position, with no need to repeat its accepted updates. None of the four films has been shown to satisfy the metric, embedding or reach requirements.

Uncommitted output archives by section with SHA256

- 16514800542  06e9a6adb472e3ee95d489ac1b1316e4e92828221022677ebfd50ca629faabfa
- 16516030487  74a072686656cefe3a0293e17fb267d14daa5329ed7846e41d2957ef3a2a7959
- 16516035349  5ef1c60f44d3e478e7f952c6c9ef47d75b07a1a78c9867fa15a2a9ead177bec0
- 16514156883  99429521888aff0aced735c60b2759b928cc7958c7e992394f0eb5633836a7f5
