# A marked-period obstruction on the actual initial parallel interval

The released-area movie keeps its original quintic torus fixed during $0\le t\le1/16$, while the outward parallel decreases from $d_0=57/5000$ to $d_1=3/5000$. The subsequent positive scale preserves Dirichlet energy in dimension two. At $t=0$ the affine matrix is the identity. At the second time allow **every** $L=\exp P$ with $P$ symmetric trace-free and $\lVert P\rVert_F\le31/20000$. Allow arbitrary material registrations on both images.

For each parallel compute the two trial energy generators directly on the original exact dyadic surface. If $x=X_u$, $y=X_v$, $n=(x\times y)/|x\times y|$ is its inward parameter normal. The two new tangents are $x-d n_u,y-d n_v$. The code differentiates this formula, including the normalizing denominator, on every bivariate quintic cell and each subdivided child. The tensor Gauss rule uses outward-enclosed eighth derivatives. For each trial matrix $M$, the true Dirichlet form obeys $M/\det M\preceq H\preceq M$ because harmonic representatives minimize energy and $\det H=1$.

| Parallel | $M_{11}$ | $M_{12}$ | $M_{22}$ | Accepted leaves |
|---|---:|---:|---:|---:|
| $57/5000$ | [0.30331449,0.30331556] | [−0.30374917,−0.30374746] | [3.60107885,3.60109010] | 10714 |
| $3/5000$ | [0.29147262,0.29147311] | [−0.29189352,−0.29189274] | [3.72316236,3.72316788] | 7606 |

The integer change-of-basis enumeration includes both determinant signs. The resulting multiplicative separation of the true cohomology energies is at least $1.04062307626$. On the later surface any allowed affine has singular-value ratio at most $\exp(\sqrt2\,31/20000)<1.002194436$, since the difference of two eigenvalues of a trace-free symmetric $P$ is at most $\sqrt2\lVert P\rVert_F$. Its restriction to every tangent plane has condition number at most the same bound. Thus it can reduce the Dirichlet separation by at most that factor. For a shared metric with relative error $\varepsilon$, the relative energy factor between two phases is at most $(1+\varepsilon)/(1-\varepsilon)$. The two actual times therefore force

$$
\varepsilon>0.01881158780 .
$$

This excludes machine refinement on the six-step thick release family, its four or six marked shears, all 70 later affine changes in the same ball, and any alternative registrations. Their full-time thickness and terminal motion estimates remain valid. A conformal world change regular on each surface likewise preserves its energy matrix. The later six-control period shooting keeps $d=57/5000$ across the stationary interval; this two-surface obstruction does not apply to that different family.

Native 48308112518, job 148317754872, artifact 16287711260 (2363 bytes), SHA-256 `859777e9c0ebfc2febd2f616faf5785e5a091e8836c95e3c3ee4837d7b261994`. Source `scripts/r940_certify_the_complete_initial_parallel_interval_hodge_obstruction_even_after_all_markings_and_every_small_affine_world_change.py`, blob `9c3fade69f1995261cbaf71b0f060aaac5c650a3`. Each integer marking has its stored direction and lower factor in the artifact.
