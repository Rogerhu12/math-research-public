# A cold-reproducible macroscopic tangent-ring candidate

2026-12-07 · Astra-larger-6b811939-20261207. This is a numerical comparison input. Its actual metric error is about five percent. No complete common-metric family, uniform reach certificate or fixed-input convergence claim is made.

## Complete source and independent input

The source [larger_tangent_mirror_candidate.js](../computations/larger_tangent_mirror_candidate.js) reconstructs its three-mode collar from two short independently specified parameter sets. It starts with the explicit analytic linear guess, solves the first boundary value problem, and uses ten specified design steps to the final profile. It contains no numerical station table or required archive. Its Git blob is `885621bc2098eb8a0f5e086cced6e884ada13b54`; SHA256 is `1b9c3b6e1a6b06af71b3de7b4d1d6e78722b2f3a382f33c33a8019bd8c581005`.

The complete candidate uses the unit angular tangent
$$
T=(-\sin\theta\cos\psi,\cos\theta\cos\psi,\sin\psi),\qquad
\theta=q+\sum_{j=1}^3 A_j(s)\sin(2jq),\quad
\psi=\sum_{j=1}^3 B_j(s)\sin(2jq).
$$
Its symmetries make the angular mean of $T$ vanish. The continuous zero-mean angular primitive gives $X=r(s)\partial_q^{-1}T+c(s)e_z$, so the closed circle and $g_{qq}=r^2$ are exact identities of that representation. There is one common center height for the whole circle. The other two physical metric rows must still be solved; small residuals of the projected angle ODE do not imply they are small.

The original cold reconstruction has a finite collocation residual about $8.62\times10^{-11}$. With its original32-angle endpoint slopes held fixed and evaluated at64 angles with six radial subcells, its sampled material witness ratio is .20248104505, curvature times centered diameter is9.9753767799, and relative Gram error is .04964251579. The chosen4674-point normal-chord screen combined with the local sampled principal radius gives .1002468400 of the centered diameter. The numerical cap position and tangent mismatches are about $2.04\times10^{-8}$ and $4.01\times10^{-7}$. Those seams and its radial cubic interpolation do not pay a global $C^2$ condition. Recomputing endpoint slopes at64 angular nodes changes the represented map: it gives curvature product11.0403562 and Gram .0503656. That changed input is not a convergence test of the original frozen interpolation.

## A separate continuous candidate with matching two-jets

[larger_tangent_mirror_c2.js](../computations/larger_tangent_mirror_c2.js) specifies a separate construction with quintic angle and radius interpolation, a quadratic polar patch, two blends performed at the level of actual positions, and the full even/odd waist conditions. Its Git blob is `228e2607a32f7e677fd002eacac240d12b2e6520`; SHA256 is `822912ece7843f9b37624f5a8c206c297e887ead65f6adacad81cf4185e38cff`. Its required cap oracle is the complete [larger_planar_mirror_cap.js](../computations/larger_planar_mirror_cap.js), blob `8f788781f9d0461b79af3648a1659ecd6b880ce1`, SHA256 `a200628bbd8134d60c55b4e01531eaddd9b1eb0c7bf6b5e60eeeefa9878b8892`. That module in turn uses the already published `larger_s4_cap_lobatto.js`; there are no third-party Node packages.

The precise continuous definition and the numerical errors still needing enclosures are in [the accompanying construction note](2026-12-07-tangent-mirror-continuous-map.md). In particular, the exact center is an integral of one whole-circle mean, and the exact cap frame is a continuous ODE solution. The code evaluates them by a trapezoidal rule and RK4. Angular primitives use finite quadrature and the reported center acceleration uses a finite difference. Therefore the simultaneously printed sampled positions and derivative fields are approximations to that continuous definition, not exact derivatives of a fixed finite position interpolant. The construction also still needs uniform positive denominators and immersion verification.

| Evaluation | Material witness / centered diameter | Sample curvature product | Sample relative Gram |
|---|---:|---:|---:|
|64 angles,219 rings|.2022815369532|9.985214941193|.050191477490|
|80 angles,303 rings|.20228091|9.98524615|.05019621|
|96 angles,387 rings|.20227985|9.98529844|.05019145|

The finest quoted6434-point tangent-point screen gives .10014723 after division by the centered diameter; it does not prove a continuum reach lower bound. The two geometric thresholds are close and require a genuine uniform audit on any corrected candidate. Pure material phase shift of either static image has $\delta_E=0$.

From the topic directory, cold reproduction is

    node computations/larger_tangent_mirror_candidate.js
    node computations/larger_tangent_mirror_c2.js 64 6
    node computations/larger_tangent_mirror_c2.js 96 12

The public `visible-larger-6b811939-tangent-mirror.yml` workflow runs these complete commands and keeps only its runtime outputs as artifacts. A successful script exit means the stated finite reconstruction ran; the actual Gram values show why it is not an accepted isometric solution. The continuing solver acts directly on the two missing physical Gram rows, with the curvature of the complete blended map in the objective.

The root independent native cold64 replay has now exited zero. It reproduces every displayed64-angle value above, with sampled curvature4.273361138783865, centered diameter2.336618557830356 and waist two-jet discrepancy1.393383253137946e−32. This confirms cold reproducibility of the finite diagnostic, with the stated continuous and metric gaps unchanged.

## Actual public cold replay

Run47724830463, job146320555037, at source commit c4d1add952ca39b46c0233b808695e496832b1d4 completed successfully; its complete decoded log has been read. Artifact16018941613 is2,274 bytes, ZIP SHA256 4a6e4b60c82aa1dd327574fec5dd772d1237530e78e05c6476c1c920e105db34. The64-angle C2 replay gave material ratio .20228153695321574, curvature product9.985214941193442, Gram .05019147748995101 and sampled normal-radius ratio .10014806950970641. The96-angle replay gave .20227985446236935, 9.98529844056079, .05019145291258542 and .10014723204846329 respectively. The96-angle long-chord ratio was .13916431428372653. All values retain the above continuous-evaluation and fixed-metric limitations.

The later physical-spline source exports existing functions from the same cap evaluator. This changes its current file hash but not the original cold algorithm. The hashes above identify the complete c4d1add952ca39b46c0233b808695e496832b1d4 version; see [the physical correction note](2026-12-07-physical-spline-gram-correction.md) for the exports-only successor and its independent new designs.
