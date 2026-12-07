# A full-circle Fourier material chart on the R1330 movie

**Status: proved chart/metric bounds for the stated dyadic controls; numerical evidence for the strain values.**

The starting surface, two signed rolls and three moving polar marks are the exact R1330 body and material packets. The new variables change only the material coordinates on its shoulders. The following metric test uses 84 even angular harmonics and includes the full mixed Gram entry.

On a half shoulder write the original material coordinates as $(v,q)$, and set
\[
 \chi(v,q)=(V,Q)=(v+\eta(v,q),q+\zeta(v,q)).
\]
Here $\eta=\sum a_j(v)\cos 2jq$ and $\zeta=\sum b_j(v)\sin 2jq$. For new material label $(V,p)$ and phase $h$, use the old unmarked Cartesian shoulder at $\chi^{-1}(V,p+h)$. Use the original R1330 family on both complete marked caps. All controls vanish through two jets at $v=.998$ and vanish identically beyond it. At the waist, $\eta=\eta_v=\eta_{vv}=0$ and $\zeta=\zeta_v=0$. Odd signed-radial reflection for the radial displacement and even reflection for the angular displacement therefore give the required strong spatial $C^2$ seam and continuous phase dependence. The full circle uses the displayed Fourier functions.

The designed metric, fixed across all phases, is
\[
 g=A(V)^2(1+e(V))\,dV^2+R_*(V)^2(1+k(V))\,dp^2
\]
on the shoulders and agrees with the original metric on the marked caps. The two scalar multipliers have zero value correction and first derivative at the waist. For every phase, the shoulder operator error has the same supremum. It equals the supremum on the entire original shoulder of the relative eigenvalues of $I-\chi^*g$ with respect to $\chi^*g$. Indeed the phase translation preserves this one radial metric, and the inverse chart covers the entire material cylinder. In particular the computation fits no phase-specific metric. On the complete caps and on both $v\ge .998$ collars the original exact isometry still applies.

For each angular frequency, the driver fits both chart displacements against all three linearized tensor entries. It then fits localized amplitudes and the two radial metric profiles by active cuts and compares the complete nonlinear matrices. Inverse chart points on three grids come from the authenticated signed packet evaluator. A separate final audit samples irregular material positions by starting at native Cartesian parameters, pushing them through the actual R1330 chart and reevaluating $A,R_*$ at the new material radius directly from the packet. The starting chart and metric controls are all zero. No state or sampled grid is stored in Git.

| Sample | Zero controls | Fitted chart and metric |
|---|---:|---:|
| Training $195\times97$ | .0038187755144 | .0037569943593 |
| Training $251\times145$ | .0038211559352 | .0037569943593 |
| Independent $297\times193$ | .0038159092603 | .0038034797504 |
| Independent native 137475 points | .0038188840884 | .0037996544498 |

For the measured state the numerical payload hash (names and little-endian C-order words of `p,ac,bc,modes`) is `fcd10e4ba9b5a833e5be0ecb7550d67eab7116ddbb3c4a84d7362f0c9800ade1`. This excludes run-specific file paths in the local archive. The final full-circle chart check treats every saved binary64 coefficient as an exact dyadic number. The mathematical chart uses the exact products of the radial spline and band coefficients; the target multipliers likewise use the exact dyadic scaling represented by binary64 .0038. Floating-point point evaluations approximate those functions. On each common radial knot interval it bounds each spline and its derivative by the supporting control points, applies the product rule to each angular amplitude, and sums absolute Fourier coefficients. It gives
\[
 |\eta_v|<.002339,\quad |\eta_q|<.001345,\quad
 |\zeta_v|<.005087,\quad |\zeta_q|<.001793,\qquad
 \det D\chi>.99586567.
\]
The lower bounds for $1+e$ and $1+k$ exceed .99947803 and .99882889. The fixed boundary circles, degree one and uniformly positive determinant give a global diffeomorphism. Hence the whole image, its original all-phase reach and diameter, the marked-cap image separation, and the unchanged material labels on the waist retain R1330's bounds: $2.56921<D<2.56925$, reach at least .256926, $\delta_{\rm mat}>.51840466$ and $\delta_E>0$. The tabulated strain maxima are finite samples. Their size exceeds one ppm and the procedure varies the metric at design time. A full-domain estimate and true convergence with all inputs frozen remain open.

From the topic computations directory, build the public packet evaluator, fetch or rebuild the SHA-checked R1330 packets as in the packet-material-movie workflow, then run

```sh
python r1330_packet_points.py "$PWD" "$RUNNER_TEMP/pointbuild" --fast
OPENBLAS_NUM_THREADS=1 python r1330_fourier_gauge.py "$RUNNER_TEMP/pointbuild/points_fast.so" "$RUNNER_TEMP/body.packet" "$RUNNER_TEMP/material.packet" "$RUNNER_TEMP/fourier-gauge"
```

The driver prints the measured payload hash and all checks, and writes replay artifacts only to its output directory. `--audit-state path/to/state.npz` reruns the exact chart proof and independent native measurement. `--smoke` uses smaller grids, 12 harmonics and one optimization step.

The complete source imports only the already published packet-movie basis/jet utilities and the authenticated packet ABI. The directory-external workflow visible-larger-6b811939-r1330-fourier-gauge.yml regenerates its full three-grid fit, independent native-point audit and exact chart check from zero controls. It logs the actual returned payload and proves the chart bounds for that returned word; no public replay outcome is asserted before that run returns.

## Completed public cold return

The complete public [run 47762484991](https://github.com/Rogerhu12/math-research-public/actions/runs/47762484991), job 146439961962, finished on 2026-12-07 at 14:17 Asia/Taipei. Its actual partial-checkout pull read `3d2db1220bdbc732196280ccf146d48021a76a02`; the immediate root, topic and definition README differences were empty. Both original packet hashes and the complete native evaluator build passed. The three inverse grids had maximum errors at most 4.778399897986674e-13.

All six accepted fitting steps completed. The two training peaks were .0037569943592134164 and .0037569943592202473; the unused 297 by 193 grid gave .0038034797503649228. The independently regenerated numerical payload is exactly `fcd10e4ba9b5a833e5be0ecb7550d67eab7116ddbb3c4a84d7362f0c9800ade1`. The actual saved state file has SHA-256 `2c26c870c0c7b3595d970585dc561ee33687ec1c65482bb053aa1d4679894e8a`. Its exact rational chart proof gave determinant lower bound .995865671887371 and positive metric-factor lower bounds .9994780323460878 and .9988288945663036; these displayed decimals are rounded outputs of the rational bounds. The independent native test used 137475 points and obtained peak .003799654449761658 and RMS .0027008222733372798, with zero-control peak .0038188840883072524. Thus the public result confirms the measured modest improvement and still fails the required ppm gate.

The seven-file artifact is `r1330-fourier-material-chart`, ID `16034676663`, 82195 bytes, with uploaded ZIP SHA-256 `b623809e3ed0efdba09d13ce8cc68715461b8f93dafcc8b6edf0410f77725174`. The complete decoded scientific job log and uploader receipt were read; no local archive download during the host outage is asserted. Later metric analysis must use this actual state and its complete radial multipliers, without silently substituting the original target.
