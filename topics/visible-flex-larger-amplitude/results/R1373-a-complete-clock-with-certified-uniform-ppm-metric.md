# R1373 — One closed analytic torus movie meets the continuous one-part-per-million metric test

For the physical material-jet initial world at $\mu=0.01$, let $g$ be the correctly rounded real material Fourier tensor specified below. For every point of the torus and every time,
$$
\left\|g^{-1/2}(F_\tau^*e-g)g^{-1/2}\right\|_{\rm op}
< 756243\,10^{-12}.
$$
In particular this single world and single metric meet completion condition 4. The bound also proves that every $F_\tau$ is an immersion. For this same finite world, [R1374](R1374-an-embedded-ppm-clock-with-positive-image-change.md) now proves all-time embedding, positive unmarked image displacement, and the strict all-time material upper bound $\delta_{\rm mat}/D<0.01015$. [R1376](R1376-a-certified-full-time-normal-tube-for-the-ppm-clock.md) proves the same original world has reach at least .275 throughout. Convergence at this fixed $g$ remains open, and this particular finite world cannot meet the macroscopic threshold. The two box sizes below validate the same finite field and the same metric. They do not constitute a sequence of refined isometric solutions.

**Status: proved for the displayed finite world and frozen metric.** The native root independently read the entire exact coefficient and continuous-cell kernels, reran the 2048-cell certificate with the same strict result, and independently reran global positivity and the uncertain intrinsic-rank box.

## Word and frozen tensor

The checked world checkpoint has SHA-256 `ce3b6533276a2601590165c8936d788bc2cbf6db76ce34642921eee289612f2a`. It has 96 radial Fourier orders, four angular blocks, and time indices $-1,0,1$. Its actual cylindrical field is $A=(R,T,Z)$ and its Cartesian position is the rotation of $A$ by the azimuth $\theta$. In fixed material coordinates the moving variables are $\theta=q+\tau,\ u=4\tau$. Thus the two true spatial derivative columns, expressed in the same orthonormal cylindrical frame, are
$$
U=A_s,\qquad V=A_\theta+(-T,R,0).
$$
Their three dot products give the actual induced metric. When $\tau$ increases by $\pi/2$, the clock repeats with quarter-shifted material labels. Four steps return the entire map. The formula is analytic and spatially periodic on a closed torus.

For $E,G$, the physical resonant tensor space has basis $\cos(ns)\cos(4\ell q)$. For $F$ it has basis $\sin(ns)\sin(4\ell q)$. The point $p=(\pi/6,\pi/8)$ and 45 literal real derivatives from the checkpoint determine the Riesz correction to the full transport-averaged metric. If $A_I$ evaluates independent derivatives in the corresponding basis, $W$ is its diagonal matrix of squared Fourier norms and $\gamma$ is the full averaged Gram coefficient vector, the exact coefficients are
$$
\gamma+W^{-1}A_I^T(A_IW^{-1}A_I^T)^{-1}(b_I-A_I\gamma).
$$
All entries belong to $\mathbb Q(\sqrt3)$. The actual component ranks are $12,9,12$ and the checker verifies every dependent equation. Each signed Fourier coefficient of the resulting real tensor is correctly rounded to binary64 by rational enclosures of $\sqrt3$. These finite coefficients define the continuous metric $g$ used at every time. The canonical export SHA-256 is `e75eb1f3bd64e5da6207806c0e06d36238f225ffb1054deaeeadd0d231a43673`.

The physical coefficient checker proves $\lambda_{\min}(g)\ge0.061460359610790$ over the entire torus. Its uniform operator difference from the exact Riesz target is at most $2.1782\times10^{-16}$, and the largest such bound through total derivative order four is $2.827847129\times10^{-11}$. At $p$ the literal target jet has $K_s S_q-K_q S_s$ in $(0.71856636559,0.71856636560)$ for $S=|\nabla K|_g^2$ evaluated on its prescribed jet. Allowing each of the 45 derivatives an independent error of $10^{-6}$ gives the strict interval $(0.4310261204,1.0061206010)$. The canonical metric lies in this jet box. Local injectivity of $(K,S)$ and the compact-orbit argument of R1371 thus give a finite intrinsic isometry group for this very $g$.

## All three metric variables

Expanding every product of real sine and cosine factors into its two signed waves gives a Gaussian rational array for $U,V$ with a common dyadic denominator. Exact integer Laurent convolution gives all signed frequencies of their three dot products. A frozen material metric wave $e^{i(ns+mq)}$ occurs in these variables at $(n,m,-m/4)$. Subtract those literal coefficients to obtain $D=F_\tau^*e-g$. The raw sum of coefficient absolute values gives an absolute matrix bound near $3.45\times10^{-6}$. The proof below keeps the radial cancellation and tests the metric relative to $g$.

For each tensor component and each signed angular-time wave $(m,k)$, write its radial coefficient as $p(s)=\sum_n c_n e^{ins}$. Evaluate $p$ on $N$ equally spaced meridians using a radix-two transform with integer centers in units of $1/B$, $B=2^{112}$. Repeated half-angle square roots beginning at $\cos(\pi/2)=0$ enclose $\cos(2\pi/N)$, and $\sin(2\pi/N)$ follows from its positive square root. Interval multiplication propagates the first quadrant and exact quarter turns give the remaining roots. Let $r/B$ be the maximum Euclidean error of any stored root, bounded by the sum of its two coordinate enclosure radii. The verifier checks $r<B$.

Every exact intermediate Fourier sum has modulus at most $L=\sum_n(|\Re c_n|+|\Im c_n|)$. Input rounding costs at most $2/B$ per entry. If a stage has complex error $e$, a butterfly costs at most $(2+r/B)e+(rL+2)/B$. After $\log_2 N$ stages the checker uses the enclosing radius $3^{\log_2 N}(5+r\lceil L\rceil)/B$. For an entire cell about one meridian it adds
$$
\frac{22}{7N}\sum_n |n|(|\Re c_n|+|\Im c_n|),
$$
since the nearest grid angle is within $\pi/N$. Integer square-root upper bounds on the modulus and the triangle inequality now cover *every* angular and time phase in that radial cell.

For each cell let $e_0,h_0$ be lower bounds for $g_{ss},g_{qq}$ obtained from the two angular-time mean coefficients after subtracting all remaining waves and error radii. Let $f_0$ bound $|g_{sq}|$. Write $d_e,d_f,d_h$ for the three complete absolute envelopes of $D$. For a proposed rational relative tolerance $v$ the verifier checks
$$
a=v e_0-d_e>0,\qquad c=v h_0-d_h>0,\qquad
ac>(v f_0+d_f)^2 .
$$
These inequalities prove both $vg+D>0$ and $vg-D>0$ on the entire cell, hence the stated relative operator bound. The cells cover the radial circle and the estimate already includes every pair $(\theta,u)$. Since $g$ is positive definite and the bound is less than one, the true induced metric is positive definite everywhere.

| Complete radial covering | Strict all-point, all-time relative bound |
|---|---:|
| 2,048 cells | $832110\times10^{-12}$ |
| 4,096 cells | $756243\times10^{-12}$ |

## Replay

The two source verifiers are [clock_physical_metric_error.py](../computations/clock_physical_metric_error.py) and [clock_full_gram_bound.py](../computations/clock_full_gram_bound.py). Their SHA-256 values are `b2aa3943cc950e3568e82c247b55eefbbb20e4198547fb4ee5e06b6410afb00f` and `87b27d56e88813d1f0a2307fda09c564194d8a0bd709a612086720bc3aeeeb48`. The physical checker shares the exact radial and point-arithmetic modules used by the companion metric certificate. A fresh output path is required when writing the correctly rounded export.

~~~sh
mkdir -p runtime
python computations/generate_larger_clock_state.py computations/contact_cubic_torus_seed.py --kind symmetric --out runtime/physical-jet-initial.npz
python computations/clock_physical_metric_error.py runtime/physical-jet-initial.npz runtime/canonical.npz --write-canonical --certify-positive
python computations/clock_material_jet_rank.py runtime/physical-jet-initial.npz --absolute-uncertainty 1e-6 --inside .4 1.1
python computations/clock_full_gram_bound.py runtime/physical-jet-initial.npz runtime/canonical.npz --radial 2048 --epsilon 0.000001
python computations/clock_full_gram_bound.py runtime/physical-jet-initial.npz runtime/canonical.npz --radial 4096 --epsilon 0.000001
~~~

For the displayed immutable words the complete 2048-cell and 4096-cell logs have SHA-256 `b553135189b81c59a58d91d9b89dd8c46f487883521d1b23d1fc1cf9f0af877d` and `2bfe1f53610c4884d387809cf544504bc1b6813d3e567aa91770e66fea6ad25f`. Their text includes the input paths. A separate cold replay can issue its own coefficient identities and its own strict bounds.


## Actual freezing and refinement work

The complete new physical projector is [larger_clock_symmetric_jet.py](../computations/larger_clock_symmetric_jet.py), with the corrected finite-band kernel and independent true-world derivative diagnostic in [larger_clock_material_jet.py](../computations/larger_clock_material_jet.py). The former unrestricted scalar-jet prototype allowed a Nyquist half-pair and could fail idempotence on arbitrary arrays; that bug is fixed, and the new construction also enforces the actual tensor parity and all exact dependent point rows. The initial physical operator's two directional checks were $2.3837\times10^{-10}$ and $2.4905\times10^{-9}$ and its adjoint error was $4.5302\times10^{-14}$. Two attempted native nonlinear continuations returned actual exit137 during host interruptions, with no new converged iterate claimed.

[larger_clock_frozen_metric.py](../computations/larger_clock_frozen_metric.py) converts this actual world into a full-metric checkpoint without changing any world coefficient. Its 1,925 signed frequency rows and all three complex coefficient vectors are retained verbatim through refinement. Their content digest is `b759b8d11e78f43b487f7c9a35b9d1992a282ea4f9c382627c01db1e09a6bcae`, and the initial frozen-checkpoint SHA-256 is `fb9a0c958bbe089f1479cde48ca515d833c5771487cb87bbade05ab35d414208`. Evaluating the same literal metric on two different space/time grids agreed with an independent explicit polynomial to $8.9\times10^{-16}$. On the full actual $96\times4\times1$ world the frozen operator's two directional errors were $2.0038\times10^{-10}$ and $2.0844\times10^{-9}$, with adjoint error $6.674\times10^{-15}$. The mean cylindrical-radius anchor is released because it constrains shape, while all three metric equations and every original geometric inequality remain. A complete nonlinear decrease to the original tolerance has not yet been established.


The first actual frozen-g native solve then completed six residual evaluations and five accepted steps before the host killed the subsequent independent fine-grid assessment (actual exit137). It saved the completed coarse iterate: cost $2.5023998857311635\times10^{-10}$, optimality $6.132528410231199\times10^{-5}$, status0 at the evaluation budget, sampled relative Gram $3.2806883852886394\times10^{-7}$ and sampled $CD_0=9.86414711879939$. Both complete metric arrays were independently compared to the initial frozen checkpoint and are identical. This is an actual decrease against the same entire metric, but it is not yet a converged solution, a bandwidth refinement or a completed independent fine-grid certificate.


## Strict same-metric improvement and completed public cold certificate

The saved native frozen-metric iterate has SHA-256 `8ce4ba37edb1f89e939e3f5be72c3163cc816ab41bbd95d0f368a1d100ab07ac`. The root then independently ran the full exact Laurent/continuous-cell certificate to actual exit0 against the original canonical `e75eb1f3bd64e5da6207806c0e06d36238f225ffb1054deaeeadd0d231a43673` metric. All 2048 radial cells and all angle-time phases satisfy
$$
\left\|g^{-1/2}(F_\tau^*e-g)g^{-1/2}\right\|_{\rm op}
<615537\,10^{-12}.
$$
The smallest final determinant margin is
$$
\frac{665370244553752872875582623052011575266864297205888443137564034614}
{26959946667150639794667015087019630673637144422540572481103610249216000000000000},
$$
at cell 711. The unchanged full metric arrays were compared literally before this certificate. Thus a real nonlinear correction improves the continuous bound from $8.32110\times10^{-7}$ to $6.15537\times10^{-7}$ at the same $g$. It does not yet establish continued bandwidth refinement to the original solver tolerance. R1374's embedding and volume computations concern the original ce3 word; they are not asserted for this new word without a new check.

The public cold certificate in [run 47737425084](https://github.com/Rogerhu12/math-research-public/actions/runs/47737425084), job `146360625378`, completed successfully and its full numerical log was read. Its actual pull/read commit is `751f509dc5628ad30180a580cfe87543b8412a8b`; all three README differences were empty. The fresh public world SHA-256 is `f61892e28869c6a474cfda9fe26868485d3143c7cd6b5f3e36206e1f3fa302bc` and its own fresh canonical metric is `9ece4b3a46aab2af4c5550c34d7d217fbb74041518a7ef7fc7c358fee3323129`. They are different literal words from the native pair. On this public pair the same complete kernel gave $\lambda_{\min}\ge.061460359610790$, true ranks $12,9,12$, uncertain intrinsic Jacobian in $(.43102612048354616,1.0061206009971748)$ and full relative Gram $<8.32110\times10^{-7}$. The canonical rounding bounds were $2.2308\times10^{-16}$ in operator norm and at most $3.524937901\times10^{-11}$ through derivative order four.

The public frozen checkpoint SHA-256 is `787a8888c69e9a033ebdb06023297efdc45c0d3d692efc59252c95b625783598` and its complete metric-content digest is `3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474`. Artifact `16024037838` has 82071 bytes and ZIP SHA-256 `71215c6b6030311dd3d817f2d40bd4a2fd42dd2aa7c1fc4da9b2f9a413bef686`. Its dependent job `146360873526` has now completed the genuine whole-metric refinement recorded below.


## Completed public whole-metric refinement

The dependent job [146360873526 in run 47737425084](https://github.com/Rogerhu12/math-research-public/actions/runs/47737425084) completed on 2026-12-07 at 04:07 UTC. The root read the entire scientific log, downloaded the actual ZIP, checked its SHA-256, and independently compared both full metric arrays in all three checkpoints. The job's actual pull/read commit is 512bbc3e9cf969e315777736efce666cb3413961; the root, topic and definition README differences were all empty.

The material coordinates and time law remain $\theta=q+\tau,\ u=4\tau$. The initial checkpoint has 1,925 signed spatial frequency rows. Both complete pin_frequency and pin_coefficient arrays remain exactly equal through the two solves, with metric-content SHA-256 3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474. Thus these are actual refinements of the same entire $g$.

| Actual physical basis | Independent fine-grid relative Gram | Checkpoint SHA-256 |
|---|---:|---|
| $96\times4\times1$, two passes of 40 evaluations, LSMR limit 650 | $3.2551919675951746\,10^{-7}$ | 12948aabdfb6450663224751f55be5baf0f7f7a727520501a5a02e8443383c3d |
| $128\times6\times3$, two passes of 40 evaluations, LSMR limit 800 | $2.260608801710166\,10^{-9}$ | 17a6fd2a9cdbf943c17a508a62db6453c0c6b18adb7f782c59d0ffdd7e810d7e |

The final nonlinear objective is $3.0538206355703626\,10^{-14}$, with optimality $1.305687490119864\,10^{-7}$ and status0 at the specified budget. Its complete exact Laurent and continuous-cell certificate uses the unchanged canonical word 9ece4b3a46aab2af4c5550c34d7d217fbb74041518a7ef7fc7c358fee3323129. On all 4,096 radial cells, all angular phases and all times it proves
$$
\left\|g^{-1/2}(F_\tau^*e-g)g^{-1/2}\right\|_{\rm op}
<2674\,10^{-12}.
$$
The smallest strict determinant margin is at cell 1418 and equals
$$
\frac{1053571374181807440375252322511678668009215930962837277900341917543}
{26959946667150639794667015087019630673637144422540572481103610249216000000000000}.
$$
This is a rigorous all-point, all-time decrease from the public initial bound $8.32110\,10^{-7}$ at the same entire metric, with genuinely enlarged physical and time bandwidth.

The final fine-grid geometry diagnostics are $C=3.586607277855574$, initial centered diameter $2.749962477708129$, $CD_0=9.863035436377722$, and four-mark ratio $0.005769104817296174$. These remain sampled diagnostics of this new literal word. The original world's all-time embedding, reach, volume difference and material upper bound are not transferred to it. The rigorous metric bound is still above the original approximately $10^{-11}$ solver tolerance, and the macroscopic construction remains unfinished.

The complete cold source and workflow above already contain both exact commands and the full certificate. The final artifact 16028726234 has 280413 bytes and ZIP SHA-256 a85ab1555c6df2a6f45eda9e1a2b9457776550fd1e00f51b6b07806e65c301d7. It contains the actual initial, first and second checkpoints, canonical metric and complete runtime logs; none of these derived arrays is committed to Git.
