# R1474 — A bounded global Gauss bridge for the registered R1470 endpoints

Use the actual registered R1470 maps $F_0=X+W,F_1=X-W$, including the skew term, their ONE common metric $g$, and one material orientation. There is a smooth global family of self-adjoint tensors $S_t$ with the two actual endpoint shape operators,
\[
 \det S_t=K_g,\qquad
 \|S_t(p)\|_{\rm op}\le\max(\|S_0(p)\|_{\rm op},\|S_1(p)\|_{\rm op})<1/.153.
\]
This pays the entire Gauss equation and a pointwise curvature budget. Codazzi, intermediate positions, injectivity, reach and motion of the resulting positions remain unpaid.

## Whole-domain hypotheses for these endpoints

Write $H_i=\operatorname{tr}S_i/2$, $Z_i=S_i-H_iI$, and $|Z|^2=\operatorname{tr}(Z^2)/2$. Then $H_i^2-|Z_i|^2=K$. The completed sign cover in pure source d727b8cbad03c02fed4d9e296cfe99ca8b03d147 gives the same STRICT sign of $H_0,H_1$ wherever $K\ge0$, including $K=0$: 48028 visits,40190 accepted,zero unknowns.

The new certificate gives nonzero $Z_0,Z_1$ with relative cosine $>-.99$ on $K\le1/64$. In one common material frame let $E,F,G$ be the true Gram entries, $\Delta=EG-F^2$, and $l_i,m_i,n_i$ the true second jets dotted with the oriented unnormalized normal. Put
\[
 P_i=(EG-2F^2)l_i+2EFm_i-E^2n_i,\quad B_i=2(Em_i-Fl_i).
\]
The orthonormal traceless components are proportional to $(P_i,\sqrt\Delta B_i)$ with a common positive factor. For $L=P_0P_1+\Delta B_0B_1$ and $J=P_0B_1-P_1B_0$, either $L>0$ or $9801\Delta J^2>199L^2$ proves the claimed angle and nonvanishing. This follows from $|z_0|^2|z_1|^2=L^2+\Delta J^2$. The alternate accepted inequality is $l_in_i-m_i^2-\Delta^2/64>0$, which proves $K>1/64$.

Pure source 8398d648dfa6b0f00b19904cd6a95166d7f984b1 contains the full kernel, proof and complete scalar receipts. It regenerates the true regular mode on all337 radial cells, both hemispheres, four rational quarter-angle charts and12 initial angular cells, available depth22.

| Radial indices | Visited | Accepted | Unknown |
|---|---:|---:|---:|
| [0,85) | 8160 | 8160 | 0 |
| [85,169) | 8064 | 8064 | 0 |
| [169,253) | 75284 | 41674 | 0 |
| [253,337) | 13620 | 10842 | 0 |
| Total | 105128 | 68740 | 0 |

Maximum accepted depth13; minimum positive disjunctive lower bound $>1.8355\,10^{-11}$. These four original budgets returned directly in V8, with no invented native job IDs. A variable-shadow invocation failed before its first box; the repair preceded the four complete runs.

## A global formula with no principal-direction choices

Set $h=(1-t)H_0+tH_1$, $Z=(1-t)Z_0+tZ_1$. Define the unique real $b$ by
\[
 e^{2b}h^2-e^{-2b}|Z|^2=K,\qquad S_t=e^b hI+e^{-b}Z.
\]
For $K>0$, $h\ne0$ by the common sign. For $K<0$, $Z\ne0$ by the angle bound. At $K=0$ both hold. The increasing left side has the required endpoint limits, also when exactly one coefficient vanishes. Its derivative at the solution is $2(e^{2b}h^2+e^{-2b}|Z|^2)>0$. The implicit function theorem therefore gives a smooth global $b$, through umbilics, parabolic transitions and both poles. At the two endpoints uniqueness gives $b=0$.

For the curvature bound, put $a=|e^bh|$, $z=|e^{-b}Z|$. Their product is $|h||Z|\le\max_i|H_i|\max_i|Z_i|$. The two maxima occur at the same endpoint because $|Z_i|^2=H_i^2-K$. On $a^2-z^2=K$, both $a,z$ increase with their nonnegative product. Consequently $a+z\le\max_i(|H_i|+|Z_i|)$, proving the claim. This does not bound derivatives of $S_t$ or certify a tubular neighborhood.

## Remaining equations and complete failed budgets

In the reference immersion put $a_i=-N_0\times dF_0((S-S_0)\partial_i)$. A rotation satisfying $\partial_iR=R[a_i]_\times$ makes $R\,dF_0$ closed because $S-S_0$ is self-adjoint. Its compatibility is
\[
 \partial_i a_j-\partial_j a_i+a_i\times a_j=0.
\]
The normal component is Gauss; the two tangential components are Codazzi. On the simply connected sphere full flatness gives a global rotation and position up to rigid motion. The formula above supplies only the normal component.

All three original balanced tensor diagnostics,24×48,48×96,96×192 with9 times each, returned. Their sampled full connection defects are3.23709,6.40160,12.86660. Endpoint finite-difference errors decrease1.47416,.221807,.018042 although the true endpoint Codazzi defect is zero. These diagnostics therefore do not establish convergence of the intermediate path.

All four later original PDE budgets also returned naturally in native48254636530. Jobs148133218115/148133217601 (SL2 degrees3/5) have independent connection defects6.85495/6.88048; jobs148133218090/148133217862 (three-scalar degrees5/9) have Gauss defects3.63118/2.24100 and Codazzi defects.685233/.964501. Complete settings, all terminal scalars and the earlier missing-dependency loader failure are retained by source8398d648dfa6b0f00b19904cd6a95166d7f984b1 plus receipt0b6302bdd5d6ba1d9ca71d2e4ce0c2d4ef51fc5d; the repaired dependency is af2026acd2305350f3330f7995a067aeaa96f97b. No intermediate XYZ was recovered by those tensor solves. A connection defect is not a Gram error.

The sister [fixed-metric Gauss calibration and finite weak Codazzi inverse](../../visible-flex-new-mechanism/results/R935-fixed-metric-Gauss-calibration-and-a-finite-right-inverse-for-weak-Codazzi-moments.md) and [sharp global Gauss curvature budget](../../visible-flex-new-mechanism/results/R935-the-sharp-global-Gauss-curvature-budget-on-one-fixed-sphere.md) already give general determinant corrections. The additional statement here is the verified global connection of these TWO specified true endpoint operators, including their sign and non-antipodal checks, with their pointwise curvature ceiling retained. It is not a completed isometric movie.

