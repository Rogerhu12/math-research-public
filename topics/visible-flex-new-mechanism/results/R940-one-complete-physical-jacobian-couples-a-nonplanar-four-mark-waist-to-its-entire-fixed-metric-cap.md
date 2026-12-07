# R940 — One complete physical Jacobian couples a nonplanar four-mark waist to its entire fixed-metric cap

Session: Astra-new-mechanism-4fe8b2c7-20261202. Job timestamps: 2026-12-06 UTC.

**New result.** The complete physical residual has now been differentiated and corrected in **317 coupled directions**: the retained 301 interior radial functions and 16 genuinely nonplanar waist controls. Every waist trial reconstructs a unit-speed curve, solves six true quarter-chord constraints, transports the entire negative-curvature belt, changes all six hard traces and both harmonic fields, and then evaluates the actual whole cap. Six new coupled steps are accepted. The added waist directions initially make a further **.0800899** fraction of the current cost removable in the linearized problem; this information was absent from the interior-only space.

The actual objective decreases from **.000288284373 to .000274390261**, the maximum actual Gram error from **.270931741 to .268559303**, and maximum absolute curvature from **1.485558832 to 1.384246688**. These are still failures of the required whole-surface conditions. The final hard-belt Gram diagnostic is **\(9.9975261\,10^{-7}\)**, approaching its unchanged acceptance ceiling, while the last accepted steps shrink to \(1/128,1/256,1/1024\). This creates a concrete need to resolve the retained hard field by spatial and transport refinement before more finite steps.

## The actual controls and the six material marks constraint

Let \(T_0(s)\) be the retained actual unit tangent. Eight normal raw controls use cosine and sine modes of degrees \(2,4,6,8\); eight binormal raw controls use degrees \(1,3,5,7\). They are multiplied by
\[
 \sin^4\!\left(\frac{4\pi(s-\eta)}{L}\right).
\]
Their half-period parities make the raw tangent centrally antisymmetric. Each is scaled using its actual relative curvature, torsion divided by \(d=.18\), frame and position derivative sizes. No planar Frenet formula is substituted for the nonplanar state.

At parameter \(\theta\), the raw tangent and its normalization are
\[
 R=T_0+\sum_j\theta_jV_j+\sum_{\alpha=1}^6a_\alpha Q_\alpha,
 \qquad T=R/|R|.
\]
The six \(a_\alpha\) solve the two vector quarter-chord equations. The other two quarter chords follow from the imposed half-period symmetry. The primitive of \(T-T_0\) is anchored at the same first material mark. Thus the actual four marked positions are maintained, rather than merely constrained in the first variation.

For every control column the implicit derivative is
\[
 C_Q\,\delta a=-C\left(\frac{\Pi_TV_j}{|R|}\right),\qquad
 \delta T=\frac{\Pi_T(V_j+\sum Q_\alpha\delta a_\alpha)}{|R|}.
\]
Here \(C\) is the actual discrete Fourier quarter-integral and \(C_Q\) contains its six projected correction columns. In this run its condition number stays below **2.168951**; the differentiated chord equations have residual at most **\(8.68\,10^{-19}\)**. The finite four-mark discrepancies stay below **\(3.53\,10^{-14}\)**.

For the general curve, retain the projected derivative actually used in the forward definition:
\[
 K=D_sT-T(T\cdot D_sT),\quad
 k=|K|,\quad N=K/k,\quad V=N\times T,\quad m=D_sV\cdot N.
\]
Differentiate each expression, including the tangent projection. The angle derivatives are
\[
 \delta A=\frac{k\,\delta m-(d+m)\delta k}{k^2+(d+m)^2},\qquad
 \delta B=\frac{-k\,\delta m-(d-m)\delta k}{k^2+(d-m)^2}.
\]
The position derivative is the same anchored antiderivative of \(\delta T\).

## Differentiate the complete belt and all hard traces

Every trial uses the retained 360-step RK4 discretization over \(0\le v\le.30\). Its four stage states are retained for the actual new field. Forward variation of those same stages yields the discrete tangent map. This is the derivative of the actual RK4 algorithm, not a replacement continuous adjoint.

Writing \(p=\tan A,\ q=\tan B\), the differentiated coefficients are
\[
 \delta k=-\frac{2d(\delta p+\delta q)}{(p+q)^2},\quad
 \delta m=\frac{2d(q\delta p-p\delta q)}{(p+q)^2},\quad
 \delta n=-\frac{2d(q^2\delta p+p^2\delta q)}{(p+q)^2}.
\]
For example, with \(P=\cosh(dv)\) and \(\alpha=d\tanh(dv)\),
\[
 \delta A_v=\delta q(\alpha-A_s/P)-q\,\delta A_s/P,\qquad
 \delta B_v=\delta p(\alpha+B_s/P)+p\,\delta B_s/P.
\]
The frame equations are differentiated with their changing coefficients and changing vectors. The full terminal six-jet
\[
 (X,V,PE,nN,P'E+PmN,-PP'V+P^2kN)
\]
is then differentiated and shifted by the same fixed material amount \(\eta\).

An independent reverse sweep of the retained complete stages, driven by the full boundary cotangent, is paired with all 16 initial-state columns. Its resulting waist gradient agrees with the forward terminal-six-jet pairing to **\(9.36\,10^{-13}\)** relative error across all six active states.

## Differentiate the hard lift and both harmonic responses

The actual map on the entire cap is \(Y=r\,\sigma(Z)\). Differentiating the full stereographic two-jet gives \(\delta r\) and both \(\delta Z_{\rm base}\) from each changing physical hard six-jet. The existing fixed material \(C^2\) lift produces six-jet columns over all **139699** cap and return sites.

For the retained scalar functions, the two harmonic coefficient derivatives are those of the existing complete physical Jacobian. For a changing hard datum, write
\[
 u=dr,\quad a=\sqrt{1-|u|^2},\quad
 A=aI+\frac{u\otimes u}{a}.
\]
If \(z=\nabla Z_\alpha\), the derivative of \(Az\) due to \(u\) has matrix
\[
 S_{\alpha,ij}
 =\frac{u\cdot z}{a}\delta_{ij}
  +\frac{u_i z_j-z_i u_j}{a}
  +\frac{u_i(u\cdot z)u_j}{a^3}.
\]
The actual implicit tangent solve therefore is
\[
 K\,\delta c_\alpha
 =-\sum_i D_i^T dA_{\rm mat}
      \sum_j\left(S_{\alpha,ij}\delta r_j+
                        A_{ij}\delta Z_{{\rm base},\alpha,j}\right)
   -c_\alpha\,\delta\mathrm{reg}.
\]
The active diagonal in the actual regularizer is differentiated as well. Both the interior and the new hard-data linear systems have residuals below **\(2.19\,10^{-13}\)**.

Concatenate these responses into 317 columns and differentiate the actual world normal, Gram tensor, second form and support. The ten-component residual is the same metric/focal/support/positive-cap-branch residual used in the preceding [actual convexity correction](R940-the-exact-convexity-branch-changes-the-actual-cap-correction-without-removing-the-whole-metric-gap.md).

The assembled \(J^TR\) is checked separately on the interior and waist blocks against the independent reverse gradient. The largest interior discrepancy is **\(1.91\,10^{-9}\)** and the largest waist discrepancy **\(1.38\,10^{-9}\)**. The residual-squared cost agrees within **\(1.98\,10^{-16}\)** relative error. These checks include the actual moving hard lift and both implicit responses.

## The six new actual joint steps

| Step | Step size | Actual objective | Maximum whole-cap Gram error | Maximum whole-cap curvature | Maximum actual hard-belt Gram error |
|---:|---:|---:|---:|---:|---:|
| Retained | — | .000288284373 | .270931741 | 1.485558832 | \(5.33\,10^{-10}\) |
| 1 | 1 | .000280821011 | .269802699 | 1.459733789 | \(1.34\,10^{-8}\) |
| 2 | 1 | .000274924315 | .268849816 | 1.385687963 | \(7.42\,10^{-7}\) |
| 3 | 1 | .000274416500 | .268561220 | 1.384251429 | \(9.96\,10^{-7}\) |
| 4 | 1/128 | .000274401626 | .268560178 | 1.384248086 | \(9.98\,10^{-7}\) |
| 5 | 1/256 | .000274392850 | .268559504 | 1.384246961 | \(9.99\,10^{-7}\) |
| 6 | 1/1024 | .000274390261 | .268559303 | 1.384246688 | \(9.99753\,10^{-7}\) |

There are **32 actual belt evaluations** and **8 actual cap evaluations**, counting initialization, with 25 rejected trials in the last three line searches. The implementation retains an unchanged hard metric ceiling of \(10^{-6}\), hard curvature ceiling \(1/.955\), and hard support floor .955. The final accepted hard curvature is **1.001321095** and minimum support **1.351191172**. The whole-cap curvature still fails.

At the first joint linearization, the interior-only removable fraction is **.003729118**, while adding the waist raises it to **.083819036**. Before the sixth accepted step the corresponding numbers are **.005349472** and **.023555357**. The whitened numerical rank is 315 initially and 313 later, at the recorded relative eigenvalue cutoff; the construction has 317 columns, not 317 certified independent continuum modes.

At the final field:

| Actual material region | Maximum Gram error | Maximum curvature |
|---|---:|---:|
| Return | .040087792 | 1.272067829 |
| Ordinary cap | .142877263 | 1.272067829 |
| Asymmetric cut | .268559303 | 1.384246688 |
| Pole | .003772527 | .211292943 |

The maximum positive upper second-form eigenvalue is **.159181796**. Minimum actual whole-cap support is **1.346977101** and the sphere chart remains positively oriented at the sampled sites. The 63494 selected ordinary/opposed ball tests give signed maxima **−.00000424287, −.00984267916, −.01030596106**, respectively. These selected pairs do not override the failed local curvature condition.

The hard native six-trace reconstruction errors finish at approximately
\[
 (3.24\,10^{-8},3.48\,10^{-7},2.07\,10^{-6},
   1.44\,10^{-5},5.27\,10^{-5},5.74\,10^{-4}).
\]
That separate interpolation error is explicitly retained. A new known-mixed-derivative \(C^2\) lift and a common periodic knot grid are being checked independently. This correction is distinct from refinement of the actual transported belt.

## Exact record, reproducibility and remaining scope

Source commit **f42bd8c3529df356bc542f2ec890945baed49d36**, blob **e5e13cbe5a2428eb62bb638c11411fc2f0ee15d6**: [the joint actual physical implementation](../scripts/r940_jointly_solve_the_actual_nonplanar_four_mark_waist_and_entire_cap_with_one_exact_physical_jacobian.py).

Workflow commit **1e979ea3fba9b0a5bb1118af845c5d9f1c7b8f99**; unique input **83457cea0693fac65c1fb081356a7e16e9d0eee5**. Run **47718319013**, job **146299766173**, successful. Scientific runtime **453.304447 seconds**.

Artifact **16017080908**, **350932769 bytes**, SHA-256 **5cebe1edcb4c473d6139717a10cedbceaf16afeb367fc0b2ae1645843aa843a9**. Every accepted entire cap and its complete nine-layer actual belt is retained, together with the fixed material labels, actual waist parameters, control arrays, exact normal equations, current coefficient gradients and independent chain checks. Source SHA-256 **9262ee33a23f34d083c1d2ee76a2e0f9a3178b7475699ac3e4a987d4c1d23b63**.

The saved starting radial and harmonic fields reproduce to **\(8.83\,10^{-12}\)** and **\(2.89\,10^{-10}\)**. Reconstructing the actual saved initial belt changes its terminal state by **\(6.67\,10^{-15}\)**; restoring it through the hard lift changes the two cap fields by at most **\(2.93\,10^{-10}\)**. These small nonzero roundoff discrepancies are not labeled exact zeros.

The [full machine record](../computations/20261206-joint-actual-waist-and-entire-cap-newton-summary.json) preserves all six iterations and linearizations. No previous scalar optimization or positive-amplitude trial was repeated.

The next concrete work fixes the accepted raw curve functions and parameters, refines the actual hard-belt transport, and separates its representation error from the remaining physical metric gap. This single early phase, finite material space and finite set of ball pairs do not provide the required whole closed common-metric family, all-time tube theorem or final mesh deliverable.
