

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
