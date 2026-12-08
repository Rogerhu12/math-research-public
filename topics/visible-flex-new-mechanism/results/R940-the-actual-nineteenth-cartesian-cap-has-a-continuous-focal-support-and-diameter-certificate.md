# The actual nineteenth Cartesian cap has a continuous focal, support and diameter certificate

**Proved for the specified compact Cartesian cores.** Both reflected caps of the actual nineteenth returned surface satisfy the following inequalities at every point with $|q|\le c$, where $c$ is the exact binary input whose hexadecimal representation is 0x1.ccccccccccccdp-1 (the stored value nearest 0.9):
$$
G+r\,II\succ0,\qquad G-r\,II\succ0,\qquad
N\cdot A(F-rN)>0,\qquad |F|<D/2.
$$
Here $D=9.52904083207455$ and $r=0.953904083207455$ denote their exact saved binary values,
$$
 A=2^{-20}\operatorname{diag}(30545,148552,2966631).
$$
The physical field, radius, diameter and this auxiliary matrix were not changed by the proof. The statement does not yet cover the outer annulus or waist, and does not yet assert a reach bound for the entire closed surface.

## Exact field and scope

Use the actual accepted joint19 returned by run48055523408, trigger99fd2069aafdcf69a931cab3b5fdd13d8fa03279, scientific source83feb4f26ebbb06f63431c8abd305a527276ee68. The parameter member is latest-actual-C2-disks-with-the-nested-material-space-and-every-retained-foot.npz, SHA-256 4e35484fa241d48b18ec8fc3b2ebcdeb03209be831086cbfd2783df44336cf83, in artifact16184655746. Its 64-cell cardinal cubic coefficients define the real polynomial pieces. The auxiliary matrix is the actual saved final positive-ray report; no new choice of a supporting field or old cone solve was performed.

The genuine collar cutoff is identically one on this entire core. Indeed, the complete directed lower bound on the squared inner radius of that cutoff is 0.8455907748025054, for both the saved binary runtime scale and the mathematical scale $2\pi/P$ of the saved period. This exceeds $c^2$. Thus the actual world surface in this region is precisely the retained Cartesian spline; no trigonometric waist interpolation or approximate sampled jet enters its mathematical definition.

The south cap is the reflection of the north cap through the middle plane. This reflection preserves the two focal inequalities, the centered point ball, and the positive-flow support since the displayed diagonal matrix commutes with that reflection. It is enough to prove the north cap statement.

## Correlated Bernstein enclosure

On each original knot rectangle the cardinal-to-Bernstein conversion has the exact integer matrix
$$
 {1\over6}
 \begin{pmatrix}
 1&4&1&0\\0&4&2&0\\0&2&4&0\\0&1&4&1
 \end{pmatrix}
$$
in each variable. Differentiate the Bernstein coefficients and elevate each of the six world jets to the same bidegree $(3,3)$. All six jets therefore have the same sixteen nonnegative weights, of total one. Exact de Casteljau subdivision preserves this representation and covers the original rectangle.

Choose an arbitrary fixed binary anchor two-jet on a cell. By a constant affine change of tangent coordinates, its first derivatives become orthonormal vectors $T_1,T_2$; let $N_0$ have the specified outward orientation. The anchor Hessian has the exact decomposition
$$
 H^0_{ij}=\Gamma^k_{ij}T_k+B^0_{ij}N_0.
$$
Write the variable first derivatives as $T_j+e_j$ and set
$$
 C_{ji}=e_j\cdot T_i,\quad \beta_j=e_j\cdot N_0,\quad
 D_{ij}=H_{ij}-H^0_{ij}-\Gamma^k_{ij}e_k.
$$
These are still combinations with the same sixteen weights. Let $a,b,d,p$ be certified upper bounds, respectively, for the Frobenius norms of $C$, the Euclidean norm of $\beta$, the tensor Frobenius norm of $D$, and $|F-F_0|$. Require $a<1$ and put $u=b/(1-a)$. The tangent vectors are independent because their projection on the anchor tangent plane is invertible. The actual continuously oriented unit normal obeys
$$
 |N-N_0|\le u,\qquad
 \left|N-N_0+\beta_1T_1+\beta_2T_2\right|
 \le au+u^2/2.
$$
To see this, solve the two tangent orthogonality equations for the tangent component of an unnormalized normal. Its tangent length is at most $u$; inversion of $I+C$ differs from the identity by at most $a/(1-a)$. Normalization contributes at most $u^2/2$.

The actual normal annihilates $T_k+e_k$, so
$$
 II_{ij}=B^0_{ij}(N\cdot N_0)+N\cdot D_{ij}.
$$
If $k_0=\|B^0\|_F$, the error from replacing this by $B^0_{ij}+N_0\cdot D_{ij}$ is bounded in operator norm by $k_0u^2/2+du$. Meanwhile
$$
 G=I+C+C^{T}+e^{T}e\succeq I+C+C^{T}.
$$
Consequently it suffices to prove, at every common Bernstein control and for both signs, positivity of
$$
 I+C+C^T\ \pm r(B^0+N_0\cdot D)
   -r(k_0u^2/2+du)I.
$$
Convexity then proves both focal inequalities everywhere on the cell. Each symmetric two-by-two control is checked by strictly positive diagonal entries and determinant. Its determinant divided by its trace gives a valid lower eigenvalue bound.

For support put $s_0=N_0\cdot A(F_0-rN_0)$ and $h_0=A(F_0-2rN_0)$. The same controls give the linear expression
$$
s_0+N_0\cdot A(F-F_0)-h_0\cdot(\beta_1T_1+\beta_2T_2).
$$
The error in this expression is at most
$$
 |h_0|(au+u^2/2)+\|A\|(pu+ru^2).
$$
Subtract this bound from every control to enclose $N\cdot A(F-rN)$ below. Finally, convexity gives $|F|\le\max_\nu|F_\nu|$ for the position controls. These estimates include correlation between the world jets; they do not differentiate an interval hull of rounded normals.

## Directed execution and complete coverage

Every arithmetic endpoint is rounded outward with nextafter; square roots, exponentials and pi use MPFR at 192 bits. The compiler disables fused contraction and fast-math transformations. Binary input coefficients are exact real coefficients, not midpoint replacements of an unknown polynomial.

The complete core has 2716 initial intersecting Cartesian rectangles. The actual execution visited 21928 rectangles, passed 12192 terminal rectangles and discarded 260 rectangles proved outside the core. Every remaining rectangle was subdivided; the final unresolved count is zero and there is no strict failing point. The smallest retained lower bounds are:

| Whole-cell quantity | Directed lower bound |
|---|---:|
| Focal-pencil eigenvalue in its constant anchor tangent coordinates | 0.0000011837654241977931 |
| $N\cdot A(F-rN)$ | 0.036869603582912296 |
| $D/2-|F|$ | 0.000013121686555983557 |

The focal number uses different constant affine coordinates on different cells; it is a strict positivity bound, not a claimed uniform physical principal-curvature slack of that same numerical magnitude. An independent interface comparison at 88 genuine core points found no sampled jet outside the directed jet enclosures. This comparison checks the implementation interface; the full-domain proof is the Bernstein covering above.

The mathematical loop took 1.817297552 seconds. The native run was48103824250, job147610004365, trigger56b7f1f5e91165a7878cddbfe8c765e9bbcc89ca. The wrapper is [the nineteenth-field certificate source](../scripts/r940_certify_the_returned_nineteenth_cartesian_field_and_its_true_radial_target.py), blob e463ea0a95223ce72c446bd6d9c5e8612148d5e0. The [configuration](../computations/20261208-enclose-the-actual-nineteenth-C2-core-and-its-new-radial-target.json) has SHA-256 25c49851eed6ac0631cb2e0e9e25b04765bb82fe0aacf4fe939bb7b8b301a709. Exact binary certificate input SHA-256 is 8b0b418be7f1c15fcc659d8770e02138d44696d39c0ee61f489488fcbe2573c1; generated C++ source SHA-256 is fb5e590b20afa877640a5c67136dc4358d3a057df18374d59c22f95edce2390a.

Artifact16187353292 has469750 bytes and SHA-256 ec744adb183240df4c57f5f9bc8df2e70445d373ff57af223a8355a8257d07c6. It contains the complete leaf addresses, exact inputs and native receipt. These regenerable outputs are not stored in the repository. The earlier run48100567239 failed on a missing python-flint import before either scientific loop; only the dependency was repaired.

Once the remaining annulus and closed waist satisfy the hypotheses of the [whole-sphere positive-flow theorem](R940-two-world-jets-and-a-single-positive-linear-flow-give-a-continuous-polynomial-test-for-the-reach-of-a-closed-sphere.md), those hypotheses will imply the global reach estimate. The present result supplies only the specified two cores.

## The actual nineteenth target must be replaced

The same restored parameter archive contains a newly changed 36-coefficient radial metric. It is not the old eighteenth metric, so the old curvature witness alone did not decide it. Its newly computed exact dyadic point
$$s=\mathrm{0x1.e520000000000p-1}=0.947509765625$$
has, for the mathematical scale $2\pi/P$,
$$
 -249.78700095239287\le K(s)\le-249.78700095239233,
 \qquad 1/r^2<1.0989820130098793.
$$
The binary runtime interpretation also strictly violates the bound. Here the radial formula is $K=-2e^{-h}(h'+sh'')$; all derivative and cutoff values at this point were enclosed at192 bits by the pinned source61d7182db96e7ffe02303587a91b48696c5f3807. The recorded point is in actual-new-radial-screen/the-actual-radial-target-exact-binary-input.json and its returned witness file in the same artifact.

Any exact $C^2$ realization with reach at least this $r$ would have both principal curvatures of magnitude at most $1/r$, hence $|K|\le1/r^2$ by Gauss. This contradiction excludes this particular fixed target at this radius. It does not exclude the actual world field as a starting surface and gives no one-ppm lower bound for a merely $C^0$-near metric. The succeeding target is the [new full-flux-compatible metric](R940-a-single-new-material-metric-on-the-twentieth-physical-sphere-passes-the-full-waist-flux-and-curvature-tests.md), with the additional true collar handled by its exact cylinder-insertion formula.

The subsequent finite reprice is recorded [here](../notes/2026-12-08-the-full-flux-target-is-repriced-on-the-nineteenth-material-map-and-then-excluded-by-its-local-Cauchy-development.md). The flux-screened replacement was itself then excluded by the [local circular-arc Cauchy theorem](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md). The Cartesian world-core certificate above is unchanged; further work retains that actual field and changes the intrinsic target.
