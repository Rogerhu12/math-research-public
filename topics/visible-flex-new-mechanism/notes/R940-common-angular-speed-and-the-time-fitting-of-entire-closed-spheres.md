# Common angular speed and the time fitting of entire closed spheres

**Numerical experiments.** The target is the metric of the actual central time. Use [the common-speed normalization](../results/R940-exact-common-angular-speed-by-a-C2-retraction-on-the-entire-sphere-movie.md) in a direct tangent chart with cosine polynomials in the polar variable and Chebyshev polynomials in signed time. The reported gap is the difference of the two opposed half-chords on the initial waist. The time-reflected last pose interchanges them, so this is a marked lower test. Amplitude divides this sampled gap by twice the largest sampled radius of the initial pose. No sampling result here certifies reach or continuous-domain error.

## Three fixed mirrors

[First script](../scripts/r940_common_angular_speed_and_a_whole_movie_of_spheres_with_the_middle_pose_metric.py), [run 49217794373](https://github.com/Rogerhu12/math-research-public/actions/runs/49217794373), job 151412176424. The fourth argument selects the [prescribed waist](../results/R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md) at the last target $3.039$ when set to one with eight harmonics. In that case the equatorial transverse speed is still free. The first and third tests vary the waist and its speed. All three use the same angular line element at all times in the exact ansatz. The angular primitive on each sampled grid uses trigonometric interpolation. The finer grid uses 52 polar points and 14 nonnegative time values.

| Parameters | Amplitude | Peak curvature | ppm | Final pose ppm | SHA-256 of final state |
|---|---:|---:|---:|---:|---|
| 9 6 2 0 24 .9 .45 | 0.304705 | 1.039457 | 42723.37 | 23159.84 | b45088f2d916b15e98962a29d108277eb4c3fbf62b8cd422d6bdc2033ec03c43 |
| 9 8 2 1 24 .9 .45 | 0.303545 | 1.094149 | 60632.47 | 60632.47 | e1096ccb4ca897772e3c32133730db2c68f9767d377ac92355de15f0cb1bce00 |
| 9 6 2 0 24 1.3 .47 | 0.304697 | 1.030245 | 43394.40 | 21611.67 | 61c1714ebec37605e1a2894723bd1617a1c39c628dc8809a27f2804965d123ed |

The largest spectral errors on the finer grids for both free waists occur in the interior time interval. All three experiments fail both curvature and spectral tests.

## The static vertical test

The separate [vertical chord script](../scripts/r940_the_reflected_vertical_chord_at_a_free_latitude_from_a_two_three_resonance.py) had no visible run from its first push, so the job above also ran parameters $1,12,9,36,1$. At target $3.025$ with a fifth-turn chord, it reached gap $3.00005$, amplitude $.29755$, peak $1.26736$ and $392307$ ppm, with the sampled reflected rolling constraint violated by $.12629$. Its final state SHA-256 was b42ffcd6b87926707dce2374f93fc2a91eecfefbf454226df090535beb68b96c. This uses the limiting block shape of the [two-three theorem](../results/R940-an-exact-thick-two-three-resonance-and-a-mixed-vertical-chord-at-one-fifth-of-a-turn.md) as initialization. The large deformation solve changes the profile.

## Half turn and exchange between opposite times

Now retain the horizontal mirror and the half turn, with exchange of the horizontal axes between $a$ and $-a$. Neither vertical mirror is imposed on all times. For tangent longitude correction $\eta$ and inclination $\beta$ allow cosine as well as sine coefficients of order $2j$. They have time parity $(-1)^{j+1}$ and $(-1)^j$, respectively. A constant longitude correction can be odd in time. To close the vertical component use
$$
  \beta_{\rm new}=\beta-\arg\int W\exp(i\beta)\,dq
$$
with the first and second meridian derivatives of that scalar adjustment. The input is restricted to the chart where the integral does not vanish. The shared speed is symmetric under $q\mapsto\pi/2-q$ but can contain $\sin((4j+2)q)$. The starting third parameter of the polar seed correction introduces a second angular mode of the opposite phase at central time.

[Second script](../scripts/r940_a_half_turn_and_one_angular_speed_at_all_times_without_meridian_mirrors.py), [run 49218560543](https://github.com/Rogerhu12/math-research-public/actions/runs/49218560543), job 151414617728. The last three parameters are the curvature scale, optical phase and opposite-phase coefficient. The final target was again $3.039$.

| Parameters | Amplitude | Peak curvature | ppm | Final pose ppm | SHA-256 of final state |
|---|---:|---:|---:|---:|---|
| 8 4 2 24 .9 .45 .5 | 0.304600 | 1.052395 | 43432.52 | 23400.56 | b7b54675a11704b465d3be7316f040a2f4a6e49e5137db1bd42c72f9ec076969 |
| 8 4 2 24 .9 .45 1 | 0.304566 | 1.053265 | 43370.59 | 23220.69 | a0936238701bd3990a0d7c6b86e63bd344464c00f661d7cb49a514f6482520c5 |
| 8 4 2 24 1.3 .47 1 | 0.304729 | 1.039991 | 43624.91 | 21612.27 | f697ec96a5290a15edd34ec411980566e7f0cb37fd09b30e4c51016d2e22e5e2 |

At the final finer-grid tests the normalized modulus of the complex mean in the inclination correction exceeds $.972$ for all three runs. Thus loss of this chart was not the observed obstacle. The Gram error peaks in the interior and differs little from the earlier three-mirror fit.

## Normalizing the actual seventeen poses

The next input uses the thirteen layers of the coupled seventeen poses and the old arclength-oval fields. Let the physical derivative in the radial variable be $\partial_s$, let $\Lambda=C(1-v)$, and write the normalized jets
$$
 F,\quad V=F_s,\quad W=F_q/\Lambda,\quad B=F_{ss},\quad
 C_1=F_{sq}/\Lambda,\quad D=F_{qq}/\Lambda^2 .
$$
For $P(W_0,W)=|W_0|W/|W|$ and $\mathbf L=(L_0,L)$ with subscript zero at the middle pose, [the numerical projection script](../scripts/r940_two_jets_of_the_common_angular_speed_on_the_seventeen_position_movie.py) evaluates
$$
 \begin{aligned}
    W^*&=P,\qquad C_1^*=DP[\mathbf C_1],\qquad D^*=DP[\mathbf D],\\
    F^*&=F+\Lambda\mathcal I(W^*-W),\qquad
    V^*=V+\Lambda\mathcal I(C_1^*-C_1),\\
    B^*&=DP[\mathbf B]+\langle B-DP[\mathbf B]\rangle
       +\Lambda\mathcal I\left(D^2P[\mathbf C_1,\mathbf C_1]-D^2P[\mathbf D,\mathbf B]\right).
 \end{aligned}
$$
The last formula uses angular integration by parts in the retraction proof. All powers of $\Lambda$ follow from homogeneity, so no derivative through third order is needed. This is a physical position change at every sampled time, with the entire original middle tensor used for comparison. The cubic time spline through the available poses uses their signed integer indices, with the other half obtained by exchanging axes.

[Run 49218891422](https://github.com/Rogerhu12/math-research-public/actions/runs/49218891422), job 151415659442, with [the source at 38cd6056](https://github.com/Rogerhu12/math-research-public/blob/38cd605620a063a08ef1e05b47cf53036343a234/topics/visible-flex-new-mechanism/scripts/r940_two_jets_of_the_common_angular_speed_on_the_seventeen_position_movie.py). The pinned geometry module and parameters are from 7d10aa45a61f4cafab77267db5e03f5d0b8532a3, the restored inputs from artifacts 16600086573 and 16711242844, with file hashes in the workflow. The summary hashes of the ordered chunk measurements in little-endian doubles are as follows.

| Quadrant intervals, radial offsets, time subdivisions | SHA-256 |
|---|---|
| 256 2 2 | 77d4bea7c8586edc5177df40b1dd8d600c6ecc8cc4c82105b5b4e5f3a9a2fe4d |
| 640 3 4 | 73c44a89371879485e40d7fedb6fb9de55f2394dac9e23b29654b1bf5439f4a3 |

Below are the finer grid samples. Focal here includes the nominal rolling radius as a factor. The comparison tensor is the actual middle, so these numbers are distinct from a simultaneous optimized target test.

| Subset | Original ppm | Normalized ppm | Original focal | Normalized focal |
|---|---:|---:|---:|---:|
| Endpoint | 38.55 | 1176.19 | 1.00510 | 1.17935 |
| Pose knots | 39.35 | 1676.92 | 1.01843 | 1.17935 |
| Inside time links | 23657.06 | 16482.47 | 1.29082 | 1.32589 |

The projected endpoint chord gap is $.89648948$ and the endpoint maximum sampled radius $1.49318743$. The angular coefficient is recovered to rounding on both grids. The large errors in the remaining components and the focal failures render this projection insufficient. In particular a small Cartesian Gram defect does not imply that the change of its angular derivative used in the projection is small in a twice-differentiated norm.

## Real interpolation with the actual signed gap

The phase indices for these nine representatives are $0,2,4,7,9,12,14,16,18$, while the initial half-chord gaps were approximately $0,.12313,.24579,.37672,.51468,.58985,.66606,.74269,.89649$. The next run compares a spline in the actual gap with a full-span physical polynomial on each interval. The polynomial is a weighted affine combination of all seventeen poses with signed gap exactly linear along the interval and fixed end poses. In the orthonormal coordinates of the central tensor each Gram difference is linear in the sixteen noncentral coefficients and their pairwise products. Streaming QR compresses the quadratic loss on that list of monomials. A degree $d$ physical interpolation gives squared Frobenius error of degree at most $4d$, so $2d+1$ Gauss points integrate this **sampled-space** time objective exactly, up to arithmetic. This uses a finite span as an initial approximation only. An exact nonrigid motion cannot be sought entirely in that span.

[Run 49219397996](https://github.com/Rogerhu12/math-research-public/actions/runs/49219397996), job 151417290176, [script](https://github.com/Rogerhu12/math-research-public/blob/669c453d393fbbc0476433e5183dda105c2936bc/topics/visible-flex-new-mechanism/scripts/r940_two_jets_of_the_common_angular_speed_on_the_seventeen_position_movie.py), same pinned geometry and input archives. The training grid has 96 intervals per quadrant, offsets $0,.55$ in each of 198 radial intervals. Validation uses $432,3,6$ for angular intervals, radial offsets and time subdivisions. The cubic spline in the true gap gives maximum $44525.77$ ppm between knots, worse than the index spline. Independent whole-span polynomial fits on each link reduce this to $21769.54$ ppm for cubics and $21772.16$ ppm for quintics. Their focal products reached $1.60157$ and $1.64098$. Largest spectral errors occur on the link next to the endpoint. SHA-256 of the two ordered sets of control matrices is b01e3a00f97a056bbe9584ef0f820985d9359af88b610e4d7e22578623661761.

## Real positions on the 142-piece motion

Proceed to [the original 142 pieces](../results/R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), restoring the actual short-link and port corrections on the 28 independent cubic segments and the 43 affine segments with both local repairs. Each physical trace is checked against the same genuine middle tensor. In addition to the whole common angular speed, test a physical angular correction at each link interpolating the squared angular speeds of its two end poses affinely. In the jet formula for $P$ above replace the middle position inside the first argument by the six-vector $(\sqrt{1-a}\,X,\sqrt a\,Z)$ for the two endpoint maps $X,Z$ of the link at local time $a$. This keeps the actual end positions and changes the intervening motion, with no third spatial derivative needed. The comparison tensor still uses the actual middle of the entire original movie.


[Run 49220123414](https://github.com/Rogerhu12/math-research-public/actions/runs/49220123414), job 151419587646, [script](https://github.com/Rogerhu12/math-research-public/blob/ab704c30051ab34ecd69e6ed4bf2df7ce5f1b8b0/topics/visible-flex-new-mechanism/scripts/r940_common_angular_speed_on_the_hundred_and_forty_two_real_pieces.py). The [workflow](https://github.com/Rogerhu12/math-research-public/blob/ab704c30051ab34ecd69e6ed4bf2df7ce5f1b8b0/.github/workflows/angular-projection-at-seventeen-spheres.yml) pins the geometry and both parameter snapshots and verifies the eight input archives. SHA-256 of the ordered sampled metrics in radial blocks of up to 40 intervals, for (angular intervals per quadrant, offsets per radial interval, subdivisions of each time link) equal to (240,2,2) and (480,3,3), respectively, is bb658d9e80e18c5addc006901f14877b0d3ab68c821f692e01ada12eaeb6886e and d90cbeb82631394c9306b993dd7698ea2efb9a23b6070958cbb794cb1819a2c0. The two base reconstructions agree on the shared nodes 2 and 18. The second half follows by axis exchange and reversal of time.

| First half, fine sample | Original ppm | Common ppm | Between ends ppm | Original focal product | Common focal product | Between ends focal product |
|---|---:|---:|---:|---:|---:|---:|
| 43 affine links | 100.286 | 1904.199 | 102.753 | .997931 | 1.213121 | .997931 |
| 28 cubic links | 88.730 | 1847.124 | 234.655 | .995682 | 1.030259 | .995690 |

Here “common” matches the middle angular metric to absolute relative error under $1.2\cdot10^{-15}$ on the fine sample. The initial waist gap changes from $.8964855613$ to $.8964870795$. The mixed component alone reaches $1575.94$ ppm on the affine links and $1663.57$ ppm on the cubics. With the ends fixed, the coarse result on the cubic links reaches $251.99$ ppm at local time $.5$ on zero-based link 14, a time missing on the finer sample. Thus neither replacement gives an improvement. These are direct samples of the physical two-jets and the primitive is evaluated by Fourier quadrature. They leave the existing interval proof for the original motion unchanged.


## Recompute the Gram square in a full Cartesian step

The old physical positions $Y$ have three mirror symmetries. Use cubic spline corrections in the physical Cartesian components and three additional height controls at the pole, as in the pinned geometry module. Form $A=dY$ and $B(x)=d(\delta Y(x))$ in an orthonormal frame for the fixed middle. Write
$$
 E=A^TA-I,\qquad Jx=A^TB(x)+B(x)^TA,\qquad Q(x)=B(x)^TB(x).
$$
Represent symmetric matrices by the two diagonal entries and $\sqrt{2}$ times the off-diagonal entry. Use the geometry module's linearized focal, height and cylinder rows $W x+k$, with the initial mark and outside radius rows only at the initial pose. With $S$ the derivative regularizer, reuse the factor of $H=J^TJ+W^TW+\mu S$ plus the module's initial rows through a full batch. The initial data are $z=E$, $q=k$, $x=0$. At each inner iteration set $p$ to the spectral clipping of $z$ and $r$ to the one-sided clipping of $q$. Then compute
$$
 x'=H^{-1}\{J^T(2p-z-E-Q(x))+W^T(2r-q-k)\},
$$
and add $1.57(E+Jx'+Q(x')-p)$ to $z$ and $1.57(k+Wx'-r)$ to $q$. This retains a fixed sparse solve while updating the exact physical strain at every step. The focal rows still use a linearization. The algorithm is a trial and has no convergence assertion. Every line search evaluates the actual second fundamental form.

At four times on the first half take separate spatial fits using 144 angular intervals per quadrant and two offsets per radial span. Test the new positions on 384 angular intervals and four offsets. The first and second levels have 40 and 64 angular spline intervals and use the second and third radial meshes of the original cubic construction. One unit of the sample index below equals half a link. Thus 75 is the midpoint of zero-based affine link 37, 87 the first cubic midpoint, and 139 the midpoint of the next-to-last cubic link.

[Run 49221159232](https://github.com/Rogerhu12/math-research-public/actions/runs/49221159232), job 151422872584, [script](https://github.com/Rogerhu12/math-research-public/blob/24217e118aaccf69abe67b2389243efe3d0faeeb/topics/visible-flex-new-mechanism/scripts/r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion.py), arguments 0 75 87 139, geometry pins and hashes unchanged from the preceding run. SHA-256 of the accepted coefficient increments in order is 075aa727260255561ccf7c3695d49901cbebac632962559f80bf727d294d9468.

| Index | Original ppm | First level ppm | Second level ppm | Second focal product |
|---:|---:|---:|---:|---:|
| 0 | 95.9894 | 95.9894 | 95.9894 | .994679 |
| 75 | 98.1933 | 98.1933 | 98.1334 | .993718 |
| 87 | 82.7467 | 82.7243 | 82.7243 | .993937 |
| 139 | 35.9786 | 35.0892 | 35.0882 | .985104 |

No step was accepted at the initial pose. The largest improvement is $0.8904$ ppm at index 139. This fits individual poses, with no assertion for the intermediate times. The next trial moves the active constraints to the actual peaks on the larger validation grid.

## Fine-grid constraints with a sparse dual stress

[Run 49221911357](https://github.com/Rogerhu12/math-research-public/actions/runs/49221911357), job 151425238345, [script](https://github.com/Rogerhu12/math-research-public/blob/52e16ce1b784965c56f59280f680b1ddb821d4ed/topics/visible-flex-new-mechanism/scripts/r940_adaptive_dual_of_the_fine_physical_gram_peaks_in_the_142_piece_movie.py), same four indices 0 75 87 139, geometry and archive hashes. SHA-256 of the accepted increments including zero steps is c365eb700bbdaf95786b0faff8614d7273a64f661a960ab60dfa383efbbc58a6.

Use the larger grid of 384 angular intervals and four offsets **inside** the solve. Every signed principal value above $\rho$ on this grid selects its own linear constraint, with negative eigenvalues using the negative sign. Let $c$ be the excess in ppm and $W$ the derivative of the signed eigenvalue along its current principal vector. In units of one millionth of the physical length unit for the coefficients, the linearized excess at the selected rows is $c+Wx$. Form a sparse regularizer $H$ on the 128 by two-offset grid from the previous metric and focal rows and the derivative regularizer. Minimize
$$
 \tfrac12 z^T(WH^{-1}W^T+\sigma I)z-c^Tz,\qquad z\ge0,
 \qquad x=-H^{-1}W^Tz.
$$
Use the script's two levels of spatial meshes and three thresholds per level. Recompute the entire actual metric and actual second fundamental form before accepting any step. The middle map stays fixed.

| Index | Original ppm | First level ppm | Second level ppm | Second focal product |
|---:|---:|---:|---:|---:|
| 0 | 95.9894 | 91.4392 | 90.3545 | .995063 |
| 75 | 98.1933 | 93.3197 | 87.7492 | .993716 |
| 87 | 82.7467 | 78.6757 | 74.0141 | .993846 |
| 139 | 35.9786 | 34.2629 | 32.8347 | .985163 |

The four sampled peaks improve. At the initial pose over sixty thousand active rows already enter the first second-level solve. This approach has not appreciably reduced the broad RMS error there. The table is a fitting-grid test at four poses. Next, share the corrections between the adjoining links and check the resulting entire motion on a different grid.


## A continuous change of the original motion

[Run 49222296314](https://github.com/Rogerhu12/math-research-public/actions/runs/49222296314), job 151426488164, [script](https://github.com/Rogerhu12/math-research-public/blob/a75b4dac947931616abb50cc897fbf6da44b0f82/topics/visible-flex-new-mechanism/scripts/r940_dyadic_cartesian_pulses_on_the_whole_fixed_middle_motion.py), arguments 2 64 2 90 1, same geometry and archives. SHA-256 of the final first-half coefficients eb3490cb3767f8ed12876823255db5ba59b64fcd01f86e2c0d25e071cf67bbbc, SHA-256 of the ordered validation measures 21020a78d5abac98e7a0a0013ce7a30d156dd9e6aed079ea1cd26b98a6440daa.

Use the third radial control mesh of the cubic construction with 64 angular spline intervals, and the same three physical pole coefficients. Fit each vertex shared by two consecutive segments. Insert midpoints, using linear interpolation for the first guess and correcting at the new sites. Repeat at the quarter sites. The middle has exactly zero correction. Extend the coefficients by linear interpolation in each quarter-link and by exchange of axes and reversal of time. This is a spatially $C^2$ field continuous in that topology. Each change on the original affine pieces remains affine on every quarter. Each change on a cubic retains degree at most three. The comparison metric is still the original middle.

There were 18 active vertices, 17 active midpoints and 12 active quarter sites on the 384 by four-offset fitting grid at threshold 90 ppm. The highest retained error there on the activated sites was 90.575 ppm. Independent checks use 480 angular intervals, five radial offsets and eight equal time subdivisions per link.

| First half | Old ppm | New ppm | Worst new time in link units | Focal product | Maximum change of position |
|---|---:|---:|---:|---:|---:|
| Affine | 102.474 | 99.778 | 35.5 | .997931 | .000016320 |
| Cubic | 90.198 | 90.198 | 43.75 | .998563 | 0 |

The sampled initial gap is $.8964603263$, the initial outer radius $1.493204931$. No cubic site was changed. On this independent check the affine maximum moved from 37.75 to 35.5. The missed spatial peaks are significant, and the numbers do not provide an interval estimate. The old 106 ppm bound still applies to the old positions. Next, increase the material resolution of the active test on each original segment.

## Densifying the spatial constraints on the same continuous construction

[Run 49223053877](https://github.com/Rogerhu12/math-research-public/actions/runs/49223053877), job 151428888211, [script](https://github.com/Rogerhu12/math-research-public/blob/04f89271d3a1de88f595a3d9cd42253c3774d334/topics/visible-flex-new-mechanism/scripts/r940_refining_the_material_sites_of_all_continuous_cartesian_controls.py), arguments 2 64 2 89 1, same inputs and coordinate convention. SHA-256 of the ordered coefficients c9160ef3846a46985f609268c822429cfa9bff69a4ffaf61f992416e6b57fced. The transient [archive 16722417192](https://github.com/Rogerhu12/math-research-public/actions/runs/49223053877/artifacts/16722417192) has SHA-256 ec53344e767599b3ff0b508c42dead442fc5da033c4bbca22ffa204822e265ac, file pulse.npz e3bef3ee0ad54b555a4af7213d7f8250a9ca7ee9600401e7851f94fa490ac3f7. The ordered validation measures have SHA-256 6849d87c66fbf86c7e2c06633bc6caa49e0564490c55553a189ed0d59253921f.

Use 720 angular intervals per quadrant and seven radial offsets to fit, 960 and nine respectively to check. There are still eight time subdivisions on the validation grid. In each inner step increase the requested clipping threshold to at least the 9000th largest pointwise absolute spectral residual, subject to staying below the maximum. This limits the number of rows on the broader plateaux. Twenty vertices, twenty-two midpoints and twenty-five quarter sites activate the correction process. The retained maxima at those three stages are 90.538, 95.060 and 94.513 ppm. The threshold 89 is a trigger only.

On the new validation grid the original affine maximum is 101.851 ppm at 37.75 and the new maximum 97.390 ppm at 37.875. The focal product there across all affine samples is at most .998521. The largest physical change of position sampled is .000021355 at time .25. The sampled initial gap and outer radius are .896464673 and 1.493213541. The cubics again have zero corrections, sampled maximum 90.199 ppm and focal product at most .998563. This new test improves the physical affine motion on its own comparison grid. It leaves the broad error at the original middle metric unresolved. No interval bounds on the new motion are inferred from these samples.
