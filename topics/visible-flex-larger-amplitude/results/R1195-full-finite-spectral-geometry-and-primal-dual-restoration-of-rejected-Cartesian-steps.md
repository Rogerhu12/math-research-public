# R1195. A full finite spectral geometry model and a primal–dual restoration for the actual rejected Cartesian steps

2026-11-30 UTC. This result concerns the complete physical R1165 calculation and the genuine returned Run150 observations. It supplies a new nonlinear solver direction and its full source. It is not an isometric immersion theorem, a claim that a local model has a feasible solution, or a proof of a continuous normal tube.

## 1. The observed failure being addressed

The original Run150 is Actions run 46444205787, source b0df92a40cdd017fdd7db705f8cc776affec7d39. The cap-and-rim scientific child is PID 2572, started 2026-11-30T14:54:58Z. Its complete small original note at observation time 2026-11-30T15:18:35Z has path notes/run150-r1165-temporal-block-cap-and-rim-46444205787-1.json, 41746 bytes, Git blob 2c6b93d41044252af460a863c752465032a6474c. The whole note was read; the much larger generated stage outputs were not read through the chat tool. The latter retain their complete identities and sources in that note.

At original stage 03 the six declared iterations all return zero accepted step. In its last actual iteration the objective is .00021684415471204553 and the true maximum relative geometry violation is .012297017334924831. Two of the eight actual trials illustrate the issue:

| Physical scale | Complete physical objective | True finite maximum geometry violation |
|---|---:|---:|
| .11744801809138528 | .00020431095315371654 | .012338943312744322 |
| .05872400904569264 | .00020083494839013037 | .012318024673839467 |

All eight trials have geometry violation larger than the current one. The current training principal-curvature maximum is 1.0225222397322473, above the required inverse radius 1/.990; the signed-ball shortfall is zero. The original filter correctly refuses these trials despite the objective decreases. The last LSMR solve uses all 128 declared iterations, stop code 7, augmented residual .005121536591783825 and augmented normal residual .000018341182486822453. These numbers do not by themselves identify an exact linear minimizer or prove that further Krylov iterations would repair the physical maximum.

The independent doubled stage-03 observation has principal-curvature maximum 1.0265975769329296 at phase .625, lower_cap at material coordinates (-1.35628984846591,-.0888959332496102), vertex 3230. The stage-04 doubled observation has maximum 1.088340332282906 at phase 1, lower_cap (1.2781903833196029,-.12589076461077928), vertex 4659, and maximum relative Gram error .014511210002757458. Its native and doubled grids have their own actual values; none is substituted for a training value. Their existence also shows why returning a better training objective would not finish the task.

Stage-03's complete generated file has 541629 bytes and SHA256 7550e21a02dd6855f7fc6ade099d0aeda919a196f9638f458d78f58c13f1914b. Stage-04's has 1048916 bytes and SHA256 35ab301a26c639ebb59afd87a9b8ef8fe4460807ccf3f03006ed9d5d9bb5e9e4. These are original generated outputs, not additional input parents. Run150 continues its original complete schedule unchanged.

The physical residual includes spatially normalized curvature penalties. Such a sum does not force its Gauss–Newton direction to decrease the largest violated curvature. We now construct a different direction from that actual maximum, while retaining the original complete residual, its original step and all of its original line trials.

## 2. A complete affine shape-matrix model, including repeated principal curvatures

At one current material/time point let the two tangent vectors be the rows of \(f\), let \(g=ff^T\), and let \(L L^T=g\) with \(L\) lower triangular. Put \(A=L^{-1}\), let \(n\) be the normalized oriented cross product, and let \(B_{ij}=n\cdot F_{ij}\) be the actual second form. Define the symmetric current matrix
\[
 C=A B A^T .
\]
Its eigenvalues are the signed principal curvatures. Orientation will not matter because both signs are included.

For a true Cartesian six-jet variation \(V\), write
\[
 \dot g=\dot f f^T+f\dot f^T,\qquad E=A\dot g A^T,\qquad
 \dot B_{ij}=n\cdot V_{ij}+\dot n\cdot F_{ij}.
\]
The normal variation is the derivative of the normalized cross product. In particular it contains both tangent variations and has no normal component. In the current orthonormal frame, transported by the symmetric inverse square root of the perturbed metric, the first variation of the shape matrix is
\[
       \mathcal D(V)=A\dot B A^T-\tfrac12(EC+CE).                   \tag{1}
\]
Indeed the normalized perturbed metric is \(I+\epsilon E+O(\epsilon^2)\), whose inverse square root has derivative \(-E/2\). Multiplying the normalized perturbed second form on both sides gives (1). This derivation does not differentiate a chosen eigenvector.

Let \(q=1/.990\). At this point the affine curvature model is
\[
 \max_{\sigma\in\{-1,1\},\,|v|=1}
       \left[\frac{\sigma}{q}v^T(C+\mathcal D(V))v-1\right]
       =\frac{\|C+\mathcal D(V)\|_{\mathrm{op}}}{q}-1.              \tag{2}
\]
The whole unit circle is included, even if the current eigenvalues coincide. For any proposed coefficient increment the right side is obtained by an actual symmetric two-by-two eigendecomposition at every original training point and every original training phase. The eigenvector realizing the maximum supplies a supporting affine row; it is a direction of the proposed affine matrix, not an arbitrarily frozen eigenvector of the old matrix.

Here is the explicit derivative row used in the source. Set \(u=A^Tv\), \(w=A^TCv\), and \(h=u u^T\). The part differentiating \(g\) contributes
\[
       -(u w^T+w u^T)f
\]
to the two first-derivative rows. The normal variation contributes the adjoint of the normalized-cross-product derivative applied to
\[
 h_{11}F_{11}+2h_{12}F_{12}+h_{22}F_{22}.
\]
The three second-derivative rows are \(h_{11}n,2h_{12}n,h_{22}n\). Multiply every row by \(\sigma/q\). The intercept is \(\sigma v^TCv/q-1\). When \(Cv=\kappa v\), the formula reduces to the ordinary principal-curvature derivative. Formula (1) proves the formula also supplies every Rayleigh row needed in (2).

The Fourier features and the full temporal word are the actual ones of R1187/Run150. For a six-jet derivative \(H_{jc}\) at material vertex \(i\), the physical coefficient row is exactly
\[
 a_{dkc}=\tau_d(t)\sum_{j=0}^5 H_{jc}B_{ijk}.                       \tag{3}
\]
There is no sampling of feature columns, Cartesian components, or temporal coefficients.

## 3. Both actual signed-ball centers and the scope of their linear model

For each current point \(p_i\), each sign \(\sigma\), and radius \(r=.990\), the original true finite oracle finds a nearest distinct material point to \(p_i+\sigma r n_i\) among the entire current training mesh. Retain that current neighbor \(j\) for the local model. Let
\[
 w=p_j-p_i-\sigma r n_i,\quad d=|w|,\quad e=w/d,\quad c=1-d/r .
\]
At a nonzero distance its differential is
\[
           \dot c=-e\cdot(V_j-V_i-\sigma r\dot n_i)/r .             \tag{4}
\]
Thus the point-position rows at \(i,j\) are \(e/r,-e/r\), and the normal adjoint at \(i\) has argument \(\sigma e\). Equation (3) is applied at both actual endpoints and summed before further transformations. The source includes one such row for every point and both signs.

This affine ball model includes the currently selected nearest point for each center. It does not pretend to include every other pair's differential, or all tied-neighbor derivatives. At zero increment its maximum value is the original true finite ball violation, because the actual nearest distances were used. At a nonzero increment a different neighbor can become critical. Every physical candidate therefore calls the original complete nearest-point oracle again. The returned finite feasibility decision always includes those changed nearest neighbors. No decrease of (4) alone is reported as a genuine feasible physical step.

Combine all the spectral rows (2), all the retained rows (4), and the constant zero row into the convex function
\[
                   \Phi(\delta)=\max_\alpha(b_\alpha+a_\alpha\delta).
                                                                    \tag{5}
\]
There are finitely many material/time points and ball rows, while each spectral block represents a compact circle of Rayleigh directions and two signs. The implementation maximizes over that entire compact set with two-by-two eigenproblems. It returns the maximizing row and its physical phase and material address. In exact arithmetic \(\Phi(0)\) equals the current maximum of zero, normalized absolute principal-curvature violation and normalized signed-ball violation. There is still no all-time or all-material assertion outside this finite mesh.

## 4. A genuine full-model primal–dual gap

Use the nonsingular right map \(S\) of R1187, with the same complete physical rows and original damping that Run150 uses. Let \(\delta=Sx\), and choose \(x_0\) from a preferred physical increment. During geometry restoration the preferred increment is zero; at a currently feasible state it is the already computed Gauss–Newton increment.

For a positive scalar \(\mu\), the new direction minimizes
\[
     \min_x\left\{\Phi(Sx)+\frac{|x-x_0|^2}{2\mu}\right\}.           \tag{6}
\]
The objective is continuous, strongly convex and coercive, so it has one minimizer. This does not say that its minimum geometry violation is zero. A fixed uncorrectable point, incompatible constraints, or a limited feature family can keep the value positive.

A finite bundle stores actual supporting rows \(A_i=a_iS\) and intercepts \(b_i\) returned by the full oracle. For any simplex weights \(\lambda_i\ge0,\sum_i\lambda_i=1\), put
\[
 u=\sum_i\lambda_i A_i^T,\qquad
 D(\lambda)=\sum_i\lambda_i(b_i+A_i x_0)-\frac{\mu}{2}|u|^2.
\]
For every \(x\), replacing the maximum in (5) by this convex combination and completing the square proves \(D(\lambda)\) is a lower bound for the full objective (6). The associated candidate is \(x=x_0-\mu u\). Its actual full-oracle upper bound is
\[
             P=\Phi(Sx)+\frac{\mu}{2}|u|^2.                        \tag{7}
\]
Consequently \(P-D(\lambda)\ge0\) is a true optimization gap in exact arithmetic, even when the finite bundle omits the eventual active row. A small finite-bundle dual gap by itself would not provide this conclusion; (7) must evaluate the entire spectral/retained-ball model.

The finite dual is the simplex convex minimization
\[
  \min_{\lambda\ge0,\;\mathbf1^T\lambda=1}
       \tfrac{\mu}{2}\lambda^T A A^T\lambda
               -\lambda^T(b+A x_0).
\]
The source uses Frank–Wolfe steps with exact line minimization along the chosen simplex edge. Its current gradient is
\[
 \nabla Q=\mu A A^T\lambda-(b+A x_0).
\]
Choose a coordinate of least gradient. The directional gap and its quadratic denominator give the clipped exact step length in \([0,1]\). At every return both the simplex gap and the full-model bound (7) are recomputed after the actual update. If the full oracle exhibits a missing row, append that very row with zero initial weight. If a repeated row returns before the inner budget has resolved its gap, the next declared inner block continues the same problem rather than falsely declaring completion.

All operations use actual floating-point arrays, so the reported floating gap is numerical solver evidence, not an interval certificate. The exact inequalities above establish the mathematical model and the meaning of its convergence test. No claim of a converged inner solve is made if its declared iteration limit is reached.

## 5. The full nonlinear successor and its limits

The new executable is scripts/resume_20261130/r1165_geometry_bundle_inverse.py. It imports the immutable Run150 temporal-block solver and the underlying unchanged Run148 physical evaluator. The sole changes in a new Run151 process are these:

1. Every declared original nonlinear iteration first constructs the same complete physical Gauss–Newton model, solves it with the original temporal blocks and original Krylov ceiling, and attempts all eight original candidate scales until the original real filter accepts one.
2. Only after those candidates fail does it form (5) from the current true field. It solves (6) with each of three declared proximal multipliers if necessary. Each returned direction is restricted by the same actual maximum position trust radius and subjected to the same eight full physical line trials.
3. In restoration mode a true finite maximum violation must decrease by the original strict amount or enter the original feasibility tolerance. At a currently feasible state the original true finite geometry must remain feasible and the complete original objective must decrease. The code does not accept a mere affine prediction.
4. It records the selected direction, every real candidate objective and true violation, the full-model and simplex gap estimates, all declared inner iterations actually spent, supporting physical addresses, the number of included curvature points and ball rows, and the actual LSMR diagnostics. Failed or unconverged local models are retained honestly.
5. All original seeds, nonlinear iteration counts, four initial orders, three unchanged-word replays, three fixed-original-metric refits, and the complete native/doubled validations remain. The final 69 phases and seven whole meshes per family, hence 207 phases and 21 meshes over the three families, remain required.

The model is built from the actual full six-jet at each current training node; no held-open subset is substituted. Nevertheless these are finite training nodes. The observed doubled-grid peaks in Section 1 remain a real warning about their practical limits, and the unchanged complete independent suffix is necessary. The fixed target metric, finite carrier, full open grip, signed normals, all three Gram entries, and original held/E(3) measurements are preserved.

Run148 and Run150 are separate original processes and continue their original full budgets. The new source neither reads their generated coefficient arrays nor alters them. Its possible improvement must be established by its own original execution, followed by the fixed-problem refinement required by the topic README. No numerical success follows from the convex subproblem or this source alone.
