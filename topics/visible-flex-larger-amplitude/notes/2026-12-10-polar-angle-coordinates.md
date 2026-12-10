# Polar curvature angle through both signs, physical position readouts, and changed resonant mothers

All four native budgets below are original completed floating trials. No closed flex, full-domain error certificate, or reach certificate is asserted. This record accompanies [R1580](../results/R1580-spectral-spacing-and-the-fourth-mode-gap.md).

## Whole-pole coordinate change

We use the curvature mass idea in the sister [R938 comparison](../../visible-flex-new-mechanism/results/R938-a-turning-angle-mass-coordinate-for-comparing-the-whole-true-Cauchy-development-to-the-certified-position.md). This application uses the normalized equations of [R1576](2026-12-10-full-static-polar-gc.md) including the positive pole, parabolic latitudes and negative waist. Keep its notation $B,c,\lambda,n,m$. For even $n>0$ and odd $m$ put
$$
 \mu=\langle n\rangle_q,\qquad
 \theta=\mu^{-1}\int_0^q n\,dq,\qquad p=1/n,\quad y=m/n,\quad p_0=\langle p\rangle_\theta=1/\mu.
$$
Write $h=\lambda p^2+y^2-\lambda$ and $T_\theta=h-\langle h\rangle_\theta$, $T(0)=0$. Integrating $B n_x=-m_q-c(l-\lambda n)$ gives $B\mu_x=-c\mu\langle h\rangle_\theta$ and, at fixed $q$, $B\theta_x=-p_0 y/p-cT$. In the new coordinates the two physical equations are
$$
 Bp_x=p_0 y_\theta+c(Tp_\theta+hp),\qquad
 By_x=-\lambda p_0 p_\theta+c[Ty_\theta+(1+\lambda+h)y].
$$
This is direct differentiation using $l=\lambda p+y^2/p$. No square root of the Gaussian curvature has been used. The pole is imposed by inverting $\theta=q+\sigma\sin(2q)/(2\sqrt{1+\sigma^2})$ on the true pole tensor. The target equator has $y=0$ and prescribed $\cos(2\theta)$ coefficient $-W$ in the radius $p$. This $W$ is different from the earlier coefficient in $n(q)$. For an actual once-turning closed waist $\mu=1$. The independent position reader inverts $q_\theta=p/p_0$ before meridional integration at **fixed material angle**, then differentiates physical positions, not the propagated frame.

## One nonlinear branch in six shape charts

[Mass solver](../scripts/polar-free/mass.py), run 48521503050. Source 077cde4c5fdbb01c011140935b99f6a56af32829, workflow larger-6b811939-mass-polar-branch.yml. MASS_GC 0..5 each read the actual saved last word 3 from 48518182592, ZIP 16388813408 under parent.zip. The six physical coefficient lists in the source use degrees through ten in x. Each uses three grids (32,9), (48,15), (62,21) and continuation from the actual reprojected state along the indicated five shape steps where applicable. The amplitude list is .48:.04:1.04, 18 Newton steps and 12 trial lengths per step maximum. All six finest grids accepted through .88; all failed at .92 under the positive-radius and step guards. The smaller waist radius is the central problem: at .88 the six largest sampled curvatures all exceed ten despite small held equation residuals.

[Material reader](../scripts/polar-free/world.py), run 48526408204. MASS_READER 0..5 each use their own corresponding mass ZIP as mass-origin.zip. Workflow larger-6b811939-mass-world.yml. Exactly five states per word; no correction. Grid 128 by 256. The R1409 full quarter shift and mirrored central diameter are sampled under the ideal symmetry assumptions, not certified as continuous extrema. Every sampled maximum of the material expression occurs at the equator, including the two strongest failed thickness states. The largest gap/D among rows with sampled CD below ten is .13746130 rounded up; .1880 is possible on this grid only at a severe curvature cost. The simple shift of an actual static solution has congruent images.

|word|W|sampled C|D|CD|gap/D|position Gram ss,sq,qq|
|---|---|---:|---:|---:|---:|---|
|2|0.56|2.849794|3.199040|9.116605|0.116631|4.801e-12,1.088e-12,4.803e-11|
|2|0.64|2.983725|3.199512|9.546466|0.133247|3.629e-12,3.039e-10,2.349e-8|
|2|0.72|3.987577|3.199383|12.757784|0.149875|3.445e-12,5.492e-8,3.913e-6|
|2|0.8|6.090897|3.198452|19.481443|0.166535|3.076e-12,3.671e-6,2.422e-4|
|2|0.88|13.023320|3.196962|41.635060|0.183222|2.228e-12,9.566e-5,5.644e-3|
|1|0.56|2.340833|3.419150|8.003659|0.109128|3.307e-12,9.802e-13,4.575e-12|
|1|0.64|2.909489|3.418516|9.946133|0.124720|3.150e-12,5.288e-11,4.563e-9|
|1|0.72|3.848214|3.417365|13.150752|0.140330|2.185e-12,1.547e-8,1.253e-6|
|1|0.8|5.692508|3.415376|19.442054|0.155980|1.821e-12,1.464e-6,1.120e-4|
|1|0.88|10.975345|3.412734|37.455936|0.171669|1.618e-12,4.977e-5,3.496e-3|
|4|0.56|3.017555|3.302793|9.966358|0.112966|2.524e-12,8.350e-13,4.598e-12|
|4|0.64|3.049185|3.306768|10.082945|0.128924|3.165e-12,5.561e-11,4.667e-9|
|4|0.72|3.864465|3.309988|12.791331|0.144867|3.426e-12,1.644e-8,1.298e-6|
|4|0.8|5.733154|3.312899|18.993361|0.160782|2.523e-12,1.561e-6,1.171e-4|
|4|0.88|11.145731|3.314993|36.948016|0.176700|2.667e-12,5.319e-5,3.660e-3|
|0|0.56|2.518258|3.234171|8.144479|0.115357|4.142e-12,9.004e-13,7.557e-12|
|0|0.64|2.940176|3.235647|9.513370|0.131749|3.666e-12,9.063e-11,7.151e-9|
|0|0.72|3.917177|3.236329|12.677274|0.148152|3.425e-12,2.491e-8,1.851e-6|
|0|0.8|5.884881|3.236609|19.047055|0.164556|2.916e-12,2.223e-6,1.550e-4|
|0|0.88|11.907778|3.236208|38.536050|0.180982|2.560e-12,7.071e-5,4.472e-3|
|5|0.56|2.961845|3.095209|9.167531|0.120514|3.853e-12,9.481e-13,1.141e-11|
|5|0.64|3.002469|3.100454|9.309015|0.137461|3.342e-12,1.425e-10,1.065e-8|
|5|0.72|3.995444|3.105408|12.407484|0.154351|2.560e-12,3.822e-8,2.685e-6|
|5|0.8|6.112791|3.109797|19.009540|0.171201|1.939e-12,3.278e-6,2.153e-4|
|5|0.88|13.166851|3.113709|40.997736|0.188014|1.534e-12,9.806e-5,5.795e-3|
|3|0.56|2.486465|3.329192|8.277917|0.112066|3.458e-12,1.039e-12,4.678e-12|
|3|0.64|2.917840|3.330967|9.719229|0.127981|2.874e-12,5.380e-11,4.739e-9|
|3|0.72|3.865817|3.332353|12.882268|0.143886|2.265e-12,1.591e-8,1.320e-6|
|3|0.8|5.738650|3.333163|19.127856|0.159792|1.842e-12,1.511e-6,1.189e-4|
|3|0.88|11.183503|3.333448|37.279628|0.175705|1.726e-12,5.134e-5,3.704e-3|

## Changing the true meridian to introduce another harmonic

[Spectral design](../scripts/polar-free/spectra.py), run 48526532067. SPECTRAL_WORD 0..7, five physical seeds each, three weights .3,3,25 with separate least-squares budgets 100,100,70. Workflow larger-6b811939-whole-eigen.yml. The code specifies every Bernstein degree, target diameter, random seed and pair of mode and eigenvalue index, including one control with the second harmonic alone and two three-mode sets. With $v=1-x^2$, $U=U(x^2)$, $b=v^{(j+1)/2}Z(x)$, the R1484 homogeneous equation becomes
$$
 -(v^{j+1} Z_x)_x + v^j[j(j+1)-(j^2-1)(v U_x)_x/U] Z=0 .
$$
On $[0,1]$ use even Jacobi polynomials of parameters $(j,j)$ normalized in $v^j dx$. The free diagonal is $(2i+j)(2i+j+1)$, by the Jacobi differential equation. Ritz matrices use 22 rows with 96-point quadrature and an independent 52-row, 180-point readout. The true whole diameter, support and principal curvature formulas of the rotational surface are sampled separately. For example word 0 seed 0 ended near D=2.930 and CD=8.665, but with higher-grid eigenvalues about 1.5e-8 and -2.9e-6. These are seeds only.

[Two independent waist data](../scripts/polar-free/pair.py), run 48527230827. PAIR_WORD 0..5 on (spectral word,seed) (0,0),(0,2),(1,4),(2,1),(6,0),(6,3), final-weight seed from the corresponding ZIP under seed.zip, mass word 0 ZIP under cont.zip. Workflow larger-6b811939-mix-two-four.yml. Vary the actual meridian along the two normalized roughness-weighted Ritz right-inverse directions. Prescribe the second and fourth radius coefficients as $-W$ and $b_4 W$ with $b_4=.18,.275,.35$. All three grids (28,7),(44,12),(56,17) use the literal 22 amplitudes, up to 21 Newton steps and 13 trial lengths, stopping each individual continuation on failure. Even the last accepted rows below can have substantial held GC errors. No resolved strong fit. None of these moving design coefficients is used as a time variation of a supposedly common metric.

|word|ratio|last accepted W, finest|held GC|sampled C|first failed W|
|---|---|---|---:|---:|---|
|3|0.18|0.15|3.54516e-1|3.725446|0.2|
|3|0.275|0.1|3.19554e-1|3.446174|0.15|
|3|0.35|0.06|4.87177e-2|3.174841|0.1|
|0|0.18|0.012|7.28019e-2|3.144886|0.03|
|0|0.275|0.012|1.53660e+0|3.235726|0.03|
|0|0.35|0.012|1.13034e+1|4.256136|0.03|
|2|0.18|0.06|2.37478e+0|3.300422|0.1|
|2|0.275|0.03|3.26293e-1|3.101171|0.06|
|2|0.35|0.03|1.66648e+0|3.258177|0.06|
|4|0.18|0.03|9.62424e-1|3.236815|0.06|
|4|0.275|0.012|1.20298e-1|2.977218|0.03|
|4|0.35|0.012|3.21398e-1|3.070072|0.03|
|5|0.18|0.15|4.84650e+0|5.713817|0.2|
|5|0.275|0.1|4.02325e+0|4.482979|0.15|
|5|0.35|0.06|6.11174e-1|4.118788|0.1|
|1|0.18|0.03|1.62761e+0|3.277789|0.06|
|1|0.275|0.012|8.12070e-2|3.160356|0.03|
|1|0.35|0.012|2.68246e-1|3.211552|0.03|

All scripts use Python 3.12, numpy 2.2.6 and scipy 1.15.3. The ZIP checks in each reader protect parent identity. The two attempted terminal workflow pushes before the material and spectral runs did not survive disconnection after non-fast-forwards (immediate rebase attempts); both paths still absent on recovery. Native publications below triggered the original budgets once.

### Run 48521503050, trigger 47e86cb2dccd491d2818de387d027f4cfc100076

Literal source SHA256 29097c508b5925de5d90819e5777ff4b5751f113262a654df1bda7bf292c7faa. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 2 149065120779 2026-12-10T10:06:31Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393015460 4649969 2ad55f21b0263d396a71e31aca6d9e595a74f82e416a6fd18c56a81ed4081602. mass.npz 676906 c2d2bf8de16bc95c99e842829295297ebbd87ea9e338cc48a3f27e7e48f97c5b; return.json 25380 3f3c5ae6613503afd56eff82986de1ee7f162066f368159e03ee19989a3e9522.
- 5 149065121388 2026-12-10T10:06:31Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393325367 4649821 be8b2d93085d6bbbfadcf0df3d9f593dbdb0775176351b6543a76616bca1520e. mass.npz 676869 3170c1d1157f47efe6e595fee8de99c5c0557b6385f2c9b6f4d49d1f325a40c2; return.json 25343 cd40dab3bbf513a6b3038867bc39503401c3eb4f184d3d68844a15114e05fb0b.
- 1 149065121434 2026-12-10T10:06:31Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393330328 4650286 07b7cc2173463937800551b6ca6245b44ab4b3e12a13d6c6a52aecd8c685bbc1. mass.npz 677614 a9391b61319437e9fe7c2796c03efcb44947a88d7b3a1282bc5831b9c2cf8564; return.json 25402 8b3812f20244d755a5736b75a13638c32359c78017fedf8c078958da5403604b.
- 0 149065121461 2026-12-10T10:06:30Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393635157 4460633 aea0d85af54920aabf4f8dfe2097cc44a7e8a6f4c67b2722700d2df43b7ef65e. mass.npz 488822 0dd3a9895e27983c9350c08f1d24a383a3c2db7831fc9f2da75108844648d864; return.json 18186 152cfb738fae8024525952b417754db46491d8bfb7622c4345b348ef43a35e5a.
- 4 149065121470 2026-12-10T10:06:31Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393765101 4650305 3139bf4400a4853269608356c4be2f65445fa40455ef035074b5a8b25e4f0ae9. mass.npz 677556 935b97f9d547c5ac54625715eb1fb50e9c49c2ea9744ab00f30fb511afba98a1; return.json 25388 3faebf447864820db351c34fc6f390828ae8c0f02fd202fa28e16961c8ef07aa.
- 3 149065121499 2026-12-10T10:06:31Z@335c898f2a102748e183b883c160db6f1cacdfd2. ZIP 16393305431 4650239 5e8cb236dfc1af6eb071e4bc47674946dcd4e9bc1c5fdcd741b1761302f6cdb9. mass.npz 677549 349cc4a0d9e8de870e851a431e7095294223c9979890116dfaed47d39225089a; return.json 25341 7f3b8729f110a340412b2e01b6c5c82e494d807a84a0f310ef1b0741b4d5730e.

### Run 48526408204, trigger 61dafd7ea74e38f26c817c72399f7a3101a1dcfa

Literal source SHA256 8d40ac078cd659e08b2074444195f740e97b10f4985d2d1191bc62dd326402ae. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 2 149082184424 2026-12-10T10:34:36Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16395810059 5343182 d97867cac2737fdbe78706eb2b7f7acf97c2a80c718cc27b511bb15256a2818b. actual-world.json 2619 1aba101b1b803e7f9b009a06b4991babaca8d9c47db5beb9052031f96d92e717.
- 1 149082184713 2026-12-10T10:34:40Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16394309332 5343808 4836c592ea225839b163de5f628d34b332700d8785e588ffff9c0e1d68e86764. actual-world.json 2621 757a5f198097350ce879e30535f417b75b9eb1c441cdb2510ad7ba0be36a0c71.
- 4 149082184742 2026-12-10T10:34:35Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16394064618 5343838 90df6fbc79600480497e07fb9f5675e00541f465c288e0cda51f3e45d1808660. actual-world.json 2627 d76718ee8ed9102f0572641e741e4e440f0e7ef8490a3008cd02d66470afe0f8.
- 0 149082184785 2026-12-10T10:34:36Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16395006669 4964472 b367d860fc089867cb6fa5fbb1f6abb9ead8571709b3a81ed54c1be84097b6db. actual-world.json 2614 694aa9aff43be964828e4f3672eb199be560c503aa85a30b4046faf99ddfe0ab.
- 5 149082184907 2026-12-10T10:34:36Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16395911029 5342908 e5fcbdc9e4146fee33a66bb0a6e856b50f481e96dbcdffef3eb26b4c55ed7499. actual-world.json 2618 f2a6880cf13e65cb2af6ecfbb72978f2ba6339fec113ab582156c2b9f5a8bd33.
- 3 149082184947 2026-12-10T10:34:35Z@dbcf96168c97baad06ea9fe3e54fbe3232e78372. ZIP 16396030033 5343699 e30e2bb2edd7b52fb18f1fcddde6fb2da116003cf607bf3b68caf6db37125836. actual-world.json 2624 e6ab8f8bcc2cfa0808778545c1cb52c97d91bd151f502e669d0a06f9780fab26.

### Run 48526532067, trigger 9eaf75102c3ec5a0ed3a3e2af04761af4a7fc56f

Literal source SHA256 a1163928bcd0bc4b852bcc21cfe71c53293bc17ecff653ce2df51cbad9b3a488. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 2 149082622078 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16395471517 6469 78076f96ff4a3c744157b036b39bd8a45637eef2a6bd8ae5fc7726ae77747447. eigen.json 4883 7c7ee5d2457182a4520f1c4831d182ca3f01141aa7508c549f74c5c5a8673b8b; eigen.npz 4803 b48198ca6507e5ab6d96f01b6f94fc8e7917ebc0d4eeaf0159be8122662dfe87.
- 7 149082622270 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16396330952 6675 f4e63ac5d480051982adc3066788fde998411795cb06134d72c9c7f533464e6a. eigen.json 4754 4693296a37d3a4c04d9b1f388c82b8b999719e4b730cd5e2a2bda8ccd39904b4; eigen.npz 4834 5ae4926fdf1f4ecef55aa799f5bfad07c2b3e7f2bd47a62dd18af0537503cb9c.
- 0 149082622389 2026-12-10T10:35:19Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16396435844 6149 4f1c966910787aa3a0ce1bdad6489c6b54a33c9db6da8a9367eb46a9e7b19bcc. eigen.json 4878 ab41f796d386e131cb87a455a38c2cc9a80d8597312ddaf6f453a4e69baf473a; eigen.npz 4325 fb69546a494296bc7621734ec5f7c99ee04cf2dd817431c35bc05d2eaeb10154.
- 3 149082622430 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16397295017 6973 a806a00cd0603608aadd8a127506484f20f0923f99e1eebde2e447992c3449eb. eigen.json 5571 6d2c3b7fc5164a7c5acd77919d81aa4daa9c613a16603a9bed8f616512f6357c; eigen.npz 4821 03cc31554a156bb35f282bfc48cccfc65501e7a532862869faa10792263392af.
- 6 149082622454 2026-12-10T10:35:22Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16395291679 7030 9b62a7a8f74feb0081d233093ff37c8a2fc4396940b07df385fefb947a6e265f. eigen.json 4939 25802240468a714372d00bdec8310638d78eca3b0e72f9767abc2ad48d7878f9; eigen.npz 5215 c7e48f4e1c5bc2758b33a4d437a5261a46cc9e17df77b6275c3e8c1125eac86e.
- 5 149082622455 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16397325017 6058 a9f46ec660f3630b75cd3923bb5406b3c26dc67faa2c8439f49b85eab7b4ecf2. eigen.json 4221 3d9685035fd030c37702554395de06d1f159c1b98701358bcfd681dc177bfdef; eigen.npz 4588 b3fd8319fabdcdad302ecfd19b65b6c58592d7817405527528414c7f739507b2.
- 4 149082622575 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16395491461 7497 a72c613b5bbc01bb81d353cf9af1501a9b5eee05d78706e9779989bac4b94212. eigen.json 5574 e8d6260147d61c94384a014bbece89cdba07fed1e5d92d238bd49c3a61df56d3; eigen.npz 5338 9ee82803ebcb44bad4cf53cfb58f4d2bd78d7e18701afda1954054023cb8e61d.
- 1 149082622608 2026-12-10T10:35:18Z@b111b4694ac42651fe1f9cc1c0886a8e599709de. ZIP 16394399289 6666 6ea3d5f9d336dc571425f2b249119e14cab7c90cdcd64fba4ccce2102f71ab7b. eigen.json 4962 e2793d64b28ffc97a77f6d6f5f83ce2357e0097b65be846f90a7eafff6af759c; eigen.npz 4840 203ed337b834d843ff9500a21ddec973e68dc0a9532b01180340303e3a3ea035.

### Run 48527230827, trigger 3479b779921459ee1b5ae8d194bba69454d5e31a

Literal source SHA256 66a1a43d21aff23129f3382e3eea6c4edfe4e79339e8e33636281a616f37ed76. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 3 149085060837 2026-12-10T10:39:22Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16398245573 4975282 d6857567f6901fc73823f43ccc9776c4cf0d24bd3b34cee921f7dd23a4c9edcf. mixture.json 28664 7f2a6bceabb73a96b855b798683a5c8a775cb05f5e0cd843602799c4e8bd5680; mixture.npz 495954 352a1628a3f16490773ea8041fb4ab8a03378dbc2283dbf0709931b250af97e0.
- 0 149085061114 2026-12-10T10:39:22Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16398180543 4728052 0014a88b6039f4416af0c91a5fc19922b68b2bc10255036c9acf0ce3979e3c72. mixture.json 14842 d7c81e7fb4e78573f5ff2b65840bbd7a1c1783269e110520705a521380330fbe; mixture.npz 251635 156fcde2c5cd1ba2eadd24530adca852ac03e5fcfaa915a07a3137b69acb5562.
- 2 149085061237 2026-12-10T10:39:22Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16398100589 4836499 a6b660ceb937c824c4f8b87d6b093b4272d4693855871676f7b7e319afb0a7df. mixture.json 20670 fcf0e9ef50cc79a3dd4d88e178e0bb7a3916f38e5b80b64155fac30c6aa9a991; mixture.npz 358167 24251e40ca78411b19152e689840ad158ea9a33eaa02718c228aeabdfb16be26.
- 4 149085061298 2026-12-10T10:39:21Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16397240728 4757635 d9ab99f06533ab764af89a0753a705705fdea797b6cd5a95cfe651876edc9f9b. mixture.json 16455 dd9edf710abe82ead698a49f85f7a87978b5e1ebb2c981a961d767b9068f2f16; mixture.npz 279200 d2f6e78847af2a9e93f7ebad63b4abe0d4b6dda2bbde2c6ac95c201ad0f03428.
- 5 149085061313 2026-12-10T10:39:22Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16395332219 4972707 925f4954bb9588894d9de27ac019fefca450887160debe325c1a9c5f7dcbb21d. mixture.json 28084 79840b97966b4dca544c8dc31d11e74d8da2efddb1470eb1e209227e06d14ce2; mixture.npz 492381 3a49ce50e14ee28b1cfa2bbdbcdb8c6a0e7e4f61cdf39d757748e53283efe473.
- 1 149085061315 2026-12-10T10:39:22Z@595a723ba4286fa7f248d0f49bc997ed0867de2e. ZIP 16396476470 4752138 3a465923d3926bfcaff47d64db35d535fc6e69597dc8bf7821e1ee35a088132b. mixture.json 15983 b513fa832e76c1c9bf3db85864bdccccf7c2dca926a7be7c593a99a0db39aa71; mixture.npz 275559 d00aede845679ae9a4e0c47f34624ce73e5646aad9dda86ca78d1cf1f5720d9f.
