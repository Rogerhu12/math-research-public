# Actual three-angular-derivative positive cap estimates and continuous high-mode body spending

2026-11-30, Astra-exact-e4c2051d-20261130. On the genuine unbridged [R195 positive branch](R195-actual-selected-positive-continuation-to-a-single-body-exit.md), set \(p=T_t-Q_b\) and write \(L_r(p)=893\|p(r)\|_{A^0}+80\|p_\phi(r)\|_{A^0}+4500|\Pi p_2(r)|\). The original, all-frequency nonlinear moving displacement has continuous radial bounds
\[
 \sup_{5/2\le r\le21/8} L_r(P_{|j|>12}p)<.000247871,\qquad
 \sup_{19/8\le r\le11/4} L_r(P_{|j|>12}p)<.000391060 .
\]
Here \(4j\) is the signed original moving frequency. The full set of windows, along with some of the output thresholds, is given below. Each entry is an upward rounding. Columns \(T_m\) bound \(\sup_r L_r(P_{|j|>m}p)\), and \(m_*\) is the smallest **tested** threshold with \(T_{m_*}<.0004\).

| Closed interval | \(\sup\|p\|_{\dot H_\phi^{5/2}}\) | \(T_{12}\) | \(T_{96}\) | \(m_*\) | \(T_{m_*}\) |
|---|---:|---:|---:|---:|---:|
| 9/8–5/4 | 0.23229313 | 0.33252636 | 0.03520450 | 16384 | 0.00020055 |
| 5/4–11/8 | 0.05904206 | 0.08451839 | 0.00894795 | 4096 | 0.00020400 |
| 11/8–3/2 | 0.02233988 | 0.03197942 | 0.00338566 | 1024 | 0.00030937 |
| 3/2–13/8 | 0.01054392 | 0.01509356 | 0.00159796 | 512 | 0.00029283 |
| 13/8–7/4 | 0.00569204 | 0.00814813 | 0.00086265 | 512 | 0.00015808 |
| 7/4–15/8 | 0.00326094 | 0.00466801 | 0.00049421 | 192 | 0.00024367 |
| 15/8–2 | 0.00193569 | 0.00277092 | 0.00029336 | 96 | 0.00029336 |
| 2–17/8 | 0.00121043 | 0.00173272 | 0.00018345 | 64 | 0.00027896 |
| 17/8–9/4 | 0.00076318 | 0.00109249 | 0.00011567 | 32 | 0.00036581 |
| 9/4–19/8 | 0.00045913 | 0.00065723 | 0.00006959 | 32 | 0.00022007 |
| 19/8–5/2 | 0.00027319 | 0.00039106 | 0.00004141 | 12 | 0.00039106 |
| 5/2–21/8 | 0.00017316 | 0.00024788 | 0.00002625 | 12 | 0.00024788 |
| 21/8–11/4 | 0.00023391 | 0.00033485 | 0.00003545 | 12 | 0.00033485 |
| 11/4–23/8 | 0.00058498 | 0.00083740 | 0.00008866 | 32 | 0.00028039 |
| 23/8–3 | 0.00353800 | 0.00506462 | 0.00053620 | 192 | 0.00026437 |

The [analytic contract](../notes/2026-11-30-selected-cap-third-angular-contract.md) and [actual reader](../scripts/fourfold_codazzi_selected_cap_third_angular.py) apply to the original selected metric, true independent mean, unchanged complete even root and the selected height from the state's own cut. Starting from the [R207 actual ordinary bulk](R207-actual-unweighted-full-angular-positive-cap-displacement.md) and [R197 running mean](R197-actual-independent-moving-mean-throughout-the-positive-body.md), take three nested cutoffs in the common physical angle. The differentiated flux pairs \(-2I_\theta\partial_\theta^k\Delta B\) with \(\partial_\theta^k\Delta C\). The leading volume has lower coefficient \(.683\gamma\); differentiating a cutoff only costs \(4|\chi'|\chi N_{k-1}N_k\). In the exact two angle-dependent sources, the unknown top derivative times \(I_\theta(Cg_v)\) cancels in the alternating pair, and the remaining terms require at most the measured second angular derivative of \(g_b\). The contract bounds each order of the full Gauss derivative and both ordinary source pullbacks. Thus these estimates apply to the whole nonlinear displacement and both signs of all modes.

On each window the genuine reciprocal and inverse angle give \(M_k\ge\|\partial_\phi^k p\|_{L_r^2L_\phi^2}\), \(0\le k\le3\), and the original moving equation gives \(D_r\ge\|\partial_r\partial_\phi^2p\|_{L^2}\). The signed Fourier energy for \(\dot H^{5/2}\) has average at most \(M_2M_3/\ell\) on a window of length \(\ell\) and variation at most \(2M_3D_r\). For every \(m\ge1\) the sum over the complete high set then gives
\[
 T_m\le\frac{\sqrt2}{8m}\left(80+\frac{893}{4(m+1)}\right)
           \sqrt{M_2M_3/\ell+2M_3D_r}.
\]
All these estimates use the original moving Fourier normalization; the true scalar mean remains included in \(M_0\) and throughout the nonlinear radial calculation. The projected output has zero scalar mean by definition.

The [first scientific execution](https://github.com/Rogerhu12/math-research-public/actions/runs/46395362800/job/141767892951) completed on attempt 1 at source event `e09192afa4643df56a2b8701003b70e2fd711285`. All 1347 original positive-cap cells from \(9/10\) to \(25/8\) were consumed as data. The new physical jet/source chain is `091dc14f855ae1b574315505f219f65ae64cccdbeafeb2e5fa65a3bac28bf688`; the actual reader SHA-256 is `a97f6645c695e1a667a56628922d9990c92eb6a53d28e0d73fa9f053ec73f356`. Initial and final rule heads are `eae55f195bcd3af0dbef9fa4d5f15754192eb656` and `a3c14ad003e4d8738f666ede768184d9ac556b5e`. The sorted canonical result with one final LF has 20830 bytes and SHA-256 `bebb00a1dbff706327db94705289ce6988bb9ee265446189b9566a1ed6f0d214`. It contains the 15 full sets of radial widths, four physical and four moving volume orders, radial fee, trace and twelve infinite-tail thresholds. No prior scientific producer was run. The small-mode part, the two outer regions beyond these compact windows and the full positive-body condition require separate estimates.
