# Physical disk positions between the new oval and a regular anisotropic extremum

**Numerical evidence.** The [three-coordinate computation](https://github.com/Rogerhu12/math-research-public/blob/cd19b8f2d2b0172684944032aa9f9ae56c777b75/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/cd19b8f2d2b0172684944032aa9f9ae56c777b75/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48760892672 uses the [five-frequency arclength oval](../results/R940-a-five-mode-intrinsic-curvature-oval-for-the-two-mirror-reconstruction-has-both-large-material-signs.md) and exactly the two endpoint expansions of the [radial metric test](../results/R940-a-convex-two-coordinate-test-for-the-whole-radial-metric-with-both-exact-length-and-area.md). Both the full position and its two transverse derivatives at the two ends are prescribed by Hermite polynomials. The free Cartesian corrections have clamped quintic meridian splines with three orders removed at each end. The horizontal corrections use odd cosine and sine, and height uses even cosine. At each control time the actual pole height and Hessian ratio are free. The shared comparison metric uses $s=Lv$, $ds^2+J(s)^2d\psi^2$. The differing material clock is included by $\phi=\psi+\pi t/2$. All physical derivatives are taken on these very positions.

For scale $w=C(1-v)$ we differentiate $V=F_s$, $W=F_\phi/w$ and use $N=(W\times V)/|W\times V|$. One must use the metric of $V,W$ to extract the principal curvatures. The actual horizontal normal curvature is the quotient of second and first forms on coefficients $(-W_z,V_z)$. The check uses both signs of $R K$ against this curvature and the eigenvalue test for the complete relative Gram. The geometric and metric derivatives in this parametrization are local in the Cartesian two-jet, with the exact dependence of the polar data on the Hessian ratio included.

Initially the endpoint relative errors were .591252 and .590690, with principal curvature ratios .929011 and .930150. The first solve used 1547 controls and 5832 sites. Relative derivative discrepancy was below $2.14\,10^{-8}$ at step $10^{-7}$. After 39 and then 56 accepted steps the separate physical checks gave the following values. The latitude nodes use seven additional offsets per knot interval, two near-end sites, both angular axes and 111 shifted angles inside the quadrant.

| stage | clocks | peak Gram error | initial radius | maximum principal ratio | min horizontal curvature |
|---|---:|---:|---:|---:|---:|
| 0 | 7 | .07838223 | 1.50621346 | 1.08991859 | −.29557272 |
| 1 | 17 | .05166487 | 1.49799653 | 1.01790864 | .01923522 |

At stage 1 the peak is on the long mirror at $v=.380383$. The minimum of $z_s/(1-v)$ is .125073 and the maximal sampled $R|K|/c$ is 2.588994, so the sufficient section nesting criterion fails. The initial radius bound also misses the intended value. The next calculation allows the common radial speed to vary, preserves the physical controls in a larger angular space, and measures the independently optimized latitude window on the actual positions. Even a successful pointwise window would require a single smooth profile and verification at fixed metric.

Archive 16510009207 SHA-256 9f8ac0a5a72727a705e0d208d31e58103da20c077df9e7518ed72c73e76ee7a6, `direct-0.npz` and `direct-1.npz` SHA-256 d8bef6e4701626111bea618b69d54d33375399e01f4c96af965fc434318803c1 and f170ebbea478264a1b105ab4e27cd7db3e13a34e2293d151a696d272866af802.

## Physical motion with both common speeds free

The [second position solve](https://github.com/Rogerhu12/math-research-public/blob/df6c849c47da32354e11b7c5e6958b5bbee33325/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/df6c849c47da32354e11b7c5e6958b5bbee33325/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48765072611 retained the preceding physical controls exactly in 11 rather than 9 nonconstant angular levels. The additional meridian speed starts at 1 with corrections vanishing to third order at either end. All clocks share both this function and the angular radius. The working derivatives have relative discrepancy $1.16\,10^{-8}$ at step $10^{-8}$ or less. We used the [convex log-ratio minimum](../results/R940-a-convex-two-coordinate-test-for-the-whole-radial-metric-with-both-exact-length-and-area.md#computing-the-sharp-unconstrained-window-by-a-single-convex-minimization) over the actual sampled 2 by 2 matrices without either integral constraint. The audit label $s$ on this output denotes the *normalized* coordinate $v$.

| physical stage | clocks | maximum relative error | best sampled radial tolerance | single-matrix floor | initial radius | principal ratio |
|---|---:|---:|---:|---:|---:|---:|
| prolonged input | 9 | — | .03943155 | .03624977 | — | — |
| after 35 steps | 9 | .05058254 | .03489664 | .03457610 | 1.51124579 | 1.00816887 |
| after 87 steps | 17 | .04427094 | .04084843 | .03079543 | 1.51607584 | 1.02631002 |

The final peak for the optimized common latitude is at $v=.069749$ with active witnesses at $(t,\phi)=(0,0)$ and $(0,.3285794587)$, and scales 1.14868115 and 1.06480598 in the auxiliary frame. The single-matrix defect already reaches .03079543 at $(v,t,\phi)=(.254166,0,.3285794587)$. The scalar bisection brackets are below $4.56\,10^{-15}$ before roundoff is accounted for. Thus even on one time slice the present radial coordinates have a substantial discrepancy. There is no universal conclusion about other charts or physical supports.

Stage zero reached a negative horizontal curvature. Stage one returned a minimum of .011661 but a nesting ratio of 1.782411. The primary curvature and radius also miss the intended limits. The smaller measured error on the fixed reported profiles did not lead to a smaller optimized radial tolerance between the two physical stages. The clock lists differ, but the last stage's active pair already lies in the initial clock.

Archive 16513599906 SHA-256 d8e5c2a3f7cb32d7d754b769c4ab82e8258eb258282b7763d1894b7013d47f3f, `direct-0.npz` and `direct-1.npz` SHA-256 216ca36a1212b082741e539c727638784af6967f534f33ca4a36a46c25cc6ca2 and e6dad061fd2183c51d583f1d2414eebf8a5e897e0d7a84e2c0afb265914ed338.

## Rejected first eight-mode variation

Run 48771202561 is excluded. Its added normal-acceleration Hermite term at the waist used the sign of a reversed radial derivative on the odd derivative of a polynomial already expressed in the forward variable. A coefficient derivative of the same incorrect expression cannot detect this. The corrected calculation restarts from the preceding valid five-mode field. It checks derivatives with respect to each physical parameter through second order before the eight-coefficient optimization.

## Eight active arclength curvature coefficients

**Numerical evidence.** The [corrected variation](https://github.com/Rogerhu12/math-research-public/blob/f615c832772fe121974785b3adb59357690210d4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f615c832772fe121974785b3adb59357690210d4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48774612224 restores the accepted second direct field with free radial speed. The perturbations of the angular position and of the acceleration $-K_0\rho N$ are prolonged with the waist value and second-derivative Hermite polynomials. The changes enter all first and second derivatives. The first angular coefficient still has its prescribed time increment $.004t$. The fit prices $p(0)-q(1)$, the turn rate, initial enclosing radius and actual physical curvatures.

At displaced values of all eight coefficients, centered differences of the position and first jets with respect to both surface parameters at step $4\cdot10^{-7}$ give maximum discrepancies $2.48\cdot10^{-9}$ radially and $9.62\cdot10^{-10}$ angularly. The relative difference of the cost directional derivative was below $7.9\cdot10^{-8}$ at step $10^{-8}$.

| steps | check times | relative peak | best independent latitude tolerance | focal | nesting | initial radius | endpoint half-width difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| 39 | 9 | .05063184 | .03679913 | .993206 | 1.341841 | 1.490570 | .89900595 |
| 85 | 17 | .04575631 | .03738267 | .989265 | 1.195100 | 1.489170 | .89885313 |

The final physical angular coefficients before the prescribed drift are approximately
$$
 (1.25056431,\ .84922974,\ .43686414,\ .06663034,\ -.05007919,\ -.05518759,\ -.03735187,\ -.02018593).
$$
The sampled waist turn minimum is .236489 and maximum waist focal ratio .980381. The previous five-mode interval proof does not apply to this changed physical boundary. The enclosing radius in the table would have enough slack for both the material test and the imposed tube radius .2982 if it holds globally. The spectral peak is now at $(t,v,\phi)=(0,.331482,.04555309)$, the focus at $(0,.227059,.31442814)$ and the nesting obstruction to the sufficient test at $(0,.915292,.66821110)$. The best independent latitude window peaks at $v=.054727$ with both witnesses at time zero. The single off-diagonal estimate alone is .02866296. The improved sampled local curvature does not prove the global tube or a common metric.

Archive 16521145242 SHA-256 ab216bbd035677aa52a918b17a540bee53233b5d911c6260aa267fb5cd168725. `direct-0.npz` and `direct-1.npz` SHA-256 c3c607bdb79c193b53a11bbd7f0f8c980926a87115cd66e247d4ca48a17929f7 and bb8e3d3e2bb0192f3ed9bb24cbf4b86ead1ee9eacded64a0eeb2716b0ca20ca2.

## Physical return under the cylindrical tube criterion

In the [cylindrical computation](https://github.com/Rogerhu12/math-research-public/blob/2d6803d2efea7fb09f9d0285caac0a6458355c02/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2d6803d2efea7fb09f9d0285caac0a6458355c02/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48788263235 the [new support test](../results/R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) replaces the two horizontal nesting prices. The physical radial spline gains knots .054727, .254166 and .331482, and the angular order increases from 11 to 13. The old position basis and its first two derivatives are recovered by knot insertion to relative discrepancies below $2.24\cdot10^{-16}$. At the displaced physical waist coefficients, centered position and first-jet differences at step $4\cdot10^{-7}$ have errors below $2.43\cdot10^{-9}$ and $8.23\cdot10^{-10}$ in the two coordinates. The new full cost derivative agrees to relative error $1.71\cdot10^{-11}$ at step $10^{-8}$.

Here $m=(X_h\cdot N_h-R|N_h|^2)/(1-v)^2$ and $R=.2982$. The stored field called cylindrical is the maximum of $-m$. The initial row retests the previous field on the enlarged sampling grid.

| physical updates | clocks | peak relative spectrum | peak focal | min $m$ | minimum pole height |
|---|---:|---:|---:|---:|---:|
| input | 17 | .04578770 | .989265 | .235847 | 1.484443 |
| 32 | 17 | .04456957 | 1.001344 | .235463 | 1.483445 |
| 75 | 25 | .04714798 | .998524 | .236289 | 1.483656 |

At output the minimum sampled scaled height derivative in the script is .116623, the least horizontal normal curvature is about −3.07336 and the former nesting ratio exceeds 1900. The new test still has substantial sampled support margin. The focal margin, however, is narrow, with the maximum at $(0,.007296,.41348737)$. This and the entire continuum of intermediate times remain to be checked.

The returned half-width difference is .898852898 and the initial radius 1.48898852. The joint radial window needs approximately .03702909 at $v=.151402$, with both witnesses at time zero. The off-diagonal error alone is .03399463. The results favor releasing both the radial comparison restriction and the second planar mirror of the interiors. They do not establish a full tube or a common metric.

Archive 16524868976 SHA-256 89fa916bf21b9dd7711bce29b0a3c813d72b74475e85e58bf05b722133973048. `direct-0.npz` and `direct-1.npz` SHA-256 810e5e0065ac872bdff6dd0e68e3c7d2fcec9e29aea16e55ac9705b94f8c6354 and 896600f02443445e3dfe0d88c507cfd1485552557b7cc7c6eb651102c2aeb8ab.

## A common tensor and all Cartesian parities on the physical oval

[Released fields](https://github.com/Rogerhu12/math-research-public/blob/69c113aaeeebb5e6eebf9edaa7d44eda85801120/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/69c113aaeeebb5e6eebf9edaa7d44eda85801120/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48795245898 continue the actual cylinder-test return. I transferred all three old Cartesian coefficient blocks, inserted a vanishing pole rotation and five frequencies of the missing parity in each component, and set the three new tensor blocks to zero. Physical angle is the material angle plus $\pi t/2$. Every added metric block uses the **material** angle and the same time-independent radial basis. These include the off-diagonal entry. The two polar eigenvalues are $\sqrt{K_p}\exp(\pm\eta)$ with movable eigendirections. The directional objective check gave relative discrepancy below $4.1\cdot10^{-8}$ at step $10^{-8}$.

| steps | checked times | peak absolute relative spectral error | peak scaled principal curvature | minimum cylinder test | initial maximum radius | waist gap |
|---:|---:|---:|---:|---:|---:|---:|
|0|17|.04712223|.99888427| | | |
|20|17|.04506519|1.02446214|.23647000|1.48951079|.89904648|
|53|25|.03268623|1.02126505|.23698630|1.48940514|.89887367|

The last spectral peak is at $t=7/24$, $v=.199857$ and physical angle 3.356076. The focal peak is at $t=3/8$, $v=.007296$ and physical angle 3.599983, in the first waist interval. The gap exceeds .3 times twice the observed initial radius. There is no whole-tube certificate for this return. In particular the positive cylinder test does not compensate for a focal failure. 

Archive 16542143545 SHA-256 287d27f60de5d8dda0fe26a2b70575fabfbb3561291f6748a590f30447cf288d. Input after transfer SHA-256 121740a9adbbd7ba9de0db364ae1e6c2d9f649489b36f54f146108b686ac64d4. Stages 0 and 1 SHA-256 bd7a3d49684c683a7549179a3dd74a0258f7dbd898cb693ee415264f02bea72a and d546590128e0fd594bfba50915ee5702288e295f36c99a0ec29f2bc65c5e9a2d respectively.

## Seven released arclength harmonics and interstitial time samples

[The physical continuation](https://github.com/Rogerhu12/math-research-public/blob/883d255bba48ecf2509973c03fd238a45441b4e4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/883d255bba48ecf2509973c03fd238a45441b4e4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48825919281 add two real time parameters to each of the last seven waist harmonics. For $j=2,\ldots,8$ the cosine coefficient of frequency $2j$ in the tangent turning rate is changed by $t b_j+4t(1-t)c_j$. The first harmonic retains slope .004. The perimeter is unchanged. For a simple strictly convex waist, the magnitude of this first Fourier coefficient as a function of arclength is invariant under planar rigid motions and a change of arclength origin. Thus while the first coefficient remains positive it marks distinct waist images. Extending this to the unmarked surface uses the saddle and symmetry assumptions of the [waist recovery result](../results/R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md).

The end of the earlier 53 steps was transferred with both added time blocks zero. The random directional discrepancy is below $2.48\cdot10^{-9}$ at step $10^{-8}$. The first waist panel and previously missed times were put into the working grids. Costs and physical fields were recomputed with compact radial blocks of the normal matrix.

| additional steps | test clocks | relative peak | scaled focal peak at .2982 | minimum cylinder margin | maximum initial radius | end gap |
|---:|---:|---:|---:|---:|---:|---:|
|16|33|.04053932|1.002027|.01384938|1.49010086|.89888558|
|42|37|.03622752|.989503|.02864154|1.49216412|.89865841|

The last spectral peak moved to time zero and $v=.078731$, angle .00494970. The largest scaled absolute curvature is now at time zero, $v=.012081$ and angle 2.85272434. The least sampled scaled vertical velocity is .1093378. The spatial and time grids do not certify a tube. In particular the tested radius .2982 is smaller than one fifth of the sampled initial maximum radius. The latter must be accounted for in the next test. The first-interval focal issue improves while the full spectrum worsens against this simultaneous metric.

Archive 16547128572 SHA-256 072be05f63a39ed38aa21d45a8c15f1f1152feded748fbf0f28efe446a172512. Stage 0 field SHA-256 bbc5e0b562d971c4d066674e2ec8cd041ec30e61caa01fa0134fbffa8a060ed5, cumulative diagnostic JSON SHA-256 91fc5e0cda3ba8a8cecd5db11d2e80bf438fb9cf9ee617cad60ed5d8d1c882f4. Stage 1 field SHA-256 9640b8c9d92bb83bc543c88bccf3576820aeb4ecd0a00b6f430ec1a1bc029b69, cumulative diagnostic JSON SHA-256 e9e95e5bb3fdbc2b65ee621a8d00ff841aa7efee1fb307f0bd8a968bbcb96863.

## Free material tensor on the actual seven-harmonic motion

Use [the four-contact theorem](../results/R940-four-times-and-two-balanced-frames-eliminate-the-full-static-material-tensor-on-a-moving-surface.md) with $Z=(1-e^2)g$. In run 48832926895 the sharp four-clock example returned price .1 but transfer to the physical grids failed because the radial panel function was missing. [The corrected panel program](https://github.com/Rogerhu12/math-research-public/blob/0f680219078ff3e03ddf66cf78d4aec1b321fdb8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0f680219078ff3e03ddf66cf78d4aec1b321fdb8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48833122161 kept the same physical data from the previous 42-step run. No field, time control, mark or material chart was changed.

For $A,B$ at any two times, their exact directional price is the largest absolute generalized eigenvalue of $(A-B,A+B)$. First maximize that lower bound over all pairs and all sites. At each site use two candidate positive rays $V$, the arithmetic mean of all forms and the sum from the worst pair there. Write $p,q$ for the smallest and largest eigenvalues of $V$ relative to all forms. Then $Z=2V/(p+q)$ gives upper price $(q-p)/(q+p)$. The pointwise smaller upper price bounds the unconstrained static tensor test. Wherever still needed, I solved a linear program in the three entries of $Z$ and the price with both sides imposed at eight directions, then added the worst high and low generalized eigendirections and repeated. The original four-clock test has all four active multipliers positive. Results below are floating point, with no directed interval claim.

| clocks | material points | endpoints alone | all pairs | upper by candidate rays | worst $v,\phi$ | pair of clocks |
|---:|---:|---:|---:|---:|---|---|
|37|21,009|.0217544320|.0329575792|.0329575792|.078731, 0|0 and 7/36|
|53|40,683|.0218315211|.0330686477|.0330686477|.082601, 0|0 and 5/26|

At the worst site of the second grid, the direction with components $(-.99719205,.07488667)$ in the normalized frame has both active signs at just those two times. The two LP multipliers were .51653432 and .48346568. Direct recomputation from the local optimizer gave .033068647723162. Even the non-LP upper and the all-pairs lower agree there to rounding. The freedom to choose the entire tensor therefore removes little of the earlier .03622752 peak. A solver for the endpoint pair alone would miss the obstruction at an interior time. A pointwise optimum on a finite grid supplies no spatial or temporal enclosure.

Archive 16550001518 SHA-256 7a6571e98065ad46e073d5f4d295ae5b4f2caef8d4eb2d394fde5b2d2f32904d. First grid and cumulative JSON SHA-256 4e52a9b8f379b70cc30c3afa752bc5a2bf4bf6bf6fdd568b754877427ff4465c and 89477aa3bcb3ac83f89dbe466133d59d8d076cf70de5b5b1240b559d9fe27edb respectively.

## Joint physical solution for the two ends without any comparison truncation

[The paired physical solve](https://github.com/Rogerhu12/math-research-public/blob/ca195a52508cb4a680c0623da1c1e03ef9a2a41a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ca195a52508cb4a680c0623da1c1e03ef9a2a41a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48831937294 starts with the 42-step fields, keeping the full end shapes and dropping the intermediate-only coefficients. The actual scaled coordinate frame is radial speed normalized by $L$ and angular speed by $C(1-v)$ on both sides. At each material position let $A,B$ be the first fundamental forms of the two physical ends. Use $g=(A+B)/2$. By the [two-time identity](../results/R940-four-times-and-two-balanced-frames-eliminate-the-full-static-material-tensor-on-a-moving-surface.md) the largest absolute generalized eigenvalue of $(A-B,A+B)$ is the pointwise best possible relative price. In this solve both $A$ and $B$ change. The Cholesky normalization, including the denominator, is differentiated through the two physical fields. No Fourier or radial truncation of a separate comparison tensor is needed. The shared polar determinant $K_p$ is free, with principal values $\exp\eta,K_p\exp(-\eta)$ and separately turning directions at each end. The two end waist fields keep the prescribed first harmonic and allow the remaining seven to vary. The physical tube radius in the tests was raised to .299.

Each normal equation has 2,302 variables. Random directional checks gave discrepancies below $8.02\cdot10^{-8}$ and $1.40\cdot10^{-8}$ respectively at the smallest test step. Independent meshes used 163 and 283 uniform angular samples per half-turn with separate offsets, the two axes and respectively eight and thirteen points per radial panel in addition to special radii.

| new steps | ordinary test peak | refined peak | refined RMS | $K_p$ | end gap |
|---:|---:|---:|---:|---:|---:|
|0|.02175443 on the preceding grid| | |1.490476|.89865841|
|34|.0003773851|.0003890136|.0000757471|1.2359005|.90535181|
|98|.0001139024|.0001170355|.0000224653|.9556925|.90670570|

After 98 steps the refined maximum is at $v=.13491953846$, $\phi=.04631351431$. There the half-trace and half-gap are .00005479144 and .00006224402. The worst negative side has magnitude .00010091201. The refined physical grid gives maximum scaled absolute curvature .91528273, minimum cylindrical margin .22352357, minimum scaled vertical derivative .39114903, minimum normalized area .95113056 and maximum initial radius 1.48575060. The two protected half-chords are 1.42922481 and .52251910. These are floating point samples, not a complete reach check.

This gives two changed real ends, with neither the intervening motion nor fixed-data convergence established. The change of $K_p$ precludes counting this optimization as refinement of a fixed solution. The plateau in the last steps requires changes to the spatial space and the small residual costs of the inequality penalties.

Archive 16550765289 SHA-256 b353fe7d21aed09ab6571e821f97233611a05c7d25b39fa485ea7768b7dc535d. Stage 0 and 1 NPZ SHA-256 3b1fbcd6a3e8057294ad09376a44ee2cd655b9ed70c4b3fcfd1f5cb4d7fe1f08 and c30e907b5c63c16cc2d5fe877a22bb253c3b41c03dcea3772c02194f05e876f4 respectively.

## Refined parity and four inserted knots on the paired equations

[The second physical pair calculation](https://github.com/Rogerhu12/math-research-public/blob/9cbf4a22b3c27c9c20f6d08506747f0920bbac42/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9cbf4a22b3c27c9c20f6d08506747f0920bbac42/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48835114147 inserted knots .063, .13492, .206, .505 in every old Cartesian radial field. Quintic knot insertion is made with all six vanishing endpoint coefficients in place. Only afterwards are these coefficients removed and both parities zero-padded to 21 and 9 modes per coordinate respectively. This continues the same two 98-step physical maps at input. It does not hold the subsequent common metric fixed.

The new spaces have 4,342 variables. Small-step directional tests gave relative discrepancies below $9.71\cdot10^{-10}$ and $5.05\cdot10^{-9}$. I reduced the smoothing of inactive geometric constraints because the old nonzero residual could dominate the metric objective at this scale.

| additional steps | test peak, ppm | refined peak, ppm | refined RMS, ppm | maximum scaled curvature | end gap |
|---:|---:|---:|---:|---:|---:|
|38|9.76733|9.85803|1.76138|.955547|.90204913|
|100|6.78084|6.58099|1.14509|.963286|.90189488|

For the final fields, $K_p=.92624878$, maximum sampled initial radius 1.48721994, minimum cylindrical support .22630283 and minimum scaled vertical derivative .44626866 on the second verification grid. The first test peak is at $v=.14349712$, angle 3.09294615 and the second at $v=.14216831$, angle 3.08799686. Their order is another reason to check the entire domain. All simultaneous statements still concern just the two ends.

Archive 16554000457 SHA-256 ef8d6e1cbb6f8d371f8b03587f112f7229304c1b840d94e747c4de518089376f. pair-0.npz SHA-256 0d25cdf63ab7725b6986ffb369d5188de8b90f0c3f1604c2f9acb17ae1590967, pair-1.npz SHA-256 bb83622c6c4da25f8b43f4084983b01cb5c1fa36fb1ded679b4c5f9674c45dd7.

## Actual middle surface initialized from the two 98-step ends

[The three-surface solve](https://github.com/Rogerhu12/math-research-public/blob/f09ae5ac2361ce0446c42a7535c52c63989e9f63/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f09ae5ac2361ce0446c42a7535c52c63989e9f63/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48835446691 kept the two ends at initialization, interpolated a third field at half-time in the physical longitude frame, then varied all three maps. The 14 time-dependent waist amplitudes, shared Gaussian pole determinant and three actual time controls enter three paired metric objectives, on edges $(0,1/2),(1/2,1),(0,1)$. The simultaneous best full price is evaluated separately by the four-contact program, including the clocks not in the cost. The objective directional tests gave minimum relative discrepancies below $8.72\cdot10^{-10}$ and $3.27\cdot10^{-11}$.

| new steps | checked times | left price | right price | end price | unrestricted common price on the grid | maximum scaled curvature |
|---:|---:|---:|---:|---:|---:|---:|
|0|3|.27400243|.27399781|.00011392|.27400243|.915278|
|36|3|.00782550|.00775300|.00718591|.00782550|1.011011|
|100|3|.00594259|.00597824|.00503344|.00597824|.995614|
|100|25|.00592950|.00597496|.00503641|.33877195|1.138982|

The last row uses a different spatial grid. Its worst pair is $t=1/3,5/8$ at $v=.101736$, $\phi=.30408213$. The full arithmetic-mean price reaches .38519103. Minimum cylinder margin .0372061 and initial radius 1.4887762 do not remove the focal failure. The last gap is .89886994 and $K_p=1.21128739$. A low-order interpolation of the coefficient arrays in the rotating physical chart does not transport their material angular modes. This experiment is a failed continuous extension, despite improvement at exactly the three times used by the solve.

Archive 16552596238 SHA-256 55253ce17df34d5801b4921f9c9c6e67c3726eda816f1280792fbf0918c70ce4. star-0.npz SHA-256 87e8ffc51ab7dac1bc18ac3eea98df195805afec3e60684b175dbf5c7d7cecab, star-1.npz SHA-256 cb4cb4ba32234fdfe5f1d021db31927a38550bf4b0c86c55afc86ee1a07d5a40.

## Five physical time controls and comparisons against the actual initial form

[The five-control calculation](https://github.com/Rogerhu12/math-research-public/blob/06fc8075af999bf3413b87d6e398b2ccb9d6bbcf/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/06fc8075af999bf3413b87d6e398b2ccb9d6bbcf/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48833755257 uses the actual full 42-step family with 14 waist coefficients varying in time. It inserts two additional physical time controls, frees the common pole determinant and uses the end-pair spectral formula on edges from the actual initial surface to all the other training clocks. The clock $5/26$ detected above enters both solve grids. The 5,738 variables include the initial map. Directional discrepancies in the two tests were below $1.83\cdot10^{-6}$ and $1.11\cdot10^{-7}$ at their best step sizes.

| additional steps | verification clocks | endpoint price | unrestricted sampled price | mean Gram error | scaled curvature | minimum cylinder margin |
|---:|---:|---:|---:|---:|---:|---:|
|16|37|.01785535|.03898369|.05019628|1.053952|−.183788|
|39|37|.01495006|.03389995|.04420177|1.160746|.040804|
|39|53|.01498971|.03416485|.04429146|1.158051|.038154|

On the last check the worst pair now involves $11/52$ and 1 at $v=.200661$, material angle 3.01761141. The largest focal ratio occurs at $t=45/52$, $v=.004$, physical angle 3.94517151. The initial radius reaches 1.48837881. The gap is .89928497 and $K_p=1.27498411$. The initial-to-terminal comparison improved but the full price exceeds that of the 42-step input. Updating the physical coefficients in a rotating frame at five spline controls has not resolved their variation in material coordinates.

Archive 16554391663 SHA-256 bd0c25c31b8a14a1d7aeb90a28033a3478ce25b18057c1b2cb53b09d0fd6b21e. star-0.npz SHA-256 365a73995070d420e2fdaccb4381d6afa9c1ea95f3c7703d13e3a15cdebf3e39, star-1.npz SHA-256 ecad0d4dcdabd024a54e1860ee3631d25b9e46885a55975cd25b2e5405edf976.

## Three real disks with a free waist and with signed material curvature

**Numerical evidence.** In both tests the unknowns are actual three-dimensional embeddings of the upper disk with the common first-order and polar data of the preceding experiment. Both tests retain a strict excess over $.8967$ in the horizontal signed chord. Both use three training times and two independent audits of the final parameters. They separate accuracy at fixed times from the error of the interpolated maps.

1. [Moving-longitude calculation](https://github.com/Rogerhu12/math-research-public/blob/bba69e786e0171b1dcafd2cceb3c5d29a89e8823/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bba69e786e0171b1dcafd2cceb3c5d29a89e8823/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48842724902. From the preceding three disks, release the missing eight sine modes in the turning rate and the first cosine coefficient at the middle, and allow a common material-angle log multiplier in the saddle curvature through frequency ten. The primitive of the tangent is recentered using the antipodal identity at every angle. In 29 then 51 steps the measured three-time minimax price changes from $.005978237$ to $.00442733$ to $.00246914$. The polar determinant ends at $1.46098989$, the signed chord is $.89896956$. At the three times the sampled focal product reaches $.998884$. On 25 times the price instead reaches $.601629$ at the pair $2/3,5/6$ near $(v,\phi)=(.613024,1.179608)$ and the focal product reaches $3.59863$ at $t=1/4$. Archive 16557019559 SHA-256 fba0a82ae0804cb33abb3d910cca776a5521bc6585cca7986ae6b12cfc0121d8. star-0.npz SHA-256 0b9b1365bfbc13e69fe8a288debd350df2ab996e7cf902b87c998a8117fe42da, star-1.npz SHA-256 3fecfa1b08ced60b2d6987ada0a2311e2e29ab1406b6994534ea7f7ba5708908.

2. [Fixed-longitude calculation](https://github.com/Rogerhu12/math-research-public/blob/538775368ec1496eb61d0f94b6f261a7c833dcac/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/538775368ec1496eb61d0f94b6f261a7c833dcac/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48844524692. Start again at the first pair of physical disks. Rotate the terminal disk in space by $-\pi/2$ after writing it in material angle. Its turning harmonics acquire the factors $(-1)^j$. Use fixed material angle, with an independent midpoint in each of the eight turning harmonics. This allows the first coefficient to cross zero. Use the original constant saddle curvature. After 48 then 56 steps the measured three-time price drops from $.399308$ to $.00518919$ to $.00074688$. The polar determinant ends at $.80102083$, the signed chord is $.89924702$ and the three-time sampled focal maximum is $.980466$. The last three-time peak is now in the first few radial spans at $(.029472,.181497)$ between $1/2$ and $1$. On 25 clocks the sampled joint price rises to $.404868$ between $5/24$ and $19/24$ near $(.202939,3.136666)$ and the focal product reaches $2.14475$. Archive 16557213674 SHA-256 113fa77f016ee92adff9f195ad414490d8f7dea97d6f39a329c65f5b71c749d1. star-0.npz SHA-256 64d901a10449c9a36cfdbd8332d280ce50cf731c98a21b0d590d56341f63dc21, star-1.npz SHA-256 7c558177aa170c89f9586127d35f56ba31f6afbbb0159229fc6050e94accec1d.

The three-time audit uses 145 shifted angular sites per half-turn plus the two axes and eight radial offsets per span plus near-pole and near-waist points. The 25-time audit uses 183 shifted angular sites plus the axes and an independent radial grid. The displayed prices come from the joint pointwise comparison with directional cuts. Neither calculation passes the continuous test. Interpolation of the terms containing the reciprocal waist curvature is particularly sensitive when the minimum turn moves across material labels. The next calculation fixes the quarter symmetry exactly and optimizes the interior clocks themselves.

## A single fourfold center and the actual quarter-reflected end

**Numerical evidence.** Apply the [signed reflection](../results/R940-an-involutive-half-path-with-one-center-metric-has-a-strict-interior-witness-for-both-required-motions.md) to the first pair of optimized arclength ends. Project onto the two vertical mirrors at the first end and both mirrors plus quarter-turn symmetry at the center. Use a positive unknown common polar determinant. This leaves 1,276 independent variables. Reproduce with [the physical center solve](https://github.com/Rogerhu12/math-research-public/blob/55e6ceb0a52405f03e7131eb559266e0bfb0bbec/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/55e6ceb0a52405f03e7131eb559266e0bfb0bbec/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48849613505. Archive 16559221996 SHA-256 b47aaf13aa4fc564428bcfc8822b64c4af278150783856723990e87e668e957e. quarter-0.npz SHA-256 69b8f716840963ec0538c855da83c4d1eafb041c143dfcd459105077611e84af, quarter-1.npz SHA-256 6d72e49a84e88d01ba8098f3e9d001d06e2e456cda8f092d5913036893f274c8.

The two solves take 58 and 102 accepted steps at 6,272 and 9,576 training points. The independent three-clock pointwise minimax price drops from $.473712$ to $.0199562$ to $.00524727$. The **single metric induced at the center** gives $.00769722$ on this last audit, with the worst point at $t=0$, $v=.130882$, $\phi=1.24957$. Its sampled maximum focal product is $.973798$. The positive first harmonic at the starting end is $1.26360865$, the pole determinant $1.16866842$ and the marked radius difference $.8988189752$. The resulting three-node interpolant is a quadratic in signed time in its free coefficients, before evaluating the nonlinear boundary terms.

The 25-clock audit of exactly that interpolant gives $.905509$ against the center, $.327859$ with a pointwise optimized comparison, and a focal product $1.249846$. The worst pair is $1/3,5/6$. The waist remains positively turning on the time audit. The three sampled disks do not qualify. In particular, the high error extends to $v=.559926$, far beyond the immediate vicinity of the prescribed saddle curvature. We now include the interior disks in the equations and separately move the nonlinear polar and saddle accelerations to the first three radial spans from each boundary.

## Actual repaired tensor, all latitudes and intrinsic area of the tube path

**Numerical evidence.** Take the [certified tube through the second pair](../results/R940-the-seven-and-a-half-ppm-end-spheres-are-connected-by-a-full-tube-with-the-waist-and-both-polar-metrics-fixed.md). The second clock in this test respects exactly the original angular labels at both ends. It prescribes the normalized arclength of each full physical latitude instead of cutting off a waist displacement.

For the raw map $Z_t$ let $B_t(r,\theta)$ be the increasing lift of normalized arclength from angle zero, of period $2\pi$ in the lifted sense. Write $a_t$ and $r=\rho_t(v)$ for the actual scale and radial adjustment of the tube proof. Set
$$
 B_t(r,\theta)=(1-t)B_0(v,\phi)+tB_1(v,\phi+\pi/2)=J.
$$
This gives $\theta_\phi=J_\phi/B_{t,\theta}$ and $\theta_v=(J_v-B_{t,r}\rho_t')/B_{t,\theta}$. The derivatives in the scaled material frame are
$$
 a_t\left(\rho_t' U+\frac{C(1-r)}L\theta_v V,\quad
       \frac{1-r}{1-v}\theta_\phi V\right),
 \qquad U=Z_{t,r}/L,\quad V=Z_{t,\theta}/(C(1-r)).
$$
The same formulas with the explicit cutoff derivatives evaluate the first clock of the tube proof. Here $B_{t,r}$ follows from the integral of the radial derivative of normalized speed, so the angle shear is included.

Reproduce with [the corrected two-clock script](https://github.com/Rogerhu12/math-research-public/blob/97d226a5b9670e747741d96810a09b7c932675ef/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/97d226a5b9670e747741d96810a09b7c932675ef/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48855596902. It recovers the radial polynomials of the two physical derivatives from six interior samples per true knot span and evaluates the angular primitive by Fourier integration. The initial run 48855254703 used warped abscissae with unwarped weights in the independent area comparison. It is superseded by this corrected run. The comparison now integrates physical area directly in the original coordinates and both pulled areas separately. Archive 16559409245 SHA-256 77bd3daddbb25c8a16922d66fad7506673be7990259f3d813773679a58eb1e5c. The reports **equal-0.json** and **equal-1.json** have SHA-256 9dbbcee046cee3ad74c05b71770f66e604fe7ef9f025c8b3d8bf35e8efe6f510 and da13a54942f55705f6d832fef9eaeaf85bac5f089d9e229b9f27a17865ef7254.

| Clocks | Body angles per half-turn | Radial order | Material angles | Waist cutoff peak | Full latitude peak | Largest area discrepancy |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 256 | 6 | 141 | 1.7683690 | 1.0874366 | $3.04\,10^{-10}$ |
| 49 | 512 | 10 | 271 | 1.7648535 | 1.0901559 | $2.63\,10^{-13}$ |

At the finer level the worst sampled first clock occurs at $(v,\phi,t)=(.530534,.562670,1/8)$ and the second at $(.201031,.017818,1/4)$. Both clocks have a largest sampled scale of $1.00001703207$. Both meshes give the physical area range $25.04754754389$ to $25.22040969698$ to the shown precision. If both induced tensors are within relative error $\epsilon$ of the same tensor, their two-dimensional area densities are within factors $1\pm\epsilon$ of its density. Hence the area spread divided by the sum of the extremes is a necessary lower bound even with arbitrary registration. The numerical value here is $.00343881396$. The area integration has no outward rounding. This signal calls for a change to the physical trajectory.

## Independent off-center disks and compact boundary accelerations

**Numerical evidence.** Keep the actual quarter-symmetric input from the previous calculation. At each positive cosine abscissa $r=\cos(j\pi/(2M))$ for $j=0,\ldots,M-1$ take an independent waist and an independent Cartesian control net. Share the four even central turning coefficients, fourfold center and log polar determinant. The opposite disks are fixed by the reflection involution. Each measured discrepancy is against the central disk using the physical pair residual. The error column below is the independent test against the center itself. Both the regularization and the geometry terms are differentiated, with the symmetry projection applied before forming local normal matrices. Eliminating the off-center blocks gives a single Schur equation at the center. The final step residuals in the original linear systems are below $5\cdot10^{-14}$ relative to the maximum of one and the gradient norm in the maximum norm.

* Global quintic accelerations use [the nested solve](https://github.com/Rogerhu12/math-research-public/blob/b4a73ecb27301d3816bf7a0e04a545103d286e24/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b4a73ecb27301d3816bf7a0e04a545103d286e24/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48852631822. Archive 16562475001 SHA-256 62530ba552cb58446f421508d4de7ca5ca503ded8b62c78dc7470639cb0a53aa. half-0.npz SHA-256 f80efe2d165c47bf24ec279f1c4ab13e89d5c9ca11f4a67548289adf4fe9b0d5, half-1.npz SHA-256 2b3f5da48a863dbde2af997f3a6338bdf83698dfedd9889da12d7579eb08cd08, half-2.npz SHA-256 4ea45f65a08a23836149f20e3f5f6bf4ef1fc7e669c446ac88bd8472ed046fcc.
* Localized accelerations use [the compact solve](https://github.com/Rogerhu12/math-research-public/blob/1cad5946a6d57e538114fd3b5841e41f394d3ca0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1cad5946a6d57e538114fd3b5841e41f394d3ca0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48852945732. Archive 16561025451 SHA-256 d469a9ae19a65067b0d61fce0c095bfd0569b5ca25e24158de96751618653009. half-0.npz SHA-256 6b5187592ff97eaf8086fc88ee55ecea44be0b00e98dd447bbd8b2fd932a1341, half-1.npz SHA-256 64a4dc85b053fd8f53c3b74b745cb861d2048e9ac2de61fd7331d9520db2e511.

With knot vector $T$ clamped to multiplicity six at both ends and $m$ interior knots, the coefficient of $v^2(1-v)^3/2$ at index $j$ equals the average of all ten choices of two of $T_{j+1},\ldots,T_{j+5}$ for the $v$ factors, with the other three complemented, divided by two. This follows by polarizing the quintic, or by the B-spline recurrence. In particular the first two coefficients vanish and the third is $T_6T_7/20$. Keep just that third control in the nonlinear waist term and the reflected one at the pole. Transfer the interior controls into the free fields, with the existing angular truncation at the waist. The pole transfer is exact. The sampled angular tail at the input end and center is $.000662714$ and $.000820891$ respectively. Recompute the full physical map after the transfer.

| Trial | Training clocks | Steps | Center error on those clocks | Center error on 49 clocks | Sampled focal ratio at training clocks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Global | 5 | 50 | .0090101 | .433326 | 1.08083 |
| Global | 9 | 41 | .0070540 | 8.75700 | 1.09528 |
| Global | 17 | 26 | .021764 | rejected | 1.14180 |
| Compact | 5 | 73 | .0040940 | .117292 | 1.04259 |
| Compact | 9 | 41 | .0042147 | rejected | .978197 |

The same first insertion changes the initial five-clock peak from $.839028$ in the global coordinates to $.127904$ in the compact coordinates. At the nine compact clocks the measured joint price is $.00333496$, minimum sampled turn $.132835$, radius $1.487667$ and marked gap $.898842$. The polynomial interpolation in signed time breaches the $.04$ turn guard between nodes. This also stops the compact solver at the 17-clock insertion. The nine-clock file was saved before that failure. We continue from this actual field, using piecewise affine weights for the controls so every intervening turning rate is a convex combination at the same angle. A midpoint error test selects the segment to split. A scalar waist condition controls the drift of the interior times.

## Material angular correction versus independent moving-longitude poses

**Numerical evidence.** Both computations start at the actual five-control field. They use different spaces of physical maps.

* [The material correction](https://github.com/Rogerhu12/math-research-public/blob/9d8f6cc10a56cb89ea9a29a483c1a126b05b95ae/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9d8f6cc10a56cb89ea9a29a483c1a126b05b95ae/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48842330988 transports a Cartesian vector field given in material harmonics to the instantaneous physical Fourier frame. It takes both constant and linear envelopes, subtracting the interpolating cubic operator at all five old control times. Thus each new term vanishes there for any value of its coefficients. The old controls continue to move. There are 6,938 variables jointly. Archive 16562091182 SHA-256 6e3247df663a1c024d2955fd9a58046826e075a2ab858a32141bbb95e0ceca4c. star-0.npz SHA-256 b789f2fd7e38c45a5a6eed2a6587554384132697c88504b0a08edebdbb0852de, star-1.npz SHA-256 e4cc431f56d5a79e97b9605a70ad9f45133ba557077283e79bac26535ac31277.
* [The independent-pose calculation](https://github.com/Rogerhu12/math-research-public/blob/1a0c2e8bdb0d1e6c2044fadb1ba23f2e6b8631c5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1a0c2e8bdb0d1e6c2044fadb1ba23f2e6b8631c5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48844087084 gives each new time its own Cartesian coefficients and waist harmonics. The initial surface, polar determinant and a material angular field for the saddle curvature are shared. It solves each off-initial block and the resulting initial Schur complement. A cubic interpolant extends the optimized fields. Archive 16561041907 SHA-256 21dad0d92b3226b1f3dba6ba0d5e17fe0e791761f355d47d99a80c3689c19dc6. clocks-0.npz SHA-256 41564277bb7ef978ce0c48f3c27244f86c57b164642d86c03d9f3cf2dd4dcdff, clocks-1.npz SHA-256 d64e65acd0779b8fdb279b43101a0b008704a7ce48ede6550ddb123b8400f2c5.

| Trial | Checked clocks | End price | Joint price | Max focal ratio | Smallest divided vertical velocity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Transport input | 37 | .0149501 | .0339000 | 1.16075 | .101576 |
| Transport after 21 steps | 37 | .0183240 | .0323699 | 1.30454 | .044308 |
| Transport after 50 | 37 | .0177210 | .0301385 | 1.01613 | .096370 |
| Same after 50 | 53 | .0177558 | .0302773 | 1.01356 | .099487 |
| Independent after 25 | 9 | .0137669 | .0333025 | 1.10881 | .025170 |
| Same after 25 | 49 | .0136448 | .148076 | 1.34548 | −.062513 |
| Independent after 54 | 17 | .0123625 | .0356215 | 1.11891 | .096037 |
| Same after 54 | 49 | .0124134 | .258327 | 1.29477 | −.043633 |

The transported physical field ends at marked gap $.89886717$, radius $1.489267$ on the finer audit and sampled pole determinant $1.18568223$. The worst pair is now $0,3/13$ at $(v,\phi)=(.107498,2.809165)$. The peak against the unscaled arithmetic average of the 53 sample tensors is $.03501692$. The independent solve ends with marked gap $.89880964$ and measured polar determinant $1.56357054$. Its 49-clock worst pair is $1/24,1/12$ at $(.538426,.888254)$. Negative divided velocity loses the cylindrical sufficient test there. It does not prove a self-contact. Both computations leave a substantial tensor error. The next fixed-angle calculation uses the asymmetric three-disk input, a quadratic turning law and compact accelerations, leaving the center free of quarter-turn symmetry.

## The boundary peak after exact insertion into the second certified pair

**Numerical evidence.** Starting with the second material pair, insert the interior knots $.029,.095,.149,.271,.366,.437,.594,.691,.873,.962$ and extend the Fourier blocks from 20 and 9 to 29 and 12. The five-degree clamped splines undergo exact knot insertion and all new angular coefficients start at zero. The 8,590 unknowns include both physical fields, both waist laws with the first difference fixed and the common polar determinant. Use [the third physical pair calculation](https://github.com/Rogerhu12/math-research-public/blob/0aafc9fa63f85464773a3fe07d61ae7af9957678/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0aafc9fa63f85464773a3fe07d61ae7af9957678/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48840998067. Archive 16563660775 SHA-256 e500413c29082c71a2c2090689841f2eccbd3e8b779f1e346e0e241e3224aa92. pair-0.npz SHA-256 c7edd04c6d7cfd005760605a1740efecd5b9dc82304256ae9c081839530e9800, pair-1.npz SHA-256 03de00cd2c5aed06e6543e6dc45bd4336b0507ef395e44fa61c2e9965a3ad4b0.

The 32-step and 61-step stages have 21,250 and 39,273 training sites. The smallest directional derivative discrepancies at their starts are $3.74\cdot10^{-10}$ and $6.15\cdot10^{-9}$ or smaller respectively. The independent peak on the 349-angle shifted check changes from $3.60617$ to $3.07134$ ppm. At the final stage the 241-angle shifted check and the finer check both locate the peak at $(v,\phi)=(.001712,0)$, included as an explicit near-waist diagnostic. The sampled signs there are approximately $+0.00079$ and $-3.07134$ ppm. The finer weighted RMS of the directional maximum is $.345711$ ppm, with focal ratio $.972951$, outer radius $1.487469$ and minimum divided vertical velocity $.427090$. The signed chord difference is $.8999211128$ and the pole determinant $.9187602414$. The maximum remains above 1 ppm. Progress in the final 20 steps is negligible while damping grows. The next input therefore inserts five knots in the first three spans, starting at $.00171$. An independent interval pass addresses the entire third pair. No common metric is frozen across this physical optimization.

## Material time subdivision and an independent asymmetric crossing

**Numerical evidence.** We compared two extensions after the compact acceleration change, each starting with its own measured input.

1. [The subdivided symmetric path](https://github.com/Rogerhu12/math-research-public/blob/a7ba32293f28e928d80db5dbf475e1da56f7d92d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a7ba32293f28e928d80db5dbf475e1da56f7d92d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48856578624. Start from the nine true disks of the compact run. Join the controls linearly in time. Every intermediate waist turning function is a convex combination of the two bounding ones at each angle. In the positive half insert a physical control at the midpoint of the segment with the highest measured error against the common central tensor. Reflect it exactly in the other half. Preserve the order and use equal time intervals between successive controls after insertion. With a single scalar condition for each inner disk penalize drift along its neighboring waist chord, weighting the harmonics by $1/j^2$. Archive 16562886722 SHA-256 d0d60531ad76dbad95437ddc960c9a5f28ac40262f50c5d7488decca1cf3ad5b. half-0.npz SHA-256 b47e5139e23c4e7d015fd3aa7296daa6ff5f20862852671aa26b8c8f828c9e34, half-1.npz SHA-256 42b86701690d7684ebbd2f81fad4f8ed6dc3b87ba6f41ba4ab1915562356af5d.
2. [The asymmetric path](https://github.com/Rogerhu12/math-research-public/blob/07e5a369aba246143da88ed42550525526a9c28d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/07e5a369aba246143da88ed42550525526a9c28d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48858199606. Start from the signed three-disk calculation. Project its Cartesian fields onto both vertical mirrors, compactify the two boundary accelerations and leave the middle free of the quarter-turn requirement. Fit the quadratic signed turning law jointly with independent interior fields. This gives a different physical trajectory. Archive 16562773280 SHA-256 7208758232dfbb1fb3b4154a9bc2c106edd0927f2a28d9441475830cb6896d3f. clocks-0.npz SHA-256 9146d843132f00ba737edfbb750ee1483d2972e72703593e86086cbb62d79f5e, clocks-1.npz SHA-256 5e5e7bd36a9cefe5a33919eb4dda685e97213cc2cc9007c6f7fdf041b3510736.

| Family | Training times | Steps in this stage | Joint price on training times | Independent times | Independent joint price | Independent focal ratio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Subdivided | 13 | 32 | .01281783 | 73 | .04503439 | 1.10277 |
| Subdivided | 19 | 28 | .01088274 | 73 | .01842014 | 1.14324 |
| Asymmetric | 5 | 56 | .01342282 | 49 | .08602986 | 1.33357 |
| Asymmetric | 9 | 46 | .01821735 | 49 | .03199059 | 1.24404 |

The 19-control path gives signed gap $.89882050$, first harmonic $1.26197373$ and minimum sampled turn $.12780129$. The 73-clock error against the single central metric is $.02988228$. The angular axis at $(v,\phi)=(.121648,0)$ contributes the worst pair $0,11/36$, an interval midpoint in the uniform schedule. The worst sampled focal ratio is at $(.022322,\pi/2,7/9)$, itself a control time. Both the radial grid and interior times need to change in the physical solve. The asymmetric nine-control trajectory gives gap $.89890163$, smallest sampled turn $.12828139$ and a pair at $13/16,23/24$ on the short axis near $v=.229337$. The next joint solve includes every actual midpoint between the 19 physical disks. It retains the shared center and neighboring cross derivatives during elimination.

## The actual mixed tensor and two free radial coefficients

**Numerical evidence.** The [whole-segment comparison](../results/R940-three-directional-contacts-and-a-sharp-time-enclosure-for-rotating-material-disks.md) gives three matrices per spatial location. Use the two body derivatives and their symmetric mixed product. Solve simultaneously for the physical coordinates and the two logarithms of a positive diagonal profile at every sampled radius. This comparison is independent of time in material coordinates. At the independent checks recompute the two coefficients by taking angular means of the two endpoint diagonals, without fitting to the check times. Consequently the audit represents a particular comparison rule, not a minimax result. The physical input projects the first arclength pair into the vertical mirrors and transfers to the compact acceleration basis.

Reproduce using [the three-matrix solver](https://github.com/Rogerhu12/math-research-public/blob/9c0e424a1b667182ebc9c098cdbd354c5746d65c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9c0e424a1b667182ebc9c098cdbd354c5746d65c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48859429718. Archive 16563695618 SHA-256 3793ff8e72d0f186f0f6776ab367dd80567254da4797e93a69aee888c8e61ecd. disk-0.npz SHA-256 0e091897bb1f6af5faba03530f34c16ccbd2963fafccd0570ec42803f0cb4ac4, disk-1.npz SHA-256 c72863a6b778fc69a418298bc83067bb339a725fdbb3a0a1019ffe0bc327276c.

| Measurement | Input | 54 steps | 126 steps |
| --- | ---: | ---: | ---: |
| Max of three relative matrix errors | .705953 | .051655 | .053059 |
| Mixed matrix alone | .455642 | .046078 | .048317 |
| Max quarter squared derivative difference in the comparison | .056593 | .010952 | .009161 |
| Focal ratio on 17 clocks | .915252 | .995502 | .988365 |
| Initial radius | 1.486352 | 1.489808 | 1.491014 |

The final independent grid uses 165 interior angular midpoints per quadrant, twelve shifted offsets per radial span and the supplemental radii. The first endpoint realizes the full three-matrix maximum, near $(v,\theta)=(.1994215,.1761196)$. The signed chord gap is $.89878271$, the pole determinant $.13909031$. The upper endpoint test is already decisive at this comparison. Both stages show substantially larger endpoint errors under a rotational comparison than the full unrestricted end-pair test. They leave open a moving non-rotational material tensor in body coordinates. Here a fixed finite-degree time law serves to locate physical controls for further refinement.

## Oblique center with a genuinely nonzero first arclength harmonic

**Numerical evidence.** Use the [diagonal-reflection half path](../results/R940-an-oblique-reflection-half-path-retains-anisotropy-and-can-exchange-extreme-waist-radii.md) in [the actual oblique solve](https://github.com/Rogerhu12/math-research-public/blob/a13f6086f77dbe62a015a52858d3beeeb2086b52/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a13f6086f77dbe62a015a52858d3beeeb2086b52/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48864946732. Start by sampling the compact 19-control trajectory on a coarser half grid. Give the new first sine term the initial value $.014(1-r^2)$ and project the center onto the diagonal fixed space. End half-chords are now measured by norms of the two true primitives, even when neither mark is on a spatial axis. Keep a free positive polar determinant. At the center take the eigendirection $\pi/4$ and release both curvatures subject to their common determinant. The waist position is integrated over a half-turn with a 72-point Gauss rule. Archive 16564034231 SHA-256 8f5974c417157a98834300a56fcd69061f747609ba8014e6ad41afc7046702c6. half-0.npz SHA-256 5f5f8b4c996166458cf44fe8e6b4d27ac1f13f57dd4e623ba4a26d46eb0fb569, half-1.npz SHA-256 2374296da1a13afab87ef9def1f128116441a9bf61ee0bc2e6b654aa6a93a32d.

| Stage | Center first sine coefficient | Joint price at controls | Price at 33 clocks | 33-clock focal ratio |
| --- | ---: | ---: | ---: | ---: |
| 5 controls after 36 steps | .12974131 | .00911953 | .07091858 | 1.01308 |
| 9 controls after 32 more | .11572778 | .00656645 | .03335060 | 1.15351 |

The last signed radius difference is $.89882601146$, with first coefficients $(1.26487623,.05328184)$ at the end and $(0,.11572778)$ at the center. The sampled minimum turning rate at 33 clocks is $.11644529$. The full error against the single central metric is $.05923259$ near $(v,\phi,t)=(.140818,1.565441,11/16)$. The active pair for the joint price includes the interior time $5/16$. The simultaneous focal check fails near $v=.022322$. The continuation retains the real nine disks. It uses the entries $Y=d\sin(2\beta)$ and $X=d\cos(2\beta)$ of the trace-free polar Hessian with $d$ the half eigenvalue difference. The half trace then equals $\sqrt{K_p+X^2+Y^2}$, and reflection changes only the sign of $X$. This keeps the angle continuous through a zero gap at the level of the actual Hessian and allows coupling the true intermediate maps to the center.

## Fixed initial density on the third pair and the cost of keeping latitude circles

Use the [third whole-domain pair](../results/R940-a-third-pair-of-thick-marked-spheres-has-a-complete-common-tensor-within-three-and-a-quarter-ppm.md). Interpolate positions in the same physical longitude before applying a horizontal perimeter correction and a vertical scale. A scalar equation for the latter matches the total area. Both tests invert the resulting radial area and angular cumulative integrals, differentiating the defining equations. They differ in target and phase. Half-turn symmetry is used only to store the periodic factors.

* In [script](https://github.com/Rogerhu12/math-research-public/blob/0ee8e1d7ec714210d0f1922a51b5b18944142ce7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0ee8e1d7ec714210d0f1922a51b5b18944142ce7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48867301566, the area form prescribed on the material sphere is the linear interpolation of the two end forms **after** rotating the second labels by $\pi/2$. The longitude shift in normalized area angles is $t$ times the terminal normalized primitive at $\pi/2$, as a function of material radius. The comparison tensor throughout is the arithmetic mean of the end tensors. Archive 16566505136 SHA-256 bcceedf568f14a9df2eadd36f83924ef628369dcc2ae4e27b591af5a284a3f8f. equal-0.json SHA-256 0b3a0158335dab4f04123fc990cfd16f0f9a0c75faddd4afa3c109f4a751d576, equal-1.json SHA-256 d49f067f751ff8e091397d03eb4b2bc1d71fcfe5737a860fe730d68b7c83aabd.
* In [script](https://github.com/Rogerhu12/math-research-public/blob/3c34aa076762fee4788ca08c70e93e12b0c788bc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3c34aa076762fee4788ca08c70e93e12b0c788bc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48868298497, the area form and comparison tensor are exactly the initial ones. Set the waist angle lift to $t\pi/2$ and integrate the [mean connection difference](../results/R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md) in material radius. Archive 16567300125 SHA-256 65f171237ef296ca4e7abb9323cb0d9b8e7c6a11ec0de2e1bca7806f3b6d3e71. equal-0.json SHA-256 49cefdd07ddfa599613f08f1bd239253c7829150d64b0660cd6f45638c594d8b, equal-1.json SHA-256 48258bbf0a1102987ca3d482d5bcdb98e32b4dbe6e3d5670f3a790178eaea87b.

The coarse and fine grids have respectively 352 and 640 physical angles per half-turn, 7 and 12 Gauss nodes per span, 143 and 239 staggered material angles and 25 and 49 equally spaced times. They use the same endpoint coefficients. The numerical maxima are

|target|grid|end Gram|all Gram|area vs prescription|area vs comparison|
|---|---|---:|---:|---:|---:|
|interpolated|coarse|2.739e−6|4.12322|2.89e−10|1.371e−6|
|interpolated|fine|3.040e−6|4.19475|9.44e−13|1.520e−6|
|initial|coarse|1.926e−4|4.12485|2.89e−10|4.05e−10|
|initial|fine|2.128e−4|4.19645|9.44e−13|1.67e−12|

With fixed initial area the fine vertical scale ranges from .99999999335 to 1.01097494. The largest sampled absolute change of the mean angular connection is below $6.0\cdot10^{-10}$, while $\max\lvert b\rvert=1.84101$ and $\max(\max(H,1/H)-1)=1.17575$ in the two-field test. Both fine grids put their Gram peak at $t=23/48$, $v=.0025286740$, $\phi=2.75532135$. The second has eigenvalues .1924390 and 5.1964509 there. The cancellation in area is real, but the forced angular derivative at very small positive radius from the waist costs much more than the endpoint tolerance. This favors moving radial labels with the angle and changing the physical middle. These are sampled residuals for explicit registrations, with no lower bound on other paths.

## Actual area transport with varying radii and one clamped transfer per frequency

Keep the third physical pair, the initial metric, the physical area and perimeter corrections and the same waist lift as in the [fixed-area test](#fixed-initial-density-on-the-third-pair-and-the-cost-of-keeping-latitude-circles). Use [two triangular maps](../results/R940-one-positive-mixed-density-and-one-phase-describe-area-registrations-that-bend-latitude-circles.md) with $e=LC(1-v)E$, $a=LC(1-v)q_0$, $b=LC(1-r)q_t$. Put $x=1-v$, $\gamma=\pi t/2$, and write $s$ for the corrected waist speed divided by $C$. The first choice is
$$
 A=q_0(v,\theta-\gamma)+x^3(1+4v)(s-1),\quad
 E=A+140v^3 x^2 \int_0^1(1-u)(q_t(u,\theta)-A(u,\theta))\,du .
$$
It has both exact marginals since $140\int v^3x^3\,dv=1$ over the unit interval and the correction in the second term has zero angular mean. At the waist $E=E_v=s$ and at the pole its difference from the shifted $q_0$ is $O(x^2)$. Positivity for this specific choice is monitored numerically. An interior ray inversion and the full chain rule are required. [script](https://github.com/Rogerhu12/math-research-public/blob/3bbf12d6976a22f1191f1b0100cb517b207e5687/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3bbf12d6976a22f1191f1b0100cb517b207e5687/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48870697417 uses this prescription. Archive 16566083930 SHA-256 c16655cd0d096f7165d40d3d7b58d54deba94f8b185909c6d6e92f6e8440a4d6. equal-0.json SHA-256 e9408bd35f76ec8b815c6b1846160fa686253e7d5192f5434752dbb031cb3174, equal-1.json SHA-256 b559b2beccf17816bcf092f05b76cc7986104484b052b04e23498bd252d2bf11.

In [script](https://github.com/Rogerhu12/math-research-public/blob/533955897c6e2284fb5050401133c998ba559c75/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/533955897c6e2284fb5050401133c998ba559c75/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48871250858 add $f_v/x$ to $E$. For each nonzero frequency $m=2,4,\dots,120$, use a complex quintic spline $f$ vanishing to orders three and four at the waist and pole. If $I=\int_0^v (1-u)(E-q_t)\,du$ before the addition, minimize the squared norms, with weight $x\,dv$, of the corresponding Fourier coefficients of
$$
 \frac{mL}{Cx^2}(I+f),\quad
 \frac{Cx}{mL}\partial_v(E-q_0(v,\theta-\gamma)+f_v/x),\quad
 d(E-q_t+f_v/x).
$$
The two constraints and the endpoint jets are unchanged. This quadratic proxy selects a transfer only. The table uses actual pullback eigenvalues relative to the initial form. Archive 16567947900 SHA-256 fdc41db647da69d1aaf0772f73114ec7211e73a9126b96d89752f5aa67d04920. equal-0.json SHA-256 54d8e92273a33152cab5e6ea16e9af06350ac5dc5a11e6ad7afae646f3e9c20d, equal-1.json SHA-256 dc4da8ae9e0c15116f6f466606cb22b51e69d68d3565abca40e0d5d297fd708e, equal-2.json SHA-256 66d3b921a19b6ca3969dd91652ee3e16e687614671d754008c2fe8b1cd6a08a9.

|transfer|times|full peak|peak for $v<.025$|end peak|maximum absolute relative density error|
|---|---:|---:|---:|---:|---:|
|none|17|2.02002|.23647|2.485e−6|1.46e−6|
|none|33|2.05064|.23214|3.449e−6|1.49e−9|
|$d=.2$|17|.65421|.60228|1.845e−6|1.37e−6|
|$d=1.5$|33|.92899|.53078|3.909e−6|1.08e−10|
|$d=4$|17|1.33820|.67785|1.868e−6|1.25e−6|

The 17-time grid uses 352 angular samples per half-turn, 8 radial nodes per span and 137 staggered material angles. The 33-time grid uses 640, 12 and 257. The smallest sampled $E$ exceeds .895. Freeing radii moves the largest defect from the seam collar into the disk. The transfer reduces the full peak at the expense of that collar. A correction using both actual metric components is needed. None of the measurements bounds the best possible registration or demonstrates convergence.

## Direct metric solve in the mixed coordinates and a pair of traveling cubics

After the preceding transfer ($d=.2$, frequencies through 108), take the independent variables $(v,\theta)$ on both the actual initial and the actual moving disk. Use densities divided by $LC$ in both marginal equations. Add $\chi_v$ to the right hand side defining the **initial angle** as a function of $(v,\theta)$, and $\chi_\theta$ to the right hand side defining $r$. Thus both mixed densities change by $\chi_{v\theta}$. The constant angular coefficient of $\chi$ gives a free phase. All coefficients vanish to order three at the waist and four at the pole. With this normalization the variations under a further field $\psi$ are
$$
 \delta\phi=\psi_v/a,\qquad \delta r=\psi_\theta/b.
$$
Differentiate in $v,\theta$ for the four entries of the two derivatives. In particular one must differentiate $a$ along $\phi(v,\theta)$ and $b$ along $r(v,\theta)$. Form the two pullbacks in the same frame. In terms of the angular ratio $H$ and normalized cross difference $B$ of the [two-field test](../results/R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md), the residuals $(H-1,B)/\sqrt H$ have squared norm equal to the relative trace minus two.

[script](https://github.com/Rogerhu12/math-research-public/blob/bea6490becaceb7c2f9e321014d35db0fb6fe23b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bea6490becaceb7c2f9e321014d35db0fb6fe23b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48873478465 uses 891 real coefficients at each time, through frequency 26, starting with zero additional field. The six directional differences for the two components are below $4.55\cdot10^{-5}$ relative to the predicted maximum. Angular evaluation uses 320 values on a half-turn with every fourth one in the normal matrix, and nine radial nodes per span. Archive 16568397247 SHA-256 63a823e4f781154315de669a61865389b28ce5537a72b839d2c79933af14f304. equal-0.json SHA-256 b35aac6aaafd18fe01108ff5cd4679d6e46378dfbb0b21fe47cfa195c8bca89b. mass-0.npz SHA-256 f581902ea8d5f33a649c4526866ac0cec77097ab132277917bd06696a5ab96a9.

|time|before|20 steps|independent|
|---|---:|---:|---:|
|1/16|.33015|.06827|.06819|
|3/16|.60448|.12755|.12759|
|5/16|.65719|.16521|.16523|
|1/2|.47612|.15505|.15511|
|3/4|.54634|.15215|.15235|
|7/8|.57402|.09732|.09739|

The independent run uses 568 physical angles and 12 radial nodes per span, a natural cubic through these fields and zero endpoint fields. [script](https://github.com/Rogerhu12/math-research-public/blob/c4d5004f85155e74f50d4908c5abb26649d9cf1f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c4d5004f85155e74f50d4908c5abb26649d9cf1f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48874625008. Archive 16568741947 SHA-256 9861ec13de29d6ce761fd55256fb7da4c2e5582f4be2c07e8d02627c236b2f4e. equal-0.json SHA-256 fe72d2462f9f8aad447ef45bd4a13f766fcd8873a11457ca142d68d6f2937006. mass-0.npz SHA-256 74e732e6ec44826c11028f9fc6955a8045278494e4cc1000cb4e5b4c2f0e2b6b. The 33-time maximum .4300043 occurs at $5/8$ rather than at a fit node. This implementation loses polar accuracy in the angular derivative of the forward mass, reporting $3.27\cdot10^{-6}$ even for the identity. Its endpoint values are discarded.

[script](https://github.com/Rogerhu12/math-research-public/blob/3446de4e7dbc2c7c95c3f2a8c5855d145110ed4c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3446de4e7dbc2c7c95c3f2a8c5855d145110ed4c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48875410997 integrates the angular derivatives from the pole in the inner polar neighborhood, using the common ray total. The numerical identity error drops to $1.64\cdot10^{-8}$. For each positive frequency $m$ interpolate the saved coefficient as $u(t)+e^{-im\pi t/2}v(t)$ by minimizing the sum of integrated squared accelerations of two natural cubics plus a positive weight times the sum of the squared nodal values of both. Solve the positive definite linear system after eliminating the nodal $u$ by the interpolation equations. Use the single natural cubic in the constant mode. At penalty .025 and 12 the corresponding 49-time peaks are .3235334 and .3211469. The latter occurs at $29/48$, $v=.511903$, and has endpoint error $1.873\cdot10^{-6}$. The density mismatch in these grids is below $5.58\cdot10^{-10}$. Archive 16570315153 SHA-256 d1c37e69098e85c8164c557470f1abf0c7d4159c974cd2eec4999dd21514d03a. equal-0.json SHA-256 cc35d1b0010bcb131b7ef7706d4cfeda1426811bd6204ed42c1766e239eb844a, equal-1.json SHA-256 734ae8f28245b83b4f97f742f8e8e8933c8b10dcd48d348525640f38aab90404. mass-0.npz SHA-256 993830d2c528e12a51d99749e7c69e855bd07f0e88c2f2167cecb0dc83673eb3, mass-1.npz SHA-256 ef74e49f0af089931d3d5774187ea68258a2df6cbe3f24156d078d761a8676d9.

These results control the area of the same physical interpolation. Independent interior images and a common tensor are still required to attain the full threshold. No assertion of convergence follows from the table.

## Fourth pair after resolving the old waist collar

Start at the [third pair](../results/R940-a-third-pair-of-thick-marked-spheres-has-a-complete-common-tensor-within-three-and-a-quarter-ppm.md) and insert knots .00171, .00392, .00615, .0124 and .02331 with the same quintic basis and angular orders. These are genuine knot insertions with no modification of either input surface in exact arithmetic. At entry the new independent grid reports 3.08409 ppm at $(v,\phi)=(.00174757,0)$. [script](https://github.com/Rogerhu12/math-research-public/blob/c657b9d416d2b8c5edc40fd4698e91474fc8295b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c657b9d416d2b8c5edc40fd4698e91474fc8295b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48861907188. Archive 16569168526 SHA-256 a42033a603c3d8b33ccba3e5c3e3835b9d9390b7ba6ea4b3fec555040d276da0. pair-0.npz SHA-256 083bf3c12354aeb469e49424dab5b9125f0c71a700f94d4b41e74712b5316d89, pair-1.npz SHA-256 7ef957e78c7fa8ba4a6d0e82ce2e4092bfcd412f1fed567cc0f5812c23d504e1.

Use all 9,850 including common and endpoint-specific variables. The finite directional checks of the full objective give errors below $3.31\cdot10^{-8}$ and $1.57\cdot10^{-10}$ at one of the three difference scales per stage. The two sets of 25,273 and 37,884 training points include the old collar and the terminal quarter-shifted angle. The comparison is with the actual arithmetic mean on the entire material grid.

|accepted steps|independent 241|independent 349|349 peak $(v,\phi)$|focal ratio at .299|initial radius|
|---|---:|---:|---|---:|---:|
|31|1.57560 ppm|1.60780 ppm|.3377244, .0735619|.981398|1.487496|
|75|1.02429 ppm|1.08025 ppm|.3289386, 1.4688251|.981906|1.487493|

At step 75 the other sign on the finer grid is 1.00498 ppm. The half-chord difference is .89981294 and the minimum sampled waist turn is .20612. The peak on the 241-angle grid is on a different interior latitude, .3517441. Both signs still exceed one ppm. This is a pair of newly changed physical maps. Neither the certificate for the previous pair nor its interpolation applies.

Two separate continuations can use this same final field. One adds resolution at the interior maxima and releases the waist again. The other keeps the waist and polar data and varies only the Cartesian fields with the actual directional stress of the spectral tail. Neither comparison keeps a single tensor across these optimization steps.

## Nineteen material controls with independently priced interiors

[script](https://github.com/Rogerhu12/math-research-public/blob/3dfe53cfbc1c1f0865760daa6c471db98d61f013/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3dfe53cfbc1c1f0865760daa6c471db98d61f013/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48863345244 retains the previous nineteen physical controls with localized boundary jets, using the linear interpolant on every interval in the physical coefficient variables, including the lifted logarithmic polar eigenvalue. Preserve the quarter-exchange symmetry, requiring the actual center to be fixed by the exchange. Put the true midpoint residuals in the joint least squares problem. Eliminate successive time blocks while retaining all shared central coefficients and the common polar determinant. The two full directional derivative tests on 8,076 variables have errors below $4.48\cdot10^{-10}$ and $2.24\cdot10^{-8}$ at one of the three tested scales. Archive 16570477655 SHA-256 30c802b230e2f35b22a1328e342eac992954bdee40fec40e31ad974c2d330274. half-0.npz SHA-256 fedd44010183126de24058ec3005b0c6e08a7756efd3e5bffac9a4a84869052e, half-1.npz SHA-256 f36999b781e5ebef0e73e016888451ce5ede9a988164f2b33157c9bc303fad6f.

The independent grid uses seven radial locations on each span plus two collar points, 93 shifted angular samples on a quadrant plus both axes, and 109 equally spaced times. The table gives peak relative error vs the current center, the best common tensor error on the finite grid (pointwise four-contact pricing), the two-end price alone and the maximum sampled focal ratio at .299.

|steps|center|best common interval|ends|focal|
|---|---:|---|---:|---:|
|31|.01033239|.00903359 to .00903362|.00618029|.989396|
|68|.00996997|.00913209 to .00913212|.00589596|.995310|

The 68-step peak is at $t=82/108$, $v=.121648$, $\phi=1.49050$. This time against the terminal time is also the strongest pair. In contrast, on the 19-node spatial audit the 68-step common price is below .008246. The 109-time maximal initial radius is 1.487846 and the half-chord gap at the last time is .89881406. At $107/108$ it is only .89261566, slightly less than .6 times the sampled initial radius. Thus the nearby interior witness in the [symmetry argument](../results/R940-an-involutive-half-path-with-one-center-metric-has-a-strict-interior-witness-for-both-required-motions.md) should be taken closer to the endpoint for this input. Terminal congruence itself does not witness noncongruence.

The second fit lowers the actual center price while slightly raising the best finite common price. The two fits have distinct polar determinants 1.43333131 and .16444796. No fixed-metric refinement is inferred from comparing them. The last central form can instead be frozen and used unchanged when altering physical Cartesian coefficients at the other times.

## The axis collar and the two signed spectral tails of the fourth pair

Start at the 75-step fourth pair. Fix its actual waist variables, polar data and all imposed jets. Release the 9,828 Cartesian coefficients. In one half-turn let $\lambda_\pm$ denote the two eigenvalues of $(G_0-G_1)/2$ relative to $M=(G_0+G_1)/2$. For an $M$-unit eigenvector $u$, the derivative with respect to the two actual metrics is
$$
 \delta\lambda=\tfrac12 u^T((1-\lambda)\delta G_0-(1+\lambda)\delta G_1)u .
$$
The implementation forms the two orthogonal projectors after a Cholesky change of frame, with a $10^{-28}$ regularizer under the square root of the squared half-gap. Compute both adjoint products by separate radial and angular multiplications. For frequency $m$ precondition the radial columns by the Cholesky factor of $D^TD+m^2 S^TS+10^{-6}I$, where $D$ is the radial derivative basis divided by $L$ and $S$ the position basis divided by $C(1-v)$. The objective is a finite $p$-norm of the positive excesses of $10^6\lambda_+$ and $-10^6\lambda_-$ over a trial level. Use the actual nonlinear forms on each trial, then evaluate the stored coefficients independently with the original spatial routines.

* [script](https://github.com/Rogerhu12/math-research-public/blob/dfc9da176b13abc4b928d93c51b214565fbfafb7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/dfc9da176b13abc4b928d93c51b214565fbfafb7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48876950031 uses 960 and 830 L-BFGS iterations. Archive 16569424132 SHA-256 3d4f0138ab170cf18e125262ef4629a249b8521fb1c86fb368fb098ae24de5f5. pair-0.npz SHA-256 abf5bd867260c4bab18187a56deaed2fb80149411c87282dbf7c3bf09063382c, pair-1.npz SHA-256 6dfb5ccb6abd3fec41168736d19d48029e7142a33ce63e241202d89bba1f079b.
* [script](https://github.com/Rogerhu12/math-research-public/blob/d4ba65f5bd1cada82be492b95cfa39f31978ba2b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d4ba65f5bd1cada82be492b95cfa39f31978ba2b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48877808170 includes both axes and extra angles within .145 radians of each axis. It continues the final field for 3,150 and 2,510 iterations. Archive 16570594273 SHA-256 2a03ecb939c1f0e4052e05b905490777f72d8bffe41ebe47a9d43bdf8e62531e. pair-0.npz SHA-256 976429c845f18b6e305c860e710449438957a25d174b8b7cae92c97be8bca9db, pair-1.npz SHA-256 ae95cece8742bf096a85db268a7d8393377f03c030d2528aa64cb2408599cede.

The smallest relative directional difference among the three scales at each restart is below $2.39\cdot10^{-6}$ for every restart. The independent grids have 253 and 391 uniform staggered samples per half-turn plus both axes, with eight and fifteen radial visits per span and extra radii.

|total steps after the fourth pair|training ppm|253 ppm|391 ppm|391 peak radius|391 peak angle|
|---|---:|---:|---:|---:|---:|
|960|.94407|1.03348|1.02053|.339193|1.600300|
|1790|.93397|.97896|1.01010|.153075|0|
|4940|.95585|.93538|.95622|.329278|1.600300|
|7450|.93676|.95401|.94558|.310523|1.616370|

The 391-angle last two signed peaks are .945572 and .940490 ppm in magnitude. The sampled focal ratio is .981654 at radius .299 and the initial distance to the origin is below 1.487492 there. The exact marked half-chord difference has not changed since the fourth pair. The rms from the 391-angle grid rises to .3710 ppm while the largest absolute strain drops. These are **two-end samples** with the comparison recomputed from each new end pair. A continuum enclosure requires the separate ball calculation.

## Thirty-seven actual controls at a single frozen central metric

Keep the full central disk after the 68 steps above, in particular $K=.16444795522367242$, and keep the whole initial choice of waist data at all nineteen controls. Insert every midpoint by arithmetic interpolation in the same coefficient variables. This gives 37 nodes on the same interval. Vary 15,120 Cartesian coefficients on the first half, extend by the exact quarter symmetry and leave the common middle field unchanged. Piecewise linear time interpolation in these coefficients defines the motion between nodes. [script](https://github.com/Rogerhu12/math-research-public/blob/90df0cfc91594dceeaa53e33878aabd3959c4c40/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/90df0cfc91594dceeaa53e33878aabd3959c4c40/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48878850071. Archive 16570644980 SHA-256 882e227c4a830676a7c709cc2c2389e30ec2e508061810b17c1aa29ba60dce0d. half-0.npz SHA-256 f3db9fb4a3622b796ca5139021ccdbf96bbc41570095d3a162116ea9c9fbfdb4, half-1.npz SHA-256 f1bfe39d1f181abfd9d80d38c809eba4a12a79e8fd22645f93e6376539980cc2.

For each frame the two eigenvalues relative to the frozen comparison are evaluated via Cholesky conjugation. For a signed principal curvature $\kappa$ with first-form unit vector $u$, the response is $u^T(\delta II-\kappa\delta I)u$. Include the derivative of the normal by projecting the cross product variation onto its orthogonal complement and dividing by the speed of the area vector. The code uses these derivatives for both focal signs, the cylinder and height tests and the initial radial penalty. The adjoints are contracted in angle, radius and time separately. The five directional checks have relative differences below $3.66\cdot10^{-10}$ at one of the three tested scales each.

|steps|training times in first half, excluding center|145-time peak vs fixed center|best finite common price|focal ratio at .299|initial radius|
|---|---:|---:|---:|---:|---:|
|1005|36|.00642044|.00558985 to .00558987|1.036299|1.489829|
|1455|54|.00617128|.00562411 to .00562414|1.026622|1.489985|

The final full-spectrum maximum is at the initial clock, $v=.093781$, angle .2575093. The strongest pair for free pointwise comparison is $(.75,1)$. The focal maximum occurs on the final disk at $v=.009661$, angle 1.3215971. The sampled initial radius supplies a diameter lower estimate twice as large by central inversion. The ratio remains above one even when .299 is replaced by .2 times this sampled radius. The measured half-chord change at $143/144$ is .8941595, with the limiting last change .8988141. The common-metric error has fallen but the focal ratio fails. These two levels do not demonstrate refinement to a solution.

The spatial continuation inserts nine knots strictly beyond the support of the waist acceleration column and strictly before the polar column, and extends the ordinary angular basis by zero. The first proposed new knot .03317 would have changed the third waist span and was rejected before any solve. It is replaced by .04951. This retains the old central tensor through exact inclusion.

## Oblique return with off-node prices and the two traceless polar entries

[script](https://github.com/Rogerhu12/math-research-public/blob/7d1c0d861d0ecc14fa6cf8a5aa371891b19b4d91/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7d1c0d861d0ecc14fa6cf8a5aa371891b19b4d91/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48867607842 takes the actual nine oblique controls and replaces the principal angle by the two entries of the traceless polar Hessian. For traceless part $\left(\begin{smallmatrix}u&v\\v&-u\end{smallmatrix}\right)$ take the scalar part $\sqrt{K+u^2+v^2}$. The common determinant stays $K$ and crossing an umbilic no longer forces a choice of angle. The central disk has $u=0$ under diagonal reflection and permits $v\ne0$. All neighboring midpoint values of the material coefficients now enter the objective with those of the original nodes. The two gradient checks on 5,227 variables are below $10^{-9}$ at one of the difference scales per stage. Archive 16571312332 SHA-256 833192f1699acf1ec92ff699d56004b8418ca7c379ba4fbbe4f0b510c63b155c. half-0.npz SHA-256 e1cd3afa9d3762a6f858790202897fd54b7a5b3bbe82d8e7ae6d4072f46801a6, half-1.npz SHA-256 f8d801d697ee377acb8ad1045e2e9c63e66e8b4270e223363475768c0ed38882.

|steps|9-control peak|65-clock peak|65-clock best common price|65-clock focal ratio|
|---|---:|---:|---:|---:|
|38|.0120120|.0120531|.00959860 to .00959863|1.074334|
|85|.0110912|.0110582|.00877732 to .00877735|1.003833|

The finer time audit uses 149 shifted half-turn angles with the two axes and seven radial samples per span plus two collar points. The 9-node audit uses 127 shifted angles and independent radial offsets, so it can return a larger maximum. The last strongest sampled pair is $(3/4,1)$ with free common form. The original central first sine coefficient .115728 has fallen to .0071802 and then to $-.00015966$. The preference for a positive obliqueness was soft. The last sampled initial radius is 1.488024 with limiting half-chord discrepancy .89881265. The focal maximum occurs near the last pole at $v=.98302$. This branch is less accurate on that audit than the fixed-center 37-control family and retains a geometric violation at the test radius.

## Enlarging both angular parities after the first tail solve

Use the 1,790-step fourth pair, before the 5,660 extra axis-resolved steps. Insert 15 distinct interior knots and pad the two parity families from 30 and 12 to 41 and 19 coefficients each. At entry this is an inclusion of both endpoint functions, with all scalar geometry variables and all boundary jets unchanged. The new space has $6\cdot54\cdot60=19440$ independent Cartesian coefficients. [script](https://github.com/Rogerhu12/math-research-public/blob/5360d19186231a989716080e8e503696e4295be9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5360d19186231a989716080e8e503696e4295be9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48877975464. Archive 16572431370 SHA-256 9cb1f9900be88b2ba33ca8c9f3538c9902fe57ed43cf66b33e0a9ca9f4723ae0. pair-0.npz SHA-256 c5f688897588f6671af84b0252eb95318e011d0a206b814802acae4d486ca09f, pair-1.npz SHA-256 c31d4cbb9e51caf374215abe98deb959ba3e5ec664656f1b8b78e95fce5d7fbe.

Use the same signed stress and radial preconditioning as in the [first tail calculation](#the-axis-collar-and-the-two-signed-spectral-tails-of-the-fourth-pair). The maximum of the six best directional derivative errors is below $2.48\cdot10^{-6}$. At entry, 23 training sites exceed one ppm and the maximum is 1.015821 ppm near the first axis. Both later tests use the original evaluator, with different radial and angular offsets from training.

|steps in the larger space|training ppm|253 ppm|391 ppm|391 peak $(v,\phi)$|
|---|---:|---:|---:|---|
|2580|.68515|.75763|.75564|.0931311, 0|
|5840|.70211|.72440|.73293|.0806645, 3.1269051|

The 391-angle signed peaks are .732925 and .706382 ppm in magnitude at the last step. Its initial radius is below 1.487492 and sampled focal ratio below .981839 at .299. The same physical waist gives the same .89981294 half-chord change. These are finite checks of the common mean of two actual end forms on one material sphere. The mean changed during optimization, so reduction in this table does not satisfy fixed-metric refinement.

## Straight interpolation of actual positions at a single frozen central metric

[script](https://github.com/Rogerhu12/math-research-public/blob/28e979b7f29faed8c9003e7751fe849a59605c64/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/28e979b7f29faed8c9003e7751fe849a59605c64/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48882745109 starts from the 68-step nineteen-control field. On the first half sample each original interval at $d$ equal subdivisions, then use the straight chord of the two **spatial maps** between successive poses. Reflect the half path by the same quarter exchange. The central comparison remains the entire actual central disk in all three cases. Archive 16572902102 SHA-256 86bffff9cfec0f1726306c575541e4d8e1d5d63684cf6d44ae354d5f272fcb01. pose-0.json SHA-256 c2954eb1cc8e2ffd5c8cc6c1067b8e1b7942c63e5d6f7d4620f10b3667f63624, pose-1.json SHA-256 874c6b94026b66ab22c412a2a1584ad72a769c11849f249395226c105dafe28e, pose-2.json SHA-256 4459deff0be79813e37ba4e1a792d69da6b8a78650094013212d00e295a0e009.

For local fraction $s$ the Gram form is
$$
 H(s)=(1-s)H_0+s H_1-s(1-s)D,
 \qquad D=(dY_1-dY_0)^T(dY_1-dY_0).
$$
Thus upper comparisons require only the nodes. On a subinterval $[u,v]$ the middle quadratic Bernstein control is
$$
 (1-(u+v)/2)H_0+((u+v)/2)H_1-((u+v)/2-uv)D .
$$
The interior knots are the average of neighboring middle controls on equal subintervals, by the derivative formula at a shared endpoint. Thus positivity of the lower difference at the two original ends and these middle controls suffices for the entire temporal interval at a fixed spatial sample. The following is numerical evidence at finite spatial nodes. There are four subintervals for lower controls and eight time visits per segment for the physical samples. The focal ratio uses .298.

|$d$|node peak|largest sampled lower-control deficit|sampled Gram peak|sampled focal ratio|
|---|---:|---:|---:|---:|
|1|.0094181|.0148605|.0148605|.991917|
|2|.0098915|.0100616|.0100296|.987902|
|4|.0098930|.0100075|.0099951|.992381|

The coarse maximum is near the waist. Subdividing once moves it to $v=.119087$, angle .082849 in the first half. The fixed center price remains around .01. The three samples of the initial radius stay below 1.48788. The scalar coefficient interpolants of the preceding calculations and this Cartesian interpolation have distinct intermediate images. Their geometry tests cannot be interchanged.
