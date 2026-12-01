# Positive initial first form of an actual closed discovery family

Let $Y$ be the native six-chart R447 immersion at phase zero with its actual finite exterior archive. Let $X_0=Y+Z$ be the phase-zero member of the full co-rotating Cartesian family, before the next fixed-target optimization begins. Its target is the actual induced form $g_*=dX_0^T dX_0$. The comparison form $\bar g$ is the complete marked R447 form `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The two forms live on the same six material charts. All estimates below include both sides of every chart boundary, both inner walls, and the four replacement disks.

## Literal source family

The factory in `scripts/3f95_r262_frozen_discovery_family.py` loads the old reference, native source and original ordered provider inputs. It verifies the complete archived coefficient and family identity, the physical phase interval, the saved angular-frame rate and the source tensor dimensions. For each actual material point the next parent has its full discovery position at every phase. The independent target evaluator in `scripts/3f95_r262_freeze_initial_first_form.py` uses the exact binary endpoint expansion of the Legendre time tensor. If $c_{likd}$ is one archived Cartesian coefficient, the corresponding initial coefficient is exactly
$$
 C_{ikd}=\sum_l(-1)^l c_{likd}.
$$
At this phase the physical Cartesian frame is the identity and the angular argument is the original material angle. No phase of the parent has been discarded.

## Whole native and correction bounds

The native exterior consumer `scripts/3f95_short_waist_cooriented_correlated.py` bounds the complete old-whitened strain relative to the angular-mean target on the four exterior charts of the literal input. It accumulates the full meridian width four, bounds radial variations by interval arithmetic, and bounds both signed angular Rayleigh extrema through trigonometric Bernstein norming. Its coefficient SHA and byte archive SHA must match the native factory. The entire $1<r<1.02$ marked patch region belongs to the zero part of the exterior correction. R447 bounds the local distortion of these four physical replacement patches by $5.791136\,10^{-7}$. On the two inner walls the native induced form equals its comparison metric. Thus with $e$ the larger of the exterior upper bound and $0.58\,10^{-6}$, one has $(1-e)\bar g\preceq dY^TdY\preceq(1+e)\bar g$ on the closed material surface.

Write $s$ for the complete meridian arclength, $L$ for its period and $q=s/L$. On the unmarked charts the angular-mean diagonal metric has radial coefficient at least one in $s$ and angular coefficient at least $r^2$ by its Fourier decomposition. On the static marked regions, the tangential factor of a parallel normal displacement of height $b$ is at least $1-|b|\|S\|>0.999$, and its extra $db^2$ is positive semidefinite. The bounds $L>5$ and $r>0.43$ follow from the original meridian height and the minimum inner radius $1-(5/8)(5/8)^{1/5}$. In particular $\bar g\succeq0.999^2(ds^2+0.43^2du^2)$.

Let $C_i(u)$ be the exact vector trigonometric polynomial of initial radial control $i$ and $n$ the number of uniformly spaced meridian spans. The quintic periodic spline is a convex combination of the $C_i$, and its $q$ derivative is a convex combination of $n(C_{i+1}-C_i)$, with a cyclic shift of labels. The consumer also covers the literal binary knot factors $5/(t_{j+6}-t_{j+1})$. Denote the resulting upper bounds for the arclength and angular derivatives by $B_s,B_u$. Each initial scalar coefficient is summed exactly as a rational before conversion to adjacent outward floating endpoints. To enclose the norm of a degree-$m$ vector polynomial, project onto the unit direction of a largest vector. Its scalar projection has that maximum, its derivative vanishes there, and its second derivative is bounded by $m^2$ times the same maximum. With $N$ equispaced directions, the largest node norm divided by $1-(355m/(113N))^2/2$ is therefore sufficient. Trigonometric values, sums of squared coordinates, and rational square roots are enclosed outwards.

Set $B=\sqrt{B_s^2+(B_u/0.43)^2}/0.999$. The triangle inequality on each unit vector of $\bar g$ gives the global comparison
$$
 (\sqrt{1-e}-B)^2\bar g\preceq g_*\preceq(\sqrt{1+e}+B)^2\bar g
$$
whenever the lower square root exceeds $B$. Strict positivity is tested before squaring. This bound proves a positive first form on the whole material surface. The maximal time-dependent Gram error of a subsequent fixed-target field requires its own full spatial and time estimate.

## Reproduction

The rank program is `scripts/3f95_r262_frozen_waist_metric_rank.py`. Pass `--factory 3f95_root_r447_complete_family.py --exterior ACTUAL_EXTERIOR.npz --reference ACTUAL_REFERENCE.json --candidate ACTUAL_DISCOVERY.npz --rad 256 --angles 192 --arc 4096 --norm-angles 256`, with the factory under the same frozen source directory. The R447 physical construction and its coefficient, reference and candidate identifiers are independently bound. Source a6ff36c6d81c4e36567b43fe0cb01bae3714df06 gives the legacy numerical basis loader a temporary cache directory when called outside the optimizer.

## Executed global comparison

Run [46598153422](https://github.com/Rogerhu12/math-research-public/actions/runs/46598153422), job 142472356462, workflow `5f0664d064856b41383e6e6890bbea9e49e6ee11`, used the physical native parent `0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad`, exterior coefficients `8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a`, exterior archive `ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0` and reference manifest `2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea`. Its four active charts have 200,448 directed angle/radius evaluations, total meridian width four, point lower bound 0.004435812157923952, and whole upper bound 0.005541727644311877. The whole native comparison uses an outward decimal upper bound 0.0055417276443119.

The nonzero 756-coefficient Cartesian fixture `0585aa8e399edcc8187a3129a253f7be41d7d4de219ca338f08727ba259e11cf` is an actual finite discovery archive `8951d3d54da6c7f09f7133f3c64c3336f4834fc929b09c61c0f244acc8b1a442` with no optimization steps. Its exact initial coefficient expansion is `27dda31209effe6962e94e8000975035fbdde2c1c22c279ac8d7c8bd6ef83fcd`. The new physical parent is `949abd7399a14accc3db9b9ddbbe8950b1bc41d06e8e568a5c46f30873fc88ab` and its frozen metric is `eab8b5d73848c9572394128dfe2d6e7846f319c36c1c0fee3cc0a9f9f8aaec55`. The meridian and angular derivative bounds are 0.0000433007108991 and 0.0000251852660776, which give $B\le0.0000729113744770$. On the entire closed surface,
$$
 0.9943128595391293\,\bar g\preceq g_*\preceq 1.0056879592060690\,\bar g .
$$
Other selected discovery families on this native input use their own initial controls in the same comparison. Run 46596407964 reached the same exterior parent and stopped when the standalone legacy basis loader requested its cache path; the successful run executed the full proof through the six-chart conclusion.

## Full-time comparison for the same actual family

Run [46601357890](https://github.com/Rogerhu12/math-research-public/actions/runs/46601357890), job 142483084420, workflow `e7f1b226aba71359878af8efb12a123faf14bb4c`, used the same native archive `ad723dcf…`, complete corrected family `949abd73…` and frozen form `eab8b5d7…`. The tool is `scripts/3f95_r262_frozen_waist_all_phase_comparison.py` at commit `f30016088951713cd8b9a3b170aff753e4071c6a`; it accepts the preceding rank command arguments and `--time-panels 4`.

The native comparison with $\bar g$ holds at every phase. On the unmarked exterior, physical rotation in space and the simultaneous shift $u-h$ preserve the full-angle bounds and the diagonal rotational reference. The two inner walls stay fixed. R447 supplies the local bound on each of the four moving replacement disks over the complete phase interval. The independently rechecked active exterior therefore gives $e\le0.0055417276443119$ for the later native field as well.

For time variable $t=h/h_{\rm end}$, expand the exact polynomial
$$
 P_\ell(2t-1)=\sum_{p=0}^\ell(-1)^{\ell-p}\binom{\ell}{p}\binom{\ell+p}{p}t^p
$$
on each of four equal subintervals. Convert the restricted polynomials to Bernstein coefficients of the common time degree by rational arithmetic. Every time slice is a convex combination of its resulting spatial control tensors. Meridian derivative differences and angular derivatives commute with this fixed linear combination. Applying the same directed trigonometric norming separately on each time panel yields absolute derivative bounds $0.0000433007108991$ per unit meridian arclength and $0.0000279849435573$ per angular radian. The correction operator on an old-metric unit vector has norm at most $B=0.0000752579344490$ on every panel. The frame rotation preserves this bound and the shifted angular argument traverses the whole circle.

Writing $a_0\bar g\preceq g_*\preceq b_0\bar g$ for the preceding initial estimate, the Rayleigh quotient $I_h(v,v)/g_*(v,v)$ lies between $(\max(0,\sqrt{1-e}-B))^2/b_0$ and $(\sqrt{1+e}+B)^2/a_0$ at every nonzero material tangent vector. For this complete field the resulting directed bounds are
$$
 0.9886845822176129\,g_* \preceq I_h \preceq 1.0114448948451459\,g_* .
$$
Thus the complete first form stays positive on every material chart at every physical phase. The fixed-target relative operator error is at most $0.0114448948451459$. This is a full-domain upper bound for this specific finite nonzero control field. Its optimizer acceptance count is zero.

## Signed comparison on a material patch and four true Frenet centers

Run [46601911934](https://github.com/Rogerhu12/math-research-public/actions/runs/46601911934), job 142485010774, workflow `9e860619f5acb60ae0052b55a5db5cc23b2976b7`, uses the same actual archived R447 family and fixed metric as above. The general consumer is `scripts/3f95_r262_actual_frozen_gram_boxes.cjs` at `df9abc205d5d6a0ff1ff25d8fbf71b0a44d3269b`. The geometric input is `scripts/3f95_r262_r447_native_frozen_sylvester.cjs` at `59170ee855365673d30d02f1954494df26640122`. The runner reconciles the SHA of all coefficients before using the true periodic correction, the certified canonical meridian integral and its two derivatives.

Let $v_h,u_h$ denote the two tangent columns after adding the physical native and correction columns at the same material point. The target is $g_*=[v_0,u_0]^T[v_0,u_0]$. In forming $\Delta=I_h-g_*$, one enclosure comes from the two total members, another from separate native, cross, and correction terms. Each signed difference of scalar products also admits the polarization formula
$$
 2(a\cdot b-c\cdot d)=(a-c)\cdot(b+d)+(a+c)\cdot(b-d).
$$
For a native tangent field identical at both phases, its native Gram term cancels exactly and the cross term uses its product with the difference of the two corrections. On spatial boxes the two material derivatives of the three metric entries are obtained from all six spatial jets. Their centered mean-value enclosure is intersected with the direct enclosure. Throughout a time slab the proof accepts a positive rational $\eta$ only after certifying both matrices $\eta g_*+\Delta$ and $\eta g_*-\Delta$ positive definite by their diagonal entries and determinant.

On the unmarked lower plane the new correction is completely free. For $1/16\le x\le1/10$ in chart 4, $\pi/2-1/100\le u\le\pi/2+1/100$, the native tangents are $(3/25)e_r$ and $r e_\theta$. Both endpoints of each spatial and time cell are included. The 32 cells over the entire time interval give a fixed-target error bounded by $35852725/10^{12}$. At each of the four marked centers the native physical frame aligns its material tangents with the original radial and angular directions, and the subsequent native vertical translation has zero tangent derivative. The separate upper bounds there are $38664290,34110103,38663218,33755205$ divided by $10^{12}$, in the order $(j,k)=(1,0),(1,1),(1,2),(4,0)$. Each center uses eight closed time intervals and first spatial derivatives only. The earlier global bound covers the remainder of the closed surface.

## Angular oscillation and a nonzero global lower bound

Run [46602855530](https://github.com/Rogerhu12/math-research-public/actions/runs/46602855530), job 142488177834, workflow `f3631510136e238b7a15feff32aedbe05116d467`, evaluated the actual $8ac9$ native input and the same complete $0585$ correction against the same immutable initial metric. The consumer `scripts/3f95_r262_frozen_native_angular_oscillation.py` at `ab9d86370ff7873c15041e5fb2af669d30d3e398` takes the earlier whole-phase arguments and `--directions 32`.

At fixed unmarked exterior radius, write $A(u)$ for the native strain in the diagonal old metric units. Its entries are degree-26 or lower trigonometric polynomials. For a fixed unit covector $p$, let $f(u)=p^TA(u)p$. Subtract half the sum of its maximum and minimum. The sup norm of this centered polynomial is half its range. Taylor's theorem at each extremum and trigonometric Bernstein give
$$
 \max f-\min f\le
 \frac{\max_{\rm nodes}f-\min_{\rm nodes}f}{1-(26\pi/192)^2/2}.
$$
The net of 32 projective Rayleigh directions costs the further factor $1-(\pi/32)^2/2$ in the denominator, using the second derivative of a degree-two Rayleigh quotient at its maximizing direction. The interval range at the angular nodes includes the entire meridian cell through the directed radial mean-value bound. Taking every pair of angles includes the physically prescribed shift $u-h$ for the whole time interval. An independent true pair at $h=\pi/6$ uses exactly 16 of the 192 angle-grid increments, outside all marked regions. This produces a lower bound on a genuinely prescribed material comparison. The unmarked inner walls do not move, and R447 already covers the moving disks.

All native phases therefore have pairwise old-normalized error at most $0.0073117538884507$, and a true native pair attains at least $0.0044165430539725$. The term from the actual added correction at the two phases is bounded by $2\sqrt{1+e}(B+B_0)+B^2+B_0^2\le0.0002971695771764$. Adding or subtracting this quantity and converting with the already certified initial comparison yields
$$
 0.0040960751683337 \ \le\
 \sup_{h,p}\left\|g_*^{-1/2}(I_h-g_*)g_*^{-1/2}\right\|_2
 \ \le\ 0.0076524439894641 .
$$
The upper bound encloses the complete six-chart family. The lower bound pertains to its actual nonzero field under the same fixed target.
