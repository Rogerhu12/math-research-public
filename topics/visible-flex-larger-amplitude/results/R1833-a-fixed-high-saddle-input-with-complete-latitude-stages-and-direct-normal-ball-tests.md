# R1833 A fixed high saddle input with complete latitude stages and direct normal-ball tests

## The physical input and the inherited budget

This record uses exactly the high hard input of R1879. The upper saddle height is

\[
 H(t)=4.35+1.70S(2t),
 \qquad
 S(v)=\frac{e^{-1/v}}{e^{-1/v}+e^{-1/(1-v)}}\quad(0<v<1),
\]

with the constant extensions 0 and 1. The radius-6/5 saddle disk has a(t)=1/8+(2/9-1/8)t, b(t)=-1/[36a(t)]. The lower hard disk is its registered J image. The entire original four-turn belt and its material coordinates are unchanged.

The two stages of 45 and 65 reserved iterations originated in the reference-preserving latitude workflow at trigger 784aa549cbb94d8c7db7a818727b8d2f9c53a4b9. That low-height run stopped during its reference preflight before either optimization stage began. Its input and returned artifact remain unchanged. The later hard-data chord obstruction requires a different physical input for further positive construction attempts.

The new calculation carries both unstarted stages to the high input and records their executions separately. It retains all three Gram rows, both physical boundary two-jets, the complete closed body, the initial diameter, both principal curvatures and direct ordered normal-ball tests.

## A concrete physical reference

On a world ray omega, an interior unit ball with centre U requires radial extent through

\[
 \omega\cdot U+\sqrt{1-|U|^2+(\omega\cdot U)^2}
\]

when the ray meets that ball. An exterior unit ball with centre V requires stopping before

\[
 \omega\cdot V-\sqrt{1-|V|^2+(\omega\cdot V)^2}.
\]

The point-star construction of R1879 supplies the continuous ordering of these intervals for the actual high hard data. This source samples all hard regions, including the disk centres, and projects a radius chosen inside the sampled intervals to a fixed tensor basis. It uses eleven transverse cubic B-splines and thirteen even angular cosine modes, at five fixed times.

This finite projection is an explicit new reference construction. It can lose the sampled ball inequalities. Its returned interval debts are recorded, and the subsequent geometric fit includes the complete closed-body normal-ball conditions.

The world field v, with rho=.997/sin(v), is corrected by the actual Whitney two-jets using width .30 and angular scale 1.10. The correction retains the exact residual between the true hard jet and its periodic cubic interpolant. Near each hard mouth it cancels the finite field's value, first transverse derivative and second transverse derivative, then inserts the actual hard values. The analysis in R1821 supplies the corresponding complete differentiation mechanism.

The positive continuation of v is the identity on the entire true hard value range, including the raised terminal disks. Its lower branch is

\[
 v\longmapsto .105+.035\tanh[(v-.105)/.035]
 \quad\hbox{when }v<.105.
\]

The value, first derivative and second derivative match the identity at the branch point. The continuation has a strictly positive lower bound. The upper continuation is also C2 and remains below pi/2.

Before material re-registration, the reference therefore remains a positive radial graph over the same complete angular decomposition of the hard sphere. Its two mouth jets agree with the actual hard pieces. The finite projection does not supply the required common metric or a reach certificate.

## Material coordinates and perturbations

The whole-latitude algorithm composes the actual physical reference with its fixed finite periodic arclength lift. It checks the exact minimum derivative of every queried piecewise cubic lift. The same lift is retained for all finite-difference queries.

The position has the form

\[
 F(x)=F_{\rm actual\ reference}
       +F_{\rm reconstruction}(x)-F_{\rm reconstruction}(0).
\]

Thus zero coefficients preserve the actual reference positions. The reconstruction retains the median-closed unit tangent, the true primitive, the pose and latitude-length variables. Its transverse basis vanishes through order two at both mouths. Both physical mouth jets therefore remain attached to the original hard body.

The high calculation uses five time coefficient frames. This is an explicit implementation change from the earlier three-frame trial. The two registered iteration budgets remain 45 and 65. Both stages retain independent doubled spatial grids and nine validation times.

The comparison is always performed in the same material coordinates. The three reported metric components include the mixed component. A geometry-only change in angular clock cannot discharge the common-metric target.

## The complete sampled normal-ball test

For actual positions P_i and actual outward normals N_i, the two ordered radius-r tangent-ball conditions are

\[
 |P_j-(P_i+rN_i)|\ge r,\qquad
 |P_j-(P_i-rN_i)|\ge r
 \quad\hbox{for every ordered pair }(i,j).
\]

Equivalently,

\[
 2r\,|N_i\cdot(P_j-P_i)|\le |P_j-P_i|^2.
\]

For each centre P_i plus or minus rN_i, a nearest-point query over the entire closed-body sample set computes the minimum over every j. This validates the complete sampled ordered condition. The optimization uses several active nearest witnesses and explicit local pairs, while the validation keeps the global nearest-point minimum at every centre.

The point set includes the entire sampled hard belt, both complete hard disks and both free annuli. The lower annulus has the true registered J image. No artificial boundary tube is substituted for a closed surface.

Only ordinary positive support is included as a geometric stability target. The stronger condition F dot N greater than r is not imposed. R1825 shows why the stronger condition is unavailable for a broad elevated range.

The fitting radius .997 and the initial enclosing radius 4.98 are sufficient numerical targets. They do not replace the required reach-to-actual-initial-diameter ratio. The returned report also includes the sampled initial diameter and the corresponding ratios. Finite samples, finite differences and an enclosing-radius objective remain distinct from a uniform continuous certificate.

## Native return

The complete high reference was formed from the fixed coefficients and hard data above. At its five projection times the maximum discrepancy in the projected angle v was .005742, .002516, .002646, .024287 and .083350 respectively. At the terminal time the sampled deficits in the lower and upper ray bounds were .618168 and .620655, rounded up. The finite projection therefore lost the hard-ball inequalities already at the reference stage.

At all nine port checks the value discrepancy stayed below 5.56e-17 and the positive continuation changed no hard value. The initial training reference evaluation preserved positions to below 1.66e-30, had sampled inverse-clock derivative above .20037 and gave an independent position-difference normal discrepancy below 4.52e-9 at step 3.5e-6.

Both prescribed iteration stages completed. The first performed 45 iterations in 51 evaluations. The second performed 65 iterations in 135 evaluations. Each retained its own independent nine-phase spatial validation.

| Quantity | Reference, five phases | First fine return | Second fine return |
|---|---|---|---|
| Angular samples | 65 | 131 | 195 |
| Transverse rows | 27 | 47 | 63 |
| Maximum whitened Gram residual | 3.312596 | 7.356604 | 7.999985 |
| Maximum absolute finite-difference principal curvature | 44.665911 | 8809.575177 | 511666.286931 |
| Sampled initial diameter | 9.524974 | 9.815444 | 9.894114 |
| Sampled initial enclosing radius | 4.935296 | 4.974376 | 4.992240 |
| Minimum signed support | .352183 | -2.750360 | -7.824251 |
| Minimum sampled area density | .313596 | .175539 | .232230 |
| Minimum sampled inverse-clock derivative | .200377 | .114997 | .126656 |
| Largest complete sampled radius-.997 ball intrusion | .982710 | .968784 | .985955 |

The final three relative material-row maxima are 9663407.112670, 1456816.868678 and 258394.663833. The final boundary-row maxima remain below 1.03e-15. This distinction is decisive. Both hard interfaces remain registered while the free common metric fails by large margins.

At the final validation stage the nearest sample to a terminal positive normal-ball centre is only .0110448813 away. Its target distance was .997. The selected ordered normal-chord radius is .0148468926 at that phase and .0072518844 at t=.875. The independently checked geometry does not supply the required thickness. The negative support after fitting also loses the ordinary positive-star target.

The large curvature values are finite-difference diagnostics. The independent finer reconstruction uses the same saved coefficient vector and changes the finite Fourier grid. Its disagreement therefore combines grid dependence of the finite reconstruction with derivative sensitivity. It is not a same-point interval proof of a particular large principal curvature. The full metric and normal-ball failures already preclude a positive numerical result.

R1845 supplies a separate exact obstruction for symmetric initial point-star completions with the stated initial mirror geodesic and J images of its inner balls. The deformation variables here are not constrained to preserve the mirror. The numerical failure above does not extend that theorem to arbitrary asymmetric completions.

## Sources and budget ledger

The successful native trigger is 509802a12ff12533b6c9fcd1a489fe26ca806ea3, run 48744685788, job 149845237915. The immutable workflow blob is 78035007fe993575b2b461241b06f9df4d500b9e. The native pull read main 04eb4d0a2f9673d0f18f16da0129285ef70b0990 at 2026-12-11T08:25:30Z with all three governing README blobs unchanged.

Artifact 16499749351, spatial-high-latitude-104, has 118,840 bytes. Its ZIP SHA256 is 891c7743ee5fb809b04b91f89ac3739d4a0fd4ce8c68323b57463dabaaa91004. An independent native artifact read in run 48746434838, job 149851107828, confirmed both iteration counts and the saved file identities.

| File | Bytes | SHA256 |
|---|---|---|
| high_budget_ledger.json | 884 | 05faeefaf1e75862efb32a4acf9edd1acb9b29af2bb3f0b4d575bf152f406cf6 |
| high_reference_seed.npz | 6667 | de1b4e7a65c03a126542a48fac7039b3cd7baacc30545c1faa83e1250af129fe |
| high_latest_0.npz | 7310 | 4e7f025f5b8dc6d0f525d6984605304ead4363ca139a1a14edb36251bb1813bc |
| high_latest_1.npz | 7383 | 376302920f1d3e333a75084060cc0ab03417efdcad2fd13f8ba2cc7cf48b61c6 |
| high_latitude_states.npz | 13219 | 1c5f799a4894c8fc4aa85b87ac272f24ede5aac2b25718918201fe96dd528b85 |
| high_latitude_results.json | 35334 | b1ed09807543a4dfb8b86387c64f79f35a4a347bd2c6df467db24777e36c5393 |

The first high launcher at run 48741421227 stopped at C++ compilation because the embedded source reader contained its enclosing raw-literal delimiter. The repaired launcher changed the outer delimiter. The Python sources and both registered budgets were unchanged. The original low-height run 48728672811, artifact 16493007504, remains an unexecuted low-height optimization following its failed preflight. The two high-input stages are the actual execution of those carried iteration budgets.

The exact three new source files can be recovered from notes/r1833-native-sources.json using scripts/r1813/restore_cpp_workflow_sources.py. The new source restorer obtains the nine previously recorded physical and latitude inputs from the two original workflow revisions and checks every source Git blob SHA. The returned artifact also contains all restored Python inputs.


## Remaining mathematical task

A successful reference projection, a smaller finite residual or the completion of the two budgets does not establish the closed large-amplitude common-metric family. The remaining requirements include a fixed limiting material metric, refinement on that same physical input, uniform immersion and embedding, and a continuous full-reach estimate. Every numerical failure in those targets is retained in the returned records.
