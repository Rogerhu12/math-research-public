# Twenty full matrix-constrained updates on the prescribed-area torus

The closed world field after the 105-phase geometry repair was the starting point. The same prescribed-area metric is used throughout. It is the metric whose curvature and total area are bounded in the [whole-metric certificate](R940-a-repaired-torus-clears-its-two-real-focal-contacts-and-a-separate-prescribed-area-target-passes-its-whole-curvature-and-gauss-budgets.md) and whose shortest essential loop has the [two-sided bounds](R940-all-essential-loops-of-the-fixed-prescribed-area-torus-meet-the-rolling-radius-length-threshold-and-one-actual-loop-bounds-its-systole-above.md). All numbers in the table below are numerical tests on registered physical surfaces.

| Independent test | Repaired starting field | Returned field |
|---|---:|---:|
| Maximum absolute relative matrix logarithm on the same 157 phases | .155589677 | .147646680 |
| Maximum absolute relative eigenvalue error on the same samples | .161103298 | .159103290 |
| RMS of the relative matrix logarithm | .053778776 | .053610847 |
| Terminal marked lower bound | 2.875452305 | 2.873087153 |

The 20 accepted knot updates each changed both the ambient world field and the two material coordinates. Both signs of the complete symmetric logarithmic matrix enter Lorentz constraints with the eigenbasis fixed only for the derivative. The material and physical differential passed a central-difference check with absolute error $1.12\times10^{-9}$. The independently audited final world coefficient multiplier was $1/8$. All positional, first and second derivatives in the final tests were recalculated on that returned field.

At 157 phases the measured initial diameter was 9.490270235, the smallest focal radius was .949474538 and the smallest remote radius was .950739617. The terminal marked bound exceeds three tenths of that initial diameter by .025006. The initial diameter and focal tests therefore have small finite margins. The tested final relative tensor error exceeds one part per million by five orders of magnitude. An all-time certificate for this new field and a fixed-metric convergent refinement are open.

The original 105-phase repair had a different previously reported density of material samples. Its peak .186821 cannot be used as the starting entry in the same-grid comparison above.

The source and host were pinned at `27b30c0bb844d4a0c7e806adb98124389daf93e6`. Native run 48108074928, job 147625202209, completed in 1698.94 scientific seconds. Artifact 16192311240 is 66756 bytes with SHA-256 `d4baf76e5f0b3b6bb1560212bb6dcf58a80acbbb9fb1ea4a38d78a4ee738259e`. It contains every time knot, all registered changes and the independent tests.

## Separate full-domain calculation for the earlier B1 family

The [B1 similarity movie](R940-a-complete-repaired-initial-torus-has-a-strict-rolling-tube-and-its-least-continuous-time-similarity-preserves-both-terminal-displacements.md) already has a continuous all-time thickness and displacement proof. For its original unscaled shape, the actual 111 Taylor time slabs and the first complete spatial subdivision of the two focal pencils were evaluated in run 48109865679. There were 4,958,884 evaluated nodes, 843,164 certified leaves and 1,806,774 remaining leaves at this depth. All eight jobs preserved the unresolved original cells and their dyadic spatial and time indices. These integers do not certify the unscaled full-time radius .94835. They do not affect the proven radius of the continuously scaled B1 family.

## Five periodic curvature fields and their physical return

The coframe of the same target can be written $\theta^1=A\,ds+B\,du$, $\theta^2=C\,du$. The connection is specified by $\omega_s=(B_s-A_u)/C$ and $\omega_u=(C_s+B\omega_s)/A$. For a symmetric candidate shape operator $S$, write $\alpha=S_{11}\theta^1+S_{12}\theta^2$, $\beta=S_{12}\theta^1+S_{22}\theta^2$. The two Codazzi equations are $d\alpha=\omega\wedge\beta$ and $d\beta=-\omega\wedge\alpha$. Gauss adds $\det S=K$. Even when these differential equations hold, descending an immersion from the universal cover to the torus needs the Euclidean frame and position to return around both generators. The code integrates two full four-by-four special Euclidean matrices and differentiates the products by the Fréchet differential of each local exponential.

Five initial physical shape operators, taken from the returned world field, were continued at $33\times23$ sites over nine accepted steps each. The complete residual derivative check gave $6.86\times10^{-10}$. On a separate $63\times43$ grid the worst of the five phases' Gauss RMS errors went from .24237028 to .23576634. The corresponding Codazzi RMS errors went from .13474490 to .13337103. The final interpolated maximum principal magnitude reached 1.40479, above the working limit $1/.94906$. The two full period residuals still had nonzero norms.

A periodic frame was fitted to the two prescribed connection directions. Its desired tangents were projected in both directions to the gradients of three periodic world coordinates. Actual increments kept finite retained contact jets and marked endpoint positions. Every nonzero tested physical step failed to improve the maximum logarithmic spectrum while passing the finite geometry tests. The returned physical coefficient is zero. At this new spatial and time sampling the parent relative tensor error reaches .175459173; this is an additional lower sample of the actual maximum.

Source `40b468617fe1b589436771dece81bb064aee7013`, physical return `6a910ab853a55ba008e96903e0042403cfba725d`, trigger `b1d1d2b1e126c61622d17bc5bb290714107d8539`. Run 48114503463, job 147648130410, artifact 16192901861, 215883 bytes, SHA-256 `683e8c167e8f32196c23922f26bc18201b3170e1f524333ab1974c161dd710a6`.

## Sub-ppm quadrature for the same prescribed-area normalization

The prescribed scale is the ratio of the two original material area integrals. Their densities on each common knot cell are $\exp(x+z+2v)$, with the old or new quintic control array. Both Fourier fields have the frozen complex coefficients, and the determinant is independent of the shear entry. Apply the 12-point Gauss–Legendre rule in each variable on each of the 8643 original knot cells. We enclosed the roots using exact rational sign evaluations of $P_{12}$ and enclosed the weights using its derivative. Each one-dimensional Peano error is bounded by
$$
\frac{(n!)^4}{(2n+1)((2n)!)^3}\sup |(e^f)^{(2n)}|
$$
in the unit knot coordinate. Fourier coefficient masses bound the derivatives of $x+z$. Repeated exact-form forward differences of the quintic control array bound the spline derivatives, which vanish above order five inside each knot cell. The exponential derivative bounds follow by repeated product differentiation. Fubini and positivity of the normalized weights add the two directional errors. The $12\times12$ rule uses 1,244,592 material quadrature sites. The old and new integrated truncation bounds are respectively below $8.025\times10^{-14}$ and $9.923\times10^{-14}$. Floating evaluation and conversion errors are separately included.

The exact scale belongs to the following reproducible rational interval.
$$
\frac{4503585445528209}{4503599627370496}< c <
\frac{4503585447727433}{4503599627370496}.
$$
Its width is $4.884\times10^{-10}$ or less, under 0.000489 parts per million. This tightens one defining constant of the same target and leaves its geometry and previously certified systolic and curvature bounds intact. Source and trigger `df74fc3cfac5d0fc1644d373d1958ae32ec06fef`, native run 48115568177, job 147651914774, artifact 16192876427, 681 bytes, SHA-256 `71f77bf32e0466ee5541db4a2a5f7fd5381b26f6ad517e66667ef440c5aeda48`.

## Sharp bounded-curvature fibers and whole-torus weak Codazzi tests

Set $\kappa=1/r$ and write a shape operator as $S=\left(\begin{smallmatrix}H+p&q\\q&H-p\end{smallmatrix}\right)$. For $K>0$, continuity fixes a sign $\sigma$ for $H$ on every connected positive-curvature component through the whole movie. The closed convex hull of the shapes with $\det S=K$ and $\|S\|\le\kappa$ on this branch is
$$
\sqrt{K+p^2+q^2}\le\sigma H\le a,\qquad a=\frac{\kappa^2+K}{2\kappa}.
$$
The equality surface is a truncated convex graph, and convex combinations of its boundary circle fill its upper planar face. For $K<0$ the convex hull is
$$
|H|\le a,\qquad \sqrt{p^2+q^2}\le b,\qquad b=\frac{\kappa^2-K}{2\kappa}.
$$
Indeed the two extreme $H$ sections are circles with the same radius $b$; their convex hull is the full cylinder and contains every intervening admissible shape. At $K=0$ the full two-sign hull is obtained by the two limiting rank-one circles. These descriptions require $|K|\le\kappa^2$.

On a closed surface, Codazzi for a symmetric shape operator is equivalent to divergence-free $\operatorname{cof}S=(\mathrm{tr}\,S)I-S$. Each periodic material vector field $V$ therefore satisfies $\int\langle\operatorname{cof}S,\operatorname{sym}\nabla V\rangle\,dA=0$. A strictly negative upper support integral would exclude the tested branch. Cofactors reverse the two deviatoric entries and have the same admissible circular fibers. On the $K<0$ cylinder the support in direction $(m,\mathbf d)$ is $a|m|+b|\mathbf d|$. For $K>0$ maximize $\sigma m\sqrt{K+x^2}+x|\mathbf d|$ over $0\le x\le b$; the maximum is either its value at $b$ or $-\sqrt{K((\sigma m)^2-|\mathbf d|^2)}$ at its unique interior critical radius.

The hard nodal Gauss run 48116199288 preserved five actual fields with the same elliptic component signs and all of their registered Fourier proposals in artifact 16193516310, 3487958 bytes, SHA-256 `de508e73cb6ea56336b45b914c61800330b7d6c183a96b6a63b0f476f58e699a`. On the separately projected $83\times61$ sites, determinant error was below $4.45\times10^{-16}$ and principal magnitudes at most 1.053674162. The worst Codazzi RMS increased to 1.747646. The workflow then failed on JSON serialization of a NumPy integer after the complete NPZ had been written. Downstream jobs read the saved fields directly; the scientific steps were not repeated.

On 3149 actual material sites we tested 234 independent periodic vector-field components using the exact covariant symmetric gradient and area weighting. A convex-fiber field achieved whitened moment norm $8.776\times10^{-12}$ while its pointwise determinant still had RMS error .112874 and peak .684358. The smallest sampled upper support among its test directions was positive .146291; independent spatial samplings gave .147400, .149094 and .149330. These positive tests give no continuum separation. The convex candidate and all coefficients of the selected test field are saved in native run 48119598012, job 147666255519, artifact 16193263485, 79105 bytes, SHA-256 `532304e77baabb5998c67f0a4f4292c8c2153966c0ac065a3aacc74932590ca6`.

### Complete trace-free elimination retains both finite period channels

At $35\times25$ true material sites the two Codazzi equations have a simultaneous linear kernel of dimension 875. The two compatibility singular values are .384602818 and .100109123. The two smallest trace-free singular values are both .000186269. The construction keeps their actual nonzero values with the two homogeneous parameters. Fifty-five accepted shape steps on five phases give a training Codazzi maximum below $3.78\times 10^{-14}$. The Gauss RMS still reaches .242905. On an independent $79\times53$ grid the whole Codazzi maximum is 1.411095, the Gauss RMS .251806, and $\max |\kappa_i|=1.228171$ exceeds the working focal bound. This is a finite collocation result. Native 48120548284, job 147669617529, artifact 16194332816, 106643 bytes, SHA-256 `1b1a9e5e2c47cfd868e9d58d926dc7b3a3988e3b80cda3ed55b27c36f15731e6`.

On the same fully specified metric, write $g=m g_b$ and $\mathrm{II}=H g+B$, with $B$ covariant and trace-free for $g_b$. In dimension two the contracted Codazzi equations are precisely $\operatorname{div}_{g_b} B=m\,dH$. Indeed the connection difference for $g=e^{2v}g_b$ cancels in the divergence of a covariant trace-free tensor, leaving the factor $e^{-2v}$. This describes each true shape using two base orthonormal-frame trace-free components divided by $m$ and its scalar $H$. Their derivatives can be evaluated on independent material points before testing both Euclidean periods. The operation keeps the prescribed area normalization and the entire reference tensor.

### Covariant shapes evaluated before differentiating the conformal multiplier

With the smooth-base divergence formula, the three material shape components were evaluated from true trigonometric coefficients on each queried point. The two period tests evaluated the exact fields at 73 and 137 midpoint nodes per cycle. Five phases took 65 steps. The 91 by 63 independent grid reports a maximum Codazzi residual .6642891 and RMS .0858618. Gauss RMS reaches .437997 and the absolute principal-curvature maximum reaches 1.069205. The projected sign condition also remains violated. Thus the ambient continuation continues from the actual XYZ field. Native 48122555251, job 147676791823, artifact 16197020777, 945755 bytes, SHA-256 `6a44a4e684c2c035405014be126fe3b50380ff7c3915b937e605fdbae8a38d15`.

### The actual three-component periodic Cartesian field

On all 21 original material times the finite tangent pencils produced a genuine nonzero biquintic world field. Scaling the completed field by $1/4$ and retesting 118 material phases gives the same-grid relative three-Gram maximum $.171079\to .157494$, maximum absolute log $.157926\to.147052$, and RMS $.053535\to.053067$. The numerical initial diameter is 9.488311, smallest optimized focal radius .9498311, smallest optimized remote radius .9517609 and marked lower bound 2.8730871. These quantities concern this new actual geometry. Continuous-time and full-material bounds are still open on this field. Run 48119597923, job 147666255115, artifact 16194689242, 110796 bytes, SHA-256 `21570d95e6eb2f69e6f5b1079dbf65fe2c904548a6b56b8a7713152bd65de64c`.

### Two adjacent time fields in a single finite stretch cone

For each actual whitened $2\times3$ derivative $T$ the upper operator norm is an exact $5\times5$ positive-semidefinite block. The lower side uses $\operatorname{sym}(TQ^T)\succeq(1-d)I$, with $Q$ the current row polar frame. This suffices for the true smallest singular value. Both neighboring temporal fields enter the same station. The 4107 finite cone constraints solved to $d=.0633844$. On 192 independently evaluated times the full real selection accepted zero. The preserved parent has relative peak .151244, maximal log .145730 and log RMS .053068 on this particular grid. The unsuccessful directions and their complete spatial bases are kept; the last accepted Cartesian field remains the one in run 48119597923. Native 48125694870, job 147687948959, artifact 16197419306, 1122534 B, SHA-256 `ff68f49ca050b0e5a58269908fffd5ad32d9687f3d0833adad3d22fc5f6dce1d`.

### Two invertible harmonic coordinates on the saved Cartesian images

Both periodic harmonic lifts use all 42 by 24 cardinal-quintic controls. A separate interpolation enforces the original finite material values and its candidate first jets. For each resulting lift the integer determinant bound covers every spatial and temporal cell before computing the true inverse and its second derivative. On 61 test phases the uniform harmonic fraction $1/2$ lowered the logarithmic RMS from .0528341 to .0431158 but raised the relative spectral peak from .1363945 to .1739509. The identity was retained on 117 independent phases with relative peak .14215932, logarithmic RMS .05320834 and marked bound 2.87308715. Both sets of unscaled trial coefficients, the actual target lift and the returned identity are saved. This calculation tests fixed global amplitudes on these fields. Native `48127346629`, job `147693836759`, artifact `16199761030`, 667167 bytes, SHA-256 `28032e602f8927f051dc83be123c4f0a2b00229ea1bb70d203149e262e4e7a80`.

### Locally signed material changes on the actual Cartesian images

The physical derivatives in each trial include the derivative of the tangent Gram at the moved material point as well as both derivatives of the material map. At 21 times, the periodic quintic displacement combines compact vector modes and spatially signed harmonic-chart differences. Every accepted candidate had a positive determinant bound on all spatial cells and temporal intervals. On the first separate layout the three accepted steps changed the relative peak from .17107821 to .15557384 and the log RMS from .05320974 to .04959386. The independent final selection used 9563 material stations and 137 phases. Its test rejected the proposed field. The retained identity gives relative peak .14694796, absolute log peak .14284450, log RMS .05321251 and material bound 2.87308715 on that layout. The artifacts preserve both the proposed rational map and the retained map. The unchanged physical image has the same geometry as its Cartesian parent. Run `48130692567`, job `147705762338`, artifact `16200743169`, 116672 bytes, SHA-256 `d128b72ccacb1f521968fbffd11e820e63c6a8a0d867dd05ef402b996898ff77`.
