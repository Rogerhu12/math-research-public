

# A fixed physical center on spatially enlarged material disks

**Numerical evidence.** This continues the [nineteen-control construction and its new midpoint fields](./R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#thirty-seven-actual-controls-at-a-single-frozen-central-metric). The comparison is kept fixed through these spatial inclusions unless a new source is explicitly specified.

## The same fixed center with nine inserted radial knots and 32,886 Cartesian variables

[script](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48880689466 starts from the second 37-control field, retaining the 68-step central form. Archive 16573706414 SHA-256 fbc39fba492499f8bc633e49913ee0488f942fdebbf482255698902af13a2aa1. half-0.npz SHA-256 63050f688650220144eefe103dbfd7b946be55a9b70d9390d78fac248f2854b1, half-1.npz SHA-256 df785c2ca8347dd805369d9bdc535fc63919d32936eb0d10131c2c38964468c0. The knot insertion operator acts on the ordinary radial quintics padded by three zeros at each end. The modified acceleration columns use exactly the third and third-from-last clamped quintics with their original support. Neither support is subdivided. Extending the ordinary angular block by seven zero coefficients per coordinate therefore includes every old physical pose, and the fixed center in particular. The solver varies only the 18 off-center controls and extends their exchange images algebraically. There are $18\cdot3\cdot29\cdot21=32886$ variables. The maximum over the five best directional derivative differences is below $5.48\cdot10^{-9}$.

|steps at this resolution|181-time peak relative to the frozen form|free common price on that grid|focal ratio at .299|maximum initial radius|
|---|---:|---:|---:|---:|
|2040|.00576834|.00529462 to .00529465|1.008443|1.491087|
|2810|.00583067|.00537577 to .00537580|.994996|1.491159|

The independent test uses 103 staggered angles in the first quadrant plus both axes, seven radial sites per span and two collar sites. At 2,810 steps the worst metric sample is at $(t,v,\phi)=(0,.158074,.1257552)$. The strongest free comparison pair uses $t=142/180,1$. The focal maximum is at $(35/180,.002936,.110505)$. The cylinder margin is .17947 or larger, the divided height derivative exceeds .08515 and the area factor exceeds .91426. At $179/180$ the sampled half-chord change is .89508765, against .6 times the sampled initial maximum radius of about .8946951. The first waist harmonic there has magnitude 1.25431740 compared with 1.26161075 initially. The last refinement restored finite focal feasibility but raised both sampled metric errors slightly. This is not sustained fixed-data convergence. The actual physical time interpolants need separate checks.

## Physical chords of the larger 37-control family

[script](https://github.com/Rogerhu12/math-research-public/blob/04392bb5fec642c9557f1d04f87e006c79e8950f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/04392bb5fec642c9557f1d04f87e006c79e8950f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48884782740 uses the last spatially enlarged field above. As in [the original chord test](./R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#straight-interpolation-of-actual-positions-at-a-single-frozen-central-metric), keep the actual central form, subdivide each coefficient segment into $d$ equal pieces and connect the resulting **positions** by straight chords. Use five equal Bernstein pieces for the time lower controls and seven actual time visits per segment. The physical checks below use .2984 as tube radius. Archive 16573826352 SHA-256 4682cb99586ca498625f9c18674e47bf41dbbd80259ea1aa97f386d1bf8162c4. pose-0.json SHA-256 934663f0afe37239d863a6745c045cf172eb215de808b67d88744283af286a30, pose-1.json SHA-256 32607e7f272a6927ba8dc8367d8640128efd6009a7792c9b1c150a8c26a2b8ee, pose-2.json SHA-256 b1bbf69b013ff5840fc668395a7a5025c092ddd468fb4947111c84cb51e77f86.

|$d$|node peak|worst lower middle control deficit|actual peak|focal ratio|initial radius|
|---|---:|---:|---:|---:|---:|
|1|.00585851|.00531989|.00585851|.988348|1.491173|
|2|.00585896|.00521029|.00585896|.993440|1.491201|
|3|.00586003|.00525261|.00586003|.991276|1.491196|

All three grids put the largest sampled Gram discrepancy at the initial pose, on the symmetry axis near $v=.033$. The finer focal check shifts the largest sample from an intermediate latitude to $v=.003032$ at $t=7/36$. Thus time refinement alone leaves a real initial discrepancy to remove. These are finite tests with independent angular and radial locations.

## A separate inward knot continuation of the fourth marked pair

For comparison the independent [nonlinear solve with 10,858 variables](https://github.com/Rogerhu12/math-research-public/blob/88313ba16f5182fe23cf1411e51693b24af7b405/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/88313ba16f5182fe23cf1411e51693b24af7b405/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48875717332 inserted four new interior knots in the 75-step fourth physical pair while leaving the waist variables free. Archive 16573556602 SHA-256 a46f63ff5758c15cdc246c3278263920493a7fcbd66afe39d5d44b4b63ad7f1d. pair-0.npz SHA-256 bd0ee19c4c09bc3169cdfa8193af0fa2415234ec0bd17660249ed975bd99158e, pair-1.npz SHA-256 b1351458faefe74381c8f5f594dafa6e4319c7be7a38f3c2b9d941c334cdea8e. At step 21 the 241 and 349 grids returned 1.05487 and 1.07949 ppm, and at step 48 they returned .99657 and 1.02731 ppm. The last fine peak is at $(v,\phi)=(.13854939,3.13413925)$. Its sampled focal ratio is .978457 at .299 and the half-chord difference is .89977614. This particular continuation does not pass the independent fine test. It is distinct from the [enlarged 0.81 ppm pair](../results/R940-enlarged-cartesian-fields-give-a-whole-sphere-0-81-ppm-tensor-window-on-the-two-marked-ends.md).

## The two center equations in actual disk coordinates

[script](https://github.com/Rogerhu12/math-research-public/blob/e54071e24e312cc3cafeddeb18c3d3b083c3c182/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e54071e24e312cc3cafeddeb18c3d3b083c3c182/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48891704181 returns center-response.npz SHA-256 b9302b7d3054dfc7b2beda6df83562dcc4174d6f8f280817e141a3ca63442550 in archive 16578246314 SHA-256 120f6bb1816c23c9821d45209e8bcb7814c110576928b82a510c3d4602e76d65. Use the exact same input half-1.npz as in [the proved 36-chord motion](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md), not the output of a reoptimized center. The independent tests here use the analytic disk formula at varied coefficients, not the chords.

For $P$ the quarter shift with inverse space rotation, split the 1,837 active coefficients at the central disk $c$ into 904 odd and 933 even coordinates. Center the log polar eigenvalue at $\tfrac12\log K$. For a proposed local curve $c+s x+s^2 y$ use odd $x$ and even $y$. At $s=0$ let $D$ denote the physical two-column frame, $L=D'$ its coefficient derivative and $A u=\operatorname{sym}(D^TLu)$ with symmetrization by averaging. The coefficients of orders one and two in the full Gram are
$$
 2Ax,\qquad 2Ay+(Lx)^TLx+\operatorname{sym}\big(D^T D''[x,x]\big).
$$
The last term includes the differentiated arclength primitive, normal acceleration and polar Hessian. Free Cartesian columns are linear. For the primitive take the directional complex step on its **first** derivative. Stack symmetric matrices as two diagonal entries and $\sqrt2$ times the off-diagonal entry.

Use 9,747 training sites. With $H=L^TL+10^{-6}nI$ and $n$ the number of sites, minimize $\|Ax\|^2+\lambda x^T H x$ at unit prescribed first-harmonic rate scaled to $1.2616107488277093$. The four values of $\lambda$ range from $10^{-9}$ through $10^{-3}$. Include the actual odd middle difference and the end difference normalized to that same rate, plus 14 low generalized strain modes at zero first harmonic. This gives a 20-dimensional space. Project the polarized quadratic source onto the even columns with $10^{-10}H$ regularization. The remaining nonlinear fit minimizes the sum of squared first-order and weighted squared second-order prices, with the amplitude row fixed. The two actual differences in the first three rows below are also tested before normalizing. For the neighboring pair the actual central first rate is $2.48283181117$. Its even term is the symmetric second difference divided by $2(1/18)^2$.

The independent grid has 23,100 sites. Columns one and two after the label are peak spectral norms of the corresponding **coefficients**, relative to the central metric. The last two columns evaluate the nonlinear disk itself, with tube test radius .2984.

|choice|first|second|true Gram error at $s=1/18$|focal ratio there|
|---|---:|---:|---:|---:|
|actual_near|0.080413054|0.79219948|0.0016956258|0.96439336|
|project_near|0.080413054|0.13315273|0.0045212810|1.7031636|
|project_end|0.25700376|0.034290849|0.014249377|0.99743762|
|first|0.042145858|0.17169857|0.0026926017|1.3153856|
|w0.003|0.042145130|0.17161258|0.0026924291|1.3151981|
|w0.01|0.042137928|0.17076426|0.0026907209|1.3133310|
|w0.03|0.042085193|0.16460326|0.0026779842|1.2987509|
|w0.1|0.042034431|0.13896379|0.0026532248|1.2275968|
|w0.2|0.043045042|0.11812130|0.0026955708|1.2113958|
|w0.5|0.047660392|0.084864141|0.0028648728|1.2119617|
|w1|0.054292291|0.055237670|0.0031387935|1.2092633|

The actual quadratic in the coefficients recovers the neighboring pose at $s=1/18$ but has a focal sample above 1.071 at $s=.02$. This does not contradict the tube for the motion affine in **positions**. Replacing just this even acceleration by its least-squares projection drops the second coefficient from .7922 to .1332 while the focal ratio at the neighboring time goes above 1.70. For weight .1 the first coefficient peaks at $v=.1569208$, and the second also peaks on this latitude. The lower second-order price does not suffice for the physical tube. This motivates the next fits in which the center itself varies with all the controls and the focal derivatives enter their common preconditioner. No infimum over all smooth center deformations is claimed.

## Elastic preconditioning of the unchanged central disk

[script](https://github.com/Rogerhu12/math-research-public/blob/a416e6c232c73b2a9f4a7be635eac2007bad50e3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a416e6c232c73b2a9f4a7be635eac2007bad50e3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48885765496. Use the same 37-control starting file and central form as the [proved straight motion](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md). The full nonlinear price is evaluated on the actual position chords. In each of the 18 free fields factor the regularized normal matrix of the first variation of the three Gram entries. Use its inverse triangular factor as the variable transformation. This run holds all waist and pole data fixed. Both stages use 32,886 unknowns.

archive 16573839902 SHA-256 6fbe4a1c917f22a9750773f707457cf46141f8b1454f237a1be1063123c60c5d. half-0.npz SHA-256 384c2b4abd4c7acf9f49393d24981e8f79cd1a80abefa6bfa37398266c438027, half-1.npz SHA-256 2c9bffa94ac7f6135de3bdebb0cc38c0f3ad2e19dacd41602fb1e90896437943. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|345|0.00712903676|0.982239784|0.187320089|1.49221581|
|2|475|0.00591999713|0.977141227|0.187431823|1.49219455|
|3|410|0.00628927574|0.981645985|0.189081778|1.49216104|
|4|430|0.00547875429|0.981428955|0.188849964|1.49226734|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|145|0.00591031691|0.00000000, 0.0347740000, 0.00000000|1.01272714|1.49221180|0.898814060|0.894212120|
|1|145|0.00546309880|0.00000000, 0.0347740000, 0.00000000|1.01514447|1.49225999|0.898814060|0.894212120|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.00293600000, 0.0952543093, 0.166666667)$. The minimum divided vertical speed is 0.0853740712, the minimum divided area is 0.914416193 and the minimum sampled cylinder margin is 0.187611192. The worst focal sample is above one at radius .2984, and the sampled initial radius also exceeds five times that tube radius. Neither test is transferred from the input proof.


## Releasing the waist and pole variables at fixed center

[script](https://github.com/Rogerhu12/math-research-public/blob/25312e49c69b02c046c18b6d880963ce55140d6f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/25312e49c69b02c046c18b6d880963ce55140d6f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48887105264. Start again from the same input. Add all eight waist coefficients, pole height and log principal curvature to every free block, so there are 33,066 unknowns. Differentiate the arclength primitive as well as the turning rate, its normal acceleration and the polar two-jet. Use a block Cholesky factor including these columns. Only the variable poses change. The central metric stays fixed. Across four changes of price, the worst of the best directional derivative checks is below $5.6\cdot10^{-9}$.

Input annulus/half-1.npz SHA-256 df785c2ca8347dd805369d9bdc535fc63919d32936eb0d10131c2c38964468c0 from archive 16573706414 SHA-256 fbc39fba492499f8bc633e49913ee0488f942fdebbf482255698902af13a2aa1. archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. half-0.npz SHA-256 fc549adeff4c0eb75ac69f94bd5b070b02e71c2fa4c327613498d06467e0c3c8, half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|380|0.00719522094|0.979742348|0.179449732|1.49182412|
|2|571|0.00558264558|0.980837707|0.179693200|1.49174877|
|3|610|0.00583905201|0.978022678|0.175722853|1.49189775|
|4|591|0.00487517754|0.979540464|0.175892742|1.49190653|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|145|0.00558173083|0.236111111, 0.164472400, 0.156256108|1.07649651|1.49176003|0.897995713|0.886762995|
|1|145|0.00484838325|0.00000000, 0.0347740000, 0.00000000|0.994422986|1.49196120|0.898230645|0.886324647|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0623422850, 1.30003984, 1.00000000)$. The minimum divided vertical speed is 0.0843543092, the minimum divided area is 0.913219714 and the minimum sampled cylinder margin is 0.175331212. On this grid alone the pair-of-times relative lower price is .00451082808 at $v=.158074$, $\phi=1.40679299$, and the pointwise minimax price with a free comparison is bracketed numerically by .00451254712 and .00451256713 over the grid. Thus changing just the comparison while keeping these physical maps and registration has little room on this grid. The discrepancy at $t=0$ still peaks on the axis near $v=.035$.

### Independent chord tests resolving the shoulder

[script](https://github.com/Rogerhu12/math-research-public/blob/29ba906ee508afde9a9b617b5cc870ccbb58847d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/29ba906ee508afde9a9b617b5cc870ccbb58847d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48891898853 tests the second saved field at the slightly larger radius .29865. The physical segments themselves are unchanged. Use five equal pieces for the middle Bernstein controls. archive 16578536144 SHA-256 ea4f646450bacb35f02603fa887fc599a074b730d165fc846f028e107b5c5fbb, pose-0.json SHA-256 8f018d8da55f21d817995bfffa7bff802f8f3f492dedb47494b8e013356323c5, pose-1.json SHA-256 799d66b86107ed0f0956bc69c83d7fc79db46e5dec13f941badfed037a9a4255.

|angular cells|radial offsets per knot span|sampled peak|worst lower control deficit|focal ratio|initial radius|
|---:|---:|---:|---:|---:|---:|
|237|14|.004875591|.004868454|.99971212|1.49196853|
|315|19|.004873410|.004868544|1.00065644|1.49196910|

The second grid finds a focal excess at $t=0,v=.06113251737,\phi=.2661427643$. This is for the trial .29865. Reducing the trial to one fifth of the sampled radius would leave a fractional focal margin below .00021 there. A successful cover at the radius required by the diameter cannot be inferred from these samples. The next fixed-center correction therefore includes both shoulder sites and a margin on normal curvature.

## Limited covers preceding the 36-chord certificate

Both initial computations used radial subdivision without subsequently restricting the angular enclosure or bisecting the temporal Gram. A box below is a failed sufficient test, not a proven pointwise violation.

1. The first [verifier](https://github.com/Rogerhu12/math-research-public/blob/c5ce2f1265fc65abf116625b0bbffbb256011121/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c5ce2f1265fc65abf116625b0bbffbb256011121/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48884102844 stopped at 395 of 608 angular panels. At the depth cap 7, 609 radius boxes, 13156 focal boxes and 17033 cylindrical boxes were unresolved. The target price was 0.0145. The report line.json has SHA-256 386960db21160cfa0e4b9481a98c56a9c373545853d68495169c7d3ffd450199 in archive 16573963340 SHA-256 3d6bfe03e469f7ddf1ba08ac40a7dd85e1cdc858eacf46933918c48b465a62bf. It uses two substeps per coefficient interval in the nineteen-control parent. It does not address the same maps as the second test.
2. The second [verifier](https://github.com/Rogerhu12/math-research-public/blob/d1767062d278751d40a1a9a63aebda2f6452d1a8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d1767062d278751d40a1a9a63aebda2f6452d1a8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48885269781 stopped at 226 of 912 angular panels. At the depth cap 6, 473 radius boxes, 35707 focal boxes and 13353 cylindrical boxes were unresolved. The target price was 0.0064. The report line.json has SHA-256 ef82e2ede4c97d6b4e9f360fa93b7d2bc85eab5cb77d5f9fbc5a6f4252d0b361 in archive 16573654305 SHA-256 89f2ea32b4cd90d3d3cfd19619a4f13c6212c8d979b64ada101a956edffd1bb9. It uses the enlarged 37-control field. This attempt is superseded by [the complete interval calculation](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md) on the latter physical position chords.

The successful calculation keeps the initial squared radius as an angular polynomial and allows time bisection within individual focal and cylinder checks. It also restricts the Taylor interval on the remaining difficult boxes. In particular none of the early unresolved counts is used as evidence against the motion.

## Two physical quintics with eleven controls

[script](https://github.com/Rogerhu12/math-research-public/blob/f40aa620f499f7ad91fbc17b06a17ead79747fb1/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f40aa620f499f7ad91fbc17b06a17ead79747fb1/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48892119720. Use the second field of the live waist run and resample its coefficients at eleven uniform times. Each half interval now has a single quintic through six physical positions, sharing the center. At the optimization sites evaluate the actual polynomials and differentiate through their Lagrange weights. The angular interpolation penalty is soft. Thus the independent tensor tests are necessary even on the waist. The saved center itself varies between stages.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16579716979 SHA-256 b7b3692f07ad6bfc681ba9865d5be80a0dcba8b21fd8850ae27ae4527dc70aa9. half-0.npz SHA-256 166f90982fa02ca6bc15c14410609c68355d5378d988ea83dade69ca1475f079, half-1.npz SHA-256 fb22addbbeb12b999864d00dd0b5f4d4dad9059c90800f36bb528444323ecf4a. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|630|0.00473114599|0.980376171|0.223415044|1.49334057|
|2|829|0.00331888682|0.977669260|0.219838983|1.49219478|
|3|710|0.00370502156|0.979418488|0.220913994|1.49244644|
|4|829|0.00438144807|0.983132933|0.185329089|1.49250565|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|201|0.00347854866|1.00000000, 0.307070544, 1.54269515|1.05244352|1.49224842|0.898391244|0.895638623|
|1|201|0.00434570500|0.00000000, 0.277960078, 1.12216700|0.995385771|1.49256784|0.898222977|0.894046413|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.559926000, 0.615059526, 0.00000000)$. The minimum divided vertical speed is 0.0467582799, the minimum divided area is 0.613566065 and the minimum sampled cylinder margin is 0.106224489. 

The center variables include four even arclength harmonics, the height, 609 horizontal coefficients with their exchanged partners and 319 vertical coefficients. For each of five free disks use a first-variation matrix $J_i$ of the three independent metric entries with the mixed entry scaled by $\sqrt{2}$ in the symmetric matrix norm. Write $J_c$ for the center variation restricted to its 933-dimensional invariant space. The regularized least-squares form for differences $J_i u_i-J_c v$ has an arrowhead matrix. Use the separate Cholesky factors of the free blocks $T_i$ to form a Schur complement in $v$, subtracting $(J_i^T J_c)^T T_i^{-1}(J_i^T J_c)$ per disk. The penalty gradients are pulled through the transpose substitution. Include in this conditioning the first variation of near-active signed principal curvatures through both the derivatives of position and the moving normal. In the actual nonlinear objective the derivative through the varying denominator of the metric comparison is also included. The directional checks have a relative discrepancy below $6.1\cdot10^{-9}$ at one of the three scales in each block.

The first saved field has a smaller sampled full-tensor peak, but has a focal ratio of 1.0524435 near $v=.036952$, $\phi=.2811107$, $t=0$. Its penultimate half-chord difference exceeds .6 times its sampled initial radius. The second field has a larger tensor peak. At the trial radius .2984 its sampled focal ratio is below one, but .2 times its sampled initial radius is about .298514. The sampled minimum divided vertical speed at the finer temporal check is also substantially below the optimization minimum. The two centers differ. The gain in focal ratio is not a fixed-metric refinement. Retain the first saved center separately and include the measured shoulder contacts in a new fixed-center fit.

## A moving center with a nonzero normalized odd bending

Use [script](https://github.com/Rogerhu12/math-research-public/blob/28b3878ca9029467b64397d25a23e3579444424b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/28b3878ca9029467b64397d25a23e3579444424b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48892692581, continuing the input of [the two center equations](#the-two-center-equations-in-actual-disk-coordinates). The saved fields are in archive 16579004821 SHA-256 7eb0d60cf3a2ac61c126e41ca1d80e817b392e0ff59fff81e8b159ccc89a2750. fold-0.npz SHA-256 2fbe2659da669794751b06f400b4a330cce1bcaacf2f14dd97e41a15af720d39, fold-1.npz SHA-256 b8003c6134024c32d07503fb5511675d033a087cfe5f9c8505499029c811d029.

Move the central disk $c$ in all 933 even coordinates and solve simultaneously for the 903 free odd coordinates of $x$, fixing its first waist harmonic at $1.2616107488277093$. For the physical frame $D(c)$ put $T=D'(c)x$ and minimize a price on the three entries of $I=\operatorname{sym}(D^T T)$. Its full differential is
$$
 \delta I=\operatorname{sym}\{(D'\delta c)^T T+D^T[D'\delta x+D''(\delta c,x)]\}.
$$
The arclength primitive is differentiated as well as its acceleration. Central polar log curvature stays fixed. The price per site is $\|I\|_F^2+\gamma\|I\|_F^4/2$, with $\gamma=900,17000$ in succession, plus geometric penalties on the actual disks at $s=0,.012$ on $c+sx$. Use damped normal equations. The directional tests at their best step give relative differences below $2.7\cdot10^{-9}$ and $1.96\cdot10^{-6}$. For reports conjugate **twice** $I$ by the inverse square root of the current central Gram.

|grid and stage|sample peak of first derivative|root mean square of its pointwise spectral norm|
|---|---:|---:|
|initial|.04191555|.003697925|
|after 43 steps|.000103501|.000016891|
|same field, new grid|.000104705|.000017288|
|after 56 more steps|.000036085|.000006625|
|independent 23,100 sites|.000036131|.000006450|

The last independent maximum occurs at $v=.542898$, $\phi=1.41796708$. The largest changed center coefficient differs from its original value by .244045. This is a design of a new central disk. It is not convergence at the old fixed metric. Freeze this last center for the following direct tests of the **nonlinear** positions, with trial tube radius .2984.

|signed amplitude $s$|actual relative Gram peak|focal ratio|
|---:|---:|---:|
|0.00000000|1.04360964e-14|0.965284771|
|0.000100000000|1.42487246e-8|0.965275381|
|0.00100000000|0.00000141396596|0.965190945|
|0.00300000000|0.0000127220061|0.965226900|
|0.00600000000|0.0000508838648|0.965489905|
|0.0120000000|0.000203518477|0.966020848|
|0.0200000000|0.000565257293|0.984884395|
|0.0300000000|0.00127154310|1.02685803|
|0.0555555556|0.00435644334|1.13428427|

In particular even at .001 the sampled peak exceeds one ppm. At .03 the focal ratio is already above one. The first derivative is much smaller than at the original center, yet a term on the scale of $1.41s^2$ dominates the observed price near zero. The resulting field supplies the actual input for the joint odd-rate and even-acceleration solve, which varies $x$ and the new even $y$ on the **same** central disk and tests finite amplitudes. This differential computation by itself does not give a finite marked flex.

## One degree twelve polynomial with both parity equations

[script](https://github.com/Rogerhu12/math-research-public/blob/48b11cf81080685bc1a84632438b4a0faa73f118/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/48b11cf81080685bc1a84632438b4a0faa73f118/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48891951019. Start with the released-waist 37-control field. Fit a single polynomial of the physical positions through thirteen Lobatto controls, with reflection across signed time zero fixed by the quarter exchange. There are six independent noncentral disks plus the common 933-coordinate central field. Use the [odd and even Gram quotients](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md#a-single-polynomial-compatible-with-the-quarter-symmetry) as additional sampled penalties together with the raw full tensor. The normal angle law is soft and the precise angular coefficients are free, so none of the ideal waist precision is assumed. Differentiate also through the moving central reference and the symmetry-reflected fields. Use the linked elastic factors including the near-focal rows as for the two quintics above.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16579692784 SHA-256 6f5c03a8fbb44e442ceb0aea3cd1b4bc4fc348eb128af739c589898d017f9967. half-0.npz SHA-256 e555ffb77f15e1c3b13cde6eda86d846c294ef14dc2058b757c4e42fee416730, half-1.npz SHA-256 3f18383291fb7e2d2080ded82c12b8ac9453a8a4f9415472018aa736a7141f06. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|444|0.00527275481|0.977942128|0.229677029|1.49376147|
|2|654|0.00377460351|0.980643157|0.224402758|1.49263061|
|3|665|0.00342467884|0.978041070|0.195540535|1.49252433|
|4|655|0.00330896147|0.980506794|0.175242577|1.49219116|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.00383876407|0.819444444, 0.164472400, 1.40664193|1.04651705|1.49263609|0.898187011|0.888700860|
|1|217|0.00340089052|1.00000000, 0.0369520000, 1.35716803|0.988409104|1.49224723|0.898404785|0.890018361|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.180291040, 0.565585625, 0.236111111)$. The minimum divided vertical speed is 0.0708232210, the minimum divided area is 0.613415722 and the minimum sampled cylinder margin is 0.160386183. 
   
On a separate spatial grid of 24057 sites the uniform-time conversion of [the polynomial criterion](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) with degree 12 uses 577 times. The finite spatial-site peak 0.0033713121644143307 gives the estimated full-time price 0.0033785458905078083. At each sampled spatial site take the lower and upper extreme eigenvalues of the squared focal matrix relative to the central form over all sampled times. Use the same norm conversion for this degree-$10d$ matrix and for the three scalar tests. Minimum resulting lower estimates are -0.060496580207788336 for the squared focal form, 0.08432120454355596 for divided height velocity, 0.17188412379452683 for the horizontal dot product and -31.222810983728408 for the squared cylinder test. A nonpositive lower estimate cannot certify that test. This uses floating-point evaluation, with no claim about the space between the sampled sites.

The maximum over the local best relative directional differences is 6.64793e-9. The last finite free-comparison window is 0.00285208652 to 0.00285210652, with active pair sampled at 0.8101852 and 1.000000. The trial radius .2984 on the final field does not yet suffice for the observed initial diameter. Use the final controls as a new frozen-center input and retain both shoulder peaks for the spatial refinement.

## A coupled center and the 36 physical chords

[script](https://github.com/Rogerhu12/math-research-public/blob/7619c336a6cb38e50cdd0fed92c1102faea3c927/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7619c336a6cb38e50cdd0fed92c1102faea3c927/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48891961769. Continue from the released-waist controls at all 37 clocks. Use the near-focal derivatives and block Schur transform described in the two quintics experiment, now with 18 independent disks and 933 independent center variables. Use actual affine position interpolation between those poses, and include the derivative of the moving center in the generalized eigenvalues. The first and second saves therefore have different comparison metrics.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. half-0.npz SHA-256 c0d8987c8db1bb846809043c330e4f6cc9a58e02f58da449a0f3fa9752b26a9e, half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|481|0.00422561639|0.973225243|0.185893473|1.49281043|
|2|560|0.00312225149|0.975341887|0.133511250|1.49206389|
|3|550|0.00301030179|0.976722246|0.132104050|1.49210735|
|4|568|0.00250678379|0.978485097|0.131481894|1.49179247|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|181|0.00339611681|0.00000000, 0.0369520000, 0.219268325|1.03456127|1.49210633|0.898492147|0.893022515|
|1|181|0.00260110309|0.00555555556, 0.0598550910, 0.206899850|1.01064747|1.49178880|0.898629020|0.893695542|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.164472400, 0.689270376, 0.666666667)$. The minimum divided vertical speed is 0.0853160845, the minimum divided area is 0.656654361 and the minimum sampled cylinder margin is 0.129104604. 
The maximum over the local best relative directional differences is 1.32863e-8. The last finite free-comparison window is 0.00233106889 to 0.00233108889, with active pair sampled at 0.000000 and 0.1944444. The last independent maximum occurs inside the first chord close to $v=.06$. The new focal excess at radius .2984 occurs near $t=2/3$, $v=.1644724$, $\phi=.68927038$. Using one fifth of the sampled initial radius (which gives the required radius from those samples by inversion symmetry) still leaves the sampled ratio above 1.010. This is not a certified improvement on the [earlier full tube](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md). The actual final center is retained for an independent correction with these extra locations.

## Keeping the moved center and solving both coefficients

Use [script](https://github.com/Rogerhu12/math-research-public/blob/43250e7e5683593d94c4dcca24e40ce12b9fe2ca/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/43250e7e5683593d94c4dcca24e40ce12b9fe2ca/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48894380727 with the preceding fold-1.npz. Save twice-0.npz and twice-1.npz with respective SHA-256 ed32796b6ba79182913c018f88812ec2309310f7610fae8886c245b50d22e6aa and cc5fdef915da95d5eacd8c9653c64449884c4b462c1271a4ae1d0f111808dab8 in archive 16580131149 SHA-256 876b20d2b3f2e541d52b400627d8cbbca01967438b3f1047ea5160fa175f0da8. The central disk, $K$ and the normalized first harmonic of the odd rate are unchanged. All 903 remaining odd coordinates and 933 even acceleration coordinates are free. Initialize $y$ by regularized projection of the quadratic source at the actual saved $x$, then evaluate the two coefficient equations on the disk. For the second equation the derivative in the odd variables includes the angular Hessian and the second derivative of the polar trace. In particular the pole scalar term contributes even when the first derivative of its trace vanishes. Geometric penalties use the full nonlinear disk at $c+s x+s^2y$. The two derivative checks give relative discrepancies below $1.5\cdot10^{-7}$ and $1.3\cdot10^{-9}$ at a tested scale.

|test|peak of first coefficient|peak of second coefficient|
|---|---:|---:|
|initial projection|.0000348281|.02464893|
|first saved state, guards at .005 and .014|.0000359634|.009791313|
|second saved state, guards at .008, .018, .029|.000325069|.009980393|
|independent grid on the second save|.000324685|.009979923|

The first state at $s=.005$ has a sampled price $7.78904\cdot10^{-7}$ but the amplitude is very small. The later guards trade first-order price for finite-amplitude geometry. At $s=.029$ the finer training focal ratio decreases from 1.03166 to .97187. Independent finite-amplitude values on the last save are

|$s$|actual Gram peak|focal ratio at .2984|
|---:|---:|---:|
|0.00000000|1.04360964e-14|0.965284771|
|0.000100000000|3.24573158e-8|0.965275369|
|0.00100000000|3.32074082e-7|0.965190760|
|0.00300000000|0.00000105225097|0.965226422|
|0.00600000000|0.00000230454661|0.965487606|
|0.0120000000|0.0000105755048|0.966011205|
|0.0200000000|0.0000490040627|0.966712781|
|0.0300000000|0.000167229459|0.974731111|
|0.0555555556|0.00108988430|1.01647873|

In particular, at $s=.012$ the nonlinear peak falls from .000203518 on the actual first-order trial to .0000105755, while increasing the amplitude to $1/18$ still fails the focal test. The local quadratic has not supplied a finite marked motion. The follow-up keeps the same central metric, uses the actual odd and even coefficients for the first predictions, fixes the first harmonic along a sequence of larger amplitudes, and corrects the remaining physical map at each.

## Enforcing the affine normal-angle prescription

[script](https://github.com/Rogerhu12/math-research-public/blob/2e7484a8aa8688a254af727af7ad59eeb59f7363/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2e7484a8aa8688a254af727af7ad59eeb59f7363/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48891789996. Use the same input as the unconstrained degree-twelve calculation. At positive signed nodes $s_j$ enforce the odd-indexed arclength coefficients to equal $s_j$ times the first pose coefficients, and the even-indexed ones to equal those of the first pose. This imposes 44 independent nonlinear-disk boundary conditions which are linear on the signed controls. In the coordinates of the linked elastic factors $w$, write the constraint as $Aw+b=0$. Use the minimum-norm feasible shift and project each subsequent step and the dual gradient by $I-A^T(AA^T)^{-1}A$. When that initial shift gives a poor turning rate, also pin the initial waist for that single shift. In stored rows use the defining product for every coefficient.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16579729187 SHA-256 8539c765533c12f597eee839a11d4bd590b70541abe6a7f455a7f4cabd577ff2. half-0.npz SHA-256 6608dd13b89923788a40b086f98a49596337f9e0664eaebfc2177c0576bc786c, half-1.npz SHA-256 8150901868511e1c6ac038ec30e29701b353a7d1d29ef31def1635ec705f5612. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|444|0.0246719295|1.13893537|0.178385606|1.50458534|
|2|654|0.0205963167|1.04816702|0.177554036|1.50186816|
|3|665|0.0165919392|1.01833249|0.128599565|1.50042145|
|4|655|0.0128965732|1.00842817|0.122636914|1.49714808|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.0211564601|0.00000000, 0.277960078, 0.998482251|2.06669803|1.50195792|0.891915544|0.886091067|
|1|217|0.0129834886|0.00000000, 0.164472400, 0.553217150|1.14298354|1.49709813|0.896198337|0.890390301|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0000310000000, 0.00000000, 1.00000000)$. The minimum divided vertical speed is 0.0750805425, the minimum divided area is 0.386970799 and the minimum sampled cylinder margin is 0.111209096. 
   
On a separate spatial grid of 24057 sites the uniform-time conversion of [the polynomial criterion](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) with degree 12 uses 577 times. The finite spatial-site peak 0.012998101653606597 gives the estimated full-time price 0.013025991300875053. At each sampled spatial site take the lower and upper extreme eigenvalues of the squared focal matrix relative to the central form over all sampled times. Use the same norm conversion for this degree-$10d$ matrix and for the three scalar tests. Minimum resulting lower estimates are -9.015001303695303 for the squared focal form, 0.0621013850184424 for divided height velocity, 0.23005755394398825 for the horizontal dot product and -78.79099559586167 for the squared cylinder test. A nonpositive lower estimate cannot certify that test. This uses floating-point evaluation, with no claim about the space between the sampled sites.

The maximum over the local best relative directional differences is 5.64186e-8. The last finite free-comparison window is 0.0119291985 to 0.0119292185, with active pair sampled at 0.000000 and 1.000000. This degree-twelve law has a very accurate waist, but its interior error is substantially higher than for the free angles. In addition to the focal excess the final gap falls short of .6 times the sampled initial radius. This gives no obstruction to other disks with the same waist prescription.

## Holding the actual symmetric center of the thirteen poses

[script](https://github.com/Rogerhu12/math-research-public/blob/65b293d0f7d289418d332907107d4cd587d2d322/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/65b293d0f7d289418d332907107d4cd587d2d322/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48894683221. Restart at the last saved thirteen physical disks with the full central map and its tensor fixed. Only the six positive-amplitude maps move. Use the degree-twelve polynomial of actual positions and a trial rolling radius of .29897.

Input annulus/half-1.npz SHA-256 3f18383291fb7e2d2080ded82c12b8ac9453a8a4f9415472018aa736a7141f06 from archive 16579692784 SHA-256 6f5c03a8fbb44e442ceb0aea3cd1b4bc4fc348eb128af739c589898d017f9967. archive 16580276217 SHA-256 22e119976041be42f00d057c2ff218adc01eaa67ec5cc1bb8138253ad120043b. half-0.npz SHA-256 7d4ea07e16222ff729123d19d3378439b9f122cb45b5fa378e01b627f62eabd7. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|431|0.00461847365|0.973906682|0.201589492|1.49392031|
|2|480|0.00375072889|0.975610903|0.219604126|1.49373901|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|145|0.00374492612|0.00000000, 0.269673114, 0.208246616|1.10677352|1.49373775|0.897987437|0.882752123|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0863405027, 0.754610555, 0.680555556)$. The minimum divided vertical speed is 0.0781339084, the minimum divided area is 0.613088043 and the minimum sampled cylinder margin is 0.176768027. 
The maximum over the local best relative directional differences is 1.02664e-9. The last finite free-comparison window is 0.00294975865 to 0.00294977865, with active pair sampled at 0.000000 and 1.000000. The endpoint pair still differs substantially in the two signed spectral tests. The focal sample on the independent grid exceeds one even though both work-grid tests are below .976. Thus this transfer by itself fails to repair the whole motion.

The attempt to change from thirteen to nineteen Lobatto positions by interpolating the signed coefficients directly failed the minimum turning rate check, before any nineteen-position fit. In [script](https://github.com/Rogerhu12/math-research-public/blob/0727321571f0b62e229c4e194939131ec82e4d4e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0727321571f0b62e229c4e194939131ec82e4d4e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895548638, for a new time $t$, use the neighboring old coefficient chord $C$ and the polynomial prediction $P$. Reduce $a$ from one along $C+a(P-C)$ in the eight waist coefficients only. Since the turning rate at fixed angle is affine in these eight entries, the intersection of its sampled lower constraints gives the largest admissible $a$ by scalar division. On 1025 angles the two changed sites (indices 4 and 5 from zero) used .796950714 and .339229649 at lower limit .081. This succeeded in the transfer but the name `f` for the local array shadowed the material interpolator, so no nineteen-position fit was produced by that run either. Resume from the first saved thirteen-disk state above with the array renamed.

## Real nonlinear correction away from the odd tangent

Use the fixed central disk of the preceding second-order solve. At nonnegative amplitude $s$, fix its signed first arclength harmonic to $1.2616107488277093s$. All remaining 1836 parameters of the physical map are free. The target is the actual central Gram tensor at the same material point. Predict the first two steps by increments from the odd and even response. Predict later steps by extrapolating the two last corrected physical coefficient vectors. Recompute the full nonlinear map, both sides of the generalized spectrum and the tube guards at each trial. The objective also includes a penalty for a turning rate below .101. This does not extend an infinitesimal estimate to finite amplitude.

[script](https://github.com/Rogerhu12/math-research-public/blob/dba42073f4cbd11a87b6697400da8288bc28d431/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/dba42073f4cbd11a87b6697400da8288bc28d431/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895440574 stopped at the initial derivative comparison. The cost uses a smoothed positive-part penalty on scale $3\cdot10^{-7}$ at the first step. At parameter step $10^{-8}$ the centered directional derivative still differs by .183692 relative. In [script](https://github.com/Rogerhu12/math-research-public/blob/eef4585ad16e07d81ac2e5836a14267fe97c81fb/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eef4585ad16e07d81ac2e5836a14267fe97c81fb/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895722700, decreasing the scalar step reaches a relative difference $1.05\cdot10^{-8}$. Applying complex differentiation of the residual to a separately differenced physical velocity gives agreement to $7.04\cdot10^{-9}$ relative. The center and the initial Taylor data are unchanged.

Input annulus/twice-1.npz SHA-256 cc5fdef915da95d5eacd8c9653c64449884c4b462c1271a4ae1d0f111808dab8 in archive 16580131149 SHA-256 876b20d2b3f2e541d52b400627d8cbbca01967438b3f1047ea5160fa175f0da8. Output branch.npz SHA-256 b1201ffe11979378529809d125410e8484451ca29c31be2a62f7c5c05d4e6569, archive 16580243396 SHA-256 3381c2e6c90b72d1b6356a66d1ecc67f53f8566da2dcff67b75c614d246add86. The nonlinear solves have up to 17 iterations, with 12261 training and 23100 independent material sites. The focal column uses .2984, before accounting for each new diameter.

|$s$|predicted peak|training peak|independent peak|focal ratio|initial radius at this slice|waist difference|
|---:|---:|---:|---:|---:|---:|---:|
|0.0010000000|3.3330200e-7|3.5269420e-8|3.5457031e-8|0.96519088|1.5562549|0.00071679118|
|0.0030000000|6.9855201e-7|1.1602403e-7|1.1807258e-7|0.96522630|1.5562527|0.0021503716|
|0.0070000000|0.000033938847|3.3194370e-7|3.6232856e-7|0.96557463|1.5562466|0.0050175876|
|0.012000000|0.000063800275|9.0819061e-7|9.3039698e-7|0.96601108|1.5562360|0.0086018970|
|0.020000000|0.00014754054|0.0000054374180|0.0000054216848|0.97639508|1.5562124|0.014338970|
|0.032000000|0.00033903108|0.000033490169|0.000034453990|0.97802122|1.5561605|0.022942744|
|0.048000000|0.00062770046|0.000056574858|0.000057573695|0.97551223|1.5560629|0.034391428|
|0.069000000|0.0011105157|0.00011074302|0.00012119324|0.97500618|1.5558860|0.049483865|
|0.096000000|0.0019275794|0.00022361563|0.00022689433|0.97588335|1.5556659|0.068723364|
|0.13200000|0.0031812264|0.00075965578|0.00075978650|0.97837368|1.5552276|0.095079370|
|0.18000000|0.0088046305|0.0015036593|0.0015350425|0.99414516|1.5544071|0.13072065|

At .012 the independent price falls from the earlier two-term value $1.0576\cdot10^{-5}$ to $9.3040\cdot10^{-7}$ after a genuine physical correction. At .020 it already exceeds five ppm. At .18 the largest price is near $(v,\phi)=(.038624,1.36253)$ and the largest focal sample is near $(.011696,1.10381)$. At .247 the extrapolated starting coefficients violate the lower turning guard before optimization. This excludes that predictor only. A valid extension can use a positive turning-rate guide with exactly the prescribed first harmonic.

These tests do not prove that the intermediate times match the metric. Also the initial radius at .012 is about 1.55624. The centrally symmetric slice would require a tube radius of at least .31124, which already raises its sampled focal ratio above one. The small-amplitude fit does not certify the requested thickness or displacement. The separate whole-motion fit uses a different center.

## Nineteen physical positions after the bounded transfer

[script](https://github.com/Rogerhu12/math-research-public/blob/6af1c0a420c8368238ae2c7376ed7f03b1e4d968/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6af1c0a420c8368238ae2c7376ed7f03b1e4d968/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895924296. Keep the same central tensor as in the preceding thirteen-pose fit. Start from its actual archived stage and apply the two controlled replacements, followed by a degree-eighteen interpolation of the physical disks. The curvature price uses radius .29897.

Input annulus/half-0.npz SHA-256 7d4ea07e16222ff729123d19d3378439b9f122cb45b5fa378e01b627f62eabd7 from archive 16580276217 SHA-256 22e119976041be42f00d057c2ff218adc01eaa67ec5cc1bb8138253ad120043b. archive 16581786913 SHA-256 4fcb8c809150289e6d7c9290b0961007357c07971640fc6e9ba67d851fce8616. half-0.npz SHA-256 1ad4534abbac83c8061505032eb76bedba113e1cbe511a21764aa52686399498. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|510|0.00334660872|0.972712168|0.193691119|1.49375094|
|2|613|0.00296921915|0.978744564|0.190957240|1.49356451|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|145|0.00298616154|0.0902777778, 0.143315745, 0.0716556307|1.02692437|1.49363323|0.898103251|0.866391731|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.00191345455, 0.863883343, 0.284722222)$. The minimum divided vertical speed is 0.103250256, the minimum divided area is 0.612839206 and the minimum sampled cylinder margin is 0.185603746. 
The maximum over the local best relative directional differences is 2.14416e-9. The last finite free-comparison window is 0.00277505006 to 0.00277507006, with active pair sampled at 0.000000 and 0.09722222. 

On 61039 independent spatial sites we also take 649 equally spaced angles in the time variable $t=(1-\cos\theta)/2$. At each spatial site the full tensor error relative to the final central tensor is a symmetric matrix trigonometric polynomial of degree at most $2d$. By the degree bound stated [here](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) the sampled peak 0.0029934285 gives the uniform-time estimate 0.0030048629. The maximum sampled focal ratio 1.0268821 occurs at $(t,v,\phi)=$0.83957834, 0.0022880000, 0.61596301.

On those same sites use $q=\det G$ and $W$ the matrix of the unnormalized cross product contracted with the spatial second derivatives and multiplied by the proposed radius. The squared focal test is
$$
 q^2G-W\operatorname{adj}(G)W\succ0 .
$$
The other three tests in order are the divided vertical derivative, the divided dot of the horizontal cross and position, and the squared cylinder margin. The trigonometric degrees are at most $10d,d,3d,10d$. Recover the cosine coefficients $a_k$ by a type-I cosine transform, then first derivatives by the corresponding sine transform. On an angle interval of width $h$ take cubic Hermite controls of the entries and subtract an entrywise remainder $h^4\sum k^4 |a_k|/384$. For the two by two matrix subtract the maximum absolute row sum of this remainder from the least control eigenvalue. There is no positive conclusion if this lower estimate is negative. All transforms and these bounds are evaluated in floating point. No enclosures between spatial sites are assumed.

Sampled minima -1.6814183, 0.10079976, 0.17731181, 0.011787455. Lower estimates including time interiors -1.6829713, 0.10079205, 0.17731181, 0.011787454.

## Pricing the missed shoulder of the first moving-waist field

[script](https://github.com/Rogerhu12/math-research-public/blob/73277ee99bd98780d1cabb2921ccf25ad0bc5d4f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/73277ee99bd98780d1cabb2921ccf25ad0bc5d4f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48892275446. Keep the full central tensor and every spatial basis of the previous free-waist run. Add the missed contact directions from the separate checks and the near-active normal variation to the local least squares factors. Both grids use the actual 36 affine segments of the 37 physical maps and a trial tube radius .29864.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16582027071 SHA-256 8a853fe0c0e3e4e256ac17155d8cf5e5fc59a7afc5308dfcc7f470fffa058ee5. half-0.npz SHA-256 4e97de1aef33fc65af1c7b5021f4d5ee3109b676c1ca1459d873f6bd5de063b2, half-1.npz SHA-256 ed7ab9b16eedb07c0d9806b5058a95b0d89615d233874f3e6e2ccc7220bb347a. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|463|0.00554198059|0.971923429|0.175972988|1.49228572|
|2|512|0.00483870058|0.973582790|0.161475458|1.49223328|
|3|470|0.00495558176|0.974275682|0.156766332|1.49229701|
|4|511|0.00443479186|0.973702705|0.156793716|1.49226966|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|181|0.00484704429|1.00000000, 0.281461114, 1.26581613|1.00957678|1.49224024|0.897794168|0.887542602|
|1|181|0.00445612024|1.00000000, 0.0743062091, 1.34479471|0.983682152|1.49226962|0.897893182|0.887808669|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0863405027, 0.730516821, 0.138888889)$. The minimum divided vertical speed is 0.0860684860, the minimum divided area is 0.913159963 and the minimum sampled cylinder margin is 0.157283118. 
The maximum over the local best relative directional differences is 6.27892e-9. The last finite free-comparison window is 0.00408025687 to 0.00408027687, with active pair sampled at 0.7944444 and 1.000000. 
The previous focal failure at the newly priced shoulder is removed on the last independent lattice. The active full-metric sample is at the end, off-axis. Positivity between all the samples will be checked by the independent ball calculation. Increasing the number of spatial functions in a separate linked-center run, [script](https://github.com/Rogerhu12/math-research-public/blob/67789f7e06f479ac4f2392346bc9fab07c981354/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/67789f7e06f479ac4f2392346bc9fab07c981354/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48897002359, was stopped by the old end-support assertion. The added knot .9364 fell into the last three intervals of the polar end. The new insertion list uses .84815 instead, between .83 and .896. No fit or estimate is taken from that rejected transfer.

## The two physical quintics at their first saved metric

[script](https://github.com/Rogerhu12/math-research-public/blob/55d86ed4f809c42e300d53bdaf449cedae1b37c7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/55d86ed4f809c42e300d53bdaf449cedae1b37c7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48894528057. Freeze the center of the lower-error first stage of the two-quintic solve. Keep the two halves and all their six interpolation sites per half including the shared center. Every residual now compares the actual physical polynomial against that same chosen metric. The radius used here is .29892.

Input annulus/half-0.npz SHA-256 166f90982fa02ca6bc15c14410609c68355d5378d988ea83dade69ca1475f079 from archive 16579716979 SHA-256 b7b3692f07ad6bfc681ba9865d5be80a0dcba8b21fd8850ae27ae4527dc70aa9. archive 16581891478 SHA-256 81799c33459f76c8068f56a7ab758661a12da790e7275c0912635776955d8651. half-0.npz SHA-256 efb8301e816a0a7f35aa83b2406321bf80827e831b3ce543993f010e32d57b87, half-1.npz SHA-256 cf037fe9ed88d259d5b575d4b768a67f1c4503f323b1044ab7f0181cddf26c5b. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|571|0.00455861032|0.976638762|0.219551807|1.49346127|
|2|592|0.00363334529|0.977028380|0.219464854|1.49332934|
|3|560|0.00366368281|0.975851215|0.219516633|1.49337629|
|4|531|0.00325710875|0.974960337|0.219474720|1.49330719|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|221|0.00364880596|1.00000000, 0.269673114, 1.36234551|1.00671029|1.49335072|0.898179984|0.895246887|
|1|221|0.00336736008|1.00000000, 0.269673114, 1.36234551|1.00695844|1.49333134|0.898255799|0.895431099|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0000310000000, 0.0723619358, 0.963636364)$. The minimum divided vertical speed is 0.114122215, the minimum divided area is 0.641628142 and the minimum sampled cylinder margin is 0.219400194. 
The maximum over the local best relative directional differences is 2.88576e-8. The last finite free-comparison window is 0.00308894718 to 0.00308896718, with active pair sampled at 0.000000 and 1.000000. 
The focal maximum moves from the last polar span in the first stage to a site just above the waist in the second stage. Both of the fine focal ratios exceed one. The sampled diameter is already at least twice the reported radius by inversion symmetry. This candidate has no continuous tube claim. The joint full-path approach is being continued with more independent time and angular functions.

## Five independent positions with a moving pole product

[script](https://github.com/Rogerhu12/math-research-public/blob/337316e6952ac3fc7321a5f805af95428b69a63a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/337316e6952ac3fc7321a5f805af95428b69a63a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48893233707. Take the first, tenth and middle physical maps from the earlier 37-position solve. Move the center in the full quarter-invariant subspace and also change the common pole determinant. The two maps away from the center have independent physical fields. The other two are the exact reflected mates. Form the damped normal matrices block by block, eliminate both exterior variables, then solve for the common center and the logarithmic pole parameter. Here the work cost includes a stronger divided-vertical-speed guard (.123) than for the preceding chord calculation. The strong damping observed below concerns this particular objective.

Input annulus/half-1.npz SHA-256 948b227edd4d499f06328608a8f7dfef15378b783dbf426a8cf35b977634a749 from archive 16575715758 SHA-256 00d88a03c861b107dfcc8088794417e22ca0db66ae84c04c8d26d23fdf4742c5. archive 16580492331 SHA-256 085aa08ed0e7773080fb9512ba29d4b91b354337e3fcf58a82d208c38495ac3b. half-0.npz SHA-256 2e77ed55567f1a9cce03f36954a34b44954e10379a9d4e3f8cd887fd82e77dac, half-1.npz SHA-256 dda32d01601ddae8f3c89b78836dced12162c042a42acde325d5897707e3d41a. 

The following are finite samples evaluated on the five prescribed times alone.

|stage|peak|focal ratio|initial radius|gap|pole product|
|---:|---:|---:|---:|---:|---:|
|0|0.008098322505204814|1.0095973894266252|1.4918911089867775|0.898005597113551|0.1795860923718318|
|1|0.007164813863865804|1.000155163457768|1.4919833730088368|0.8977376228694202|0.2061489316187771|

The 41-clock test also visits interiors of the actual straight physical chords.

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|41|0.131247020|0.375000000, 0.0000310000000, 0.568018252|1.00855394|1.49192810|0.898005597|0.884535334|
|1|41|0.128567237|0.625000000, 0.0000310000000, 0.995030846|0.990480404|1.49201644|0.897737623|0.884020105|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0774513000, 1.13228489, 1.00000000)$. The minimum divided vertical speed is 0.204818655, the minimum divided area is 0.871364326 and the minimum sampled cylinder margin is 0.225637118. 
The best relative centered differences of the objective derivative were .00000113 and below $8\cdot10^{-10}$ respectively. The damping reached 2.85 and then 20.07 at the ends of the two blocks. In particular the penalty descent did not produce an accurate five-map interpolation. The independent 41-clock check misses one focal peak seen on the 81-angle collocation grid. The chordal error is largest at an interstitial time near the waist. Neither the angular check nor the off-time check can be discarded for this design.

## A degree-eighteen physical path with no prescribed angle law

[script](https://github.com/Rogerhu12/math-research-public/blob/0202d96ee57ee8860f191ae544334119ec0c29f4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0202d96ee57ee8860f191ae544334119ec0c29f4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48896524495. Use the preceding linked 37-position control family. Interpolate its coefficients linearly only for initialization at the nineteen new cosine times. The actual time polynomial then interpolates full physical positions. No cost is assigned to departures from an affine normal-angle law. The odd and even tensor residuals are divided by the amplitude and its square respectively for an auxiliary penalty in addition to the full unscaled spectrum. Update the symmetric center along with the other controls. This step designs a metric. The independent tables always compare with the center of the particular saved stage.

Input annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 from archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. archive 16581607448 SHA-256 1a2efe54f220b65601d49be38cf92ee745a04ad85f8239076d11271f0f9f15d5. half-0.npz SHA-256 c49fa853ca161738efd93b539612cfc54b35f82344de78ba728fe3ab48897c97, half-1.npz SHA-256 a86880ecc855d9a032487f72357a33100614f5ef10fef9b11861ad9ca0062d2d. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|381|0.00377183284|0.971054847|0.214231050|1.49371482|
|2|475|0.00285069698|0.974476762|0.195165506|1.49317677|
|3|464|0.00277458438|0.971255431|0.171374260|1.49337041|
|4|514|0.00234043758|0.973339868|0.150127691|1.49308690|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|289|0.00275726801|0.00000000, 0.263955934, 0.194531375|1.09694461|1.49360159|0.897986120|0.886004891|
|1|289|0.00234578104|0.00000000, 0.0347740000, 0.219268325|1.00269606|1.49314935|0.898133961|0.885611252|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.187859680, 0.887165976, 0.291666667)$. The minimum divided vertical speed is 0.0826856525, the minimum divided area is 0.475526324 and the minimum sampled cylinder margin is 0.141412362. 
The maximum over the local best relative directional differences is 3.80443e-9. The last finite free-comparison window is 0.00203511502 to 0.00203513502, with active pair sampled at 0.000000 and 1.000000. 

On 56430 independent spatial sites we also take 649 equally spaced angles in the time variable $t=(1-\cos\theta)/2$. At each spatial site the full tensor error relative to the final central tensor is a symmetric matrix trigonometric polynomial of degree at most $2d$. By the degree bound stated [here](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) the sampled peak 0.0023554841 gives the uniform-time estimate 0.0023644817. The maximum sampled focal ratio 1.0082738 occurs at $(t,v,\phi)=$0.70690536, 0.19118848, 0.67921655.

On those same sites use $q=\det G$ and $W$ the matrix of the unnormalized cross product contracted with the spatial second derivatives and multiplied by the proposed radius. The squared focal test is
$$
 q^2G-W\operatorname{adj}(G)W\succ0 .
$$
The other three tests in order are the divided vertical derivative, the divided dot of the horizontal cross and position, and the squared cylinder margin. The trigonometric degrees are at most $10d,d,3d,10d$. Recover the cosine coefficients $a_k$ by a type-I cosine transform, then first derivatives by the corresponding sine transform. On an angle interval of width $h$ take cubic Hermite controls of the entries and subtract an entrywise remainder $h^4\sum k^4 |a_k|/384$. For the two by two matrix subtract the maximum absolute row sum of this remainder from the least control eigenvalue. There is no positive conclusion if this lower estimate is negative. All transforms and these bounds are evaluated in floating point. No enclosures between spatial sites are assumed.

Sampled minima -0.0045133352, 0.079143667, 0.13178275, 0.0038589955. Lower estimates including time interiors -0.0045222029, 0.079096950, 0.13178275, 0.0038589953.

At trial radius .29882 the dense focal ratio is above one, though the corresponding work peak is only .97334. The next solve keeps this particular physical center and includes both the near-third-time shoulder and the waist contacts.

## Large-amplitude continuation with the first harmonic prescribed

[script](https://github.com/Rogerhu12/math-research-public/blob/50da51501c74dd492962ed903e2cafac953e4aa3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/50da51501c74dd492962ed903e2cafac953e4aa3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48897194901. Input annulus/branch.npz SHA-256 b1201ffe11979378529809d125410e8484451ca29c31be2a62f7c5c05d4e6569 in archive 16580243396 SHA-256 3381c2e6c90b72d1b6356a66d1ecc67f53f8566da2dcff67b75c614d246add86. The center from the second-order fit remains untouched. Keep all twelve saved states including the zero slice. The following seventeen states are new. Output branch.npz SHA-256 f09eff82895520bb803742750dd730ed74eeec13bd493fc09d9988d23aaef8b0 in archive 16583550194 SHA-256 b145c6759e57db13bb962fe0d2666bd2005e73e59a1901ce4d2f482b4604ec3c.

For each target $s$, preserve the true first harmonic $a=1.2616107488277093s$. Let $P$ denote the extrapolated vector of angular coefficients after imposing $a$, and $W$ the five-mode reference scaled by $a/1.2862$. The turning rate of the latter is bounded below by $.184$ by the [Bernstein calculation](../results/R940-an-antipodal-spatial-geodesic-and-its-exact-common-hyperbolic-collar.md). Intersect the segment $W+f(P-W)$ with all 301 angular lower constraints .109, retaining the largest possible $f$ as the predictor. Only this initialization is constrained by that segment. The subsequent nonlinear correction with up to 14 steps uses the actual signed first harmonic, physical guards at radius .29913, an initial radius penalty tightening to 1.4938, and a signed gap penalty tightening to .8994. Compare against the original central tensor. The initial relative centered difference of the scalar derivative reaches $3.77\cdot10^{-12}$ and the physical variation comparison reaches $2.05\cdot10^{-14}$.

|$s$|$f$|predicted peak|training peak|independent peak|radius|focal ratio|waist difference|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0.20700000|0.87425359|0.024372483|0.0011014509|0.0011403125|1.5537842|0.99291927|0.15088981
|0.23600000|0.87501054|0.026812760|0.0014077651|0.0013672807|1.5531382|0.99538340|0.17300516
|0.26800000|0.98163704|0.0076249113|0.0015590427|0.0015500065|1.5523452|0.98575060|0.19798075
|0.30500000|0.99013631|0.0056403069|0.0022050210|0.0022214189|1.5513053|0.97668262|0.22691859
|0.34600000|0.98379104|0.012560237|0.0027393878|0.0027215818|1.5499973|0.97782209|0.25901993
|0.39000000|0.95051479|0.012114503|0.0028895877|0.0030961574|1.5484039|0.97493633|0.29366488
|0.43900000|0.92063372|0.019841154|0.0036283165|0.0036860807|1.5462878|0.99569058|0.33455418
|0.49500000|0.98490108|0.011918098|0.0039362563|0.0044448884|1.5435215|0.99006762|0.38227217
|0.55400000|0.96118049|0.011870948|0.0043589765|0.0043267741|1.5403700|0.99111422|0.43420144
|0.61700000|0.87523528|0.027333814|0.0046022453|0.0045700798|1.5364481|1.0043313|0.49200344
|0.68300000|0.94352180|0.040839530|0.0053550230|0.0053208019|1.5315578|0.99625666|0.55706374
|0.75000000|0.97076916|0.020099914|0.0059556352|0.0059443054|1.5266725|0.99713375|0.62576685
|0.81900000|0.36204706|0.10106861|0.0065801284|0.0066193166|1.5199539|1.0197587|0.70116023
|0.88700000|0.54621245|0.12610941|0.0076420799|0.0077849732|1.5130986|1.0000033|0.76816346
|0.94200000|0.79082580|0.042352135|0.010823350|0.010830555|1.5067150|0.99986832|0.82336881
|0.97800000|0.90918458|0.024354518|0.013472957|0.013483464|1.5018591|1.0066823|0.86567608
|1.0000000|0.73377528|0.029708860|0.014965260|0.014950665|1.4984426|1.0513446|0.89530976

The old failure of the turning guard is removed, including through $s=1$. The final independent peak occurs at $(v,\phi)=(.287491,.217472)$, while the highest sampled curvature occurs near $(.0032,.421804)$. Even the sampled initial radius 1.49844 would require a half-chord difference exceeding .89906 for this particular witness. Its .89531 is insufficient and the sample focal value already exceeds one at the smaller trial radius. The corrected slices give neither a continuous-time estimate nor the desired endpoint. The next coupled design lets the central form move, with the nonlinear jets enforced throughout each cubic time span.

## Refitting the physical chords while preserving the linked center

[script](https://github.com/Rogerhu12/math-research-public/blob/4e714ad4387e0303159c2b9c5fa0ffae6caf433e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4e714ad4387e0303159c2b9c5fa0ffae6caf433e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48895796870. Keep the symmetric middle map designed by the linked 37-position solve, including every one of its Cartesian entries and its pole determinant. Include the one-third shoulder, the near-axis contacts, and the off-axis initial-radius maximizers in the two new optimization grids. The independent checks here use .29861.

Input annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 from archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. half-0.npz SHA-256 5fa9af66e7d8706d6efe029618934da25b274a38af2d3e7e08dc595af3e39ada, half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|421|0.00401443521|0.977601114|0.153288867|1.49283718|
|2|438|0.00307581445|0.973714222|0.149796064|1.49273157|
|3|421|0.00322996385|0.972992821|0.147242917|1.49278658|
|4|471|0.00270233631|0.974727581|0.146741874|1.49279346|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|145|0.00310388023|0.00000000, 0.238022433, 1.52956018|1.01222113|1.49287189|0.898097617|0.891610411|
|1|145|0.00272357228|1.00000000, 0.269673114, 1.36479133|0.991311045|1.49282342|0.898165011|0.891788518|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.00264072727, 0.727685129, 0.861111111)$. The minimum divided vertical speed is 0.0847272116, the minimum divided area is 0.657425839 and the minimum sampled cylinder margin is 0.146648618. 
The maximum over the local best relative directional differences is 7.27080e-9. The last finite free-comparison window is 0.00262811156 to 0.00262813156, with active pair sampled at 0.000000 and 1.000000. 
A 145-clock check now gives a smaller focal ratio than one. The tube check still has to exclude the entire continuous-time and spatial complement of this calculation. A separate interval calculation uses the saved second stage alone with a larger test radius and the full Cartesian maps.

## A nonplanar geodesic on the complete northern disk

**Numerical evidence.** Use the [antipodal seam formulas](../results/R940-an-antipodal-spatial-geodesic-and-its-exact-common-hyperbolic-collar.md) through the transverse second derivative. In this test the horizontal normal angle is the actual eight-term one of each fitted disk. Use $b$ in the cosine modes 3,5,...,15. Keep a plane of symmetry in the $y$ coordinate. Release the remaining parity in the upper disk by using every frequency through 41 in $X,Z$ and every positive frequency through 41 in $Y$. The lower cap is determined by inversion at the opposite material longitude. The polar tangent plane is horizontal in the fitted frame, the pole has a free horizontal shift, and a free rotation of the seam relative to that frame is allowed. Thus neither a horizontal reflection nor a stationary upper pole is imposed. The product of the polar eigenvalues remains fixed.

[script](https://github.com/Rogerhu12/math-research-public/blob/7cf4bd0dc84c24511890d56a888761d50e4576a4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7cf4bd0dc84c24511890d56a888761d50e4576a4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48899136094. Input annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 in archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. Output archive 16583145689 SHA-256 0736a8b1b25b73c7bad743871b365e18dbf15f89f61851774023926bd7deea03. Every comparison uses the same 19th map of the input as reference metric. The arclength frame uses the exact primitive of the odd-frequency product $p b$, and Fourier quadrature for the waist position and the angular derivatives of the seam fields. The original analytic planar evaluator and the new zero-bend one differ by less than $1.44\cdot10^{-10}$ on the transfer points through the sampled second derivatives. The largest of the six best directional derivative discrepancies is below $1.8\cdot10^{-8}$ relative. Local Gauss–Newton assembly uses the actual radial support blocks of the quintic basis.

The three starting controls are respectively the center (A), ninth interval (B) and initial end (C). The coefficient of $\cos3\phi$ is prescribed. For A and B the first planar harmonic remains fixed. For C all eight planar coefficients remain fixed. Later stages at a letter inherit the actual preceding state at that letter. Zero amplitude B0 is a restricted planar solve. The independent grid uses 15 radial samples in each of 30 spans and 363 angles of a half circle. Focal ratios use radius .29879. The cylinder observation uses the displaced pole and does not certify a global tube centered on a common fixed axis.

|case|third coefficient|work spectrum|independent spectrum|focal|outer radius|waist vertical maximum|maximum absolute twist|
|---|---:|---:|---:|---:|---:|---:|---:|
|A0|0.00100000000|0.000338451845|0.000338530975|0.995389312|1.57063293|0.000608467251|0.00273072235|
|A1|0.00600000000|0.000369236568|0.000389844597|0.980502181|1.57065089|0.000437287550|0.201776160|
|A2|0.0200000000|0.000895082154|0.000895122320|0.984459757|1.57069247|0.000677470583|0.509595358|
|B0|0.00000000|0.00442242619|0.00452433718|1.02526365|1.53054056|0.00000000|0.00000000|
|B1|0.0200000000|0.00477361075|0.00484318360|1.11012759|1.53094455|0.00166225733|0.223306998|
|B2|0.0200000000|0.00437707816|0.00444371932|1.03716424|1.53096774|0.00220024482|0.232167642|
|C0|0.0160000000|0.00553382243|0.00553810807|1.06596496|1.49278412|0.00861932003|0.175826580|
|C1|0.0160000000|0.00501669010|0.00501485941|1.02473535|1.49287801|0.00934024496|0.190170917|

The component called vertical maximum is in the polar frame. It is not by itself evidence of nonplanarity. For nonzero $b$ with no first cosine harmonic here, nonplanarity follows independently. A planar relation would give $b\cosh h=A\cos\alpha-D\sin\alpha$ as in the linked proof. Evenness forces $D=0$. As the angle is strictly increasing from zero to $\pi/2$ on the first quadrant, $\cos\alpha$ and $\cos\phi$ have matching signs over the whole circle. For $A\ne0$ this contradicts the vanishing first cosine coefficient of $b$. The other case gives $b=0$. This argument requires positive turning throughout. In these finite experiments positive turning is a sampled guard.

The full independent peak at the unperturbed B control was 0.0020372591964157305. On the same test B2 did not recover this value. For C the independent zero-bend price was 0.0025886977864496563 and C1 still has a focal violation near $(0.009129333333333333, 2.643202658821404)$. Freeing a nonzero third coefficient has therefore not produced a better endpoint on this fixed central form. Some higher harmonics exceed the small explicit collar bounds. This experiment uses only the boundary equations and does not import the collar thickness proof. There is no interpolation claim between cases.

Saved cap files and SHA-256 values

- cap-0-0.npz c757ddabb41ed860c7a6210a1a2a03a783500eccff3de21f44597a53518e9e87
- cap-0-1.npz 86faa633e8a90bb62746a4477002d36c0b1025a5af1f026c61c80e8a48c01080
- cap-0-2.npz 46ef303260d97d0dc5f13f63ed5294a6e0191e55a1c075ad52c3cc839dd274c6
- cap-1-0.npz 5bb40eba432ab0ffb0ed188d80c4b4a3c8ee029fa3d9ea99bd6a19c96bb1b628
- cap-1-1.npz a88a977583c85866c05a2579558fca8ad05d3b9fbc8067c53a4b9f0713fd567d
- cap-1-2.npz 7c180ca76a85a79fc52e2ee429924b6a00053e4a495017c439c171c70268af66
- cap-2-0.npz 77d0b0b7cb26c0534e3f9ccaeaaa2dd840e77b7190d3e01d4184e657d9e44770
- cap-2-1.npz caf3e521edd0849e53d97c4dc1b3f35116d8a31d202f5b6c1154e116f3fbd67b
