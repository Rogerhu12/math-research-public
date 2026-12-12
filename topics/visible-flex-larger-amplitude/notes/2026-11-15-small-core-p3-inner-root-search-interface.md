# R278 candidate: actual approximate p3 roots with a two-coordinate outer model

Date: 2026-11-15. Author: ChatGPT / amplitude.

**Status.** Independent source and interface prepared for one public Actions request. No new equation, Jacobian, inner root, direction, finite difference, interval enclosure or optimizer has been evaluated during this preparation. Original source files remain unchanged. This is a new candidate algorithm; it is not the frozen `ec9` resume algorithm under another label, a BVP acceptance gate, or a claimed nonzero parent.

## 1. Motivation and exact input identity

[Original interface specification, lines 8–26](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-small-core-p3-inner-root-search-interface.md?plain=1#L8-L26).

## 2. Frozen entry, reused sources and dependencies

[Original interface specification, lines 28–48](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-small-core-p3-inner-root-search-interface.md?plain=1#L28-L48).

## 3. Inner scalar probes and honest failure

Write the original unit equations as $d(p)=(d_1,d_2,d_3)$ and their original full parameter Jacobian as $J$. The diagnostic still consumes all entries of the actual $112\times112$ zero slope Jacobian. It requires that matrix to be exactly diagonal as recorded and all three original targets to be nonzero before attempting this unit-equation algorithm. It does not round off-diagonal entries to zero, use a ready linear graph, or silently omit high-core coupling in a general case.

At fixed $p_1,p_2$, each inner call tries to obtain

$$|d_3(p)|\le 10^{-8}.$$

This is the original unit-equation scale, not a scaled, projective or relative residual threshold. At every current inner point needed for a Newton update or root validation, the source evaluates the complete original $3\times3$ Jacobian. If the full Jacobian is nonfinite or $J_{33}$ is zero or nonfinite, it records that failure. It does not substitute a denominator floor, pseudoinverse, previous derivative or alternative parameter coordinate.

The inner Newton direction changes only the third parameter:

$$\Delta p_3=-d_3/J_{33}.$$

For an inner trial $\alpha=1,2^{-1},\ldots,2^{-19}$, it calls the original real model at $p_3+\alpha\Delta p_3$. An inner update requires the actual absolute third defect to decrease strictly. The other two parameters are preserved. Every original real-domain exception and every rejected trial remains in its inner report. No trial is called a valid root merely because its linear prediction is small.

There are at most 12 inner Newton updates and 20 backtracks per update. A reached residual tolerance is checked separately from a usable Schur point: the source still obtains the actual full Jacobian and a finite nonzero $J_{33}$ at the returned point. An update-budget failure, line-search failure, nonfinite or zero partial, exactly zero Newton step before convergence, or original domain/cell failure returns an explicit unusable result. The last inner probe and its actual three residuals are saved, but are not adopted by the outer algorithm.

Inner points are **trial root-finding trajectories only**. Inner `accepted` terminology is qualified as `inner_step_accepted`; it does not signify an original outer merit acceptance, BVP solution or native solve. The actual third defect is never overwritten by zero.

## 4. The initial p3 projection is separately accountable

The fresh actual90 starting point is the initial accepted candidate state for bookkeeping. The first inner call fixes its first two coordinates and tries a p3 root. All intermediate points are probes.

If the final near-root differs from the starting point, let its complete actual parameter displacement be $v=p_{\mathrm{root}}-p_{90}$, with the first two components zero. Using the full original Jacobian computed by the **fresh initial** `description`, the source records

$$F(p)=\tfrac12 d(p)^Td(p),\qquad s=d(p_{90})^T J(p_{90})v.$$

It adopts the root as the new baseline only if $s$ is finite and strictly negative and

$$F(p_{\mathrm{root}})\le F(p_{90})+0.2s.$$

This is an explicit step of size one in the actual total p3 displacement. Both full merits, the complete Jacobian, actual displacement, slope and bound are saved. A worse projection cannot silently replace actual90. If this test or the inner solve fails, outer iterations are skipped, the fresh actual90 point is retained, and the original final FD/Arb/circle diagnostics still run there.

If the fresh parent already meets the actual inner tolerance and the point does not change, the report marks a no-op baseline. It does not invent a negative slope or call that unchanged point a newly accepted step. This initial projection is an algorithmic initialization distinct from the eight permitted outer directions.

## 5. Two-coordinate positive-damped outer model

Only at an actually computed usable near-root does the source form

$$t=-J_{3,1:2}/J_{33},\qquad K=J_{1:2,1:2}+J_{1:2,3}t.$$

The third actual residual is retained. At a true smooth inner root this is the Schur derivative from R278. Here it is explicitly an **algorithmic local model at an approximate root**, not an assertion of an exact implicit function or of the derivative of an arbitrary stopped root finder.

Let $D_j=\|K_{:,j}\|_2$, using `hypot.reduce`; an exactly zero column receives scale one and is retained. With $A=KD^{-1}$, the new source solves the explicit $4\times2$ least-squares model

$$\min_z\ \tfrac12\|Az+d_{1:2}\|_2^2+\tfrac12\eta^2\|z\|_2^2,\qquad \eta=0.1,$$

using `lstsq([A; eta I_2], [-d_1;-d_2;0;0], rcond=None)`. It does not form normal equations. The recovered full original-parameter direction is

$$v_{1:2}=D^{-1}z,\qquad v_3=t v_{1:2}.$$

The source then computes the actual full action $Jv$ and the original complete merit slope $s=d^T(Jv)$, saving all three components. In exact algebra the tangent construction annihilates the third row of $Jv$; the actual computed third component is saved, not forced to zero. A nonfinite or nonnegative actual full slope stops the outer candidate search honestly.

The same-point two-dimensional spectrum is also saved: SVD of $A$, both singular-vector matrices, $\xi=U^Td_{1:2}$, and the actual damping removal/retention fractions

$$\frac{\sigma_i^2}{\sigma_i^2+\eta^2},\qquad
\frac{\eta^2}{\sigma_i^2+\eta^2}.$$

These explain this already formed local model. They do not create another direction, evaluate another damping candidate, predict an accepted nonlinear step or add an acceptance gate. A failure of this optional spectrum readout is recorded while retaining the original direction and subsequent original merit tests. Actual88's saved85 spectrum is not an input or prerequisite.

## 6. Every outer trial resolves p3 and tests the original full merit

For each of at most eight outer directions, the source tries the original 20 values $\alpha=1,\ldots,2^{-19}$. The seed is $p+\alpha v$, including the Schur-predicted p3 component. A fresh inner call then holds the seed's first two coordinates fixed and solves p3 again with the stated inner budgets.

Only a usable actual near-root is an outer candidate. Its unchanged actual full three residuals are evaluated with the same unweighted merit as before. Acceptance requires

$$F(p_{\mathrm{candidate}})\le F(p)+0.2\alpha s.$$

The damping penalty is not added to the nonlinear merit. The two-coordinate residual is not substituted for the full merit. There is no weakened finite/physical/native/BVP tolerance, no automatic accept based on the inner tolerance, and no claim that linear feasibility or a small local model predicts actual nonlinear descent.

An inner solve can fail at one outer trial; that failure is preserved and the next original outer backtrack is attempted. If all 20 fail the inner requirement or original full Armijo check, the last accepted outer point remains the final candidate. Every actual root point, full merit, residual error, derivative, trial index, alpha and reason is retained.

## 7. Final original checks and mathematical scope

At the final adopted point, the entry invokes the unchanged original `description` with its complete112 right vector, unit defects, original3×3J and three real FD scales. It invokes the unchanged declared-real scalar `a/ap` Arb procedure at 160 bits/depth14 and the original complete zero-core circle FFT/node/mid/two-RMS check on the original 699-node mesh. The source does not use the finite-Gauss `app` as the exact derivative of the supplied radius.

The original two threshold statements remain distinct: an early search stop may report the maximum of the three unit equations at most `1e-8`; the final candidate flag tests the actual complete112 `full_right` vector against that same numerical threshold. Neither statement is an original nonlinear BVP acceptance. `success` and `full_nonlinear_nonzero_lambda_solution_computed` remain false. High109 nonresonance, interval transversality and a nonzero continuation are not inherited from a different parameter point.

## 8. CLI and output contract

[Original interface specification, lines 129–153](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-small-core-p3-inner-root-search-interface.md?plain=1#L129-L153).

## 9. Static preparation scope

`source-only-static-check.json` records 40 source/AST/original-JSON/byte checks: the exact actual90 status; all eleven frozen source bytes; the independent schema; Actions-before-import ordering; p3-only updates; the Schur/lift/column scaling expressions; full original merit responsibility at initialization and outer trials; direct original final checks; and preservation of the actual residuals.

The preparation imported no mathematical source and ran no numerical fixture, root solver, finite difference, SVD, Arb, native solver or scientific test. No repository/Git branch or workflow was edited or dispatched by this preparation. The paired request92 workflow/request draft supplies the one concrete Actions execution and complete source pins for the root's normal publication process.
