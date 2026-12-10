# The locked R1511 core with an explicit oscillating right profile

This is a new literal input and its original fixed budget. It does not supply a nonlinear isometric disk, a completed left cap, an all-frequency inverse, or the final closed movie. The actual core is the compact R1511 core. The new right profile replaces the non-explicit tail selections by stated functions and four finite controls. The old plateau-only fits had zero slope on the entire locked core and tested a different input.

## One stated physical profile

Let $A=7/5$, $a=\sqrt{18/5}$ and $T=23/20$. Solve
$$
r_{XX}=2a r_X+(X^2-A)r,\quad r(T)=1,\quad
r_X(T)=q_-+(q_+-q_-)/4,
$$
where $q_-=a-\sqrt{a^2-A+T^2}$ and $q_+=a-\sqrt{a^2-A}$. Set
$$
\lambda=\frac{1/4}{e^{2aT}r_X(-T)},\quad
r_{\rm phys}=.6r,\quad w_{\rm phys}=.48\lambda e^{-2aX}r_X .
$$
The two locked vertical modes are $f_2=e^{aX-X^2}$ and $f_3=Xe^{aX-3X^2/2}$. The source derives both physical radial derivatives from this same ODE. Its floating integration and inverse interpolation evaluate these declared functions; they are not a physical interpolation definition or a directed error proof.

On $.601<r<.609$ a flat-ended exponential step blends the core's normal slope $\nu=w/\sqrt{1+w^2}$ to a positive baseline $\nu_b$. Add the rounded trapezoid with corners $.615$, $.615+.96/2.68$, $1.403-.96/2.68$, $1.403$. Its height is $.96$ and slope $2.68$. Each positive-part function is convolved with six uniform kernels of total half-width $.0002$; the source gives the finite truncated-power formula and its exact expressions off the transition.

The four controls are
$$
\log w\longmapsto\log w+\sum_{\ell=1}^4\alpha_\ell
\left(1-\left(\frac{r-c_\ell}{.00055}\right)^2\right)_+^6,\quad
(c_1,c_2,c_3,c_4)=(.6097,.6110,.6123,.6136),
$$
with $-10\le\alpha_\ell\le10$. They lie in the weak positive interval after the exact core blend and before the strong lobe, preserving five derivatives at their ends.

Set $R=1.425$, $R_t=1.405$, $L=n_0(R-R_t)$ and
$$
n=\frac L{R-r},\qquad \ell(n)=-n^{5/2}+n^2\sin(2\pi n).
$$
On $r\ge R_t$ use the new literal tail
$$
w(r)=\frac{\nu_b}{\sqrt{1-\nu_b^2}}\,
e^{\ell(n)-\ell(n_0)}.
$$
A flat-ended exponential cutoff multiplies the log-slope change between $1.4032$ and $R_t$ to join the positive baseline.

| Original word | $n_0$ | $\nu_b$ |
|---|---:|---:|
| n3-b10 | 3 | $10^{-10}$ |
| n3-b12 | 3 | $10^{-12}$ |
| n4-b10 | 4 | $10^{-10}$ |
| n4-b12 | 4 | $10^{-12}$ |

This tail is positive and extends smoothly by zero at $R$. Indeed $\partial_r=(n^2/L)\partial_n$ and every fixed derivative is bounded by a fixed polynomial in $n^{1/2}$ times $\exp(-n^{5/2}+n^2)$. It vanishes faster than every power of $R-r$, so its primitive joins a constant graph height with all derivatives. This flatness statement supplies neither a quantitative curvature bound on the finite beginning nor an endpoint-flat solution line for a height equation.

The different Morse-cell construction in [Hu, Sections 5.1--5.8](https://hexagonmath.org/pdf/2611.00534v1) and [its exact source](https://hexagonmath.org/api/v1/works/2611.00534v1/source?path=05-flat-end-chain.tex) uses freely selected amplitudes to avoid all matching resonances. No such selection or inverse is silently attributed to this sine tail.

## Original budget and its exact meaning

Literal [actual_r1511_outer.py](../scripts/r1511-explicit-outer/actual_r1511_outer.py): 14032 bytes; Git blob 0a70e12a293c8ae62aef4a8cd343c671a1e160f9.

Original [Actions run 48476900892](https://github.com/Rogerhu12/math-research-public/actions/runs/48476900892), trigger 32da831b760ccff532c834279be866bc4e68b8c8, workflow .github/workflows/larger-6b811939-r1511-outer-transfer.yml. Each of the four words has all three predeclared seeds $(0,0,0,0)$, $(6,-6,6,-6)$, $(-6,6,-6,6)$, with max_nfev=100 and the source's fixed tolerances. All original jobs run to their natural return; there is no shortened replay.

For $k=w'/w$ the exact linear equation and world first field are
$$
f_j''=k(j^2f_j/r-f_j'),\qquad
V_j=A_j\cos(jq)e_r-\frac{A_j}{j}\sin(jq)e_q+f_j\cos(jq)e_z,
$$
$$
A_j=\frac{w(rf_j'-j^2f_j)}{j^2-1},\qquad A_j'=-wf_j'.
$$
The solver transports the angle and log norm of $(f_j,f_j')$ and the four exact control-angle sensitivities. At each finite cut $n=7,9$ it imposes the Dirichlet line $f=0$ and transports inward. Agreement is only a truncation sensitivity check, not proof of a true endpoint-flat line at $n=\infty$.

The fitting residual is the sine of the angle between this transported line and the actual core Cauchy line. Rescaling by their cosine gives a Cauchy seam of exactly that relative two-vector size. A nonzero reported seam is retained.

Each return gives modal amplitudes and radial first/second derivatives, reference curvature samples, and all three Gram components and principal curvatures of $F+\epsilon V$ for $\epsilon=-.01,-.03,-.06,-.1$. These finite first fields are not nonlinear isometries. The world jets come from the displayed field on each represented piece. The geometric sample interval $.6\le r\le1.405$ excludes the core interior and the infinite tail. A maximum there is not an entire disk or closed-body bound. Every numerical array remains in its original Actions artifact.

The source and original budgets are frozen. Changing the core scale, mode choice, left cap, weak profile or continuation equations creates a new input. Advancement still requires controlled actual full modes, a compatible left cap, a finite nonlinear full-metric solution, and geometry on that same complete material disk.

## Original b10 returns: numerical failures, not a completion

The original run `48476900892`, triggered by commit `32da831b760ccff532c834279be866bc4e68b8c8`, has naturally completed both baseline $\nu_b=10^{-10}$ jobs. No seed was cancelled, replaced or rerun. The $10^{-12}$ jobs remain in progress as of this registration. Each row below uses its original fixed seed, the actual core normalization and its own represented right continuation. The seam entries are the absolute sines of the two projective Cauchy-angle errors, so a small first entry does not hide a failed second mode.

| Word | Seed | Evaluations / termination | Mode 2 seam | Mode 3 seam | Sampled $C(F_0-.01V)$ |
|---|---|---:|---:|---:|---:|
| n3-b10 | zero | 35 / step tolerance | .0040127286 | .0040803812 | 571003.35 |
| n3-b10 | alternating positive | 100 / original budget | $3.9207541\times10^{-6}$ | .0007720943 | 183414.85 |
| n3-b10 | alternating negative | 100 / original budget | .0009705828 | .0682401638 | 180943.96 |
| n4-b10 | zero | 36 / step tolerance | .0040127452 | .0040803649 | 572696.12 |
| n4-b10 | alternating positive | 100 / original budget | $3.8406697\times10^{-6}$ | .0007720278 | 204405.02 |
| n4-b10 | alternating negative | 100 / original budget | .0012991428 | .0682412511 | 184377.34 |

The corresponding reference-curvature sample is $2.680000000000002$ in every row. That reference bound does not control the normalized first field. Already the zero-seed rows have modal second radial derivatives of order $10^{10}$; the other rows reach $10^{12}$ through $10^{15}$. In the n3-b10 zero-seed row the three relative Gram maxima at $\epsilon=-.01$ are approximately $2.651744982\times10^{10}$, $1.797704674\times10^8$, and $4.72180621\times10^6$. The remaining displacement rows at $-.03,-.06,-.1$, cutoff-9 comparisons, every optimizer vector and every geometry diagnostic are retained in the complete original returns, rather than selecting a successful-looking entry.

These six rows do not supply two matched global modes, a controlled finite bend, or a geometric completion. The finite first-field test is not a nonlinear common-metric solve. In addition, all the scope restrictions above remain: the left cap, true infinite-tail endpoint line, all angular frequencies, excluded radial regions and whole-body tube have not been paid. Failure here applies to these actual source words and budgets, not to all smooth continuations or to R1511's qualitative existence statement.

| Original job | Actual rule read | Complete JSON bytes / SHA-256 | Original artifact / ZIP SHA-256 |
|---|---|---|---|
| `148914581758` n3-b10 | `19e17d18d2b3fd4caac46950392e0057ea2818de`, 2026-12-10 05:06:02 UTC | 11115 / `8f8819ea3b0819a4efa41a522ea3892b83ed80f3e4bc01da0ef86ed1cc3ec3a5` | `16370160192` / `222938724911aec1a9b1e16ed3fe548f21a80ba06882c067baddf96c705cdf87` |
| `148914581834` n4-b10 | `19e17d18d2b3fd4caac46950392e0057ea2818de`, 2026-12-10 05:06:01 UTC | 11107 / `195f49ddddfff223c6eca62c30efc8e7c7b9a1a5290c8b184bcc0da1f8e1069f` | `16370415929` / `53e44d6192798de117d7588078d8157c3a3bb994dbe3344cf23b791ddf17245e` |

The original artifacts include the literal source, full JSON and represented arrays. Only source, parameters and identifiers are stored in Git. The two outstanding original jobs are `148914582204` (n3-b12) and `148914581491` (n4-b12); retain their natural returns. A further useful input must control the actual normalized field jets or solve the finite nonlinear disk equations directly, rather than reusing this low reference curvature as a bound for a deformed surface.

## Rule reads and execution

A fresh terminal partial clone and actual pull--rebase read 295bcb794e85e0340f4c18965fa217e5c6b3e634 at 2026-12-10 05:13:51.945841 UTC. The root, topic and closed-surface READMEs had no differences from baseline 399122ec09e684825d76d850988b2650ded6e9c2. Their blobs remain b9484a599d60e395cafa7258690df32bca330fc2, ae89a2f979b9505f32f3c8fe44a30b97d63e249e and 0fcd0958b4c11d310601a8add083087d6c038b90.

The terminal then lost its exec-server transport before publication. The authorized native ordinary-git publisher performs another real partial-clone/pull/read and records its exact head here and in HANDOFF. This publication performs no research calculation.

Publication rule read: 2026-12-10 05:22:42 UTC at f3e57789b953f0bb1f5ab1ca40b2a543fc71c85a, native 48478969658. Every non-fast-forward refusal is followed by a new pull, rule comparison and ordinary push.

Terminal publication pull: 2026-12-10T05:56:58.065140+00:00 at 43e05c8043053736eeb49d03846c8adc6decd6f8; root/topic/closed-surface README blob comparisons unchanged.

Terminal publication pull: 2026-12-10T05:58:50.739694+00:00 at a355af9a74dee83d6d7376b4402a10b6600cebfd; all three governing README blob comparisons unchanged.

Terminal publication pull: 2026-12-10T05:59:19.469622+00:00 at 614a3d7eb41b2b680286cfde2bc7c7f273f6aea1; all three governing README blob comparisons unchanged.

## Original b12 interruption and stable continuation

The original jobs 148914582204 (n3-b12) and 148914581491 (n4-b12) were automatically cancelled at 2026-12-10 06:31 UTC by their original 85-minute job limit. Neither returned a complete seed. Their original artifacts 16374155379 and 16372769173 are both 5602-byte source-only archives with ZIP SHA-256 48eb2610dc8270761747fc72b866a4c05a966ee3e351c632b094697ec1123fe0. This is an unfinished computational budget, not a geometric failure or a completed return.

The algebraically equivalent evaluation in [stable_original_continuation.py](../scripts/r1511-explicit-outer/stable_original_continuation.py), Git blob 3c60f3fdf5a447b14019a7514cec7e920e17a5c1, 12726 bytes, continues only these two original b12 cases. The two completed b10 cases are not executed again. For the six-uniform smoothed positive part $R$, reflection gives $R(x)=x+R(-x)$ and $R'(x)=1-R'(-x)$ on $x\ge0$. The wrapper evaluates the negative half directly and uses local ramp/corner/plateau formulas for the same exact-real trapezoid, so a small lobe does not result from subtracting plateau-sized terms. The exponential step's complementary weight and derivative are also evaluated directly, rather than forming $1-s$ from a rounded value near one.

A separate 90-digit Decimal evaluation of the defining convolution audits fixed nodes around all four corners, and independently checks the exponential complementary weight. The continuation retains the original three seeds, bounds, 100-evaluation optimizer limit, DOP853 method, tolerances, maximum steps, core, tail, and diagnostic phases. Checkpoints preserve all completed original seeds and partial evaluations. The 355-minute native envelope permits completion; it does not shorten the mathematical budget. This is an evaluation correction for the stated real input, not an assertion of identical floating-point solver trajectories.

[Continuation run 48492355322](https://github.com/Rogerhu12/math-research-public/actions/runs/48492355322), trigger 734a57260c368d643d050ae2e9865bcb02c1bfaa, workflow blob 7b840d5510e64f18d6cc5d5f4fc75109467c6b58; jobs 148966098144 (n3-b12) and 148966097745 (n4-b12). All actual outputs stay in Actions. At source publication these continuations still require their complete original returns and independent geometric interpretation; no nonlinear or whole-body success is inferred.

The terminal clone attempted at approximately 06:59 UTC was interrupted when its network approval was cancelled; it returned no successful pull receipt. This source publication uses a native partial clone and ordinary git push. Its exact rule read is recorded in HANDOFF and the source-alias manifest.

## Final original b12 returns (10 December 2026 UTC)

All six fits of the above continuation finished. Both jobs ended red in the old *readout*: a direct $EG-F^2$ evaluation could lose the determinant, after which the strict JSON writer rejected NaN. The true fitted arrays and evaluation checkpoints had already been persisted. Neither the optimizers nor the differential equations were rerun. The defining-formula audit (219 hump and 35 blend nodes) found a maximum relative value error near the floor of $7.72\,10^{-12}$ or less for the revised evaluation versus $1.60\,10^{-4}$ for the old one. This is a numerical audit on those nodes.

Continuation 48492355322 at 734a57260c368d643d050ae2e9865bcb02c1bfaa read all three unchanged rules at 07:03:18/20Z (n3/n4). Its two original ZIPs:

- n3 job 148966098144, artifact 16376421830, 336721 B, SHA-256 a96ef73db06afbf3e68893100c44178a5b617f9ee67bb1dfd43d64af411d1c33.
- n4 job 148966097745, artifact 16375414686, 337646 B, SHA-256 d25b15d49a3283fd623f63caa432c89f7c8dfc24246293acae882461a04ee1aa.

[Readout only](../scripts/r1511-explicit-outer/recover_original_readout.py), 8747 B, SHA-256 0993fd912bee11f9842ec326b4a508ad32a5d2f429f130574e802f98ada98597, [run 48497897778](https://github.com/Rogerhu12/math-research-public/actions/runs/48497897778), trigger 3869244df565f9ac21e301bc94c2d38ea0311e16, workflow larger-6b811939-r1511-b12-readout.yml. Set SCIENCE_INPUT=n3-b12 or n4-b12 and ORIGINAL_DIRECTORY to the respective extracted parent directory; set ORIGINAL_ARTIFACT and ORIGINAL_ZIP_SHA256 as above; NumPy 2.2.6, mpmath 1.3.0. This reads the accepted coefficients from each saved NPZ, not the last trial. The two core angles come from the original stage logs. At all four original phases $-.01,-.03,-.06,-.1$, evaluate the same world derivatives, with the original diagnostic retained, then evaluate the determinant as $|F_r\times F_q|^2$ in extended precision and recalculate the worst sampled curvature point independently at 90 decimal digits. This checks arithmetic at that point, not the continuum supremum.

The rows use the original zero, alternating positive and alternating negative starting words, respectively. Columns are evaluation counts, absolute sines of the two Cauchy phase discrepancies at .609, both peak absolute radial second derivatives and, specifically at $-.01$, the sampled curvature peak and radial Gram error.

|input|word|eval|seam 2|seam 3|jet 2|jet 3|curvature|rr|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|n3-b12|0|34|0.0038425161147966963|0.003909885677991653|7027822095915.269|7965543591840.935|566051.9564664826|264418718323251.47|
|n3-b12|1|100|0.000004108661888923657|0.0009264700109664259|17168093689479468|109657956544780.53|331034.67098316876|287816209571336000000|
|n3-b12|2|100|0.000028649845285133314|0.06839454533471603|188751821835107680|5254028220626282|167774.35928879277|2.7464278076966104e+22|
|n4-b12|0|40|0.0038425017271861176|0.003909899798570784|7027822095938.025|7965543591869.1|569126.2321949851|264426256263930.16|
|n4-b12|1|100|0.0000042238794035628215|0.0009263714393616588|17374618266304202|109774917640115.05|314142.25421956595|294225277249063000000|
|n4-b12|2|100|0.0016403968996415307|0.0683933552866891|186743045945552100|5250246265849043|184447.89020173706|2.689742071189294e+22|

Each completed JSON, including the accepted coefficients, all individual NPZ hashes, original record and all four phases, stays in Actions:

- n3 job 148984635431, 33798 B SHA-256 97a67a34d142716623f37594685fab70198b824a1dbe36d6910226ea8b71bf1a; ZIP 16379515252, 682675 B SHA-256 880ce3e7053feb6eb9ddc990e28bd9ad44a522d06151d4cbca7a66ba2a9fa3cb.
- n4 job 148984634976, 33852 B SHA-256 7480835b6ac768a7ec2026e7f5ad2f3ffb38f555af9acf85f297adb53a9005b0; ZIP 16377424312, 684572 B SHA-256 bd6650e632dd5b34c7bb37cad062644b3673bc6d407e8fc51ba5c575809cc05f.

Every word fails already on these samples. Reducing the first seam by pushing a coefficient to the imposed bound amplified the jets, and the second seam remained nonzero. This is a statement about the actual frozen words, not an impossibility theorem. Work proceeds with a wider physical core, a different resonant pair and simultaneous transmission of amplitudes as well as directions.
