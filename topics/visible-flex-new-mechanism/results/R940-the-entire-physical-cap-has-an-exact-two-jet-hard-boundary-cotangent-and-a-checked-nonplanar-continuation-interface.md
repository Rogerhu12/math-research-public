# The complete actual harmonic-cap objective has a two-jet hard-boundary cotangent

This result changes the actual hard boundary after [the fixed-space Newton continuation](R940-the-complete-physical-cap-jacobian-resolves-a-finite-space-stationary-residual.md) reached a small projected correction. It differentiates the complete solved physical cap, including both harmonic coordinates, into its true hard six-jets. It then extends the reverse map to a general nonplanar closed waist with the same four material marks.

The cap-boundary derivative passed its independent actual-solve checks. One normal waist direction passed a full belt-and-cap difference check and produced two complete new physical fields; both finite moves worsened the focal objective. The first binormal full-world difference exceeded the declared validation gate, and execution stopped before making its finite-amplitude fields. The retained partial artifact contains every completed field and cotangent. The failed check is preserved below and is being diagnosed at each level of the chain. There is no claim here of an accepted complete nonplanar motion or of the requested closed common-metric family.

## The boundary part of the two harmonic adjoints

In the same fixed initial orthonormal material frame, set \(u=dr\), \(a=\sqrt{1-|u|^2}\) and
\[
 {\cal A}=aI+u\otimes u/a.
\]
The state is \(Z=Z_{\rm lift}+Bc\), where the two columns of \(c\) solve the same actual regularized stiffness system. Let \(q_Z\) be the direct six-jet load of the physical objective and \(p\) the two solved coefficient adjoints. Since only the gradient of the lift enters the weak equation, its complete load is
\[
 (q_{\rm lift})_0=(q_Z)_0,\qquad
 (q_{\rm lift})_i=(q_Z)_i-dA\,{\cal A}_{ij}D_jp\quad(i=1,2),
 \qquad (q_{\rm lift})_{ij}=(q_Z)_{ij}.
\]
The radial load is the previously derived six-jet radial cotangent including the conductivity and regularizer derivatives. Thus both base-field changes have their full effect through the two actual elliptic solves.

For a new hard six-jet \(J\), the new radial base is the retained base plus the *fixed initial-material* C² lift of \(r(J)-r(J_{\rm old})\). The spherical base changes by the corresponding lift of \(Z(J)-Z(J_{\rm old})\). The initial metric, regular material coordinate, free interior basis and retained radial coefficients stay fixed during this boundary experiment. This defines a concrete full physical trial, instead of treating a boundary load as though it were a completed new cap.

## Exact transpose of the C² lift

The radial boundary coordinate is \(v\), its angular coordinate is \(\theta\), and \(t=v-1\). The executed lift is
\[
 {\cal L}(J)=\chi(v)\left(g(\theta)+t\,u_1(\theta)+\tfrac12t^2u_2(\theta)\right).
\]
Here \(g\) is the periodic quintic Hermite interpolant of the value and first two angular derivatives. The two radial coefficients \(u_1,u_2\) are the same periodic cubic interpolants used by the physical forward model.

Every product and composition is transposed at order two. The quintic part scatters to only the two adjacent material nodes and their three endpoint data. For a periodic cubic, its second derivatives solve the cyclic symmetric system
\[
 h_{i-1}M_{i-1}+2(h_{i-1}+h_i)M_i+h_iM_{i+1}
 =6\left[\frac{u_{i+1}-u_i}{h_i}
         -\frac{u_i-u_{i-1}}{h_{i-1}}\right].
\]
The transpose applies the same factorization followed by the transpose of this right-hand-side difference operator. No dense matrix of all interior points against all boundary points is required.

At the material rim put \(A_{ia}=\partial_i\xi_a\) and \(d=A^{-T}\xi\). The first radial coefficient is \(d\cdot\nabla_{\rm native}J\). The second is
\[
 d_id_jJ_{ij}-
 \left(d_id_j\,\partial_{ij}\xi\right)\cdot A^{-1}\nabla_{\rm native}J .
\]
These formulas also are transposed exactly; tangential and mixed boundary derivatives are retained.

Finally the boundary map
\[
 r=|X|,\qquad Z=(X_x,X_z)/(r+X_y)
\]
is reversed in the same six-jet algebra. It returns loads on all of \(X,X_v,X_s,X_{vv},X_{vs},X_{ss}\), with no assumption that they are independent along a subsequent true belt solve.

## The full belt and the genuinely nonplanar waist

All six terminal belt traces are algebraic in the actual 14-component state. Their reverse includes the angle derivatives of \(k,m,n\), the frame and position. The material phase shift is transposed before applying the exact existing discrete RK4 reverse.

The retained best waist is already nonplanar. Therefore the earlier planar \(\xi,w\) formula is not reused. For a normalized unit tangent \(T\), the actual forward correction computes
\[
 K=T_s-T(T\cdot T_s),\quad k=|K|,\quad N=K/k,\quad V=N\times T,\quad
 m=V_s\cdot N,
\]
\[
 A=\arctan((d+m)/k),\qquad B=\arctan((d-m)/k).
\]
Position is the zero-mean Fourier antiderivative of the tangent increment, anchored at the first actual material mark. These formulas are reversed, including the anchoring evaluation, normalization and periodic derivative transposes.

The six quarter-chord corrections remain part of the finite curve map. If \(Q_j\) are their tangent variations and \(C\) is the linear quarter-chord map, their derivative matrix is \(C(\Pi_TQ_j)\). Its transposed six-by-six solve removes the constraint load from the raw tangent cotangent. The final raw load is projected perpendicular to \(T\). Half-period symmetry and low-pass projections then select smooth admissible directions. The finite construction still solves its six actual three-dimensional chord equations; it is not just a first-order four-mark condition.

## Actual validation and the two completed new fields

[Run 47714702695](https://github.com/Rogerhu12/math-research-public/actions/runs/47714702695), job 146288140632, used unique parameter commit `55eba34e0376ebf4b58d151cb1501a62d23df2b4`. Both stored cap two-jets and the replayed retained **new** waist final 14-state agree with their saved values by exactly zero in the reported floating-point arrays. The one waist replay retains stages for this new boundary objective; no old optimization is repeated.

| New check | Actual relative difference |
|---|---:|
| Radial C² lift transpose | \(4.21\,10^{-14}\) |
| Spherical C² lift transpose | \(2.54\,10^{-13}\) |
| Entire solved cap boundary difference, step \(2\,10^{-5}\) | \(3.32\,10^{-7}\) |
| Entire solved cap boundary difference, step \(10^{-5}\) | \(3.61\,10^{-7}\) |
| Complete normal waist/belt/cap difference | \(4.17\,10^{-5}\) |
| Complete binormal waist/belt/cap difference | **0.00316685**, exceeding **0.0008** |

The normal direction predicts derivative \(-6.4760096\,10^{-5}\); its actual symmetric difference is \(-6.4762791\,10^{-5}\). The two finite actual motions preserve the four marked points to \(1.06\,10^{-14}\) or better. Their complete hard-belt sample metric errors are \(9.79\,10^{-8}\) and \(3.53\,10^{-7}\), and maximum hard-belt curvature is 1.000162 and 1.000616.

| Actual whole cap | Objective | Maximum Gram error | Maximum absolute curvature |
|---|---:|---:|---:|
| Retained baseline | 0.000195105 | 0.25102179 | 1.24389725 |
| New normal amplitude .02 | 0.00202327 | 0.25093546 | 3.97813854 |
| New normal amplitude .08 | 0.05818012 | 0.25062724 | 14.56419595 |

The negative infinitesimal derivative therefore does not justify either of these finite amplitudes. They were diagnostic new fields, not accepted descent steps. Their actual inner and opposed sampled-ball gaps remain negative. The reported hard-six-jet interpolation mismatches also grow in second derivatives, reaching about .000786 and .003250 in the \(vv\) slot; these are retained explicitly rather than called exact seam data.

The failed binormal check predicts \(-0.000353931868\) and measures \(-0.000352811018\) at step \(10^{-5}\). Neither its finite fields nor the subsequent combined-direction fields were executed. The concrete remaining issue is being separated into the corrected initial-curve map, true terminal belt traces and the entire solved objective, using the already saved adjoints. It is not relabeled as a successful check or as a geometric obstruction.

## A newly identified physical branch defect

The independently established [local-convexity theorem](R940-the-actual-asymmetric-positive-stadium-cap-stays-locally-convex-through-every-exact-fixed-metric-bending.md) requires \(N_{\rm out}\cdot Y_{ij}\preceq0\) throughout the retained upper material disk for every exact C²-continuous fixed-metric motion from its initial cap.

At the restored actual field, the largest positive eigenvalue of this actual bilinear form, measured in the initial orthonormal material frame, is **0.615481549**. At the two new finite normal fields it increases to **2.20364106** and **8.20684165**. This distinguishes the needed exact branch from a mere two-sided bound on curvature magnitude. The theorem is not being extended to arbitrary single-tolerance Gram data without second-form convergence. A subsequent actual objective must control this sign if it is to approach the specified continuous branch.

## Exact files and scope

Source commit `0403df21f912e0bf40ccc214a67aa39afdc0e0fa`, blob `f8ab85926ce1375cc08e4fe6632350745f0ec4a6`: [the complete boundary implementation](../scripts/r940_reverse_the_actual_entire_harmonic_cap_into_a_general_nonplanar_four_mark_waist.py). Workflow commit `525d4ab180f82d5e4297f94438399af9bed4bf42`: `.github/workflows/visible-r940-complete-physical-cap-to-nonplanar-waist-adjoint-20261206.yml`.

Partial artifact **16015066953**, **101854836 bytes**, SHA-256
`3515663b7a5dfbe6405c1a984a477000b5e9a4489dbc68dc7b8efb6474bf8637`.
It includes the complete initial-state and boundary cotangents, passed lift/boundary checks and both completed full cap/belt fields. The source run has conclusion **failure**, as required by the unpassed binormal derivative gate; successful earlier scientific outputs survive in that artifact.

The complete parsed partial transcript is in [the machine record](../computations/20261206-complete-physical-cap-to-nonplanar-waist-partial.json). This is an exact algebraic boundary derivative with numerical validations and a specifically recorded failed later gate. It does not supply a complete closed isometric family, an all-phase tube certificate for a new completed surface, or the missing caps of the separate annulus construction.


## Follow-up: the concrete nonplanar difference failure is resolved without changing its threshold

Unique follow-up run **47716456095**, job **146293754395**, succeeds in **73.491066 seconds**. It uses the retained complete boundary and initial-state cotangents; it repeats zero old adjoint computations, zero baseline belt replays and zero previously completed positive-amplitude fields. The original run 47714702695 retains its failure status.

Two independently implemented maps now agree before any finite objective difference: the general nonplanar Frenet/chord-correction forward tangent paired with the retained initial-state load, and the earlier reverse raw-tangent gradient. Their relative discrepancies are **\(4.45\,10^{-12}\)** for the binormal control and **\(2.92\,10^{-13}\)** for the combined control. Thus the nonplanar curvature, torsion, normalization and six-chord derivative are checked at the actual nonplanar initial state.

The actual whole-cap difference, with its actual waist, full belt and both harmonic fields recomputed on either side, gives:

| Central-difference amplitude | Binormal relative error | Combined relative error |
|---:|---:|---:|
| \(3\,10^{-5}\) | .013966727 | .013921582 |
| \(10^{-5}\) | .003167032 | .003169628 |
| \(3\,10^{-6}\) | .000003071 | .000013941 |
| \(10^{-6}\) | .000030205 | .000003797 |
| \(3\,10^{-7}\) | .000250792 | .000141397 |

Both directions pass the unchanged original **.0008** relative gate at \(3\,10^{-6}\) and \(10^{-6}\); they also remain below it at the smallest tested amplitude, where cancellation has begun to increase error. The independently checked curve and actual terminal-belt pairings locate the coarse-step discrepancy in the complete objective difference. This establishes a usable scale window. It does not by itself identify a unique analytic cause, such as a specific spectral active-set crossing.

The binormal predicted derivative is **−.0003539318681174894** and the combined predicted derivative is **−.0003538307980833974**. At \(3\,10^{-6}\), the directly recomputed actual derivatives are respectively **−.0003539307810633277** and **−.0003538357308206944**. The four-chord roots remain at at most \(3.56\,10^{-15}\) residual.

Source commit **abee5686d63a14b23e2825a0bca62cd3223f8e63**, blob **a84148d29e8e42ba9f73cd977157f058ccb5755c**: [the scale-separated actual diagnosis](../scripts/r940_locate_the_actual_nonplanar_waist_derivative_error_between_curve_belt_and_entire_cap.py). Workflow commit **613b4e455bef6f4ddbe65a3d115a2ae9d9e796b0**, unique input **8516761d125165258d60caa7c0e439e8936055e2**. Artifact **16015820867**, **5320653 bytes**, SHA-256 **a5dc0ad55f14b547ab5e737efbaf2c6be3670f15db0ca00f1c90ecd011d6a796**. Source SHA-256 **2f2847014152d7a21be523fd3fe6f80eecb157b58018cd8023a370fa6372e4e6**.

The full five-scale curve/belt/cap transcript is in [the follow-up machine record](../computations/20261206-nonplanar-entire-cap-adjoint-scale-diagnostic-summary.json). The former failed gate is no longer an unresolved implementation issue. The two previously tested finite normal moves still worsen the actual cap; passing this infinitesimal derivative check does not retroactively accept those moves. The next scientific question is the joint finite correction of the moving hard data and the whole cap.
