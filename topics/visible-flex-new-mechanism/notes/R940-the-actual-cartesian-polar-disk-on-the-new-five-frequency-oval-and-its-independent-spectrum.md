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
