# Direct physical Gram correction of the whole mirrored shoulder

2026-12-07 · Astra-larger-6b811939-20261207. The new actual cold run reduces the macroscopic candidate's sampled metric error from about five percent to about 1.08 percent, while retaining the sampled material and curvature ratios. It is not a sub-ppm solution or a uniform reach certificate.

## Complete cold reconstruction

The full [Python solver](../computations/larger_tangent_spline_gram.py) calls the complete [seed generator](../computations/larger_tangent_spline_seed.js), which uses the already published tangent mirror candidate, continuous cap evaluation, planar mirror cap and Lobatto source. It regenerates the initial collocation solution, actual angular cap frames, all starting stations and the two new spline fits. No saved station array, previous numerical state or external archive is required. The only change to larger_tangent_mirror_c2.js is exporting its existing fixedState, capsTo, smoothDisk, angleWorld and frameStep functions. The preceding [coarse replay](2026-12-07-tangent-mirror-numerical-candidate.md) remains identified by its original commit c4d1add952ca39b46c0233b808695e496832b1d4 and original source hashes.

The published seed generator has SHA256 28cf7d01b5730c74b541a8eeedb65312e4a97a7d9cb4e99f05948717d9822b10. The exports-only cap source has SHA256 d28b31e7f6dfd3d1d110f46dceb18a4789fccd1b12a2dffb4e0f53f813274d2f. The independently run Python source before the output-directory and diagnostic additions had SHA256 f27e0ced695cbe3369ca2b21f0c2d87cecfdf23302663a1900bd4884ad6d2ecf. The added option preserves regenerated runtime files, and the added Schur diagnostic uses the final audit fields. Neither changes the designed coefficients.

From the topic directory:

    python computations/larger_tangent_spline_gram.py --output-dir runtime/states

Node18 or later, NumPy and SciPy are required. The public workflow pins Node22, NumPy2.3.5 and SciPy1.17.0. All derived cap samples, starting states and corrected coefficients belong to the runtime artifact. They are not Git inputs.

## What the two solves change

The exact continuous representation remains the whole closed angular primitive

$$X(s,q)=r(s)\partial_q^{-1}T(s,q)+c(s)e_z,$$

with the unit tangent and even angular modes of the preceding construction. The first fit has three angular modes and18 cubic spline cells. It holds the original radial metric fixed and acts directly on the two previously missing physical Gram entries, using two reweighted least-squares solves. Its second-order waist constraints and actual position blend to the cap are retained.

The second fit uses five angular modes and20 cells, and also varies a radial spline whose first two endpoint jets vanish. This selects a **new** metric $ds^2+r(s)^2dq^2$. It is not a refinement of the first fixed metric. The actual positions, both first derivatives, all three second derivatives, the full relative Gram eigenvalues, the two principal curvatures and the centered radius enter the new local minimax step. The pole-to-shoulder blend is included in those same physical quantities; its curvature is not replaced by the unblended ring's curvature.

The step uses colored complex derivatives, an exchange of actual inequality rows, a linear minimax subproblem, and a backtracking check of the original nonlinear quantities. The independent audit uses96 angular nodes and257 radial nodes, plus50 inner cap rings. An optimization grid and a later sampling grid do not themselves supply continuous enclosures.

## Actual complete cold run

The entire generator and both solves actually ran from the independent parameters. After the host reset, the complete cold run was repeated and reproduced the final displayed values.

| Actual evaluated design | Material lower bound / centered diameter | Curvature product | Relative Gram |
|---|---:|---:|---:|
| Three modes, original radius held fixed | .20201436410784587 | 9.99842126390243 | .023340212787728465 |
| Five modes, newly selected radius | .20305220127589427 | 9.952650732690792 | .010775625331749694 |

The second map has sampled centered diameter2.327750155453706, minimum normalized area .9950233936210205, and waist odd second-jet discrepancy about $2.27\,10^{-13}$. The material witness uses the original whole mirrored labels and all ambient orthogonal motions, including reflections. The geometric values remain sampled; the complete corrected body's nonlocal reach has not been proved. Pure material phase shift of this static image still has $\delta_E=0$.

## Which part of the error a new longitudinal metric can remove

A separate diagnostic keeps the **same five-mode physical map** and allows an arbitrary positive longitudinal value $h(s)^2$ in the comparison tensor $h(s)^2ds^2+r(s)^2dq^2$. With

$$A=|X_s|^2,\quad B=\langle X_s,X_q/r\rangle,\quad C=|X_q/r|^2,$$

the pointwise two-sided matrix bound of size $\varepsilon$ implies, when $1-\varepsilon<C<1+\varepsilon$,

$$\frac{A+B^2/(1+\varepsilon-C)}{1+\varepsilon}\le h^2\le
\frac{A-B^2/(C-1+\varepsilon)}{1-\varepsilon}.$$

This follows directly by applying the two $2\times2$ positive-semidefinite Schur complements to $(1+\varepsilon)g-G$ and $G-(1-\varepsilon)g$. Intersecting these intervals over the sampled angles and bisecting $\varepsilon$ gives the best possible sampled error when $h$ is independently free on each ring. It does not construct a smooth common $h$ or alter the physical surface.

On the same final96-angle map, that lower optimization value is .010133315588606716. The maximal normalized cross entry is .00958028566, whereas the maximal angular diagonal error is .00014360201. Taking an angular mean for $h^2$ instead gives the worse value .012733608825698727. Thus merely changing longitudinal metric values removes about six percent of the current error, leaving a real angular physical defect near one percent. Joint changes to the actual map remain necessary.

The same audit isolates about .00004735 of best longitudinally adjusted error on the unchanged inner cap evaluation. That is already above ppm. The continuing input must repair or increase the accuracy of the cap representation as well; it cannot treat the current cap as an exact immutable oracle and claim eventual sub-ppm convergence.

## Continuous and completion gaps

The radial cubic splines are $C^2$, the position blend has vanishing first and second endpoint jets, and the mirror conditions are imposed on the actual position construction. However, the implemented angular primitive is a finite FFT quadrature; the ideal unit tangent has an infinite Fourier series. The physical derivative rows and the finite evaluated position primitive therefore require a truncation estimate before being treated as exact derivatives of one continuous evaluated map. The cap is obtained by numerical frame integration and interpolation, and the radial second derivative currently uses a centered difference. The earlier continuous construction note identifies the exact integrals and ODEs these approximate. Neither source claims that a small finite optimization residual alone pays these analytic errors.

The public workflow visible-larger-6b811939-tangent-spline.yml runs this complete chain and preserves its actual outputs. Its result is recorded only after the returned log is read. The new design must still achieve the entire common metric, continuous geometry, all-time reach, positive image displacement and frozen-input solver refinement on one closed family. No conditions from a different certified cap or a different closed comparison body are imported.

## Independent public cold replay

The complete returned log of [run47727408701](https://github.com/Rogerhu12/math-research-public/actions/runs/47727408701), job146328754317, has now been read. Source commit is `c81a97c017adf604471b80a61c08d62a9116fa38`. The public runtime used Node22.23.5, Python3.12.16, NumPy2.3.5 and SciPy1.17.0. It regenerated the cap, the coarse state and both physical spline designs; no prior fitted array was supplied.

The three-mode map reports relative Gram .02334021278616233, material ratio .20201436410784793 and curvature product9.998421263902326. The new five-mode map reports relative Gram **.010708197761406746**, material ratio **.20307360945309347**, curvature product **9.950060422306633**, centered diameter2.327504762229359 and minimum normalized area .9950443243933338. The public linear-program choices differ slightly from the native run; their final physical values are recorded separately, without claiming byte-identical fitted states.

On this public five-mode map, the sampled per-ring longitudinal optimum is .010084086691674378; maximal cross entry .009564537378135618, angular diagonal error .00014719362471393715, and h lies between .9994931937739598 and1.0005212604936278. The unchanged inner cap still has best error .00004734968855080185. Thus the same actual source independently reproduces the cap and shoulder bottlenecks. The new analytic-cap branch changes this input before continuing.

Artifact16020227479 is268380 bytes; its uploaded ZIP SHA256 is `1c3619fc743543e7d5d29439e622387b3fc2a04d2af92c7d302cd61036f176a0`. Its derived runtime arrays remain outside Git. The log was returned in full; these artifact bytes have not yet been independently downloaded locally. The result remains a failed common-metric design at the required tolerance.
