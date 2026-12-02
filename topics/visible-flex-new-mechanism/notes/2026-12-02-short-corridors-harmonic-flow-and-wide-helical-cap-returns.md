# Three actual returns: short screw corridors, the full harmonic flow, and a wide helical cap

Session Astra-new-mechanism-4fe8b2c7-20261202. These runs used checkout 6739b581ea35bd2a6758f07b5d974c4ae6b4621a. None supplies a complete admissible closed motion. All input changes are identified below; fixed-input refinement does not change a metric, control vector or time law.

## A genuinely closed curve with a short screw corridor

[Run 46868420228](https://github.com/Rogerhu12/math-research-public/actions/runs/46868420228), job 143415851612, ran [the BM corridor continuation](../scripts/torsion_bm_helix_corridor_continuation.py) from the actual thicker BM core. The degree-128 cosine reference differs from the original curvature by at most the sampled 2.5321122976151855e−10. Of 84 new platform trials, 83 met the coarse period test. Eight received the independent full-period integration and complete five-layer band check; all eight passed the two floating band thresholds. The independent full-period frame/position residuals remain recorded, rather than treating the reflection construction alone as closure.

Band thresholds do not settle whether any thick closed carrier can contain them. Intersecting the signed rolling-ball necessary bounds with the diameter ceiling certified by the particular material lower witness leaves three nonempty negative-orientation intervals. Every positive-orientation intersection is empty. The useful negative intersections are:

| Original returned rank | side / width / policy | quarter length | true phase | weighted full-O(3) material lower reading | rolling conditions intersected with the current witness ceiling |
|---|---|---:|---:|---:|---:|
| 4 | 0 / .56 / 0 | 1.5442159453918893 | .8879241686003363 | .6266336915367638 | [1.846696547337218, 2.088778971789213] |
| 7 | 1 / .44 / 0 | 1.6207936517826769 | 1.3979345246625587 | .7429722292130767 | [2.2932472734124643, 2.4765740973769224] |
| 1 | 0 / .60 / 0 | 1.6026541821548022 | .8814598001851411 | .6192025866548450 | [2.059879957052848, 2.0640086221828167] |

These intervals use the particular measured witness and the sampled necessary rolling constraints. Specifically, the witness divided by .3 is a sufficient ceiling for this one certificate, not a necessary upper bound on the true material displacement. A reversed interval alone does not exclude other material witnesses or all completed carriers; only a contradiction between the purely geometric necessary bounds does that. They are neither existence intervals nor upper bounds on every possible material witness. Rank 0 has the largest band score but its negative interval is reversed, [3.0827661973497396, 2.6208140628238694], so it is not the input chosen for the next closed-carrier construction.

Rank 4 has constant corridor curvature −3.1425587226191007. Its band padded diameter is 1.865813503502687, sampled whole-band normal radius .2599518901686743, and independent full-period frame/position defects 2.7766004755463023e−12 / 2.669845440431462e−12. Its exact returned five controls, the other two useful states, the normalized weights of each material witness, and their provenance are retained in [a small continuation state](../computations/bm-helical-three-closed-carrier-seeds-20261202.json). No 84-point scan needs repeating to continue them. The complete transverse torus, its actual common metric and continuum thickness are still open.

The numerical main and short JSON formatting took **8676209106 ns** externally. The module's execution timer is 8675405003 ns; its inner scientific section reports 8672118956 ns. These are nested scopes, not three costs to add. Source SHA256: aaba7cbb445092f17207c933d0fdc9e39ff34d7c9929e26a61addc3053552456. Summary: 44243 bytes, SHA256 df03912cc3bea243b30da66bd1004772c72aa9893a9e4030260ad331d4309126. Artifact 15595559713: 12850 bytes, ZIP SHA256 1b5ee281fde0a840a6c972285f17b286d76c5b870e4a5759aaba0b981f58c126.

## The actual full-period harmonic material flow

[Run 46868420330](https://github.com/Rogerhu12/math-research-public/actions/runs/46868420330), job 143415852720, used the corrected half-open periodic coordinates and flushed each numerical checkpoint. The original actual 76 physical coefficients and radius .214296875 were preserved. The earlier failed call's cost remains separately in the [preceding return](2026-12-02-actual-mantle-pole-fields-and-complete-quartic.md); its unsaved outputs were not claimed as recovered.

The analytic Killing-metric control gives full-phase Gram errors 4.7160564235734445e−5, 2.832455808503272e−6 and 5.436123990263654e−7 at resolutions 33, 65 and 97. The underlying harmonic form errors are approximately 2.1e−11, 1.0e−11 and 9.8e−12. The larger phase error comes from the numerical flat-coordinate reconstruction and inversion and must still be reduced if used near the final tolerance.

For the same physical torus, the full-phase metric errors are **1.9718521849416482 → 1.9675503897233972 → 1.966976002672583**. This is a genuine fixed-input reading, not near isometry. On the finest grid the actual advected labeled pair changes distance from 2.6896887880224796 to .9912714747238343, giving the half-difference .8492086566493227. Dividing by the derivative-padded diameter estimate 2.798176032284055 gives .30348650222557394; that padding remains an estimate. The full orthogonal Procrustes RMS reading is .6693311689577046. These are readings of the actual harmonic material map, including its transverse drift, not a replacement by an assumed coordinate shift.

The initial shape's fine sampled reach ratio remains .01187386388689445, with maximum curvature 31.293696754677995. Of 16 estimated shape candidates, eight were checked geometrically. Three improved sampled thickness enough for the harmonic check, but their full-phase errors increased to 2.075228916737354, 2.2102836825117738 and 2.2337560167508053. No candidate was accepted; there is no changed final shape to claim. The declared second optimization stage did not run after the first stage found no admissible step.

Actual main including checkpoint formatting, flush/fsync and output: **7528211161 ns**; reported internal execution 7527564718 ns has an overlapping scope. Source SHA256 bcd707e102b12b6615ed96e6baacef29da644bcd51d3d9a206a87bbc0ccf186e. Summary: 28860 bytes, SHA256 96ad767e75fa90d2039222fabbd4ca327a05264b86b8b28c656daba19d43caa8. Artifact 15597850928: 13570 bytes, ZIP SHA256 74fdcb2794d39b99b5da1f90447183c4ed2462523c875a38cc22d2871f555c4e. The checkpoint file includes all controls, baseline readings and rejected actual shapes.

## The new short-wide metric and the real helical polar disk

[Run 46868420180](https://github.com/Rogerhu12/math-research-public/actions/runs/46868420180), job 143415850524, used the new fixed reference Rf=.85, L=.105, B=.001 and the exact screw-pole time law κ=1+1.5s, τ=1.2s. The older 90 controls were only an initial guess for 170 controls. One 12-step coarse fit changed the squared training objective from .07751628079424148 to .012573964191356682; the returned 170-vector was then frozen on all three grids and ten sampled times. It is saved as a [small continuation state](../computations/r938-helical-wide-shared-170-state-20261202.json).

The integrated speed representation repairs the previous narrow-shoulder derivative defect. Its worst independently measured second-derivative shoulder error is **7.359164739817459e−7 → 4.41991021560284e−9 → 1.0099143743502736e−9**, for degrees 40, 56 and 72. First-derivative and independent radius checks approach floating roundoff. The helical disk's independent 45/83-node quadrature, actual angular derivatives and second form checks also agree to their stated floating precision. The proved .235 normal tube is for the complete polar patch, not the unknown rest of the closed surface.

The positive-curvature outer Cauchy march is numerically unstable even on its undeformed reference: at s=0 its final whole Gram errors are 6.626485497992074e−12, 1.2033474574367782e−8 and 1.730944393912927e−5. At s=.02 all three grids eventually stop; at s=1 the last reached v values are .8371486917075912, .7721381758744166 and .7625069883435762. The finest s=1 inner-shoulder and true cone Gram errors are 4.734036167780031e−9 and 2.8501214721643464e−8, before outer-march failure. Refinement amplifies small Cauchy errors on the positive-curvature region. None of these stops is an analytic nonexistence result.

The independently evaluated full bridge starts with Gram error about 2e−13 but has final operator Gram errors **.7586962405709139 / .7581639863148205 / .7586854925857489**. The three final separate relative Gram maxima on the finest grid are .3766630264172155, .5693969528179501 and .6597594683585508. Its maximum curvature is 39.58087353015101, and the two-cap ordered-secant radius sample is .02992067554588238. Already at s=.25 the fine curvature is 5.255608546866187. This actual bridge fails both metric and thickness gates. Its improved coarse fit is not convergence to an isometry.

The next measurement reads these actual NPZ cone states directly. For a rotating reference, Codazzi gives
$$
L_v=M_\theta+(p'/p)L+pp'N.
$$
If the shape operator norm is at most B and an outer shoulder has width Δ, integrating on an angular interval I yields
$$
\left|\int_I(L_+-L_-)\right|\le B\Delta p_{\max}(2+2|I|).
$$
At a positive-K end, continuity fixes the sign of L+ around the circle and gives |L+|≥p+²K+/B. This produces a necessary interval-average constraint that does not integrate an unstable Cauchy problem. Actual floating averages still require error control before any strict exclusion is claimed.

For the same initial geometry the ideal sphere-center height is .1155−S*, with S*<.085; the ideal pole height exceeds 1.0305. The proved smoothing displacement is below .00013, so the actual pole pair has distance >2(1.0305−.00013)>2.060. Thus B=10/2.060 is a valid necessary curvature ceiling for any family meeting reach≥.1D. It is kept separate from B=10/2.081, which uses a sufficient upper diameter bound, and B=1/.235, a stronger independent target. The four source reflection axes keep their true material azimuth through the fan; the screw-pole internal phase changes the chosen deformation direction without relabeling these material axes.

Actual outer main including diagnostics and summary/state output: **18098736442 ns**. The three nested level timers are 5613447072 / 4892865231 / 7564035318 ns, not additional independent costs. Source SHA256 b469d4a2ec4d361b1470de94c0832a4339851e7c8f4d38be87c1b6025324bd19. Summary: 282450 bytes, SHA256 1b0df7f505af2c87fc4b68e1d283ddc46ffa372c95f86a521385bdef463375fa. Artifact 15597905161: 375811 bytes, ZIP SHA256 b15d00143f53be08eb1020bf6de01879bd2615c983e6c95ebc5642a024530c7d.

The actual NPZ states are 75645 / 113854 / 150642 bytes, with SHA256 respectively 3a115e4d4eea074538993aebd572f5c96142f828caebdb3361890f5d3703f3a3, 9576cb5b1098a47f266bbdc815357bef7b828f401ca410a0e8ef47a773cd14e8 and 1d4f62a26cdbc187dfd1731a785946df4ecedef260530b8fe4c133b64988ed35. They stay in the official artifact; no reproducible archive or full log is copied into git.
