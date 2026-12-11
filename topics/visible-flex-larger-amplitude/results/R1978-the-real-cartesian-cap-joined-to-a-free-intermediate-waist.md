# R1978. Rejoining the whole radial Cartesian cap with a free intermediate waist displacement

**Numerical failure.** Use the actual 25-time radial Cartesian grid of R1872, with its position and the complete six evaluations at $x=3.2$. The cap of R1876 has an exact center correction fixing its mathematical outer two-jet. Here we take the floating outer evaluations from the same grid. The following computations check the numerical interface against the returned six traces independently. They do not transfer an analytic or finite cap theorem to a new shoulder.

## Changed boundary and interior constraints

Use the [R1938 Cartesian ansatz](R1938-cartesian-positions-with-a-prescribed-dirichlet-rim-and-inversion.md), now with $d_0=2.9430145053315812\cdot 10^{-6}$ and with the direct two-jet of the developed disk for the particular part. Interpolate the stored six outputs in time at the 25 Lobatto nodes. Use the 257-angle periodic interpolants of $P,P_x,P_{xx}$ at the selected time after projecting to the mirror parity. Subtract the angular position average and allow the one translation in the mirror plane given by the constant mode. Differentiate these three interpolants to obtain $P_q,P_{xq},P_{qq}$ for the actual shoulder. All six of the original trace outputs are compared to that position at the end, after one common translation. The numerical angular derivatives from the earlier period correction in R1938 no longer enter the particular solution.

Transfer each previously returned homogeneous correction separately by padding its unconditioned Chebyshev coefficients with zeros and solving for the larger conditioned null-space coordinates. This preserves the inversion and clamping identities. Use the same normalized three-row objective and absolute principal curvature penalty as R1938, changing the nonlinear Gram scale to $.00054$. The half-chord term is $\gamma(m-m_{\rm lin})$, where $m_{\rm lin}$ interpolates the two endpoint half-chords at labels $0,\pi$. Especially in sections 0–1 the cap's time parameter no longer imposes a time parameter on the material amplitude.

The actual waist evaluation also forms $T=P_q/|P_q|$, $N=P_q\times P_x/|P_q\times P_x|$ and $D=N\times T$. Then
$$
 k=-P_{qq}\cdot N/|P_q|^2,\qquad
 m_S=\frac{-P_{xq}\cdot N/|P_q|-(P_x\cdot T)k}{P_x\cdot D}.
$$
These are the angular and mixed entries in the actual orthonormal frame, even when the first form is inaccurate. Inversion forces $k,m_S$ to be respectively even and odd under the material half-turn and forces $T,D$ to be odd and even. This direct check of the four functions does not use the nonvanishing-curvature hypothesis required to infer the full join from shape alone in R1974.

## Complete returns

Run 48774200074, WORD=0, PART=waist, SECTION 0–3, using `python scripts/r1978/source.py > coupled.py` in the topic with [the edit](../scripts/r1978/source.py), the R1938 program and dependencies. Read each corresponding R1938 accepted state (36, 36, 36, 45 updates), and the R1872 high-order uncommitted archive 16517151383, SHA256 edab86d22980b5a903b1f6930933881c67b07801a3db8b3f1e3ac862da5e70ff, member whole-radial-cartesian-cap.npz. No prior iterates are repeated.

| Section | Phase | $D,M$ | Fit grid | $\gamma$ | Accepted |
|---|---|---|---|---|---|
| 0 | 1/2 | 27,22 | 57 by 72 | 0 | 62 |
| 1 | 1/8 | 27,22 | 57 by 72 | 0 | 53 |
| 2 | 1/24 | 28,23 | 59 by 75 | .0015 | 51 |
| 3 | 1/2 | 34,29 | 71 by 91 | .4 | 63 |

All updates returned. At step $10^{-8}$ the scaled directional gradient and normal discrepancies were below $1.15\cdot10^{-8}$. On the final 165 by 412 full-angle audit, the maximum six component interface difference over all sections was below $1.14\cdot10^{-9}$. The numerical discrepancies in the waist parity of $k,m_S,T,D$ were below $1.70\cdot10^{-12}$. Sampled absolute errors and actual measured half-distances follow.

| Section | $m$ | Perpendicular half-distance | Radial Gram | Mixed Gram | Angular Gram | Max absolute curvature |
|---|---|---|---|---|---|---|
| 0 | 1.006158 | 1.003986 | .00441385 | .00432165 | .00490861 | 3.17986 |
| 1 | 1.253595 | .736832 | .00542900 | .00475523 | .00478896 | 3.39251 |
| 2 | 1.310274 | .692705 | .00234355 | .00185964 | .00176734 | 3.42439 |
| 3 | 1.000071 | .996187 | .00416880 | .00401805 | .00404275 | 3.21841 |

In every section the largest demonstrated Gram error occurs in $.35<x<1.5$, whereas the new cap join is at $3.2$. On the half-time waist, the sampled minimum of $k$ was $-.14823$ in section 0 and $-.65329$ in section 3, with positive maxima in both. The same fields therefore fail the nonvanishing condition as well. The direct outer boundary has removed the earlier numerical interface discrepancy to high accuracy, but simply releasing the intermediate amplitude does not yield a metric-compatible connection in these attempts. The results do not exclude another motion, including change of the trace or loss of the imposed mirror.

Uncommitted output archives by section with SHA256

- 16516974354  31626d208090a05a7182f4aa993c523f3ad53c1fdbbb717758d020801321766a
- 16518330159  af0e4defd841098f61e6f9e1712f94c1cc7b7523f41582dad6ea36824cc22dfd
- 16518565137  d50819d952514c17c70ad34b07e522749fb0ffb899f4880b5671947a72657082
- 16517917872  3b8ac48ebf6e64c9124e81ec2198241d1872b4502e8d0f1c99336d49264c3941
