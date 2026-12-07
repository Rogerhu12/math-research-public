# Whole frozen clock: resolved defect and an invertible block refinement

This continues the *same entire metric* in R1373. It does not supply the missing macroscopic displacement. The completed public input is frozen-second.npz, SHA-256 **17a6fd2a9cdbf943c17a508a62db6453c0c6b18adb7f782c59d0ffdd7e810d7e**, from run **47737425084**, job **146360873526**, artifact **16028726234**. The canonical tensor file is **9ece4b3a46aab2af4c5550c34d7d217fbb74041518a7ef7fc7c358fee3323129**; its complete 1925 signed frequencies and three complex coefficient rows have content digest **3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474**. The existing all-domain bound on this input is $2.674\,10^{-9}$.

## What the actual residual says

The new complete source larger_clock_residual_spectrum.py evaluates the actual Cartesian first derivatives and that literal tensor. At the exact bandwidth of the $128\times6\times3$ world, the $514\times48\times14$ numerical grid resolves all finite Fourier frequencies of its Gram tensor. The FFT is a numerical diagnostic, not a directed interval certificate.

The native completed diagnostic gave sampled relative operator error $2.0581402399541013\,10^{-9}$. For the coefficient table only, scale the three raw defect rows by the global means $\bar E,\sqrt{\bar E\bar G},\bar G$. The sum of the absolute scaled coefficients was $2.1261500951752022\,10^{-8}$. Its time-frequency-zero part was $2.087779760258983\,10^{-8}$; the $|k|=1$ part was $3.774967504756149\,10^{-10}$ and each $|k|\ge2$ part was at most $3.052\,10^{-12}$. The largest angular sectors were $|m|=2$ ($1.0649705504575275\,10^{-8}$) and $|m|=12$ ($5.041017712237454\,10^{-9}$). The $129\le|n|\le192$ meridian sector still contributed $2.9022432864675254\,10^{-10}$. Thus increasing angular and meridian bandwidth is warranted; the time tail is already smaller. These are coefficient diagnostics with the displayed normalization, not alternative definitions of the geometric error.

## The change of unknowns

All actual equations and inequalities remain those of larger_clock_frozen_metric.py. For a preconditioner only, take the axisymmetric, time-independent part of the present cylindrical world:
$$
X_0(s,q)=(r(s)\cos q,r(s)\sin q,z(s)).
$$
For $\phi=mq+ku$, an increment has cylindrical components
$$
(R(s)\cos\phi,\ T(s)\sin\phi,\ Z(s)\cos\phi).
$$
Direct differentiation in the moving cylindrical basis gives
$$
\begin{aligned}
\delta E&=2(r'R'+z'Z')\cos\phi,\\
\delta F&=[rT'-r'T-m(r'R+z'Z)]\sin\phi,\\
\delta G&=2r(R+mT)\cos\phi.
\end{aligned}
$$
Use the inherited positive, meridian-dependent row weights. For each angular index, put every allowed radial Fourier coefficient in the complete sampled matrix $D_j$ of these three displayed rows. The actual angle/time quadrature supplies the factor $\sqrt{N_qN_u/2}$. Zero angle and zero time have the ordinary constant-mode factor instead. The omitted identically zero tangential mode is omitted from both matrices.

For $D_j^TD_j=V_j\operatorname{diag}(\lambda_i)V_j^T$ set
$$
P_j=V_j\operatorname{diag}
\left(\max\{\lambda_i,\eta^2\lambda_{\max}\}^{-1/2}\right)V_j^T,
\qquad \eta=10^{-5}.
$$
Each block is positive definite. Its appropriate principal submatrix is also positive definite for the exceptional constant sector. Every actual coefficient occurs in exactly one block; the source checks that complete coverage. Consequently the assembled $P$ is an invertible linear change of unknowns, without deleting any physical direction.

For each outer solve write $x=x_{\rm origin}+Py$. If the original complete residual and Jacobian are $\mathcal R(x)$ and $J_x$, the solver receives exactly
$$
\mathcal R(x_{\rm origin}+Py),\qquad J_y=J_xP,\qquad J_y^*=P^TJ_x^*.
$$
The code uses the actual matrix transpose in the adjoint. The reference rotational world is used only for $P$; it never replaces the true Cartesian Gram, the frozen target, any curvature or normal-chord row, or the material witness. Inactive-row shortcuts remain the original exact shortcuts. The full metric arrays are checked byte for byte in every saved successor.

## Complete run recipe and present status

The source larger_clock_frozen_blocks.py includes the full block construction, retained geometry, nonlinear solve, complete checkpoint writer and a directional/adjoint check of the transformed physical Gram operator. The public workflow visible-larger-6b811939-frozen-blocks.yml authenticates both parent files by the full hashes above, uses Python 3.12 / NumPy 2.3.5 / SciPy 1.17.0, and runs:

- $160\times8\times3$, three passes of at most 18 evaluations, LSMR limit 350, $\eta=10^{-5}$;
- all-domain exact rational Gram verification on 8192 radial cells;
- if that bound is still above $10^{-11}$, $192\times10\times4$, two passes of at most 14 evaluations, LSMR limit 500, followed by 16384-cell verification.

The parameter domains, all time coordinates and the complete target tensor remain identical. Every new physical coefficient starts at zero; all old coefficients are retained. The continuous checker includes the entire angle/time spectrum. Geometric samples from a successor do not inherit the old world's global geometry proof.

The local $160\times8\times3$ pilot and the $128\times6\times3$ transformed-operator check were both killed with exit 137 before returning a successful result. The host then went offline. No accepted preconditioned step or completed operator check is claimed here. The complete source and public run continue the calculation under the repository's normal Actions resources. The already completed residual diagnostic above is separate from those interrupted runs.

## Completed whole-metric refinement

Public run [47755190516](https://github.com/Rogerhu12/math-research-public/actions/runs/47755190516), job 146416812441, completed successfully at 08:11:08 UTC on 2026-12-07. Its actual pull read 953d48034539f1676815f1d8e8e4247d030f8d0f with empty differences in all three README files. The original full parent hashes were checked, and the transformed operator returned adjoint relative error 5.234701561107613e-14 and central-difference relative error 7.0541268298727375e-9.

The actual completed successors are:

| World resolution | Final sampled relative Gram | Continuous all-s/all-angle/all-time bound | Complete state SHA-256 |
|---|---:|---:|---|
| 160 x 8 x 3 | 2.5433300614400975e-10 | 332 / 10^12 | 1f1dd20992ca7cd33b11c20e3963291a952339b799b46b2dd296a2eec8cb3a5b |
| 192 x 10 x 4 | 2.2804221754446078e-10 | 275 / 10^12 | cecc52ebc5123f07cae7d0f8f2a4736b5c84003c30a920b7240f67633a60a678 |

The exact rational continuous checker used 8192 and 16384 radial cells respectively. Both saved targets retained every frequency and every complex coefficient byte for byte, including content digest 3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474. These bounds improve the completed parent bound 2.674e-9, but remain above the requested approximately 1e-11. Each nonlinear pass reached its specified evaluation limit, with optimizer status zero; normal process completion is not convergence to the target.

For the last world, the returned weighted coefficient L1 defect was 1.209869690226762e-9. Its temporal-zero sector was 1.1272071303397658e-9, angular absolute frequency two contributed 8.850797039428168e-10, and the largest individual rows remained at radial indices 2, 3, 4 and angular frequencies +/-2. The 129--192 radial sector contributed 1.1368470800239879e-10. These retain the numerical normalization of the diagnostic above and are not a substitute for the continuous geometric bound.

The final sampled C D was 9.864146397695556 and the sampled four-orbit ratio .005771109375683331. The new world does not automatically inherit the old full reach or embedding certificate. The previously proved small material amplitude still cannot be replaced by a macroscopic claim.

Artifact 16041571835 contains 37 runtime files, 954631 bytes. Its complete ZIP SHA-256 is d3a152a91626eabdbdca64f4837cbf79c82e4ff211c8f4f231d2a5e25e7a830a. The actual operator records, nonlinear returns, both complete continuous-checker conclusions, whole-metric equality assertions and uploader receipt were read. No generated states or certificate arrays are committed to Git.

## Continuation resolving the actual low singular direction

The completed 192-resolution block report exposes a concrete remaining conditioning issue. In angular index one (physical harmonic two), the smallest squared eigenvalue is about .0015448120709554206, whereas the chosen singular-value floor is 3.1904427412171588. The actual smallest positive singular value is about .0393, so that direction's inverse scaling has been clipped by roughly a factor of 81. The direction was never removed from the equations, but the finite iterative solve may resolve it slowly.

The next complete run retains the cecc52 state, the entire target tensor, all domains and the same 192 x 10 x 4 world basis. It changes only the invertible coordinate preconditioner floor to eta=1e-7. For this block the new floor is about .0319, below the measured positive singular value. Positivity and invertibility still follow from the same formula for every eta>0; this change does not refit or reweight the physical metric.

The standalone workflow visible-larger-6b811939-frozen-soft-block.yml authenticates the cecc52 state and original canonical tensor, performs the changed operator's actual adjoint and directional checks, then runs three passes of at most 12 evaluations with LSMR limit 500. It repeats the complete 16384-cell continuous checker and byte-for-byte target check on its actual return. No improvement from this continuation is claimed before those results return.

## Actual return of the smaller-floor continuation

Public [run 47780439532](https://github.com/Rogerhu12/math-research-public/actions/runs/47780439532), job 146497828534, completed successfully at 10:59:14 UTC on 2026-12-07. Its actual initial pull/read was a43df6b4e8c226e62fb3b8a7ed1df0b1c4717559 with empty three-README differences. The full input cecc52 and canonical tensor identities were checked. The new operator returned adjoint relative error 1.398337432134635e-14 and central-difference relative error 1.606821184134681e-9. All three 12-evaluation passes reached their limit (optimizer status 0), with final costs 4.79083743735356e-16, 4.771719457534983e-16 and 4.635690755462439e-16.

The complete output state is SHA-256 2afb82b2d917a4b28426791995c157d18b67ee6ccfed6c28427d5bc1c8eb0373. Every one of the 1925 signed frequencies and all three complex coefficient rows remained byte for byte unchanged, with content 3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474. At the same 192 x 10 x 4 world and 770 x 80 x 18 evaluation grid, the last sampled Gram error was 2.36703593882388e-10. The complete exact-rational Fourier checker on 16,384 radial cells certified **Gram < 280 / 10^12** over all s, angle and time. This is slightly worse than the retained cecc52 certificate 275 / 10^12; the smaller floor has not solved the remaining defect.

The returned weighted coefficient L1 defect is 1.099698335263584e-9: temporal-zero contributes 1.0177753626308215e-9, angular absolute frequency two contributes 8.177143372847723e-10, and the resonant/nonresonant parts are 1.972838242583365e-10 / 9.024145110052476e-10. The leading rows still occur at radial indices 2 and 3, angular +/-2 and time zero. These diagnostics motivate resolving the true coupled linear operator in those sectors. They do not prove a compatibility floor or justify changing the frozen target.

The final sampled C D is 9.864146395308218; 294,052 sampled normal chords have largest violation -.013645933709854341. These finite samples are not a new all-domain reach certificate. The original small-body material bound remains below .01015D and cannot meet the macro condition. Artifact 16053552160 holds 47 runtime files, 1,389,691 ZIP bytes, SHA-256 d5fde7bb275cdb2cb95c26a716f1db371449e33f22ebb31a0574c41741f51cc8. Root read the actual full progress/return, entire residual-spectrum report, continuous certificate conclusion and uploader identity; no separate ZIP download is claimed.

## Actual coupled coarse correction on the unchanged problem

The complete computations/larger_clock_frozen_coarse.py has 7775 bytes, Git e328f438cfcd2aead5e5856daca72c4ddbb19e5b and SHA-256 978a19cf1394277017b72676c8bd9cac570110873b8d1d0a9c6a9848baadaa95. It imports the complete frozen-metric and meridian-block implementations above. From the SAME cecc52 at 192 x 10 x 4, it selects two largest inverse-reference eigenvectors in each time-zero angular block 0,1,2,3. These eight orthonormal physical directions are an auxiliary subspace; all actual Gram rows and the whole world basis remain.

It builds the actual three-row Cartesian Gram derivative over the full evaluation grid, checks a mixed central difference, normalizes columns and solves coupled least squares by SVD with rcond=1e-12, reporting all singular values and the projected normal residual. Each backtracked trial must decrease the original full residual cost AND actual sampled relative Gram while every original geometric row stays strictly inactive. It then exchanges original normal pairs and rejects new violations. Both entire metric arrays must remain byte-for-byte unchanged in each saved state. The continuous Fourier checker remains required.

The local 128 x 6 x 3 pilot on original 17a6 was killed with exit 137 before a successful return. Public run 47815944627 instead authenticates cecc52 and canonical 9ece4b3 and executes:
~~~bash
python computations/larger_clock_frozen_coarse.py work/prior/block-second.npz --out work/coarse.npz --ns 192 --nq 10 --nt 4 --passes 3 --angular 4 --per-block 2 --relative-floor .0000001
python computations/clock_full_gram_bound.py work/coarse.npz work/prior/parent/canonical.npz --radial 16384 --epsilon .000001
~~~
The complete workflow also returns the full spectrum, all identities and actual rule-read commit. No gain is claimed before its actual return, and the small body's macro material limitation is unchanged.

## Actual complete eight-direction coarse return, 2026-12-07

Public [47815944627](https://github.com/Rogerhu12/math-research-public/actions/runs/47815944627)/job146618022289 completed all three passes, original full-pair exchanges, residual spectrum and16384-cell continuous check. CI actual pull/read17caaadddc2fde47b8b398f7cbae2383a6cde12b compared all three READMEs with no difference. Complete source e328f438 was authenticated and the input was the entire cecc52eb state with the entire3980db34 metric, not a mean/pullback replacement.

There were3326400 actual metric rows and8 actual physical columns; the central-difference relative check was1.6418814234484314e−9. All three scaled linear systems had rank8; the first normalized singular values were [1.375047842440947,1.357376796441791,1.0929349226044087,1.005597981769426,0.9495552365578155,0.7545912137406017,0.5876494725594514,0.49461365505269916]. Every trial preserved the original strict geometry maximum−2.0000420202781477e−5.

| Pass | Accepted | Physical coefficient step norm | Starting full cost | Final sampled relative Gram |
|---|---|---:|---:|---:|
| 0 | true | 6.634816692513344e-14 | 4.821167440927395e-16 | 2.2803772154644096e-10 |
| 1 | true | 1.5279004871350114e-15 | 4.821157637451738e-16 | 2.2803772153324926e-10 |
| 2 | false | 1.4880923915645928e-15 | 4.821157581718373e-16 | 2.2803772153324926e-10 |

Pass0 accepted alpha1; pass1 accepted only alpha1/256; pass2 accepted none of12 trials. The full cost changed from4.821167440927395e−16 to4.821157581718373e−16. These are extremely small corrections, not substantive further convergence. Final state SHA2563e316b5c6c73bb7f13870eb03dbdc8d195bba8ca24fc96bc2600388a27c21f7b retained every signed frequency and all three metric arrays byte for byte: SHA2563980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474. Final Fourier coefficient diagnostics still have angular2 L1=8.850886304080008e−10 and temporal0 L1=1.1271925644415992e−9. The original full geometry screen exchanged294052 pairs and had sampled normal-chord radius.27880454852027126, but that sample is not a fresh continuous reach proof.

The independent exact16384-cell metric certificate returned the same whole-domain bound:
~~~text
all s, angle and time relative Gram < 275/1000000000000
determinant margin =
1162587464309525957278972952210522655535848306317615257189075569698 /
26959946667150639794667015087019630673637144422540572481103610249216000000000000
lowest cell10710 of16384
~~~
Thus the entire-g bound remains2.75e−10; original tolerance near1e−11 is not reached. This numerical result tests only the specified eight directions and proves no general infeasibility. The same family remains far below the macro material threshold; do not transfer its certificates to a different body.

Artifact16061177436, larger-whole-frozen-coarse, has46 files and1388143ZIPB, SHA256f9712aa3caa99014185b92d61392ab29fd8d32e2eac0e31ccd2f40bcb72b011a. Root read the complete scientific JSON and exact certificate stdout plus artifact metadata; no new ZIP download is claimed. The full source, literal arguments, input artifact and original continuous-checker identity above remain sufficient to reproduce this return. Repeat of these eight already-tested directions is not the next correction.

