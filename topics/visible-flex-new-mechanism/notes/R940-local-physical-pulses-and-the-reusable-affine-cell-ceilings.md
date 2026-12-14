# Local physical pulses and the reusable affine cell ceilings

The reference is the [unscaled 142-piece motion](../results/R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). The test metric is its true middle. We keep the 56 cubic links and all unchanged material cells of the affine part. A correction is allowed to move derivatives outside the old small window excluded by the [pair test](../results/R940-moving-the-derivative-center-is-necessary-even-with-a-free-metric-on-two-original-physical-poses.md).

## Candidate locations on the first 43 links

[Run 49228305750](https://github.com/Rogerhu12/math-research-public/actions/runs/49228305750), job 151445907314, [script](https://github.com/Rogerhu12/math-research-public/blob/69c828415db601166006b6fb894fa3b577d5e6fc/topics/visible-flex-new-mechanism/scripts/r940_find_the_physical_supports_for_local_continuous_pulses_on_all_affine_segments.py), arguments 960 11 32 96, same pinned archives as the [original true positions](./R940-common-angular-speed-and-the-time-fitting-of-entire-closed-spheres.md). The ordered summary of cells and the selected samples have SHA-256 72cfbc3be6d28447936e766ba8542dc26eb6756b6d9021e04181da318984409d and 173e8a1fd0dead4b0fe2d20b2c63d6d590f8e09563944e6cb87d9bb89679d0cd respectively.

Whiten each endpoint differential by the actual middle. The signed tensor along a link is the linear interpolation of endpoint errors minus $s(1-s)$ times the Gram of the differential increment. The three quadratic Bernstein controls allow an early screen before testing 32 equal time subdivisions. Use 11 offsets in each of 102 radial spans and 960 angular intervals in the quadrant. In zero-based link and spatial indices, 105 triples exceed 96 ppm and eleven exceed 100 ppm. The largest sampled value is 101.56 ppm in radial span 76 and angular cell 86, on link 37. Other high samples occur near angular cell 11 on radial spans 0 through 14 and near angular cells 108 through 110 on span 76. The leading sign is negative. The test is numerical. A separate interval sweep handles the full original material and time cells.

The new corrections use horizontal even or vertical odd radial profiles through the waist, or compact radial B-splines away from it. The angle factor is a compact cubic B-spline wholly inside the quadrant. Piecewise linear time weights change only specified consecutive vertices. On all remaining vertices that correction is zero. The first and last parts of the movie are related by the original reversal and axis exchange.


## Three compact changes

[Run 49228887613](https://github.com/Rogerhu12/math-research-public/actions/runs/49228887613), job 151447857302, [source](https://github.com/Rogerhu12/math-research-public/blob/64921b99d62cadba7a12a150cec8a6b5d4c920a3/topics/visible-flex-new-mechanism/scripts/r940_compact_cartesian_pulses_over_the_active_material_cells_of_the_43_affine_links.py). The native archive 16724441738 has SHA-256 0b47369f672856c382f375f9f74256c932ae8d0fae0702a3495f460d4d71a44e, compact-pulses.json inside has 7343a10088f49df696a7457993d51c9b37bb906e92460626f14a84fcb0b137aa. The terms are rounded physical Cartesian amplitudes in units of $10^{-9}$. The first group has two terms at time window $[24,40]$, the second eight terms on $[35,41]$ and the last three terms on $[1,7]$. Interpolate on exactly the same affine links.

The signed eigenvalue cuts use the differential of the actual quadratic Gram at updated positions. A linear program minimizes the sum of absolute coefficients with a penalized slack at 97.45 ppm. On the independent sample of 1920 angles per quadrant, nine offsets per radial span (45 on span 76), and 64 time subdivisions, the three peaks in ppm change from (101.5843, 102.4745, 99.1605) to (97.7698, 99.6238, 97.4513), rounded up. The largest sampled position change is below $8.4\cdot10^{-8}$. These are only planning data for an interval pass. In particular, the middle window nearly reaches 100 ppm just before time 41.


## Interval check on all 436 changed material cells

[Run 49229518770](https://github.com/Rogerhu12/math-research-public/actions/runs/49229518770), job 151449892809, [source](https://github.com/Rogerhu12/math-research-public/blob/34e898ec1cb8cbaffd25ecb392da2487b36a0671/topics/visible-flex-new-mechanism/scripts/r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links.py). The native archive 16724991723 has SHA-256 561dd712b0c99dca2addb9d8245187051cae296c0970e11a740f1ca2577a1afe, updated-cells.json inside has 199362d84518c4947c782eea699fd0ec28780520f36e35f718a6e124a15bcad7. All 436 changed cells passed the true middle Gram tests over all 43 links. At 96, 98, 99 and 100 ppm the respective cell counts are 399, 10, 6 and 21. All 5376 touched space-time blocks passed the physical focal test at radius .2986652 over 1002996 final boxes. The sum bound on change of position is below .000000997. The complementary cells require their own sweep. No new whole-sphere tolerance follows from the 436 alone.


## Actual material point witnesses

[Run 49230220764](https://github.com/Rogerhu12/math-research-public/actions/runs/49230220764), job 151452156335, [source](https://github.com/Rogerhu12/math-research-public/blob/87a7f4f8316320e795543cbaf8f4e8083c749dfc/topics/visible-flex-new-mechanism/scripts/r940_two_enclosed_point_values_before_and_after_the_first_compact_pulses.py). Use the interval kernel's full radial and angular fields and its first three time controls on the specified links. The unmodified movie at link time $37+47/64$, angle $86.5\pi/480$, radial coordinate $.2665+.0238(4/5)$, has strain strictly between 102.474 and 102.475 ppm. With the 13 terms the point at time $40+63/64$, angle $87.375\pi/480$, radial coordinate $.2665+.0238(7/9)$, lies strictly between 99.623 and 99.624 ppm. In each case test the determinant of the strain plus the lower bound times the true middle metric for a negative sign, and positive definiteness of both comparisons at the upper bound. These are pointwise bounds, requiring a separate global upper bound to turn them into a descent statement.


## Two updates at the actual new positions

[Run 49230056392](https://github.com/Rogerhu12/math-research-public/actions/runs/49230056392), job 151451632450, [script](https://github.com/Rogerhu12/math-research-public/blob/884e688da460442c44380d3c9b57485b1e5565f7/topics/visible-flex-new-mechanism/scripts/r940_adaptive_small_support_columns_at_the_actual_cartesian_gram_gradients.py). Input compact-pulses.json as above. Archive 16724168998 SHA-256 1f54762b8f616463a1d5de2644e8a9e4b9661a920121a931bb6cda9496741f12. Extra cumulative terms in successive-0.json and successive-1.json have hashes 5298111e4f0da561ea5681aecb8fb261a7e767a47a0ed94e1baf845aa00c972e and c2b3875ff23240548cd16860529a0c1574c805ec5f494acda948af4a80c842e7.

At a hot sample use a unit extremizing material direction $d$ for the true current differential $A$. The cut for a physical column $V$ uses $2\operatorname{sign}(\lambda)(Ad)\cdot(dV\,d)$ in the orthonormal material frame. Include all rows over 90 ppm and generate localized columns from the cells exceeding the next target. Select columns with an absolute-amplitude cost and penalized slacks on every row, then reconstruct the new Cartesian positions before the next pass.

The independent scans (angular grid, radial offsets, time subdivisions) were (1200,11,32), (1440,13,40), (1680,15,48), with sampled maxima 98.559, 97.115, 96.980 ppm rounded up. The two solves used 17839 and 13382 columns, retaining 45 and 39 nonzero increments. The last sample changed position by at most $1.17\cdot10^{-7}$ and sampled focal product was below .999395. All ten largest final cell peaks occurred at time 0, a vertex then held fixed. The three ordered hot sample digests were b3a0177f77c3dffd0e36b1e2f95db23056ef96829c4c1de37059f9ef702f4bb3, 58bc167b4c2652ab19d94a2d9152ed933410541222f087c3f1d0ba0456f61c0a, 533c02150ba40bd081d6dc2ffaf9a33b233a62edcd4001d63cc366641470a4d3. The sample grids differ. This gives no interval bound on the new 97-term motion.

## Joint motion of the middle and 71 poses

[Run 49230735412](https://github.com/Rogerhu12/math-research-public/actions/runs/49230735412), job 151453823556, [script](https://github.com/Rogerhu12/math-research-public/blob/75d1891fa63ce2f81b75ac627aebb7bd7b1927b3/topics/visible-flex-new-mechanism/scripts/r940_joint_low_mode_normal_and_tangential_positions_against_one_moving_physical_middle.py), input compact-pulses.json, arguments 64 72. Archive 16724603034 SHA-256 f66da71782bcd5a8cb1c04cb6c69a5e82e1e69258a9d7dc2d75b4f7bca3d3cb8. The control digest is 16787a677e993321d23da02cde56a51564190aceea297dcbe72ae508b250388c and the independent validation digest is 9504a8002de2a1d17e1eb20bc91ef3cb42fdd373376bde61dec1a27155d21909.

The common target is the actual middle, now allowed to move by an exchange-symmetric true position. At each real vertex use 1629 low mode Cartesian controls before the extra middle symmetry. Normal and tangential position costs are separate. In the Douglas–Rachford iteration each edge stores a copy of the middle tensor and the pose tensor. One operator fits all copies to one physical middle and fits physical displacements at the other vertices independently, including focal and immersion inequalities through their auxiliary coordinates. The second operator clips the difference of each pair to an operator ball and gives each side half the change. The training mesh was 102 radial sites by 61 angles. After 64 iterations at target 72 ppm the linearized peak was 96.011 ppm, above the initial training value 92.379. On 3 offsets, 360 angular intervals and half-link sampling the full proposal gave 169.117 ppm and focal product 1.000314. At one eighth of this displacement the sample rose from 97.612 to 98.683 ppm. Reject the change. This motivates including fine material samples in the active constraints before taking a joint step.


## Coupling both endpoints and the middle at a physical contact

Use all 97 terms through successive-1.json. [Run 49231729979](https://github.com/Rogerhu12/math-research-public/actions/runs/49231729979), job 151456978408, [source](https://github.com/Rogerhu12/math-research-public/blob/25b06270eab9bc05d3e3dbe65fef864180c82b42/topics/visible-flex-new-mechanism/scripts/r940_fine_material_contact_rows_for_every_link_and_the_same_physical_middle.py), arguments 100 87 .04. The native archive 16724489084 has SHA-256 0b6f98b440d0c36db1d9778d1314a0b3a3e23c034d10d45587e4322e3ffeb602, controls bef2f3b89568d8282fbfd19b62cb40c494dc3520c8ee851edc50528338795dab, validation digest acad91d660594ac47c9f85cb58e83a74b4ae5e9451a3e3d001a267beb1723d02.

At a point of link $i$ with local fraction $s$, use the signed principal direction $d$ normalized in the middle $M$ and principal difference $\lambda$. With $A$ the sampled position differential, $B$ the middle differential, use the linear row
$$
2\operatorname{sign}(\lambda)\big(
 Ad\cdot((1-s)\nabla_d V_i+s\nabla_d V_{i+1})
 -(1+\lambda) Bd\cdot\nabla_d V_{71}
 \big).
$$
The three copies of the row are split with scalar weights $1-s,s,-1$ and each occurrence of a given vertex is fitted to the same physical displacement. A lower resolution positive regularizer and the original focal linearization remain in the physical solves. All displacements are actual Cartesian positions interpolated linearly in link time, including over the original cubic links.

On a 720 by six-offset mesh at every vertex and midpoint, keep up to 4500 rows per pose over 82 ppm. The resulting 67783 scalar rows drop from 96.619 to 87.423 ppm in the 100 linear steps. On the complete 960 by nine-offset validation mesh with quarter-link times, the full displacement changes the true cubic maximum from 90.199 to 88.682 ppm and the full focal product remains below .99821. But the affine maximum rises from 96.953 to 132.694 ppm at the initial time. Even at one quarter amplitude the maximum rises to 100.439. The current rows do not suffice to control the full material continuum. The direction must be rechecked against additional contacts before taking the joint step.


## A free initial vertex and 123 actual terms

[Run 49231216560](https://github.com/Rogerhu12/math-research-public/actions/runs/49231216560), job 151455378128, [source](https://github.com/Rogerhu12/math-research-public/blob/45eea87b4b569892013da77fa5d69dec04fc5029/topics/visible-flex-new-mechanism/scripts/r940_full_motion_compact_physical_columns_with_free_initial_vertex.py), input compact-pulses.json and successive-1.json. Archive 16726070700 SHA-256 5a05f55fc61a2ba1e4ffb19af46b173d9c0c5ecd555922f123f9d3b1ed86c96c. The new extra cumulative files successive-2.json and successive-3.json have hashes b55e76a1a574707695a630074e9f99820a69c4aa92d72407a4d00f66495b798c and 39461b1a1feb203fda3435e7363509a93f15c9b5fed0116e8721b5184f1c5dff. To recover all 123 terms concatenate only compact-pulses.json, successive-1.json and successive-3.json.

Allow a time weight with formal support $[-1,r]$ peaking at 0, evaluated on the original $t\ge0$. Use 1920 angular intervals, 17 radial offsets and 12 time subdivisions over the first five links to choose 17 new columns. Then use 1680 angular intervals, 15 offsets and 36 time subdivisions over all 43 links to choose nine more columns. No active row above the target lacked a column. On 1920 angular intervals, 18 radial offsets and 48 time subdivisions the new sampled peak is 94.372 ppm rounded up. The sampled focal product on changed links is below .999557 and sampled displacement below $1.16\cdot10^{-7}$. The corresponding hot sample digests are ec186ff1ad6226c5b1696d26ac32d7974143798aa7ce7ff715d2d08ae85b31b7, 3b2da4337cbd201943bd1ceb6317fcb28cf8264488e924164f1367d1ce9a2ab0 and d5434baefbc771698d6753b3c4de19f99ebce0c9bc91d98ba2a9c85d867923d8. All figures here require interval verification.


## Where the cubic ceiling must be retested

The unchanged cubics were checked in [run 49158582678](https://github.com/Rogerhu12/math-research-public/actions/runs/49158582678), job 151221858568. The [pinned test](https://github.com/Rogerhu12/math-research-public/blob/554be078d5bd86845aef8ab1a0ba1fc435b7fcb4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) assigns paired angular panels $j,239-j$ to worker $j\bmod4$, in increasing $j$ from 0 through 119. It reports cumulative counters after each $j\equiv\mathrm{worker}\pmod{12}$ in HARD. Each step includes all 70 radial spans and all cubic times. The worst-index counts at indices 1, 2, 3 correspond to ceilings 89, 92, 96, with index 0 for 87.

| $j$ | Worker | Cells processed | 89 | 92 | 96 |
|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 70 | 0 | 0 | 0 |
| 15 | 3 | 280 | 1 | 2 | 0 |
| 48 | 0 | 910 | 0 | 0 | 0 |
| 60 | 0 | 1120 | 0 | 2 | 1 |

These increments account for all nonzero high counters in STATIC_CLOCK (1,4,1) on 8400 paired cells. Hence every old ceiling above 87 ppm belongs to $j\in\{7,11,15,52,56,60\}$ with its angular mirror. Checking those 420 paired cells suffices for a lower tolerance down to 87, if it succeeds. Their original positions have no additional compact terms. The two adjacent affine parts use separate material grids.


## Four checks of the accumulated controls

[Run 49232716538](https://github.com/Rogerhu12/math-research-public/actions/runs/49232716538), [source](https://github.com/Rogerhu12/math-research-public/blob/63821414f5ddd4554729aba1f73ca95737369734/topics/visible-flex-new-mechanism/scripts/r940_refine_the_persistent_material_ceilings_including_endpoint_pulses.py), arguments $j\bmod4$, compact-pulses.json, successive-1.json, successive-3.json. The source imports the previous full interval check and its grid merger. Each sector starts from its 6120 certified old cells. It retests every cell with old ceiling above 95 or touched by any of the 110 additional terms. The new time support $[-1,r]$ simply starts its loop at vertex zero and still checks every touched link. The new total displacement bound from the absolute amplitudes is $3.2186436\cdot10^{-6}$. The following recorded hashes are SHA-256 of the sorted cell lists.

| $j\bmod4$ | Job | Archive | Rechecked | Touched links | Focal leaves | Cells at 96 | Cell digest |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 151460206623 | 16725572263 | 574 | 3094 | 32948669 | 0 | e9b67bcce15c2edd889796a96e1f0685ea7d461d8e79a87499267a7b4a5b481c |
| 1 | 151460206269 | 16725727593 | 615 | 3200 | 25579794 | 0 | 7ab3ce340ad3aeb59c991ca194feebdb6cf0c876711fcc9b7c9ab58e804aeaac |
| 2 | 151460206678 | 16726351560 | 604 | 3037 | 21454006 | 0 | 69c9c9b022ce80cbf7e4e0e663b0fc59024a4776224469275a870e91069b39b5 |
| 3 | 151460206698 | 16726286030 | 625 | 3143 | 33375006 | 1 | 2d7a8ba438f283f5117ac929628237ec888de87de101c1f2589ee2220b1812d5 |

Every focal test passed at .2986652. All but one of the 24480 affine cells have a strict bound of at most 95 ppm. The sole exception is angular cell 79, radial span 71, with ceiling 96. The center remains unchanged. The full cubic bound previously proved is 96. To lower the whole-motion bound to 95 one must cover the last affine cell and the six paired angular groups of cubics described above.


## Iterated physical middle contacts on the 123-term starting point

[Run 49233128754](https://github.com/Rogerhu12/math-research-public/actions/runs/49233128754), job 151461524712, [source](https://github.com/Rogerhu12/math-research-public/blob/946a2e6343fa47778d9a60d8e4f86f59c617cf10/topics/visible-flex-new-mechanism/scripts/r940_accumulate_relinearized_material_contacts_at_the_true_updated_middle.py), arguments compact-pulses.json successive-1.json successive-3.json 100 89 .12. Archive 16726700758 SHA-256 ed44e9735cb166b3468377f47444a9493ca1afb84e44e6eef9a0ddd71b8f2871, joint-iterated.npz 4bbb988cd57382908be53a922748e1e6d3633ef338948b53b6b296dad3c04f66, selected fourth control vector fceb54d289d63a558c3a6ac30af589452b2ce3ca805dfa27776fbe0c055ddf85, validation digest e4e38f3ba49c10fd870b410246d918163ad70ce4ed9fd78c333c011a1ff6c70b.

Use the same coupled contact row from the 97-term trial, but after each step recompute both the extremizing direction and the true middle. At an updated displacement $x$ use the affine function with intercept $\lambda(x)-D\lambda(x)x$, for the signed choice giving a positive error. Keep all prior cuts. Probe up to 960 angular intervals, eight radial offsets and four subdivisions per time link. The successive material scans use distinct grids. They record the original 94.088 and then 109.963, 96.740, 92.298, 89.933 and 90.242 ppm, rounded up. Missing contacts below the trigger are omitted from these diagnostics. The final pass records 55278 total rows. Retain the fourth displacement.

On a separate 960 by nine-offset by quarter-link validation the sampled maxima are as follows. Every blend uses its own actual middle, so this first change of comparison metric does not count as fixed-input refinement.

| Blend | Affine ppm | Cubic ppm | Focal product | Largest added position norm | Largest added differential norm |
|---:|---:|---:|---:|---:|---:|
| 0 | 94.372 | 90.199 | .998243 | 0 | 0 |
| .25 | 93.116 | 89.748 | .998235 | .000008258 | .000173465 |
| .5 | 91.973 | 89.297 | .998226 | .000016516 | .000346929 |
| 1 | 90.565 | 88.396 | .998209 | .000033031 | .000693857 |

These are sampled measurements. The new whole-time upper bound still needs an interval verification. The next problem is refinement with this new middle held physically fixed, using a separate moving-middle solve as a control.


## Signed focal rows in the local control solve

[Run 49233692082](https://github.com/Rogerhu12/math-research-public/actions/runs/49233692082), job 151463356238, [script](https://github.com/Rogerhu12/math-research-public/blob/c32d97ab3dba8e0d3dda4c21e1eae9d1a9cc104d/topics/visible-flex-new-mechanism/scripts/r940_adaptive_material_pulses_with_signed_physical_curvature_contacts.py), starting at the same 123 compact terms as [the 95 ppm proof](../results/R940-a-free-initial-vertex-and-123-compact-terms-lower-the-whole-sphere-motion-below-95-ppm.md). The true old middle is fixed throughout. The moving-middle trial is a separate line.

Let $A=DX$, $G=A^TA$, $T=D^2X[e,e]$, $d=G^{-1}A^TT$, $N$ the chosen unit normal. At a unit principal direction $e$ for signed principal curvature normalized as $\kappa=-R N\cdot T$, use
$$
 D\kappa[V]=R N\cdot(DVd-D^2V[e,e])-2\kappa (Ae)\cdot(DVe).
$$
Indeed $DN[V]$ is tangential and satisfies $A^TDN[V]=-(DV)^T N$. This gives the first term from differentiating the unit normal. The second displayed term accounts for the varying first fundamental form. Use both signs and hard linear bounds at selected sites with $|\kappa|>.990$ on the 480 by four-offset mesh, checking each vertex and midpoint. Use the most active selected direction at a repeated eigenvalue. This is a sampled first variation and leaves the full nonlinear and interval tests necessary.

On the 1200 by eleven-offset, 32-step grid, add 332 columns using 29248 strain rows and 18005 relevant focal rows. On a 1440 by thirteen-offset, 32-step grid add another 311 columns using 38802 strain rows and 16075 relevant focal rows. On the 1680 by fifteen-offset, 40-step validation grid the sampled peak is 93.104 ppm rounded up, compared with 94.243 on the first grid. The sampled maximum focal product over affected links is below .999395. The surviving peak is at vertex one in the wide radial span 76. The three ordered hot sample digests are b794ab7f13a8577326c0db533c31182f9217bb81715428cfc513b5083b112324, 3ff38885092a5baf7c86173244e63101c94088e14bdacea00004f280c142ac8f and 822bf81fa3483109123651be0ed439ea2a114c0c485becf34cc077cb9ccbdee8.

Archive 16727245714 SHA-256 9e0ade21f1350a5a21e688fb2710c4de56590a085d9e7d5c5c194b4073bba37d, curvature-4.json 368e7615ed3703627a95476c390081a802f7de35770d3658dc61fe78339f2fa9, curvature-5.json 21fee5bfc4bce94e7e909c903df7b29ea88258717da7b6d7881276414909772a. The last file alone adds 643 terms to the prior 123.

## Releasing the entire comparison metric

The [matched directions formula](../results/R940-two-matching-directions-or-four-crossing-directions-determine-the-optimal-common-metric.md) applies pointwise on the sphere. Here the reference tensor used for whitening is the actual middle of the trial being sampled. Write each whitened sampled Gram as $I+10^{-6}(c_i I+Z_i)$, with $Z_i$ represented by the pair $z_i=((Z_i)_{11},(Z_i)_{12})$ and traceless. Include the reflected half of the time axis by exchanging angular sites and reversing the mixed sign. A free center $I+10^{-6}(h I+Z)$ achieves $q$ ppm iff, writing $a_\pm=1\pm10^{-6}q$,
$$
 \max_i\{(c_i-q)/a_++|z-z_i/a_+|\}
 +\max_i\{(-c_i-q)/a_-+|z-z_i/a_-|\}\le0
$$
for some $z$. This eliminates $h$ between its Loewner lower and upper bounds. Cut the two-dimensional polygon of possible $z$ at subgradients and bisect $q$. Independently price at most four matched rays with a linear program on exposed directions. The checks use floating point and finite iterative tolerances.

[Scanner](../scripts/r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors.py), [run 49236047256](https://github.com/Rogerhu12/math-research-public/actions/runs/49236047256), commit a652e87a75a4b87bc8a9b343e96d9bfc97793687. Both motions include the proved 123 compact terms. Motion one additionally includes the fourth relinearized joint shift. On the 960 by nine-offset, quarter-time grid, the two physical middles give respective maximum errors 94.371049 and 90.564545 ppm rounded up. Allowing a scalar conformal factor at every sample gives 93.716893 and 89.797982. Free pointwise metrics give 91.791345 and 89.142107. At the largest sampled sites the independent directional dual prices are 91.7913409 and 89.1421013 ppm. The active times are 142 versus 1.25 at radial and angular coordinates (.27443333333333336,.7281295473163844) for the first motion, and 142 versus 0 at (.21466666666666667,.36324665057131983) for the second. A single direction suffices at each of these two sites. This small gain by itself cannot replace moving the actual positions. Ordered output SHA-256 6e7fee702e2f4d1bb8fda517476c7b3e7a76bdc826b4e334d000784743031b30. This is a comparison on the samples only.

## Repeated strain and curvature constraints with extra radial sampling

[Adaptive physical net](../scripts/r940_unequal_radial_sampling_of_the_persistent_physical_pressure_sites.py), commit 994d402057c3c0cdeaf87ba6d789a1e836be8ee0, [run 49234942275](https://github.com/Rogerhu12/math-research-public/actions/runs/49234942275). Retain all 766 compact terms on the original true middle and continue the two signed constraint types. Sample wider active intervals at extra radial fractions, including fourfold sampling on spans 71,76,78,80. The initial survey at angular size 1920 used 36 substeps and radial count at least twelve, giving 93.0984563 ppm. Add 367 controls using 27599 strain contacts and 16968 focal rows. The next survey at 2160 by at least fourteen, 44 substeps, gives 92.340638 ppm rounded up. Add 432 controls using 35394 strain rows and 17206 focal rows. On the validation mesh at 2400 by at least sixteen with 52 substeps, the active-link sampled maximum is 92.032049 ppm rounded up and the focal product is below .999579. Three sample values exceed 92. The largest is at the initial pose, on angular panel 111 and radial panel 74. Ordered sample contact SHA-256 values are a76e7967a2decde6297f8c71ab39c76203bbde10259b14ff63aead5537b274f3, 6dc4977113e69864401a1d6f7797f42ad72907374c4f2db3b7ef5ec411be6317 and 9c07fbbf78078d8b3914febcf0fe5ad70b1bd8905174c3338abd696300751802.

Archive 16727122184 SHA-256 fa5b3ae117f1e64ff2faa35ad06ffc2b8573dd2d5a52ef10c169f80d9aacadef. The two additional stages together are unequal-7.json SHA-256 a5e5967132834a30ea54a2eb0bbc48effe2fc6f7e89caf1e99902d9981058e63. The first alone is unequal-6.json SHA-256 6750064a79dd703c770e97db5482f2f6e63c3ab4182d94fb16eb54309be8bac7. The proposed trajectory comprises 1565 terms, with separate all-time certification required.

## Refining the moved middle or freezing it

[Refinement script](../scripts/r940_freeze_the_recovered_physical_middle_and_refine_all_71_displacements.py), commit 95dd5ca828df8a5277bca3f8bad267f8c74da705, [run 49234860069](https://github.com/Rogerhu12/math-research-public/actions/runs/49234860069). Start with the recovered fourth joint shift on top of the 123 true pulses. Add 40 angular intervals and 49 radial nodes in an independent field at each of the 72 poses, using the same interpolation conventions. Mode 0 preserves that moved middle. Mode 1 also varies it. The solve uses 140 cycles per stage, target 85 ppm, stabilization .08. The 960 by nine-offset, four-substep validation gives the following values. Displacements and normalized derivative changes are relative to the 123-pulse positions.

| Middle | Additional fraction | ppm | Focal product | Displacement | Derivative |
|---|---:|---:|---:|---:|---:|
| Either | 0 | 90.565 | .998209 | .00003304 | .000694 |
| Fixed | .5 | 90.077 | 1.003470 | .00010820 | .002152 |
| Fixed | 1 | 92.874 | 1.014133 | .00018353 | .003830 |
| Moving | .5 | 89.747 | 1.002226 | .00005160 | .001004 |
| Moving | 1 | 89.376 | 1.011642 | .00007023 | .001494 |

Values rounded up. None of these nonzero new steps passes the sampled curvature test. The largest focal product is attained at time 37 in each of the four nonzero cases. Each mode outputs refined-positions.npz with the extra coefficients only.

| Mode | Archive | ZIP SHA-256 | File SHA-256 |
|---|---:|---|---|
| 0 | 16726918868 | 5a8d505b01c9b0ceec3226c2e6d33d2a7ef51610554a6d06dfd0fb2cfe8b652f | 153b7574052c15be27504d9cac60b5210be9a26a6632574d4957448ff7bf4996 |
| 1 | 16727582165 | d4cde0f7bbe032fa9867a022464a68e22183a8f5127b4e768847536f73764c3a | 519c3f4a997596203f68cb79fe8af9ddfeaaac39aead2806b4e15ba56cb6e565 |

Ordered validation SHA-256 values are 403dd58668280aba5142d49e9b0c6788ec90ee36f58f8a929cc5302977ef5f48 and 3a5380751a9606b45eeb955e08e34d31d26e4c499549c77f7accafc7edd12f90.

## True physical changes driven by two or four directional terms

[Joint solver](../scripts/r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link.py), commit ba8a3c3d4d38e37f164110ccb19b9e76178e84d4, [run 49236943228](https://github.com/Rogerhu12/math-research-public/actions/runs/49236943228). Start with the 123 compact terms and the fourth moved middle shift above. Keep its 20 angular intervals and 29 radial knots and all its position coefficients as the origin of the new unknown. For every sampled site use both halves of the physical motion in the same material frame. Compare the two-term generalized eigenvalue ratio to combinations of two exposed rays per sign using intersections on the doubled-angle circle. All retained combinations are valid lower tests for the free center. They need not be exhaustive. If the two positive total Gram prices are $A,B$, the directional pressure on the actual coefficient variation is $2(BdA-AdB)/(A+B)^2$. The active velocity of one direction therefore enters its squared Gram derivative with a factor $4B/(A+B)^2$ times its upper barycentric weight or $-4A/(A+B)^2$ times its lower weight. Accumulate these terms at both adjoining position vertices with the affine interpolation weights. This applies to the new position perturbation also on top of each cubic.

Use 130 iterations per phase, stabilization .18. The initial 600 by five-offset half-step survey for the 84 ppm target contributes 16274 cuts, of which 2318 use four terms. All six passes together yield 29624 cuts. The analogous counts at 86 ppm are 11881, 1263, 17903. The last pass only selects and measures a saved trial. Independent nonlinear evaluation on the 960 by nine-offset quarter-time grid gives the following values rounded up.

| Goal | Free center ppm | Actual new middle ppm | Old middle ppm | Focal product | Displacement | Derivative |
|---|---:|---:|---:|---:|---:|---:|
| 86 | 86.534 | 93.989 | 98.295 | .998209 | .00003857 | .000824 |
| 84 | 85.551 | 97.279 | 102.444 | .998209 | .00004639 | .001092 |

Here displacement and derivative compare to the 123-pulse movie. The envelope for the 84 target peaks at radial and angular coordinates (.2850111111111111,.6299547768917033). The pressure procedure improves the sampled free-metric objective even while the comparison with the physical middle gets worse. A single smooth shared tensor and all-time interval bounds still need certification.

| Goal | Archive | ZIP SHA-256 | pressure-position.npz SHA-256 |
|---|---:|---|---|
| 86 | 16729000225 | 49ae9516f51960f7ef1f74343107c323316cf65e99632715fbb60de73bdb3239 | bce5f2023ec9afc3ffcafdcef2e59150ceba9e400c436e9e1f3cf95142cf6450 |
| 84 | 16728855060 | fd0270f778a904527098588b0ea71d66420500c68560fa6c2c092a1bec2cf128 | 53865509d978460e1aa3157223578a5bf4e32c9ac74d54e4cf15fc600991e668 |

The stored coefficients include the previous joint shift. Validation envelope SHA-256 values are ac736902d5cbf8bba2e4a478d2f69def2e52965ae6066741f9bda8726c25a8d5 and e81ab05629948d30322ebb9cc726e2bea373eba776656594813c0c33ae5bdbf4.

## Reselecting the principal curvatures at the proposed positions

[Solver](../scripts/r940_relinearized_focal_and_position_constraints_with_a_shared_true_middle_on_every_real_link.py), [run 49237582533](https://github.com/Rogerhu12/math-research-public/actions/runs/49237582533), commit 503b180ab3f4cd96776deb577946b4b7230546f3. Start at the 20-interval motion before the first matched-ray solve, against its own true physical middle. Add a 40-interval position field with 49 radial nodes. Use 160 iterations, 84.75 ppm and .14 stabilization. Recompute signed principal directions and position deviations at the actual proposed displacements for each round. The eight surveys select respectively 4,5,18,8,2,0,2,0 extra focal rows. There are no active displacement rows. At 1080 by eleven offsets and five time subdivisions the saved trial gives 86.282062 ppm rounded up, focal product below .998711, displacement below .00005089 and normalized derivative change below .001055 from the 123-pulse input. The peak of the affine group is at time 33. The cubic peak is below 85.141 ppm. This sampled moving-middle trial does not yet give a fixed-metric certificate on a continuum.

Archive 16729447370 SHA-256 22ed0a998ed250e3e2513a428df4cb5beb666e64055e59e44f6ead4d5c997d87. The additional curvature-positions.npz has SHA-256 9b8a32813a55ad7e374fac522649e8eec73018dc5c8977f8f1e7c3d1cb73105e. Ordered validation SHA-256 618df5825d8bacd36ae5cc983feb4d8fb8fa4e3de937f35bf784acde81a400b5.

## An enclosing calculation of all time links on the 84 target trial

[Construction and test](../scripts/r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history.py), [run 49240485944](https://github.com/Rogerhu12/math-research-public/actions/runs/49240485944), commit 54e0599e41e6e5a74a55d5a7a3b9b3f1e8ead085. Take the 123 pulses and pressure-position.npz for target 84. Use the 72 rows including the previous joint shift. Interpret binary64 controls as exact, with a quintic Hermite interpolation of each polar amplitude on every radial span matching the original values and first and second derivatives at its ends. This changes the sampled trial between the knots in the polar transition. All 36 selected paired material cells pass 87 ppm with one common comparison tensor for 86 affine and 56 cubic pieces. This covers entire time intervals at these cells only. The output sampled-cells.json has SHA-256 518ca05d1eee7b5b2cc51cf4e58e856c5534eab642f1514bcb55814f3b00bbc6. Coverage of the other cells and curvature on all these new positions are separate requirements.

## A focal test preserving the linear part in the physical jets

[Geometry script](../scripts/r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound.py), commit e74199a53a83ec5aa76cfaf7cb088986ce807bcf, [run 49241507015](https://github.com/Rogerhu12/math-research-public/actions/runs/49241507015). Take the same exact interpretation and 84 target file as in the preceding test. On the 52 designated material cells the enclosed displacement is below .000022183 and both signed curvature tests pass at radius .2986652. The 3692 link blocks give 4626 accepted leaves. Output enclosed-geometry.json SHA-256 b6e5bfdec0e5a720c1bc944e009755623d7aa31312197a7a205b5d23269bd844. The tests include the old corrected vertices and three polar cells. The full geometry sweep is still necessary.

## Continuing the matched rays with true position and curvature inequalities

[Driver](../scripts/r940_free_metric_projection_with_accumulated_curvature_and_position_inequalities.py), commit cf7240f66548b961e05538726809602dc985245a, [run 49239122463](https://github.com/Rogerhu12/math-research-public/actions/runs/49239122463). Start at the full target-84 pressure coefficients, still adding the 123 compact terms. Retain the 20-interval space with 29 radial nodes, 165 Douglas–Rachford iterations and stabilization .14. Each round reevaluates actual signed focal and displacement inequalities at 480 by three offsets on integer and half times. The position inequality starts contributing above .000082. No sampling step is interpreted as a uniform bound.

Target 79, job 151481080951. After seven solve attempts the best training score is 82.258010 ppm rounded up. On the 1080 by eleven-offset, fifth-time validation the saved trial gives 84.245611 ppm for a free center, 110.828330 for its own physical middle, 112.871192 for the old middle. The largest free-center score is near coordinates (.057578363636363636,.31852258848896514). The sampled curvature product is below .999112, with displacement below .00009023 and normalized derivative change below .002113 relative to the 123-pulse input. Archive 16730305272 SHA-256 291c825a9ff61b848234f739981f8273c70d0c8c1535f026d14af3c117ac4f31. The cumulative safeguarded-pressure.npz has SHA-256 196e62a219f9730cb91b35d514b02f180e3e1a15e845e9465a8dc6dcb754a306. Validation envelope SHA-256 160b03bf1636c5ee4c55e89e7e123a8d8f6b55bc141227131aad68df08b49442.


Target 74 on the same run, job 151481081297. At the final 1080 by eleven-offset, fifth-time check the maximum free price is 89.336546 ppm rounded up, and the price against its physical middle is 131.455029 ppm rounded up. The sampled curvature product reaches 1.00240765 despite the coarser signed checks ending below .998503. This continuation fails the geometric test and is discarded. Archive 16730066118 SHA-256 3132a73963fefb0ba38911deba2d068987904c57856fe7c7d469e16f4a0c7e9c, safeguarded-pressure.npz SHA-256 26ffa7e22505a6d3b83f30b0e8bd1cc50007a00ff1bde6364b0a640bcaff2bc3. Validation envelope SHA-256 06b770713cafbdcebb548551a18517adcf016f841db694fb9c84fa1fc2f1cf42.

## Eliminating the physical vertices and all the midpoints

[Material Schur solver](../scripts/r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls.py), commit 3b9aec8acca2dac1e5fc0646611b4f6cdf598c70, [run 49244297639](https://github.com/Rogerhu12/math-research-public/actions/runs/49244297639), job 151498226742. Start at target 79 after spline refinement to 40 angular intervals and the radial grid given in the program. Preserve the 123 original compact terms, add independent midpoint displacements on all 71 links and interpolate the position change quadratically. Use 143 physical nodes, with the exchange relation imposing the other half of the movie. Each linearized iteration penalizes the Frobenius residual between the Gram increment and a common free material tensor in an orthonormal frame for the old middle. Eliminate each position by its own sparse Cholesky factor. Solve on the symmetric subspace of the material tensor by 24 conjugate-gradient steps. The weighted relative residual remains between .00050 and .00054. Increase the power on the reselected strain weights from zero to five. Include signed focal rows, displacement regularity and the endpoint constraints. The search uses 120 angular intervals and one offset per radial span.

On that search grid the RMS with respect to the current tensor falls from 45.616 to 32.542 ppm over eight steps, but the maximum reaches 136.728 ppm and the curvature product exceeds 1.005. The lowest merit occurred after the second step. For that saved output the independent 720 by seven-offset quarter-time check yields 133.868522 ppm with a free center, curvature product 1.003981 and displacement .00022675, rounded up. This output also fails. The gain in average strain cannot by itself enforce the maximum or curvature inequalities. Native archive 16731113262 SHA-256 d2f4676a08d5157eecf475ad79da6b9cc7df4648cd3c0c379cedf8b2f66e1238, schur-midpoints.npz SHA-256 2a15ea7247505bf87be42fdb3f07b216e477aa52cde67288a4b88556752454ed. Independent envelope SHA-256 862df8c631b797fb67c8157308a6ffdb22f5704f4bbd2e8746121c5bf1226114.

## Direct tensor Bernstein products

[Three-variable product test](../scripts/r940_direct_tensor_bernstein_products_of_material_derivatives_with_the_full_common_center.py), commit 456375594ab5f42932a707fa43d64d52e0dabf6e, [run 49245078062](https://github.com/Rogerhu12/math-research-public/actions/runs/49245078062), job 151500846822. Load target 79 with the same exact coefficient conventions, polar interpolation and affine time change as the target 84 interval proof. Form angular Bernstein coefficients of the differential, including the angular remainder interval at each coefficient. Multiply by the two spatial and one temporal Bernstein product formulas before choosing a joint comparison form at each spatial coefficient. All 38 selected paired cells pass 85 ppm on the full time interval. The JSON summary SHA-256 is 4c73ad98ec9deb61aefd23c1ee91152039a908f37ef689f4804577ebdf887fe8. The remaining cells and the full geometric inequalities need to pass separately.

## A larger actual displacement with finer angular corrections

[Position refinement](../scripts/r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses.py), commit ce84f13e59632e5b7f5f67cd718885ef9bd450dc, [run 49242226860](https://github.com/Rogerhu12/math-research-public/actions/runs/49242226860), job 151491281347. Start from target 79. Re-express the 72 displacements at 40 angular spans. Between consecutive old knot indices $i,j$ differing by more than two add the index $\lfloor(i+j)/2\rfloor$. This gives 49 radial knots and 5649 controls per physical pose including the three polar amplitudes. Keep all 123 compact terms. Use 165 splitting steps per solve, objective target 74 and stabilization .11. Project the midpoint under angular exchange and keep the normal changes, initial radius and marked gap distinct from the position constraint. The last training pass has 291901 accumulated inequalities. Its coarse sample gives initial radius below 1.493215, gap above .8964847 and maximum normal change below .002426.

Independent 1080 by twelve-offset fifth-time validation gives a free-center maximum of 77.385734 ppm rounded up near $(.27245,.7214027574909896)$. Comparison with the moved physical middle gives 119.089880 ppm and with the original physical middle 120.281321 ppm. The focal product reaches .999958653, close to its limit. Relative to the 123 compact terms the maximum position change is below .000122017 and normalized derivative change below .002429 on this grid. These values are samples. The old .000107 criterion does not cover the observed shift. The [position-only anisotropic test](../results/R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) permits a larger change, with a separate requirement on the initial diameter and mark margins.

Archive 16732352722 SHA-256 4c2b145314708201b4ed5a1fa6118386739a26d347de0f25bc628192b0638867. The file lifted-pressure.npz SHA-256 is 0d04243d5ee08d40b134c2cce2d3b67806b839371e407768d48b64a28eb7501b. The coefficient SHA-256 is 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. Independent envelope SHA-256 89d9321429451610840cd59d1443972de5f9b3ca406d46c36056910108a90b3d.

## Dense spectral constraints and independent midpoint positions

[Pointwise projected solve](../scripts/r940_pointwise_spectral_projections_at_all_143_true_knots_and_midpoints_with_a_free_tensor.py), commit 3514e616214109ec7131dd73246dc432810d9e18, [run 49246567204](https://github.com/Rogerhu12/math-research-public/actions/runs/49246567204), job 151505869362. Start at the same target-79 positions with 143 vertices as in the material Schur solve. Project the two eigenvalues of the whitened linearized Gram differences against independent copies of one free material comparison tensor. The common-tensor projection averages the copies with their angular reflections. Each of the four rounds relinearizes at the returned physical positions. The limits are 73, 69, 65 and 62 ppm with 95, 115, 135 and 160 splitting steps. Include the signed curvature contacts from a separate 480 by two-offset grid.

The lowest training merit occurs at the second step. Its computed maximum relative to the resulting comparison tensor is 72.190809 ppm rounded up on the training grid. This grid misses physical peaks. At 960 by nine offsets and sixth times, even reselecting the free comparison tensor gives 156.626586 ppm rounded up near $(.3807244444444445,.6937683776677459)$. The measured focal product exceeds 1.003078. The trial fails. Subsequent searches need to discover new material constraints away from the previous training sites. Native archive 16732282461 SHA-256 c5be3d1e993c25cf3419b107788552016c32c30877f911159a28c8a9b9bcc94a. The file spectral-midpoints.npz SHA-256 is ecdd79c1a4296ed054f6a2991f84a70721692706234f7680172c89f74c5bb3f3. Independent audit SHA-256 4507ee79dfb36ebf4aef99fe0139bbaaee8e13392bc07acb33197d2572468ece.

## A common numerical center and 143 separate displacement solves

[Independent positions](../scripts/r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates.py), commit bdb4810472ca4796e5381f82de012612194d204e, [run 49249154217](https://github.com/Rogerhu12/math-research-public/actions/runs/49249154217), jobs 151514537119 and 151514537480. Take the 40-span trajectory from run 49242226860 with its 123 compact terms. Construct 143 half-step nodes including the center and their 143 exchanged copies. On each spatial sample use the same comparison tensor for all positions. Start with the half-plane feasible seed at 79.985 ppm and take up to 40 damped Newton steps for the 80 ppm logarithmic determinant barrier. Both jobs obtained the same diagnostics. All seeds passed. The largest final Newton direction tested was 1.387908 ppm rounded up at the iteration cap, so the array defines a fixed numerical target on the sample set without certifying convergence to the analytic center.

Fit an actual spatial position change at each node with 80 angular spans and the extra radial knots at indices 0 through 16 and 69 through 80. Apply the exact polar Hermite rule. For the last node impose exchange. Accumulate active spectral, focal and displacement constraints on 408 by 481 samples, fitting with a coarser regularizer. The algorithm retained a nonzero update at 122 of the 143 nodes. At all nodes indexed 10 through 142 the measured errors relative to the fixed tensor were under 68.198 ppm and at index 9 the error was under 70.016 ppm. The first nine nodes retained the starting input, leaving the maximum at 79.866278 ppm rounded up at index zero. Focal products on this grid remained below .998792 and motion relative to the compact input below .000122. These are samples only. New inter-node overshoots are possible.

| Even or odd node | Native archive | Archive SHA-256 | File and SHA-256 |
|---|---:|---|---|
| Even | 16732614227 | a736c4fdb19e6917e3a810039464deae19c8fa5c52530f7a70b17de63e504219 | fixed-node-0.npz 41512c4003563d05ca21bebfd3c0fbfcb927be99b3cf33c48968c05160a90977 |
| Odd | 16733628117 | 722e39667f3ee8f3794feb0d88e8abad07f8cfa3e1120a9ebfe0b3738e4bff3c | fixed-node-1.npz 9b2a812aa5ec3183a585f5a8c14e56f44ad590df0e2213f9d8fcf0f8946e23cf |

The files contain only the new displacement corrections. Sum these with the original 40-span controls after lifting them to the new knot grid. The [early-time repair](../scripts/r940_resolve_the_early_time_pressure_at_one_center_then_retest_all_updated_nodes.py) uses a denser regularizer, more contact rows, backtracking on the physical merit, a stronger barrier decrease condition, and an off-grid test for the quadratic-in-time corrections.

## Early-time correction and the off-node failure

[Run 49251924192](https://github.com/Rogerhu12/math-research-public/actions/runs/49251924192), job 151523891719, [program](../scripts/r940_resolve_the_early_time_pressure_at_one_center_then_retest_all_updated_nodes.py) at c4b33ebe5f989183988f4ff5bbc74130d8693e3c. The tighter decrease criterion and higher iteration cap reduce the last tested Newton direction below .000000020 ppm on every training and audit block. The sampled fixed tensor is still defined by the unchanged 286 input forms.

The nine early nodes were refitted. The retained peak errors on the 480 by four-offset mesh were 79.669, 72.770, 70.269, 69.722, 69.086, 68.827, 68.207, 68.209, 67.853 ppm, rounded up. Lift the 40-span array to the finer basis and add all 143 position corrections. Use the unique quadratic interpolant through the added positions at each half step and both endpoints. The original cubic terms remain.

The validation mesh has 720 angular intervals, six offsets on each radial span and six substeps per link. The highest error at the 143 half-step nodes rises to 81.366182 ppm rounded up. Including all intermediate test times gives 88.107868 ppm rounded up near time $46+5/6$, $v=.00575$, $\phi=.18762289458939044$. The measured focal product exceeds 1.00044868 at time $30+1/6$, $v=.021$, $\phi=\pi/180$. The radius was below 1.493217 and the axial half-chord difference above .89647176. The movement from the 123-term positions stayed below .000916306 on this sample set. This trial fails the focal check and the error target.

Native archive 16734611784 SHA-256 231d2cff6ef302ccd8e19c48ab9246b30e15c7cda20c17e20e6f9b960511ec8f. File early-node.npz SHA-256 971fc4522e368692974cff144c34540f2bcbc85c344dde2cd7bc3f80e4a33921. Cumulative position controls in binary64 little-endian row order SHA-256 f1538385f3dcc7154f5a8f32a830d4aa684bafd423acc68a8c730f82dd86938e. Audit SHA-256 5cf3bb3b77c813eb6ec442da83068b9ea49e65ca1e46f377992f5ad8da641ca2.

## Reweighting the early positions at the material center

[Run 49252854448](https://github.com/Rogerhu12/math-research-public/actions/runs/49252854448), job 151527030766, [program](../scripts/r940_weighted_first_time_ceiling_and_full_matrix_corrections_on_the_forty_span_motion.py) at 760738e94fcce3aa9390b63c5fbf29dd7a0960e6. Keep the same 286 input forms and compare two choices at each spatial sample. In the first use the existing 80 ppm barrier. In the second take allowances $q-12$ ppm on half-step indices zero through eight and their exchanged copies, $q+12$ ppm elsewhere. Start at $q=80$ and increase this common value by bisection only if the feasible-seed search at 0.015 ppm below each allowance fails. On the 480 by four-offset check, 26656 independent labels required such an increase. The largest $q$ used was 88.9501953125. All four center calculations reached the last tested Newton step below .000000020 ppm.

At ten nodes fit the physical 80-span spatial fields separately by full matrix spectral projections at 240 by two offsets. The three stages have 88, 132 and 165 iterations and targets 55, 48 and 43 ppm. Include the exact Gram square during iteration, stop a stage if this quadratic term exceeds .00036, and select the damped step by the 480 by four-offset merit with signed focal constraints. These are a few of the retained sample values in ppm, rounded up.

| Half-step index | Uniform allowances | Early preference |
|---|---:|---:|
| 0 | 79.867 | 76.940 |
| 8 | 78.085 | 76.632 |
| 30 | 73.217 | 70.426 |
| 75 | 76.619 | 92.843 |
| 78 | 79.208 | 94.494 |
| 90 | 77.193 | 88.169 |
| 116 | 61.736 | 75.767 |

The first pose itself accepted no physical move with either center. Moving the target toward the difficult early nodes raised the measured errors on several later nodes. This does not resolve the whole family. Native archive 16733729192 SHA-256 12e6eac7f25b1cf7f13bd5a4989d0c0a2de5a9d7845f7efddd601f3e4885403f. File matrix-node.npz SHA-256 501f63e63ea90828854fcac6ee5b7b84322255ee157ca3d7c0615ac98df4043b.

## Three true ambient axis factors

[Run 49253893013](https://github.com/Rogerhu12/math-research-public/actions/runs/49253893013), job 151530563463, [program](../scripts/r940_three_independent_ambient_axis_squares_and_the_full_priced_motion.py) at 25fa165636f8792554369cface83b45925254c09. Start at the complete 40-span input and use a diagonal physical transformation in each position. Interpolate the **squared** scale factors at half-step times and take their positive square roots to act on positions. Use the usual axis exchange in the second half. See the [joint affine test](../results/R940-simultaneous-ambient-affine-fits-and-common-metric-stresses-on-the-closed-motion.md) for the exact reduction to these variables.

Generate material constraints from exposed matching directions and minimize their largest signed excess at 74 ppm with a small 1-norm regularizer. Use a 34 ppm box on each squared axis deviation. Compare a free branch in this box with a branch imposing identity at the first and last positions and the linear reach-preserving inequalities (4) in that result. Together the two searches added 13920 rows in nine rounds on the 240 by two-offset half-step mesh and seven rounds on the 360 by three-offset quarter-time mesh. The free branch retained the starting trial. The second branch reduced the sampled maximum to 76.550355 ppm rounded up on the latter training mesh.

On the separate 720 by six-offset sixth-time mesh the maximum for the original positions was 77.264217 ppm rounded up. For the proposed reach-preserving branch it was 76.770691 ppm rounded up. These angular and temporal samples can miss higher values. In fact the original positions have a strictly verified obstruction over 77.64 ppm at a label omitted from this mesh. No strict upper bound on the modified motion or exact feasibility of the floating linear constraints follows from this trial. The independent nine-pose lower bound exceeding 74.93 ppm continues to apply for any affine scales.

Native archive 16735682852 SHA-256 8e7414573589d9f556c7a0ea8595e665cfb1e25383918680aeedb9ac88e247d9. File axis-squares.npz SHA-256 21b3e1eead9e60a7490202e1d2de480d844f1dd7fb37af6ac65581b3c49aa745. Audit SHA-256 a84162b5020506fce45cb05d31a07a3a403fdb8f819f9e07d1d16f1e6d9d54a2.

## A true cubic change of the world position at every time

**Sampling result.** [Run 49256781333](https://github.com/Rogerhu12/math-research-public/actions/runs/49256781333), job 151540345545, [script](../scripts/r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest.py) at 1db1b611116bc7ea175dd66923b195fb3cb037f5. The forty-span motion is the input. In the first half choose 72 sets of twelve coefficients, with the initial set zero, and act on every physical point $x$ by
$$
 H_i(x)=x_i\left(1+a_i+\sum_{j=1}^3 b_{ij}x_j^2\right).
$$
Linearly interpolate the coefficients between each neighboring pair of vertices, enforce compatibility with exchange of the two horizontal axes at the middle, and use exchange and reversal in the second half. For a chosen tangent $v$ on the original position the new tangent is
$$
 (dH\,v)_i=v_i\left(1+a_i+\sum_j b_{ij}x_j^2\right)+2x_i\sum_j b_{ij}x_jv_j .
$$
The same map acts on positions and both position derivatives, including at the poles. Reprice the material tests on these tangents and their exact first variations in $a,b$. The linear program uses a 15 ppm box on the coefficients, a trust bound on each update, and a 1-norm penalty. It accumulated 14580 rows on the two training meshes above and gave 76.405186 ppm rounded up on the last training scan.

The independent sixth-link check recomputes the two-jets by the chain rule. The largest sampled discrepancy for a common metric was 76.482594 ppm rounded up. Its sampled location was near radial coordinate $.1574416667$ and angle $.1548979711$. The maximum sampled curvature factor was $.999723487$ rounded up, with physical position change below $.000122015$ from the original reference on that mesh. As for the linear axes, there can be higher peaks between material points or time samples. These figures give no whole-surface or whole-time certificate.

Archive 16737106340 SHA-256 e3222e23618101406d4644c15bc69f15c123e7ccf1be6d02933affe8b74b4964. File ambient-cubic.npz SHA-256 1d2061e9b9358a2a0ec0ab5a9652de0c7a7da2f68791c543d39ee6e18b409771. Coefficient array in ppm, little-endian binary64 row-major SHA-256 539ac2ce34940bd078a873ba16f80557fdad76848882bd07080b2b13f3371e79. Accumulated audit SHA-256 71502a32d76c9514fb6a3b4766404d447ca50c1f186944a75ad89e3f1979682b.

## Actual neighboring half-step positions in a common linear program

**Sampling result.** [Run 49255837143](https://github.com/Rogerhu12/math-research-public/actions/runs/49255837143), job 151537133062, [program](../scripts/r940_blend_actual_non_affine_position_changes_in_adjacent_half_steps_at_angular_and_temporal_contacts.py) at c3383f12e5c2ff972c66b917e021a81b98cc5e26. Lift the forty-span controls to 80 angular intervals and add radial knots of indices 0 through 16 and 69 through 80 from the fine mesh. Interpolate the lifted positions at half steps by averaging the two neighboring controls. Form the differences from this control array to the earlier independent fit early-node.npz. At each of the 143 time nodes allow a linear combination of five **position** differences from the node itself, the two adjacent nodes and their next neighbors, omitting missing neighbors. Restrict the initial and center positions to their own columns. This preserves the reflection and exchange conditions at the center. Use the unique quadratic through the new displacements at each endpoint and midpoint.

After each solve collect two- and four-direction material cuts for a free common metric, physical position rows and curvature rows. Apply each sparse row to all five columns of the corresponding pose before solving. In seven sampled iterations the best penalized trial cost was 76.574123 ppm rounded up. Its 960-angle, nine-offset, ten-substep validation yielded 76.615863 ppm rounded up. The largest change from the compactly corrected input was below $.000198878$ on that mesh, the initial radius below $1.493218$ and the axial half-chord difference above $.89647176$. The sampled focal factor **exceeded 1.00006517** on validation. This trial fails the imposed focal test. The training curvature grid with at most 600 angular intervals and four radial offsets was insufficient.

Archive 16736454378 SHA-256 2e4a94eed392294759a1f32588da4b1b293d07ab57764dc65460052dcaf2ef7b. File blend.npz SHA-256 b0488af59e80e6ca3660518331630a9d5afe6d65642e5021f4d8eaa05213ebba. Little-endian binary64 row-major position array SHA-256 f94b408dbdc28af46c1c560560ee3c6bccee46775042816a4d2bef8ea362128c. Audit SHA-256 bfc95563c9a5b09ef26ed352131c7de192ffe07edc9fddd85080d159f40ce481.

## Double material coordinates after the ambient cubic

**Sampling failure.** [Run 49260952383](https://github.com/Rogerhu12/math-research-public/actions/runs/49260952383), job 151554507501, [program](../scripts/r940_two_component_material_diffeomorphisms_and_ambient_cubics_with_the_axial_labels_fixed.py) at d7b76c53d6f08533a0d8934d702e3f0b703504d5. Start at the 72 ambient cubic fields and impose exact horizontal exchange of their coefficients at the middle. Keep the 143 half-step material maps described in the [mirror result](../results/R940-sharp-common-spectrum-on-all-three-mirrors-and-physical-arc-lengths-after-arbitrary-material-changes.md). Use the Lie derivative of the old physical middle metric as the approximate derivative of the pullback at all times. Select matching directional stresses, compose the spectral rows with this common derivative and split the linearized constraints into 143 solves. Use a 65.5 ppm cut target, quadratic time weights and a weak common quadratic regularizer.

The first solve on 2000 rows had an estimated maximum of 65.547336 ppm rounded up on those rows, but the recomputed common-metric peak on the same training grid exceeded 112.40 ppm. Adding contacts up to 21600 rows gave a predicted 74.230222 ppm on the retained linear constraints. The next full scan on the 480-angle, four-offset, four-substep grid gave more than 147.08 ppm in the approximate model. These full steps did not improve the retained positions. The saved material displacement was **zero**. The audit uses the two-jet Taylor approximation to the shifted differential. Since the saved shift vanished, its last discrepancy 76.482600 ppm rounded up is only another sampled comparison of the physical ambient cubic. The exact endpoint arc obstruction above holds even for nonzero allowed shifts.

Archive 16739257075 SHA-256 6a5e219d6f0d18c3db0b43576b22fc302858ffa8f73ca5670c7a23a6e15ef83f. File material-axes.npz SHA-256 a4f86961aaaa409f09f941251af55fdcfc02d662bf837ac1e45a13213dddc3be. The zero material array SHA-256 is 00e3691b57ae6567c393cafe4537c7387e4bcd58a79e5c77ca615850306e9e2a. Audit SHA-256 3ab3738967d75279fde36afc8af73bffb0c2ae3a02fc9101ed920c32b88aabbd.

## An 80-span increment with too many unscreened material changes

**Sampling failure.** [Run 49248393287](https://github.com/Rogerhu12/math-research-public/actions/runs/49248393287), job 151512006985, [program](../scripts/r940_pressure_rows_in_the_80_angular_spline_space_for_all_real_positions_beyond_the_first_tube_window.py) at 2d605fe129d094e1f50e29d9c70224433a99d10e. Lift all 72 physical displacements from the 40 angular intervals to 80 and add the fine radial indices 0 through 16 and 69 through 80. Retain the three polar profiles. Try 185 splitting iterations per fit with regularizer .057 at target 68 ppm. Accumulate the matching-direction, movement and signed curvature rows through eleven mesh levels.

The original trial gave 77.119462 ppm rounded up on the 600-angle, five-offset half-time training mesh. The next full scan exceeded 255.711 ppm. Even after accumulating to 347766 rows the monitored peak exceeded 135.409 ppm. The independent 1320-angle, fourteen-offset sixth-link check on the saved array gave a free-metric peak of 135.038876 ppm rounded up. The largest sampled focal factor exceeded 1.00105114. This array failed both tests. The save rule compared the nonzero proposals to one another and did not retain the original position when all were worse.

Archive 16739776304 SHA-256 f424d56b7125da9f2a8fb634a1b30e28740d2fb0a062d0580fc04d69b7843033. File denser-pressure.npz SHA-256 1fb8fc03ffd647bf0b4cb1afcf8456709a219250406fe2d49ee5768dd6fd2bc7. Little-endian binary64 position array SHA-256 347c871072a3707cd37fa9add95b18b9bbada502d6338ec3a24b1baf59df721c. Validation SHA-256 a749fc2cf2ae31a5c4f12fa8f15449212b69e685ed10a58dbe20c2a3438a83b7.

## Reselecting the normal-orthogonal stresses during a true position update

**Sampling failure.** [Run 49259724215](https://github.com/Rogerhu12/math-research-public/actions/runs/49259724215), job 151550354644, [program](../scripts/r940_joint_genuine_position_solve_with_reselected_normal_orthogonal_stresses_and_focal_constraints.py) at 53d91b566b6e86199e166d3d2af16f2c32f01ed3. Start at the 40-span geometry, include 143 physical nodes with quadratic interpolation of each displacement, and select at each stage additional tests by the [normal-orthogonal dual](../results/R940-four-normal-orthogonal-stresses-and-the-required-tangential-change-on-the-forty-span-motion.md). For a stress $s$ applied to the original orthonormalized derivative pair $U,V$, the Cartesian derivative row is
$$
 ((s_0+s_1)U+s_2V)\cdot\delta U+
 ((s_0-s_1)V+s_2U)\cdot\delta V.
$$
Reverse the off-diagonal stress sign on the other half and assemble the derivative from genuine Cartesian position columns, including the three polar columns. The program checks the resulting pressure numerically and checks a test direction on the initial pose. Give these rows an extra 1.45 ppm of requested reduction. Accumulate the standard two- and four-price test rows, movement and focal constraints and solve with target 68 ppm, 145 iterations per round and regularizer .036.

At the original four-stress label the successive reoptimized sampled lower estimates were 75.24438, 88.88975, 78.01599, 77.87368 and 76.76879 ppm. The largest found moved to other labels and exceeded 95.697 ppm on the saved nonzero trial. The separate 960-angle, nine-offset, sixth-time check gave a common-error peak of 98.946078 ppm rounded up, near radial coordinate $.24690733$ and angle $.52032628$. The focal factor exceeded 1.00679189. The iteration did not give a usable improvement. Reselection of sparse tests without a step limit did not prevent new contacts away from the original label.

Archive 16739836029 SHA-256 9c27f49bfaffaa4cba47405ae5377d4eb616a112f5d8154dc9c3ef1d9913d2b0. File tangential-pressure.npz SHA-256 1e78e0b78b451b6ae26b0e0ecb8742d7185bffe122142fc91534a27fab497d45. Little-endian binary64 position array SHA-256 1af341bf12aee3bc066d3b18ff2a0bd7e47e98dfa1f4174075d085641be3d198. Validation SHA-256 fb56fee56fe20cfca6751190f800d278d72e04c043539a5c1a1e88f122a090d2.

## Signed quadratic interpolation between the physical control times

**Sampling failure.** [Run 49250590090](https://github.com/Rogerhu12/math-research-public/actions/runs/49250590090), job 151519357747, [program](../scripts/r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve.py) at ec8badbd5775c50b7c11b3f82916e6f5b99379e8. Start with 143 nodes from the 40-span physical family. The two endpoints of each link retain their previous displacements and the initial midpoint correction is their mean. Apply the three signed Lagrange weights $(1-t)(1-2t),4t(1-t),t(2t-1)$ on each link both to the full three-dimensional position updates and to each sampled linear derivative test. The underlying original affine and cubic links are kept. The goal was 69 ppm, with regularizer .072 and 165 iterations per round. The last training grid had 1080 angular divisions, 12 radial offsets and sixth-link samples.

The separate 1200-angle, 13-offset, eighth-link check of the selected nonzero update gave free-target peak 89.9013253 ppm near radial coordinate .27565385 and angle .44113197. The original-target peak exceeded 132.85 ppm. The largest measured focal factor was 1.00283367, displacement .000182882 rounded up and normal change .004011 rounded up. The measured initial radius was 1.49322424 and the marked gap .89648624. These sampled geometric tests and the search score fail to improve the previous whole-family certificate.

Archive 16741365091 SHA-256 5887a58d5452c9c4549658b5a53bfe349714f5055ecbcdeea2402c3f7476205e. File quadratic-pressure.npz SHA-256 902706f31da3eb66c6380004e214ecc19041c1fa9077b9afeb3ab402cf66b447. Little-endian binary64 position array SHA-256 f9a8a0dab13da8e1b095b318c19c6e7f52f0c6572dda94ca9c1201adc7cb1d72. Validation SHA-256 7ecccffc8b7dc184e13538bb96074ce224fcaf1f6b27522b139a9bf2ae8b5eb4.

## Three physical arc constraints in every position correction

**Sampling failure.** [Run 49263495310](https://github.com/Rogerhu12/math-research-public/actions/runs/49263495310), job 151563168317, [program](../scripts/r940_physical_mirror_length_equalities_in_every_material_pressure_solve_on_all_143_control_positions.py) at 70564d229b12e93a71f93566c453573214258b5e. On 143 control times and the same signed quadratic update space, form exact first variations of the two meridian lengths and the waist length, using six radial offsets and 480 angular divisions for the edge integrals. Let $M$ be the three rows at a given node and $b$ the residual to the sampled targets $(2.286706,2.286706,1.5344035770769509)$. The last node is symmetric and retains two independent rows. Apply the equality correction in each sparse positive Hessian solve by
$$
 y\longmapsto y+H^{-1} M^T(MH^{-1}M^T)^{-1}(b-My).
$$
The other controls include bending and sampled stress rows, with 145 iterations per round, target 75 ppm and regularization .105.

The observed relative arc mismatch before the step exceeded 17.49285 ppm at time 38.5. An independent seven-offset, 720-angle check after the selected nonzero update gave maximum mismatch 1.950206 ppm rounded up, at $55+1/6$. However a 960-angle, nine-offset, sixth-link check put the free-target metric peak at 142.362350 ppm near the first mirror at radial coordinate .27972222. The original-target peak exceeded 177.3625 ppm and the largest focal factor exceeded 1.0002578. Satisfying the linear arc equations at the control times does not suffice for the full derivative tests or for exact off-node lengths.

Archive 16741180585 SHA-256 7a086c5b470c9b6c5860ba17da2b478d0a863a00650a5df16740b27e15c0dff7. File calibrated-pressure.npz SHA-256 8db098557b425f0f8dc75627e1f3add276a1f59761788b63f132239b068a9dec. Little-endian binary64 control array SHA-256 926bb871dea94e331536f15696bceaec7dde56bd880e41961a883687b9b4a256. Validation SHA-256 1214ef65cd4cba76cd08a6d1004a01710b646d31efa7712b31b533ee88be7857.

## Two material coordinates and an inverse horizontal scale at the pole

**Numerical diagnostic.** [Run 49265170846](https://github.com/Rogerhu12/math-research-public/actions/runs/49265170846), job 151568918118, [program](../scripts/r940_full_material_update_after_matching_all_physical_mirror_lengths_with_a_polar_chart_change.py) at d549fe66f532f34f5c292ce8220398ef4a202d4d. Use the true positions and the three physical scales from a Newton solve for the mirror lengths at 427 time samples on the first half. With six radial offsets and 480 angular divisions the computed area range from 23.0607674140 to 23.0612281987 gives a sampled two-pose price of 9.9905611 ppm. The minimum occurs at $53$ and the maximum at $233/6$. At a world point $x$ consider the three polynomial changes $U_h=e_h x_h x_i^2 x_j^2$ for cyclic indices $h,i,j$. Their summed relative area derivative from the tangential divergence was between .33353 and .36690 on these samples. All three changes vanish on each mirror.

For the material correction compose two tensor-product fields with a fixed polar formula. In the Cartesian chart $(1-v)(\cos\phi,\sin\phi)$ near the pole multiply the horizontal coordinates by $\exp(-z_0 f(v))$ and $\exp(-z_1 f(v))$, where $z$ are the physical log scales. Use the quintic cutoff $f$ on $[.51,.83]$, constant zero below and one above. At the polar center this cancels the added horizontal scale in the first differential. Compute the two-coordinate changes by signed quadratic time weights. Limit the change of the estimated material derivatives and backtrack at each round. The initial 240-angle scan gave 138.786694 ppm rounded up. The saved nodal coefficients had maximum absolute value .884106 micro-units rounded up.

On the independent 720-angle, six-offset, sixth-time check, use the full Jacobian of the composed material map, but approximate the physical differential at the shifted point by Taylor expansion from its unshifted second jet. With the actual quadratic Gram of those derivative estimates, the free-target peak was 114.277598 ppm rounded up. For the two tensor-product fields alone the measured maximum norm was below .697 micro-units and their derivative norm below 24.455 micro-units. This Taylor check does not evaluate the exact shifted field or establish an interval bound.

Archive 16740027601 SHA-256 e1588b7b905031cefc041fbf7d334519ffdd133ce387705e93d3d40ace04f313. File calibrated-area.npz SHA-256 bbcd71aed4eb802f8502dbd45f4c3d4c82db068e5c7a345a7d11393609d5c6e0. File polar-chart.npz SHA-256 2ab81dfb8e25b3fad39e0c642da390056c9eadaa7d5094b5429e1f75e8c6dc86. Velocity array SHA-256 6a1226fe869cd9648bc802e50b5b0d0c09f2dcf6f489aef4255d3d625779ec30. Taylor check SHA-256 ed70e5fea28f87a976d5d1d4ac9b218ccadd3f6d6eaecbdb9965932a250b666b.

## A fourth physical scalar fixing every mirror point

**Numerical diagnostic.** [Run 49266296035](https://github.com/Rogerhu12/math-research-public/actions/runs/49266296035), job 151572808031, [program](../scripts/r940_orthogonal_mirror_factors_in_the_physical_area_adjustment_after_three_axis_calibration.py) at 53f3d1559a5917708521474b7d973b7b6018573c. After the three logarithmic scale solve at each sampled time, write $x$ for the scaled world position and try $x+\lambda U(x)$, where for cyclic indices $h,i,j$,
$$
 b(s)=\frac{s^2}{s^2+d^2},\qquad U_h=x_h b(x_i)b(x_j).
$$
Also try multiplying each $U_h$ by $b(x_h)$. The unmodified form kills the tangential derivative on all the mirrors but allows a transverse derivative there. The modified form kills both. Each field commutes with the coordinate reflections and with the endpoint exchange. In exact geometry both preserve the calibrated lengths.

Test widths .18, .27, .40 and .60 at half-link samples with 480 angular divisions and five radial offsets. Minimize the largest predicted linear amplitude multiplied by $1+.19/d+.04/d^2$, excluding nonpositive area responses. The unmodified $d=.27$ form won, with relative area slopes from .9904782 to 1.0415513, normalized to the sampled initial area 23.060789312733522.

Keep that numerical target and use a different grid with 720 angular divisions, six radial offsets and quarter-link samples. For each time take two scalar Newton updates using the area of the physical map and the derivative of its cross-product norm. The maximum observed relative area residual was below $4.45\cdot10^{-16}$ with $|\lambda|<.000018941$. Using both signs of the true second fundamental form on these samples, the minimum focal radius was .2988519945 at time 31. The observed initial maximum radius was 1.493200318 rounded up and the maximum over all samples was below 1.567209. The little-endian binary64 table of times, responses, corrections and results has SHA-256 d77ef8177c2f0cdec472c8c8fb353c0170929125ae0547b35d44f68db00e7cf8.

The two grids gave unadjusted minima 23.0607172398 and 23.0607674112 and maxima 23.0611743982 and 23.0612280608. Agreement of the adjusted areas within one quadrature rule does not settle equality of the actual areas to one ppm. The true initial area should also be used as the target if the initial position must be preserved. A continuous all-time scalar solve, focal and global tube checks and an interior strain estimate are still needed.

## Shear from cumulative physical latitude and conditional angle

**Sampling diagnostic.** [Run 49270021510](https://github.com/Rogerhu12/math-research-public/actions/runs/49270021510), job 151585566456, [program](../scripts/r940_the_complete_equal_area_pullback_after_matching_mirror_arcs_and_calibrating_the_fourth_scalar.py) at 2c90a2773b1035c59999581774e2cdbb40831aee. Keep $d=.27$, replace each horizontal $b(s)$ in the preceding world field with the uniform average of $b((|s|-a)_+)$ for $.0499\le a\le .0501$, and leave the vertical factor unchanged. Integrating the rational function gives its explicit arctangent formula and two continuous derivatives. This modification is intended to protect the narrow curvature strip. Take the fourth target to be the midpoint of the extreme computed areas after the three physical scales, separately in each grid. Solve for each fourth amplitude by two Newton updates with the actual cross-product area.

On a physical octant write $f=\sqrt{\det G}$ in material coordinates $v,\phi$, with $v=0$ on the waist and $v=1$ at the pole. Let $M(v)=\int f(v,\phi)\,d\phi$, $A=\int M$, and put
$$
 r^2=\int_v^1 M(u)\,du/A,\qquad
 p=\int_0^\phi f(v,\theta)\,d\theta/M(v).
$$
The area measure is $2Ar\,dr\,dp$. Use actual first and second jets to obtain $p_v$, and compare the metrics in the covectors $dr,r\,dp$ to that of the true symmetric middle. These coordinates fix the mirror network setwise. They do not prescribe the tangential speeds on its open edges.

Interpolate the three metric components at the common middle coordinates by local radial and angular Lagrange interpolation in $r,p$. Check the determinant defect and then normalize the numerical determinant to $(2A)^2$ to compare shear. All peak values are sampled and the normalization introduces an extra interpolation uncertainty. The angular integration uses closed rules per original panel and radial integration uses the specified offsets on each radial span.

| Angular divisions, radial offsets, samples per link | Target | Largest $|\lambda|$ in micro-units | Minimum focal radius | Relative metric peak after determinant normalization in ppm | Largest absolute determinant defect in ppm |
|---|---:|---:|---:|---:|---:|
| 480, 5, 1 | 23.0609458190 | 10.9630 | .29910405 | 3277.55 | 124.246 |
| 720, 6, 2 | 23.0609961070 | 10.9686 | .29885198 | 3274.41 | 13.478 |

In both tests the measured metric peak occurred at time 27 and radial coordinate .0718 in the middle labels. The angle was 1.24355 and 1.24137 respectively. The mixed component in an orthonormal middle frame exceeded 2772 ppm in both. Comparisons with the middle in the second half follow by exchange. The maximum coordinate changes in the second test were below $4.0\cdot10^{-6}$ radially and $1.985\cdot10^{-5}$ in conditional angle after matching the radial coordinates. Small coordinate motion alone does not control shear.

The full little-endian binary64 diagnostic table digests were e265f696c681888e227e5d4c691bf527b6c662a75aa7eb11a893f02f220a098d and 3101b5acec5122e90af089608eaa852e4ab978eb6a6aac37ac2e81d1bb9b7b59. This test uses the raw area registration. It does not apply the Hamiltonian mirror or interior corrections, establish a global smoothness certificate for that registration, or provide a lower bound independent of registration.

## A common conditional angle with a strip-area correction

**Numerical diagnostic.** [Run 49271547802](https://github.com/Rogerhu12/math-research-public/actions/runs/49271547802), job 151590806505, [program](../scripts/r940_a_common_conditional_angle_and_a_smooth_axis_weight_in_the_whole_material_area_transport.py) at 1a4aae008c48c0ee998ea0489ced5e5d37061d95. Use the preceding fourth-scalar calibration and its same two grids and targets. Write $f_t$ for the octant area density divided by its total so that it integrates to one. Use a star for the symmetric middle. Set
$$
 Q_t(v,\theta)=\int_v^1 f_t(u,\theta)\,du,\quad
 B_t=Q_t(0,\cdot),\quad
 E(\theta)=\int_0^\theta(B_t-B_*) .
$$
Let $M(v)=\int f_*(v,\cdot)$, $s(v)=\int_v^1 M$, and $p(v,\theta)=\int_0^\theta f_*(v,\cdot)/M(v)$. The new radial and angular labels $w,\theta$ at input $v,\phi$ are specified by
$$
 p(v,\theta)-J_v(v,\theta)/M(v)=p(v,\phi),\qquad
 Q_t(w,\theta)=Q_*(v,\theta)+J_\theta(v,\theta).                      \tag{4}
$$
For this test take $J=h(s(v))E(\theta)$. Modes zero and one use respectively $h=s^3(10-15s+6s^2)$ and $h=s^2(3-s)/2$.

In exact arithmetic $J$ vanishes on both angular sides. It has derivative $J_\theta=B_t-B_*$ at the waist and $J_\theta=0$ at the pole. Where $f_*-J_{v\theta}>0$ in the interior, the first equation increases strictly in $\theta$, covering the full conditional angle, and the right side of the second decreases from $B_t$ to zero at fixed $\theta$. Thus (4) defines a map of the open octant, and its Jacobian satisfies
$$
 \theta_\phi=\frac{f_*(v,\phi)}{f_*(v,\theta)-J_{v\theta}(v,\theta)},\qquad
 \left.\partial_v w\right|_\theta=
   \frac{f_*(v,\theta)-J_{v\theta}(v,\theta)}{f_t(w,\theta)} .
$$
This gives exact area transport provided the positivity holds. The test does not verify that condition between the samples.

Use second-order scalar Taylor estimates of the angular and radial shifts in (4) and the corresponding derivatives. Expand the original physical differential at the shifted material point through the true second jet, applying the Jacobian and retaining the quadratic Gram. The small angular derivative of a difference is estimated numerically. These tests have no certified interpolation remainder.

| Mode | Angular divisions | Maximum metric error against the middle in ppm | Largest determinant defect in ppm | Largest mixed component in ppm |
|---:|---:|---:|---:|---:|
| 0 | 480 | 4834.65 | .1140 | 4822.99 |
| 0 | 720 | 4836.30 | .1166 | 4824.64 |
| 1 | 480 | 3885.87 | .0420 | 3878.29 |
| 1 | 720 | 3884.61 | .0540 | 3877.03 |

All four peaks occur at time 60 and angle $3\pi/16$, near radial coordinate .166. The second weight improves the first but both remain worse on shear than the preceding raw latitude registration. The binary64 diagnostic digests on the finer grid are 74ff9ecbea79174649b13aaf5b57eed61e3d0fdbadec76024dc8e7f24710a6ba and bc91ddadcc71f2ba180f8f7cdec9cc725a79e88d2c6bb16f719cca7323817de4, in mode order.

## Angular modes in the physical strip transport

**Numerical diagnostic.** [Run 49271575284](https://github.com/Rogerhu12/math-research-public/actions/runs/49271575284), job 151590902444, [program](../scripts/r940_regularizing_the_real_material_area_transport_by_angular_modes_and_radial_strip_potentials.py) at a0a69aed75f72644562a77edbd09e14351500786. Start from the second weight in (4). Expand the radial primitive difference
$$
                   D=Q_t-Q_*-h(s)(B_t-B_*)
$$
in discrete angular cosines, retaining modes with frequencies $w=2,4,\ldots,360$. Add $y(v)\sin(w\theta)$ to $J$ for each frequency. For the coefficient $a(v)$ of $\cos(w\theta)$ in $D$, obtain nodal values of $y$ from the tridiagonal approximation of
$$
       -\sigma^2(1-v)^2 y''+w^2 y=w a,\qquad y(0)=y(1)=0 .
$$
Estimate first derivatives by nonuniform differences and assign second derivatives from this equation on the interior and zero at the waist. Use a quintic cutoff from .90 to .985 and its differentiated products, with zero jets at the pole. The resulting values, first derivatives and second derivatives specify a piecewise quintic correction in $v$. Use the same two-jet Taylor test as for (4).

| $\sigma$ | Peak against the middle at 480 divisions, ppm | Peak at 720 divisions, ppm | Mixed peak at 720 divisions, ppm |
|---:|---:|---:|---:|
| .26 | 1810.69 | 1806.46 | 1804.66 |
| .46 | 1815.81 | 1811.10 | 1809.45 |
| .72 | 1821.89 | 1816.86 | 1815.22 |
| 1.10 | 1832.62 | 1827.41 | 1825.74 |

All maxima again occur at time 60 and angle $3\pi/16$. The sampled relative determinant defect stays below .027 ppm on both grids in all four trials, while the metric errors remain large. The finer-grid diagnostic table at $\sigma=.26$ has SHA-256 0740b969989f5681c6d635aaab9f2b1c60756b230d6b0bf70d8478e000b5451e. The finite cosine cutoff leaves the full angular derivative of the omitted remainder in $D$.

## Retaining the actual high-frequency remainder

**Numerical diagnostic.** [Run 49272427168](https://github.com/Rogerhu12/math-research-public/actions/runs/49272427168), job 151593856428, [program](../scripts/r940_preserving_the_full_angular_remainder_in_the_physical_strip_transport_after_both_area_calibrations.py) at 756b37528dd00f1a288277f6a545bdd253e84ff6. Continue the scalar strip potential from (4). Given the mean and the first $n$ nonconstant cosine coefficients of the radial primitive difference $D$, denote their synthesis by $D_{\le n}$. In addition to the smoothed low modes include in $J$ the term
$$
            \chi(v)\int_0^\theta(D-D_{\le n})(v,z)\,dz
$$
with the same polar cutoff $\chi$. For the transverse derivative use the actual angular derivative of the high remainder. For its two material radial derivatives integrate the corresponding radial differences from the physical first and second jets. In the sampled version these are quadrature and transform estimates. The mean is taken with the panel integration rule.

| $\sigma$ | $n$ | 480 angular divisions, full link nodes | 720 angular divisions, half-link nodes |
|---:|---:|---:|---:|
| .26 | 96 | 391.54 | 393.25 |
| .46 | 180 | 364.09 | 384.34 |
| .65 | 280 | 344.15 | 369.02 |
| .35 | 350 | 377.66 | 390.43 |

The columns are maxima in ppm of the Taylor metric error relative to the symmetric middle. In particular, holding $(\sigma,n)=(.46,180)$ exactly as in the preceding modal test, retaining the high part lowers the independent half-link peak from 1811.10 to 384.34 ppm. All four finer-grid peaks occur at time 45.5 and angle .11126474 near radial coordinate .0135. The fine-grid determinant defect is below .026 ppm in all four settings. At $(.65,280)$ its maximum is below .024 ppm and the mixed component peak is 352.245 ppm rounded up. The diagnostic array hash for that finer-grid trial is 31eafb0fabf6471c0f62d67549b6f34a68a49ec0c422b55fbc5ba5b58d6fa68d. These tests still make no exact edge assignment for the material locations inside the physical mirrors.