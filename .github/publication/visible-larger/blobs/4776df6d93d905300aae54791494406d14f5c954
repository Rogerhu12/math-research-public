# R1233 / Run157. A joint curved-cap world BVP with one frozen metric

Status: **prepared full input and executable source; no scientific execution or
numerical success is claimed in this record.** This is a new input. The older
Run156 continues independently on the R1217 planar-portal annulus problem.
Run157 starts from the actual nonplanar R1228 band and solves whole curved caps.

The three scientific files are `r1233_world_geometry.py`,
`r1233_joint_solver.py`, and `r1233_world_audit.py`, all under
`topics/visible-flex-larger-amplitude/scripts/run157_curved_caps/`.
The adjacent original computation records are
`computations/run157-curved-cap-parameters.json` and
`computations/run157-curved-cap-request.json` within this topic. The request
contains the complete Git blob, byte count and SHA256 identities of all three
scientific files, this contract and the original parameter file. The immutable
scientific checkout is separately named in every public dispatch; the request
itself is identified by that checkout and by its observed whole-file hash.
Every run records actual package/wheel versions, public Actions run and attempt,
original parameter manifest, and every continuation checkpoint. There is no
local scientific run and no reduced-budget preflight.

## 1. What a successful candidate would and would not pay

The sought object is a strong spatial C2 family on one closed material sphere,
with the three Gram entries approaching one fixed rotational metric through
actual refinements. The two prescribed scale-free requirements remain
material displacement at least .2D and all-time global reach at least .1D.
Distinct closed images, including after every reflected or proper Euclidean
motion, must be proved as well.

This packet does the complete declared **candidate computation and whole-world
numerical audit**. It does not contain an interval inverse for the nonlinear
BVP, a continuous all-angle/all-time error certificate, or an a posteriori
global reach theorem for an as-yet unknown numerical solution. A finite
collocation residual, decreasing sampled errors, and the infimum of a finite
normal-chord table do not supply those assertions. Every audit JSON leaves
these gates explicitly unpaid. Even a very small returned residual is not
topic completion.

That distinction does not excuse an incorrect finite geometry. Every valid
finite coefficient vector below already defines an entire closed C2 world
map, with actual common mouth two-jets and two regular Cartesian poles. The
three induced Gram entries are evaluated on that actual map. A Gauss movie,
cap Cauchy data, an unclosed integrated frame, or a collapsed sampled rim is
never substituted for the world surface.

## 2. The exact anchor and the fixed nonzero shape window

Fix the R1228 input A=9/5, B=1, L=37/20 and

\[
 h(u)=\sqrt{A^2\cos^2u+B^2\sin^2u},\quad
 f_0=\frac1{2\pi}\int_0^{2\pi}h(u)\,du,\quad
 \rho=A^2B^2/h^3,
\]
\[
 J(u)=\int_0^u(h-f_0)\,du+h'(u),\quad
 p_0=(J(u+\pi/2)-J(u))/L,\quad
 k_0=(J(u+\pi/2)+J(u))/(2f_0).
\]

Thus the anchor clocks are
\(q_{0,1}=u+k_0\mp Lp_0/(2f_0)\), exactly the two R1228 clocks.
The fixed anchor angle is the odd, anti-quarter solution

\[
 \theta''=(1-\theta'^2)\frac{p_0\cos\theta-\sin\theta}
                                  {\cos\theta+p_0\sin\theta},
 \qquad \theta(0)=\theta(\pi/2)=0.
\]

Its numerical representation is built once at each declared stage/angular
precision and saved atomically as the authoritative `anchor_state.npz`.
Every checkpoint binds the actual archive hash, coefficient hash and `ap.hex()`.
A resumed worker loads those same actual floating coefficients and cannot
reconstruct a new anchor around an old state. A new stage carries forward the
original seed's actual first-p observation exactly; it still computes and
records the independent quadrature observation for comparison. The mathematical
anchor is not changed. The spectral Newton construction always
executes its three full levels 32, 64, and the stage's listed anchor order,
with 32 Newton iterations per level, ten line trials per iteration, and the
declared independent angular residual grid. These are input construction steps
inside the full public run, not a small separate experiment.

Write T in [0,1] for movie time and fix once

\[
 \varepsilon_{\rm mov}=1/1024.
\]

Let \(a_p\) be the sine-two Fourier coefficient of \(p_0\), computed by the
specified 32768-point quadrature. The allowed bank fields are

\[
 p(u,T)=p_0(u)+\varepsilon_{\rm mov}T
       \left[-a_p\sin2u+\sum_{\substack{n\ge3\\n\ {\rm odd}}}
                       p_n(T)\sin2nu\right],
\]
\[
 k(u,T)=k_0(u)+\varepsilon_{\rm mov}T
             \sum_{\substack{n\ge2\\n\ {\rm even}}}k_n(T)\sin2nu,
\quad
 \theta(u,T)=\theta_0(u)+\varepsilon_{\rm mov}T
             \sum_{\substack{n\ge1\\n\ {\rm odd}}}d_n(T)\sin2nu .
\]

The complete permitted Fourier sectors grow at every declared refinement.
Only the first p observation is fixed along the window. The other two clocks
and the angular frame may adjust to solve the same-metric whole problem.
Fixing the complete preselected ellipse-clock curve at every T would impose
additional, unproved compatibility conditions. This input avoids imposing
those extra conditions while retaining the actual R1228 macro mouth at T=0.

The window is never reduced on a failed stage or a refinement. The cap center
parameter, all cap coefficients, and the bank corrections use the same time
basis: a base value plus \(\varepsilon_{\rm mov}T\) times a Chebyshev polynomial.
This rescales unknowns; it does not allow the metric to depend on time.

## 3. An actual closed band at every finite coefficient vector

Set Z=-theta', ell=sqrt(1-Z^2),

\[
 n=(\cos u,\sin u,0),\quad T_h=(-\sin u,\cos u,0),\quad
 P=-Zn+\ell e_z,
\]
\[
 Y=\cos\theta\,T_h+\sin\theta\,P,\quad
 X=-\sin\theta\,T_h+\cos\theta\,P,\quad R=X+pY.
\]

The ideal exact band has a midpoint curve satisfying
\(C'=f_0(1+k')Y\) and
\(F_b(w,u)=C(u)+(w-L/2)R(u)\).
For a finite candidate C is the explicitly specified finite Fourier
antiderivative of that velocity. The projection keeps

\[
 C_x=\sum_{n\ {\rm odd}}a_n\cos nu,\quad
 C_y=\sum_{n\ {\rm odd}}\sin(n\pi/2)a_n\sin nu,\quad
 C_z=\sum_{n=2\bmod4}c_n\cos nu.
\]

The coefficients are the average of the compatible x and y velocity
coefficients divided by n, and the z sine velocity coefficient divided by -n,
exactly as in the source. Frequencies through 4 nm+1 are retained and the
velocity is sampled on the fixed power-of-two grid at least max(512,16 nm+64).

For A_world(x,y,z)=(-y,x,-z), the actual formulas therefore give

\[
 C(u+\pi/2)=A_{\rm world}C(u),\quad
 R(u+\pi/2)=-A_{\rm world}R(u).
\]

The finite band closes in space and has the exact quarter relation. It is not
called exactly flat when theta has an ODE residual or the C antiderivative has
a truncation residual. Its actual world derivatives, including those residuals,
are used in all three band Gram entries.

Its material clock is

\[
 q=u+k(u,T)+(w-L/2)p(u,T)/f_0.
\]

Both endpoint clock derivatives must remain positive. The source includes
trial guards, but an accepted candidate must have no guard active. In
particular it must have both clock derivatives above .12 and |theta'| below
.94 on the declared grids before it can be a promising candidate.

## 4. One radial metric, designed once

Use cap coordinate r in [0,1], starting at the actual band mouth. To distinguish
it from the angular u above, call it r in this record; the source calls this
cap coordinate `u`. Its prescribed orbit radius is

\[
 f(r)=f_0(1-r^4).
\]

The metric being designed is

\[
 g_{\rm cap}=\alpha(r)^2\,dr^2+f(r)^2\,dq^2.
\]

Put c=9/10, let \(b(r)=\exp[-r^2/(c^2-r^2)]\) below c and b=0 at and above c,
and set

\[
 {\cal A}(r)=a_0+r^2\sum_{j=0}^{23}a_j T_j(2r/c-1),\quad
 \kappa=\exp(\mu),
\]
\[
 \alpha=-f'\sqrt{1+\kappa^2 f^2}
                  +f_0b(r)\exp{\cal A}(r).                 \tag{1}
\]

This is positive; it has alpha'(0)=0 and alpha(0)=f0 exp(a0).
The mouth has f'=f''=0. On the entire last tenth the metric is exactly the
regular polar paraboloid metric

\[
 (1+\kappa^2 f^2)\,df^2+f^2dq^2 .
\]

The free profile can contain negative-curvature pockets. There is no
assumption that a positive cap alone admits the required macro deformation.
The twelve starting profiles are precisely the product

- a0 in {-1.2,-.6};
- kappa in {.15,.30,.60};
- bump in {1,2.5}.

Their 24 Chebyshev coefficients are the specified 96-node projection of
\(-1+{\rm bump}\exp[-((r-.68)/.12)^2]/.68^2\). All twelve are original
full-budget designs, not sequential small searches.

Once the twelve D3 outputs exist, the one stated selection rule chooses a
candidate and writes `frozen_metric.json`. Every coefficient is stored by its
exact float hex string, with a descriptor and SHA256 hash. From that point
none of a0, mu, the 24 profile coefficients, f0, c, L, or the movie window may
change. The F stages set the metric's Jacobian columns to zero and replace
the metric tensor with the saved values at every evaluation. A changed
source identity or metric hash rejects continuation.

Here g is fixed in the material angle q. Evaluating a cap in the convenient
time-dependent chart \(q=q_1(u,T)\) gives
\(\alpha^2dr^2+f^2q_{1u}^2du^2\). This coordinate pullback is not a new
time-dependent target metric.

## 5. Whole cap charts and the actual mouth two-jet

Let Gamma=F_b(L,u,T), and let \(F_w,F_{ww}\) be its actual derivatives with w
taken at fixed material q. They are computed from C,R,p,k and their real
angular derivatives, including the first three derivatives of R. No equation
such as \(F_{ww}=p^2cN\) is assumed for a finite candidate.

The cap's boundary term is

\[
 \chi_b(r)\left[\Gamma+\alpha(0)rF_w+
                     \tfrac12\alpha(0)^2r^2F_{ww}\right].
\]

Here chi_b is exactly one through r=.08 and exactly zero from .28 onward,
with the fixed flat smooth transition in the source. The outer free term is
a Chebyshev radial polynomial times
\[
 \chi_o(r)\frac{(r/.2)^3}{1+(r/.2)^3},
\]
where chi_o is one through .72 and zero from .92 onward. It has arbitrary
allowed reflection/half-turn Fourier coefficients: cos odd modes in x,
sin odd modes in y, and cos even modes, including the mean, in z.

The outer term and its first two radial derivatives vanish at r=0. The inner
term vanishes on a neighborhood of that boundary. Hence the actual finite
cap has Gamma, alpha(0) Fw, alpha(0)^2 Fww as its radial position/two-jet,
and differentiation along the whole actual rim gives the mixed and angular
jets as well. Because alpha'(0)=0, this is exactly the two-jet required by
the change from band arclength to cap coordinate. The second cap is the
congruent A_world image with material quarter shift. The entire seam is C2,
not just a finite list of boundary positions.

The trial quotient guard q1'>=.05 is purely numerical protection during
line searches. A valid finite world map uses the unguarded formulas. The
audit reports the guard condition explicitly.

## 6. A genuine curved Cartesian pole, including the m=2 center

The inner cutoff is zero through r=.48 and one from .70 onward. Let
\(R=f(r)\), let q be the canonical material angle, and write

\[
 c_\eta=\sqrt{1+\eta(T)^2},\qquad
 P_\eta=
 \left(R\cos q,R\sin q,
 z_p(T)-\frac{\kappa R^2}{2}
                  [c_\eta-\eta(T)\cos2q]\right).
\]

This uses the reflection-compatible part of the true R1229 pole center.
It is not a flat-pole decay boundary condition. In Cartesian tangent
coordinates the inward pole second form is

\[
 \kappa\begin{pmatrix}c_\eta-\eta&0\\0&c_\eta+\eta\end{pmatrix},
 \qquad \det=\kappa^2.
\]

The remaining inner x/y terms are regular Cartesian disk modes of minimum
total degree three, and the remaining z terms have minimum degree four.
Concretely they are
\(\xi^d P_j^{(0,d)}(2\xi^2-1)\cos mq\) or sine mq,
where xi=f/f0, d=max(m,3) for the odd x/y modes and d=max(m,4) for the even
z modes. In each case d-m is even. Each is a real Cartesian polynomial.
Multiplication by the fixed cutoff does not alter any polar jet.

Thus there is one actual pole point, one actual tangent plane, and the stated
positive definite m=2 pole tensor, before any numerical convergence. The two
poles are at (0,0,+zp) and (0,0,-zp). No Fourier-dependent limiting pole,
unpaid frame holonomy, or post hoc collapsing operation is present.

In the exact common-metric limit, the GC forced means have their usual
physical form. For physical II entries (L,M,N),

\[
 (f^2\overline M)'=0,\qquad
 (f\overline N)'=f'\overline L,
\]
\[
 \overline M=0,\qquad
 f(r)\overline N(r)=-\int_r^1 f'(\zeta)\overline L(\zeta)\,d\zeta .
\]

The mean angular form is not an extra free cap bank. The audit reconstructs
actual II from the world derivatives, takes angular means with measure
q1' du, and reports both the f^2 mean-M defect and the complete mouth
mean-N balance. These diagnostics are not substituted for the world Gram
equations.

## 7. The physical nonlinear residual

On the cap chart (r,u), the solver uses exactly

\[
 E_{11}=|F_r|^2/\alpha^2-1,\quad
 E_{12}=(F_r\cdot F_u)/(\alpha f q_1'),\quad
 E_{22}=|F_u|^2/(f^2q_1'^2)-1 .
\]

All three actual band Gram entries at fixed q are included as well. The
omitted polar coordinate endpoint is covered algebraically by the regular
Cartesian representation, not treated as a small deleted disk.

For conditioning, the time residual is represented by its value at T=0
and \([E(T)-E(0)]/\varepsilon_{\rm mov}\) at the other declared time nodes.
The unscaled physical errors are always reported separately. The window
is not changed by this conditioning.

All inequality penalties have zero cost in their permitted region:
clock derivatives >=.12; |theta'|<=.94; .025<=kappa<=2.35;
absolute pole height <=1.99; actual cap radius <=1.99;
nonnegative cap vertical speed; pole operator curvature <=2.40.
They are search constraints, not proved all-point bounds. The program does
not equate satisfying them on nodes with global embedding or reach.

The world unknowns include the whole outer and inner cap coefficients, the
true pole height and m=2 center at every time, and the full permitted band
correction sectors. The radial metric variables are free only in D1--D3.

## 8. Original complete numerical budgets

| Stage | Radial order nr | Angular count nm | Time order nt | Anchor modes | Outer iterations | LSMR ceiling | Metric |
|---|---:|---:|---:|---:|---:|---:|---|
| D1 | 12 | 12 | 3 | 96 | 96 | 64 | free |
| D2 | 24 | 24 | 4 | 128 | 128 | 96 | free |
| D3 | 40 | 40 | 5 | 160 | 160 | 128 | free |
| F1 | 56 | 56 | 6 | 192 | 160 | 160 | frozen |
| F2 | 72 | 72 | 7 | 224 | 192 | 192 | frozen |
| F3 | 88 | 88 | 8 | 256 | 224 | 224 | frozen |

All twelve seeds execute D1, D2 and D3. The chosen seed then executes all
three F stages. The outer iteration counts are actual counts, not loose
upper bounds permitting a low-budget substitute. LSMR may satisfy its own
declared backward-error tolerance before its ceiling; this does not reduce
any nonlinear-stage budget.

Each solve grid has 2 nr+5 radial Chebyshev midpoint nodes,
4 nm+8 equally spaced full-circle nodes,
2 nt+5 Chebyshev-Lobatto time nodes including both endpoints, and nine band
meridian nodes. The independent stage holdout doubles both spatial counts,
shifts the angle by .314159 of one mesh interval, uses 2 nt+9 time nodes,
and uses seventeen band meridian nodes.

At F3 this is the original full 181 by 360 by 21 cap solve grid, not a
lower-dimensional Fourier-multiplier test. It is represented by all growing
world basis coefficients. The solver never declares a finite mode cutoff an
infinite-bank inverse.

A full residual is evaluated in radial blocks of 24. Every block uses the
original full angular/time grid and the original global normalization;
common band and scalar terms occur in exactly the first block. Jv is the
concatenation of the block products. VJP is the sum of all transposed block
products. Only one reverse graph is kept in memory at a time. This changes
storage, not the objective, the grid, the precision, or the original budget.

## 9. Optimizer, deterministic freeze, and automatic continuation

The solver uses float64 Torch forward JVP and reverse VJP with a SciPy
LinearOperator and LSMR. There is no dense Jacobian. The coefficient
preconditioner is fixed by the source. Each nonlinear step has ten
backtracking trials. The trust/damping update, LSMR forcing rule and initial
trust/damping values are fixed in the source, not tuned after a small run.

The public package environment is fixed to Python 3.12.14 with numpy 1.26.4,
scipy 1.13.1, torch 2.5.1+cpu, and matplotlib 3.9.2. The public producer checks
its actual Python version and the exact original pip argument list before
science. The actual `pip --report` retains wheel download URLs and archive
hashes; every scientific stage also records complete installed versions. Use at most four Torch/BLAS threads. No credential belongs in any
of the source files, parameter manifests, output artifacts, or commits.

One execution worker performs exactly 32 nonlinear steps, atomically saving
its complete state and best state after every step. The next worker resumes
the same stage and coefficients, with the same source identity and metric
hash, until the full original count is reached. A worker boundary is not a
scientific stopping point. Its status is CONTINUE_FULL_DESIGN or
CONTINUE_FROZEN_REFINEMENT. No input can be selected and no candidate can
pass at that boundary.

The root coordinator must arrange automatic public Actions continuation
after every incomplete worker, including a runner-timeout interruption.
It must preserve the checkpoint artifact, restore it without mutation,
and resume the remaining declared count. Do not rerun a complete stage
merely to fill a time slot and do not replace an incomplete stage with its
last progress report.

The executable commands are:

```text
python topics/visible-flex-larger-amplitude/scripts/run157_curved_caps/r1233_joint_solver.py design --seed 0 --out run157/designs/seed-00
# Repeat the same command automatically until design_complete.json exists.
# Do the same complete process for seeds 1 through 11.
python topics/visible-flex-larger-amplitude/scripts/run157_curved_caps/r1233_joint_solver.py freeze --design-root run157/designs --out run157/frozen
python topics/visible-flex-larger-amplitude/scripts/run157_curved_caps/r1233_joint_solver.py refine --frozen run157/frozen --out run157/refinements
# Repeat the exact refinement command automatically until refinement_complete.json exists.
python topics/visible-flex-larger-amplitude/scripts/run157_curved_caps/r1233_world_audit.py --frozen run157/frozen --refinements run157/refinements --out run157/audit
```

Freeze requires the twelve complete D3 states, matching the original
manifest and source. Selection minimizes the complete independent holdout
maximum Gram error plus 100 times the maximum stated clock/frame/radius/
vertical/pole-curvature violation; ties use the lower seed number.
The complete ranking is saved. If all candidates are poor, the selected
state is still a recorded failed attempt; its subsequent frozen refinements
do not make it a successful solution.

The completed freeze cannot be overwritten by the same continuation. The
selected original anchor is copied first, the full `frozen_input.npz` is
atomically written and verified second, and `frozen_metric.json` is atomically
written last as the completion marker. A restart before that marker finishes
the same selection; a restart afterwards verifies and reuses all original
bytes. The complete ranking explicitly records every D3 hard gate, its Gram
threshold and trial guards. If the selected attempt fails, its status is
`BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT`. Every later stage
checks the descriptor hash, the actual coefficient bytes, original source,
manifest, seed, stage, full budget count and actual saved anchor. This includes an actual cap profile, not merely the
three band constants. The saved metric descriptor refers to exact symbolic
f0 and the exact stored real design coefficients; finite arithmetic
approximations of its evaluations are reported as such.

## 10. Complete whole-world numerical audit

The independent A1 audit uses 96 cap meridian nodes, 384 full-circle nodes,
33 times, and 40 band Gauss nodes. It is applied to F1, F2 and F3 on this
same common grid. The A2 audit of F3 uses 160, 640, 65 and 64, respectively.
All physical components are measured; no mean, axis value, or handpicked
mode replaces a full grid.

The audit reports actual area, signed volume, complete Willmore integral,
central second moment, both caps' and band's operator-curvature samples,
whole actual mouth bending energy, and both forced-mean diagnostics.
It compares the two independent spatial quadratures at both time endpoints.
A nonzero-looking scalar difference is labelled observed, not a validated
interval separation.

The normal-chord budget is fixed independently: 17 times; 33 cap meridian
nodes; 192 full-circle nodes; and 17 band meridian nodes. The true shared
rim indices and single polar vertices give one whole closed mesh.
Every ordered pair of distinct vertices is evaluated, in row blocks of 128,
and the exact count n(n-1) is checked at every time. Squared chord lengths and
normal dot chords are accumulated from coordinate differences directly, without
cancelling two large squared norms or dot products. The signed comparison at
radius .398 and the minimum normal-chord quotient are both saved. The .398
probe is reported separately: it is not a necessary .1D test for an arbitrary
new whole-body diameter.

Every completed quadrature or normal-pair time slice is atomically persisted.
Its identity includes all original scientific source hashes, the manifest,
the frozen descriptor and actual metric bytes, the selected state and its
actual coefficient hash, its original anchor, stage, audit level and exact
time index. A resumed audit skips only an identity-matching continuous prefix
of complete times. It never credits an interrupted or differently identified
time slice. The original 33/65 quadrature times, 17 pair times and all ordered
pairs remain due. Undefined geometric quantities are recorded as numerical
failures with actual coverage and explicit reasons; they are never replaced
with invented finite numbers or a fabricated material mesh.

No off-diagonal pair is discarded because it looks local, distant,
unimportant, or expensive. No nearest-neighbor reduction is used. Diagonal
pairs alone are excluded. Possible coincidences of different vertices are
recorded, not silently merged.

Nevertheless, the infimum over these sampled pairs is **not** a lower bound
on the continuous reach. The audit therefore writes `reach_lower_bound:
null`, `continuous_certificate: false`, and the exact pair coverage.
A future complete continuous normal-chord argument must cover every missed
point and every time, including the limiting local pairs. This packet does
not fabricate that argument before it knows the candidate.

## 11. The actual material movie and image separation

The large displacement is supplied by the fixed material rotation

\[
 \tau(T)=\pi T/2,\qquad \widetilde F_T(s,q)=F_T(s,q+\tau(T)).
\]

The shape window alone is only 1/1024. It is not credited with a .2D
material displacement. Since the one target metric is q-independent, this
material rotation preserves that same target g and carries the physical
Gram error without changing its supremum.

The delivered movie meshes genuinely implement this map. At each band
meridian row the code inverts
\(q=u+k+(w-L/2)p/f_0\) for the fixed material q+tau. On the upper cap it
inverts q1; on the lower cap it inverts q1 at q+tau-pi/2 and applies
A_world. All inversions use 64 safeguarded Newton steps with positive
clock checks. Five frames at T=0,.25,.5,.75,1 share exactly the same
material vertex labels and triangulation. Their colors are fixed material
angles, not a time-dependent spatial color chart.

The material witness uses the actual pair at lower-rim material angles
0,pi initially and the same material pair after the quarter slide at T=1.
Half the absolute change of its two-point distance is a lower bound on the
maximum displacement under every Euclidean alignment, including reflections.
The newly computed whole-body D must still be paid; the old R1228 convex
comparison diameter is not borrowed for these new caps.

For image separation, total volume, the complete Willmore integral and the
central second moment are Euclidean invariants of an embedded closed image.
A validated nonzero endpoint difference of any one is sufficient for
noncongruence. The source reports the numerical observations and their
two-resolution discrepancies only.

There is also an exact-limit intrinsic rim identifier. The designed cap
curvature is \(-\alpha^{-1}f^{-1}(f'/\alpha)'\). It is positive near the
mouth because f=f0(1-r^4), is real analytic on (0,.9), is not identically
zero there, and is positive in the polar core. It therefore has no open
zero-curvature piece. In a true exact realization the flat band is the
unique open flat annular component, so an ambient congruence must carry its
two actual rims to themselves or exchange them. Their actual bending energy
would then be an invariant. This is why the audit also records that energy.
The argument is not applied prematurely to a finite band with a nonzero
Gram/ODE residual.

No arbitrary normal marker is added to a curved cap. No homothety, changing
target metric, shrinking shape window, or refinement-dependent epsilon is
used to manufacture a nonzero image change.

## 12. Outputs, interpretation, and the next mandatory scientific work

Every worker saves an independent small block log, full state/checkpoint,
complete source identity and original-budget counters. Each stage saves
its complete anchor representation and independent holdout report.
The freeze artifact contains every design score and the sole frozen metric.
The F-stage artifacts contain the actual increasing-resolution coefficient
arrays, not merely residual plots.

The final audit writes common-grid refinement histories, both independent
whole-world quadratures, complete normal-pair summaries, the material witness,
five full NPZ/OBJ world meshes and five two-view material-colored PNG figures,
all with artifact byte counts and SHA256 identities. Large arrays and mesh
files remain full public Actions artifacts. They are not flattened into chat,
truncated, selectively extracted, or encoded into tool messages.

Numerical candidate status requires the actual common-grid errors to decrease,
the full denser-grid three Gram entries to meet the topic threshold, all
stated final-grid inequalities and all requested geometric quantities to be
defined, the actual sampled normal quotient to be at least .1 times the actual
sampled diameter, the chosen half-chord witness to be at least .2 times that
sampled diameter, and a nonzero image invariant to be observed at the stated
two-resolution test. These sampled ratios do not certify continuous diameter
or reach; failure of this chosen material witness is not a nonexistence
claim. A failed gate gives `NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE`
with its actual result and full executed budget.

Even if these numerical gates succeed, acceptance still requires a genuine
continuous all-angle/all-time bound, the real same-input refinement/machine
tolerance conclusion, a whole-body diameter bound, a global reach lower
bound at every time, a validated material ratio, and a nonzero closed-image
separation argument. The task continues with those obligations. A numerical candidate is marked
`NUMERICAL_CANDIDATE_AUDITED_NOT_TOPIC_COMPLETE`; no branch can produce a
forged topic-complete status.


The complete public execution and immutable artifact-lineage protocol is
recorded separately in
`.github/administrative/visible-larger-run157/run157-administration.md`.
All scientific formulas, original stage/time/angle budgets, stage anchor
identities, unique metric-freeze rules and complete audit coverage remain in
this topic contract and its original parameter file.

### Implementation references

The JVP/VJP interface and the iterative least-squares interface are used as
documented by their maintainers:

- https://docs.pytorch.org/docs/stable/generated/torch.func.jvp.html
- https://docs.pytorch.org/docs/stable/generated/torch.func.vjp.html
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.lsmr.html
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.LinearOperator.html

The geometry, cap charts, metric choice, frozen-input rule and coverage
requirements above are part of this repository's actual Run157 input.
