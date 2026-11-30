# R1197. A whole-sphere Cartesian solve on the independent R1193 metric, with the initial surface left free

2026-11-30 UTC. This is the complete mathematical and numerical definition of Run152. It uses the R1193 six-packet input, its prescribed positive metric, every chart of its closed sphere, and a fixed closed grip. It is a new input, separate from the R1165 runs. The complete source and parameter identities are in the Run152 delivery document. This note proves the structural statements about the correction space and the finite convex restoration problem; it reports no execution, numerical decrease, continuum tube, or completion.

## 1. Freeze the metric, not an unsuccessful phase-zero position

On the top Cartesian chart put
\[
 \lambda(x,y)=1+\tfrac12 a(x)^2r(y),\qquad
 g=dx^2+\lambda(x,y)^2dy^2 .
\]
The taper and the six squared pulses are exactly the fixed R1193 definitions: \(k=.18\), cell width \(w=.0615\), pulse rise \(\ell=.47\), ease width .002, and taper mollification .0005. In particular \(r\) and \(g\) do not depend on phase. On the complete side and bottom charts use their original fixed R1193 first forms. The top target is Euclidean throughout an open boundary collar, so it matches the same side and floor atlas at the actual rims. The target is positive on the entire sphere.

The target Gaussian curvature on the Cartesian top is
\[
 K_g=-\frac{\lambda_{xx}}{\lambda}
     =-\frac{(a'^2+aa'')r}{1+a^2r/2}.
\]
This is the prescribed curvature, not the curvature of a fitted initial mesh. The complete target is evaluated independently of all correction coefficients, including at phase zero. The exact target source, chart addresses, and numerical witness-grid values are recorded separately from the actual initial image.

Let \(B_t\) be the single finite R1193 implementation with 12 density subdivisions per original pulse interval and six RK4 steps. These two numbers remain fixed through every Run152 level and replay. The exact integral in the analytic R1193 theorem and this numerical position are different definitions. The numerical implementation differentiates its own RK stages and its own Hermite density prefix and inverse; increasing the measurement mesh does not silently replace it by another baseline.

The unknown field is
\[
 F_z(t,p)=B_t(p)+
       \sum_{d=0}^{D_t}T_d(2t-1)\sum_{j=1}^{N_s}b_j(p)z_{dj},
 \qquad z_{dj}\in\mathbb R^3.                                      \tag{1}
\]
There is no factor \(t^2\) in the correction. The constant temporal coefficient is present, and every other Chebyshev coefficient also generally acts at \(t=0\). Thus \(F_z(0,\cdot)\) is an unknown embedding of the already prescribed \(g\). Replacing \(g\) by \(F_z(0)^*e\) at any iteration, selection, replay, or refit is forbidden by this definition and is not done by the program.

This matters for R1193: its explicit family has a nonzero metric floor in its given marking. Keeping its whole initial position fixed while demanding another independent metric would introduce an incompatible initial equation. Equation (1) instead lets the entire non-grip initial surface move. The original R1193 positions provide an initial guess and a proximity reference; they do not redefine the target.

## 2. One global correction and the actual closed grip

Write \(q(p)=B_0(p)\), once and for all. The global spatial functions are real sines and cosines of the Cartesian linear forms
\[
 \pi(2m_1q_1+2m_2q_2+4m_3q_3).
\]
Their complete integer lists are given by the declared family and order. The constant is included. The three family lists are genuinely different but no coefficient in a declared list is discarded. For this run the ambient order is capped at three; the separate local tensor resolution continues to increase. This is an explicit finite approximation space, not a density theorem for every possible outer-wall correction.

A common scalar mask \(M(p)\) multiplies every function. It is one minus the product of three fixed \(C^2\) plateau bands in the coordinates of \(q(p)\): world \(x\), the original grip tangent, and its normal. The plateau intervals are
\[
 |x|\le .139999,\quad |\xi|\le .00016,\quad |\nu|\le .00002,
\]
with transition widths .045, .012, and .025. The tangent and normal are respectively
\[
 (0,1,-k)/\sqrt{1+k^2},\qquad (0,k,1)/\sqrt{1+k^2}.
\]
The origin is the actual fixed finite grip-center position. Define
\[
 H=\{|x|\le .13999,\quad |y+2.5w|\le .00015\}
\]
in the top material chart. This is closed and has interior.

On this rectangle the taper is one and the physical pulse is in its plateau; the R1193 arclength coordinate and its registered straight pulse segment give a phase-independent position. In particular, its \(x\) direction is the fixed world \(e_x\). Its tangential material scale is \(1+k^2/4=1.0081\), so the extreme tangent coordinate is at most .000151215, strictly inside the declared mask plateau. The normal coordinate is zero. Consequently the mask, and its first two material derivatives, vanish on a neighborhood of \(H\). Every coefficient in (1), at every temporal degree, preserves the whole pointwise grip. The endpoints at \(x=\pm.13999\) have separation .27998. This is a genuine fixed rectangle, not just two tracked vertices.

Additional top functions are degree-three tensor B-splines on
\[
 [-.395,.395]\times[-3w,3w].
\]
Each knot vector contains all original pulse, taper, and grip breaks, together with its declared dyadic subdivision. At each outer endpoint the knot has multiplicity four. Remove the first and last three univariate functions in each coordinate, take the tensor products of the remaining functions, multiply by the same \(M\), and extend by zero to the remainder of the surface. The first surviving cubic vanishes to order three at an outer endpoint. The extension therefore has zero value and first and second derivatives at the rectangle boundary. The inner rectangle lies in the actual complete top; its extension neither fixes the outer top rim nor alters the side atlas artificially.

These observations prove the following compatibility statement. Whenever the fixed finite baseline and its inverse are regular, every finite word (1) is a globally compatible \(C^2\) field on the same closed material sphere, strongly continuous in \(C^2\) over \(0\le t\le1\), with the entire closed grip fixed. All charts see the same ambient \(q\)-functions and mask. At the top/side and bottom/side rims those functions satisfy the ordinary chain rule on both descriptions. The local tensor functions are identically zero near those rims. At the side equator both actual carrier branches are evaluated with their full correction, rather than checking only the baseline.

This structural statement does not assert that every choice of \(z\) is an immersion or an embedding, or that it has any prescribed reach. These are independent conditions on the resulting field.

For a refinement the old ambient coefficients are copied by their exact integer key. In the tensor part, insert the additional actual knots into the old cubic representation along each axis; include the omitted zero boundary coefficients before insertion and remove the same boundary coefficients afterward. In exact arithmetic this represents the identical function and all its derivatives. Only then may an actual refit change the coefficients. The implementation uses the documented BSpline insertion operation with interpolation axis explicitly zero, moves that axis back afterward, and ignores only the documented unused coefficient tail. No approximate least-squares interpolation or new initial target is used for prolongation. See the [SciPy BSpline definition](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.interpolate.BSpline.html) and [insert_knot interface](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.interpolate.BSpline.insert_knot.html).

## 3. The full finite differential and unchanged physical damping

At every material/time sample write the actual tangent matrix as \(A\), the fixed target matrix as \(G\), and \(L_G= \operatorname{chol}(G)^{-1}\). The error tested is
\[
 E=L_G A A^\top L_G^\top-I_2.
\]
All three independent entries, with the off-diagonal Frobenius weight \(\sqrt2\), are retained. The maximum absolute eigenvalue is measured separately; additional peak rows do not replace the three full rows. For a Cartesian variation \(V\),
\[
 \delta(AA^\top)=D V\,A^\top+A(D V)^\top,                        \tag{2}
\]
with the same chart-coordinate derivatives as the evaluated position. No initial-image tangent is substituted for \(G\).

The spatial matrix has exactly \(6N\) rows, corresponding to position and the five first/second chart derivatives at all \(N\) material points. It has every declared spatial column. Its sparse CSR form removes stored arithmetic zeros, not nodes, modes, endpoint contributions, or equations. Temporal contraction and its adjoint retain all phases. Tiling is an evaluation order only.

The residual includes the three Gram rows, declared peaks, actual principal-curvature penalties, and the original directed two-end chord rows. It also includes the buffer for the genuine nodal departure norm from \(B_t\). There is no imposed volume change and no held-motion reward in this new solve: whole-image held motion and noncongruence are evaluated independently afterward. A position penalty or a selected chord residual alone is never a full tube check.

For each spatial/component column, sum the square of every actual residual row, after combining both ends of a pair row. Form the full temporal principal block from these sums and all temporal outer products. Add the actual regularization and physical damping squares. If this block is \(LL^\top\), put \(S=L^{-\top}\). Solve the augmented system
\[
 \min_x\|J Sx+r\|^2+\alpha^2\|Sx\|^2,\qquad \delta z=Sx.         \tag{3}
\]
The lower rows are \(\alpha S\); using a scalar damping in the transformed variable instead would change the physical problem. The forward map and adjoint solve the two corresponding triangular systems. A pair's two endpoint columns are combined before squaring, so their cancellation is retained.

The full residual and the normal residual, actual Krylov iteration/stop code, estimated condition, all block dimensions and extreme eigenvalues, and every physical trial are recorded. Reaching a Krylov iteration limit is recorded as such, and is not a claim that (3) was solved to its requested tolerance.

## 4. Geometry restoration, including the real position norm

The design radius is \(R=.140\), from the declared design diameter upper value 1.40. The curvature penalty buffer is .1405. The finite filter uses \(R\), while terminal reports also use .1 times each field's independently measured actual initial diameter. Neither 1.40 nor .140 is a proven continuum bound for the corrected field.

At every training phase, including zero, let \(I\) and \(II\) be the actual first and second forms, \(L_I=\operatorname{chol}(I)^{-1}\), and \(C=L_I II L_I^\top\). Express a varied form in the current orthonormal gauge. With \(Q=L_I\delta I L_I^\top\), its first-order symmetric shape variation is
\[
 \delta C=L_I\delta II L_I^\top-\tfrac12(QC+CQ).                 \tag{4}
\]
The normal variation in \(\delta II\) is included. The complete largest absolute eigenvalue of \(C+\delta C\) is a supremum over both signs and every unit vector in the two-dimensional tangent plane. Thus the oracle uses the entire Rayleigh circle, including repeated-eigenvalue cases. It is not an angle subset or just the two eigenvectors of the unvaried \(C\).

For each actual signed center \(P_i+\sigma Rn_i\), \(\sigma=\pm1\), the filter computes its nearest distinct material point among the entire current training set. Its normalized shortfall is
\[
 1-\frac{\|P_j-P_i-\sigma Rn_i\|}{R}.
\]
The local model includes the affine variation at each currently returned nearest point, with the variation of both endpoints and of \(n_i\). A tied or switching unselected pair is not claimed to be represented by that affine row. Each physical trial instead performs the complete new nearest-point search for both signs. Every ordered finite pair is covered by these fresh searches when deciding finite ball feasibility.

Let \(U_i=F_z(t_i,p_i)-B_{t_i}(p_i)\), and let \(A_i\delta z\) be its linear positional variation. Add the actual convex norm
\[
 \|U_i+A_i\delta z\|/.002-1                                    \tag{5}
\]
for every current sample. The position component is an exact norm in the unknown increment, not its squared or linearized substitute. Its support row in direction \(v\) has intercept \(v\cdot U_i/.002-1\), which is retained in the dual.

The maximum of zero, the full affine spectral expression from (4), all declared affine signed-ball rows, and all norms (5) is a convex function \(\Phi(\delta z)\). In the same coordinates as (3), minimize
\[
 \Phi(Sx)+\frac{\|x-x_0\|^2}{2\mu}.                            \tag{6}
\]
Every oracle return supplies an actual affine support \(a_j\cdot x+b_j\), including its intercept. For any nonnegative weights \(w_j\) with sum one,
\[
 \sum_jw_j(b_j+a_j\cdot x_0)
       -\frac\mu2\left\|\sum_jw_ja_j\right\|^2                 \tag{7}
\]
is a lower bound for (6). This follows by replacing \(\Phi\) by its weighted support and minimizing the resulting quadratic over all \(x\). The implementation computes a primal value using the full oracle and a feasible simplex dual value (7), not only an error on the latest collected rows. The full-model gap has its ordinary finite floating-point interpretation; it is not an interval proof.

Run all eight original Gauss--Newton factors first, with the actual physical position trust scale. Only if they all fail does the code try the three declared proximal multipliers \(1,16,256\). It allows 48 outer supports and 2048 inner simplex iterations, with recorded tolerances \(10^{-9}\) and \(10^{-11}\). While current finite geometry is infeasible the center is zero and a candidate must actually reduce the violation; once feasible, acceptance requires finite feasibility and a strictly smaller actual residual objective. The nodal departure is included in that same actual violation. The additional directions cannot cause an original trial or any later original stage to be skipped.

## 5. Actual whole-surface evaluation and the complete fixed-input schedule

The measurement mesh has both Cartesian face poles, the actual tip, the true common rims, all side return and equator stations, and every original pulse/taper break. The central top is one Cartesian product of its full station sets. The remaining face region is triangulated together with its actual outer rim; bottom marker circles and their centers are also present. The side rows use the same rim indices. Edge incidence, orientation, connected components, Euler characteristic and full index/address hashes are reported as actual mesh facts. They are not asserted in advance and are not a new admission gate before the scientific solve.

At every original evaluation phase the physical moving-pulse and taper stations are also inverted through the same finite field, and measured there. This is additional coverage of the current physical feature locations, not a change of the material metric or a quantization of those coordinates.

The complete schedule retains the three independent families, three original coarse seeds in each, and the original four main levels. Across the three families there are 18 training-stage returns, nine frozen-word replays, and nine actual fixed-target refits. The main levels use spatial orders \(2,3,4,5\), time degrees \(1,2,3,4\), \(5,6,8,10\) nonlinear iterations and \(128,192,256,256\) Krylov iterations. Refits use orders \(5,6,7\), time degrees \(4,5,6\), \(6,8,10\) nonlinear iterations and \(256,320,384\) Krylov iterations. All original phase and native/doubled station counts are explicitly preserved in the parameter file.

The finite baseline, prescribed \(g\), pulse and taper widths, grip rectangle, phase interval, and physical geometry parameters stay fixed. A frozen replay changes only evaluation resolution. A refit enlarges the declared spatial/time space and actually changes its coefficients on the same target, with both the original-word and previous-refit six-jet comparisons reported. Neither kind of replay scales the input family, shrinks the grip, changes the target, or imports another run's acceptance.

Each family then evaluates 69 terminal phases and seven complete doubled meshes, for 207 phases and 21 whole meshes in total. All ordered normal chords, both signed balls, the current initial mesh, actual image diameter, fixed-grip size, whole-image distances including the tip against the entire initial triangle mesh, the full rigid-motion quotient including reflections, and all joins retain their independent reports. Coefficients, raw reports, and mesh bytes remain with the original public runner; their full identities and the complete reconstruction inputs are retained under root README §15.

A returned protocol status of complete means that its requested evaluations returned. It does not mean that the geometric or metric inequalities succeeded. Numerical failures, nonfinite values, original exceptions and the whole original stdout/stderr identity are retained. No scientific output is asserted in this source publication.

## 6. A useful conditional image margin, and the remaining obligations

Here is the limited geometric justification for a small proximity envelope. Let \(\widehat F_t\) be the analytic R1193 field and assume, as an additional hypothesis, that a candidate has
\[
 \sup_{p,t}|F_t(p)-\widehat F_t(p)|\le\delta .
\]
Then the Hausdorff triangle inequality and the diameter inequality give
\[
 \operatorname{diam}F_0(M)<1.365+2\delta,\qquad
 d_H(F_0(M),F_1(M))>.28-2\delta.                               \tag{8}
\]
No alignment is used. In particular a *proved uniform* \(\delta\le .0025\) would leave a positive margin above the required .2 held ratio, since .275 exceeds .2 times 1.370. The pointwise fixed grip already has diameter at least .27998.

The nodal .002 envelope in Run152 is not the hypothesis of (8). The finite baseline would first need a uniform comparison with the analytic field, and the correction would need a uniform off-grid bound. Nor does a small \(C^0\) displacement control reach: curvatures and cross-piece normal collisions remain separate, even under (8). The original R1193 .141 tube and positive rigid quotient cannot simply be copied onto arbitrary corrected coefficients.

What this input changes is the actual simultaneous equation being solved. The whole non-grip surface, including the initial surface and outer wall, is free inside a declared \(C^2\) space; the independent \(g\) stays fixed. The unresolved claims are the true full relative metric tolerance, actual fixed-input decrease toward the original solver or machine tolerance, a continuum .1D tube at every phase, and the complete image/quotient inequalities for the same resulting field. They remain unresolved until the original computation and the required continuous estimates actually supply them.
