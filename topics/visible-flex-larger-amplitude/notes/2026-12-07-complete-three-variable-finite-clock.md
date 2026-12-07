# Complete physical finite-clock design on the torus

2026-12-07 · Astra-larger-6b811939-20261207. This is a complete numerical design formulation and an actually checked initial input. It does not yet give a common-metric flex, the requested amplitude, positive image displacement, or a continuous reach certificate.

## One whole periodic movie

The full source is [larger_torus_finite_clock.py](../computations/larger_torus_finite_clock.py), first saved publicly at commit ea1819445f15fd1d569b0a73b7474164336b83dd while the native host was offline. Its imports are the published complete larger_torus_smooth_step.py, larger_torus_spectral_chord.py, larger_torus_exact_step.py and their original cubic-seed chain. The independent input is contact_cubic_torus_seed.py. No private array or omitted correction map enters the computation.

On the material torus define

$$Y_u(s,q)=Z(s,q+u/4,u),\qquad 0\le u\le2\pi.$$

The actual Cartesian map $Z$ is periodic in all three variables. Thus the entire maps, and all spatial jets, satisfy $Y_{2\pi}=Y_0\circ\psi$, where $\psi(s,q)=(s,q+\pi/2)$. Repeating four such steps gives one pointwise periodic movie. This is a structural identity for every coefficient vector, not an endpoint collocation condition. The grid computes all three actual spatial Gram entries. Their continuous Fourier support must satisfy $m+4k=0$ to give one metric on the material movie; the exact Fourier projection $P$ implements this transport equation.

The real cylindrical basis uses $R,Z$ cosine atoms and tangential sine atoms with phase $2j\theta+ku$. For $j>0$ it retains **both signs of $k$**. Only the joint reflection $(\theta,u)\mapsto(-\theta,-u)$ is built in; a separate angular reflection at every time is not assumed. The spatial symmetry $(s,\theta)\mapsto(-s,\theta+\pi/2)$ gives the order-four orthogonal rotoreflection $A=R_z(\pi/2)\operatorname{diag}(1,1,-1)$. Its determinant is $-1$; the simultaneous material reflection reverses orientation too, so the outward normal transforms by the same $A$. The zero-angular sectors remove duplicate or zero columns. Cartesian derivatives retain the derivative of the moving cylindrical frame, including every mixed second derivative used by the physical curvature constraints.

With orders $(n_s,n_q,n_t)$, the main grid is $(2(2n_s+1),8n_q,2(2n_t+1))$. These sizes resolve the full quadratic Gram products without aliasing. The independent reported evaluation uses oversampling factor three. A finite sample is still not a continuous error bound.

## The metric actually being designed

Let $P_4$ be the conjugate Fourier pair $(m,k)=(4,-1),(-4,1)$ and put $P_f=P-P_4$. The complete residual is

$$ (I-P_f)G-G_4^*, $$

for **each** of $G_{ss},G_{s\theta},G_{\theta\theta}$. Here $G_4^*$ is the actual initial endpoint's complex $m=4$ coefficient, transported as $\exp(i(4\theta-u))$. The cross entry's imaginary coefficient is retained. Deleting it would change the fixed-metric problem.

The candidate common metric is $\bar G=P_fG+G_4^*$, evaluated at $u=0$ in the material chart. Positive definiteness is checked on the evaluation grid. Other resonant coefficients remain free design variables. Increasing the resolution while these coefficients remain free is **a new design**, not the README's fixed-$g$ refinement. A successful future design must freeze the entire continuous $\bar G$, not only its fourth harmonic.

The cold seed is $X+\epsilon Y$ at $u=0$, with the true second-order $m=4$ correction added as the difference of its static and transported modes. That difference vanishes at both endpoints and pays the desired metric transport to second order. It does not solve the remaining nonlinear equations. The input is the independently specified contact-corrected cubic meridian; the strict parameter box in R1367 belongs to a different input and is not borrowed here. The old cubic mean correction is not silently imposed as part of the target metric.

A nonzero $G_4^*$ prevents a static axially invariant $Z$ from satisfying these equations. It alone does not prove that the full intrinsic isometry group is finite, nor that images at two times are incongruent. The existing neighboring [finite intrinsic symmetry result](../../visible-flex-new-mechanism/results/finite-intrinsic-symmetry-makes-nonzero-material-motion-an-unmarked-shape-change.md) supplies a later implication once its hypotheses are paid on an actual successful metric. It is not a new result here. This analytic Fourier branch cannot insert an exactly rigid open portal into a nonrigid movie: a componentwise analytic identity on an open material set extends to the whole connected torus. The piecewise $C^2$ sphere branch has a different regularity class and is not subject to that identity argument.

## Higher temporal harmonics are a real requirement

Remove the one common ambient rotation $R_z(\tau)$ and write the full repeated time as $u=4\tau$. An atom then has actual temporal index $\ell=2j+4k$. The naked first- and second-order seed has only indices $0,2,4$. The neighboring [two temporal harmonics rigidity result](../../visible-flex-new-mechanism/results/R940B-rigidity-of-closed-isometric-surfaces-with-two-temporal-Fourier-harmonics.md) rules out promoting such an exact two-harmonic closed movie to a nonrigid isometric solution. The full current basis includes $6,8,10$ and, at the next order, further indices. These coefficients are genuine unknowns, so the two-harmonic theorem does not exclude the full search space.

The material_differential_spectrum routine sums the complete complex spatial derivative fields at each true time frequency before computing their Parseval energies. Its two independent analytic atom checks give $\sqrt{3/2}$ for $R=\sin s\cos(2q+6\tau)$ and $\sqrt2$ for $Z=\cos(2q+2\tau)$, to machine precision. The diagnostic reports which higher harmonics the actual iterate uses; declaring them in the basis is not evidence of a flex.

## Geometry and the material witness

The full principal-curvature, centered-ball, area, and actual normal-chord constraints are inherited from the complete physical solver. The $C^1$ positive-part width is $10^{-6}$; it makes the zero-penalty set stricter and leaves all physical metric equations unchanged. Actual normal-chord exchange compares only points at the **same time**. It uses a whole quarter angular source sector, because the old eighth-sector reflection is unavailable for a general movie. Every target point is retained. Sampled diameters are reported separately for each time; they are lower bounds on the continuous diameter, while twice the maximum centered radius is the sampled centered-ball proxy used by the current objective. Neither is yet a certified continuous $D_0$.

At $u=0$, the four fixed labels $((-1)^j s_*,j\pi/2)$ have images $A^j(a,0,c)$ and quarter-shifted images $A^j(0,b,d)$, $j=0,1,2,3$. Both centroids vanish; the cross-covariance singular values are $|ab|/2,|ab|/2,|cd|$. The exact all-$O(3)$ RMS lower bound is

$$\sqrt{(|a|-|b|)^2+(|c|-|d|)^2}.$$

The minimax material displacement is at least this value. It includes all ambient reflections. The initial optimizing label is then frozen. Warm continuation preserves that label, its floor, the area floor, the gauge target and the full pinned metric Fourier function; newly introduced coefficients are exactly zero. Repeating clock cycles does not multiply this material bound.

## Actual native checks and continuing public run

The complete $8\times4\times1$ operator check passed. The actual $96\times4\times1$ input has 3,087 independent coefficients and physical grid $386\times32\times6$. Its full directional relative errors at steps $10^{-7},10^{-8}$ are $5.41958\,10^{-11}$ and $5.34478\,10^{-10}$; the full adjoint relative error is $1.00730\,10^{-14}$. The off-transport target Fourier coefficient, normalized by the angular and time grid size, is $2.96060\,10^{-16}$. The test requires two consecutive successful steps and the original $10^{-5}$ threshold.

For $\epsilon=.01$, this actual initial map reports:

| Quantity | Actual sampled value |
|---|---:|
| Whole-movie relative Gram error | $2.636055224361352\,10^{-5}$ |
| Maximum absolute principal curvature | $3.587158203005194$ |
| Initial centered diameter proxy | $2.749930621944478$ |
| Curvature times initial proxy | $9.86443618820331$ |
| Minimum area density | $.21091992235578527$ |
| Minimum target determinant | $.044487213935868956$ |
| Four-label material lower bound | $.01587147466141664$ |
| Bound divided by initial centered proxy | $.005771590939335738$ |
| Minimum sampled normal-chord radius | $.2788610270889331$ |
| Pinned metric magnitude | $.0009197247201902068$ |

These numbers show a small nonstatic movie input with sampled thickness room. They do not pay the macroscopic requirement. The reported change in co-moving positions, $.00017146899485558835$, is not a distance modulo all ambient motions and is not called $\delta_E$.

The native full solve actually saved its initial and every fifth accepted-iteration checkpoints. Its fifth and tenth costs were $1.9528391444292763\,10^{-9}$ and $1.949425532327234\,10^{-9}$. The host reset then returned actual exit137; no terminal physical success is asserted. The public workflow visible-larger-6b811939-finite-clock.yml runs an actual partial-fetch pull and immediate rule differences, the same full operator check, the $96\times4\times1$ correction and then $96\times5\times2$ with zero extension. Complete iterates and logs are Actions artifacts, not Git data. Public success and physical results will be recorded only after the full returned logs are read. The task remains the same whole closed family with a fixed metric, macroscopic displacement, image change, uniform reach, and genuine fixed-input refinement.

## Recovered tenth-iteration state

After actual exit137, the saved tenth-iteration checkpoint was independently evaluated with the complete published three-variable map. Its sampled relative Gram is1.1552917174939592e−6, curvature product9.864808120759896, minimum target determinant .04448905606406595 and material ratio .005771749987442315. True material differential L2 amplitudes at indices0,2,4,6,8,10 are respectively1.2535384903123297, .009417376441805018, .0001424284019927954, 5.162629428156265e−6, 1.7194591790064047e−8 and9.77192035413634e−10. This is a recovered nonterminal iterate, not an optimization success, continuous estimate or macroscopic example. Ordinary CLI commit aa22a3a6e4579a80c5915cd94934e4be1df3e189 has published the full public continuation after six immediate pull/rebase attempts; every actual root/topic/definition README difference was empty.

## Input compatibility now being corrected

The [third-order compatibility note](2026-12-07-finite-clock-cubic-compatibility.md) distinguishes the raw transported mode2 return from the mean-corrected static cubic return. The old static mean cannot cancel a different time Fourier coefficient. The continuing normal-profile input changes the pinned metric design and tests all four real cubic radial returns; it is not presented as refinement of the old target. The actual contact meridian is numerical and does not inherit R1367’s different strict parameter enclosure.


## Returned public full computation, 2026-12-07

The actual push run [47726879463](https://github.com/Rogerhu12/math-research-public/actions/runs/47726879463), job146327095814, completed successfully. Its rule check actually pulled `aa22a3a6e4579a80c5915cd94934e4be1df3e189`; root, topic and definition README differences were empty. The returned physical records, solver termination records and artifact identities were read. The first $96\times4\times1$ stage used two passes of35 evaluations. Its final independent fine-grid relative Gram error was $1.152953492745184\,10^{-6}$. Zero extension to $96\times5\times2$ preserved the same prescribed transported mode, while the other resonant metric coefficients remained free design variables. Two further passes of30 evaluations gave a fine-grid relative Gram error $8.643769562495588\,10^{-7}$, sampled $C D_0=9.860425926087304$, initial centered diameter proxy2.749956591028375, four-orbit lower witness .015864719099274744 and ratio .005769079828762666. The fine normal-chord sample was .27885478970903466. All four solves ended with status0 at their evaluation budgets; the last optimality was .00015204541263261838. Job success is not nonlinear convergence or a continuous geometric certificate.

Artifact16021618542, 124198 bytes, has ZIP SHA-256 `1564a6d883b7c2d2d4fb46c8ac584119c11d357f39dd7dc5244c95fd36e9e22e`. It was actually downloaded, its ZIP hash checked, and the files extracted. The first and second actual NPZ words have hashes `d2a2a53543059e378613cf5c45316e82cd71393b8c267ccca6535eff1211bc60` and `f2c8042239c3eb4df9f020564f024ce11ad2e88d3f508950cddc8a8011405bdd`. Their full runtime states remain artifacts. This gives a numerical sub-ppm candidate only: the motion is still small, no global reach or positive image separation has been proved, and changing the free resonant coefficients is not refinement against one frozen entire metric.
