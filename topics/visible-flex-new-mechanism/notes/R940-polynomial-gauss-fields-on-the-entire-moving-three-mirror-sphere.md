

# Polynomial fields on the moving three-mirror sphere

## The exact eight-frequency trace with a common radial coefficient

**Numerical evidence.** Use the [one-moment method](../results/R940-one-polynomial-moment-gives-a-closed-waist-and-an-automatic-polar-jet-without-a-fixed-cap.md) with $H=2.24$, $K_*=1.1$, $C=1.0477$, $R=.29869$. The base radial coefficient is the degree-six Hermite interpolant to the end jets. For the indicated sizes $d,e,m$, add $d$ Legendre terms with the factor $v^3(1-v)^4$ to this coefficient, where $v=r/H$. Take $m$ mixed sine modes with $e$ Legendre terms multiplied by $v^2(1-v)$ in each, plus the first-mode pole term $\beta v^2$. The mean uses $e$ terms with factor $v(1-v)$ plus $Lv$. The first free radial function in each block supplies the exact missing moment. All moment corrections are differentiated in the solve. Time interpolation is piecewise cubic through seven half-clock controls, with two splines meeting at the inner waist. The turn data are piecewise linear between the three actual prescribed turns. The opposite half is given by symmetry.

The inputs to the backward integral are polynomials in the radial coordinate of degree at most $2(d+6)+(e+2)-2=2d+e+12$. The solver uses $2d+e+17$ Gauss nodes and integrates the interpolating polynomial from the pole in the Legendre basis. Audit on 23 extra radial and angular sites per direction and 67 half-clock samples. The RMS is uniform in radial distance and discrete in longitude and time. The integral column estimates the greatest $\int_0^H |P|dr$ over fixed longitudes and times, and focus is for the proposed second form.

[script](https://github.com/Rogerhu12/math-research-public/blob/030ed81718126104b7b40a89148082b1b5d639ff/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/030ed81718126104b7b40a89148082b1b5d639ff/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48928395292. Output archive 16596879967 SHA-256 c3dd3ebb58755a62cbc29fc95878b2aa29ae23ca4dbf7a11604941e2f80b8ece. moment-0.npz SHA-256 bb2b0ba96ee0a71a8b37449e935a0f6f8c22b55ef00e4161d03a410607ff38f0, moment-1.npz SHA-256 cf9d51198d8b935a49ae5ca27aa581fec688b58a3389c7c0672168b0e9e68067, moment-2.npz SHA-256 fc5aa8bd742f4378590c92588946a02967b40dfe060b66808174d2c614f473fb. 

|basis sizes|variables|peak Gauss error|peak polynomial|RMS of Gauss|absolute radial integral|max focus|area|turn moments|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|5, 8, 8|483|0.798598638|0.799039723|0.117656074|0.461164999|0.975055795|22.7077223|4.44089210e-16|
|9, 12, 11|951|0.795327269|0.795466795|0.107857494|0.426981441|0.992481961|22.9283083|4.44089210e-16|
|13, 19, 15|1995|0.772021241|0.772031727|0.105306100|0.425498221|0.981387371|22.9078633|4.44089210e-16|

Worst best relative directional derivative difference 2.33406772e-9. The maximum of $|E|$ at the last order is near $(t,r,\phi)=(0,.024923,0)$. The polynomial forcing at that location is also large. The turn moments and the pole conditions are compatible with these trial fields but the Gauss residuals do not yet produce accurate positions. The metric changed at every fit. The next run admits longitude variation and starts from the third actual field.

## Turning the metric with longitude in the full polynomial fit

**Numerical evidence.** Take the actual last radial field as input, including the three blocks of the Legendre ansatz. For the common $a$ now include the modes $\cos(4j\phi)$ up to $j=3,6,8$ respectively in the three fits. The mixed-entry sine orders are $2,4,\ldots,2m$. Compute $l$ by the full angular primitive, with enough sites to recover all modes in the products. Solve simultaneously for the first radial slot of each mode and the mean slot by the $(m+1)$-square matrix giving the first $m+1$ cosine moments of $X(0,\cdot)$. The angular solve includes the constant turn and thus periodicity. Keep the remaining higher modes of the derived turn in the physical section. Charge them in the loss. This trial uses a low-degree coupled solve in place of the entire endpoint reproducing kernel. Check 67 half-clock samples on the enlarged grid.

[script](https://github.com/Rogerhu12/math-research-public/blob/1a31061751c28b98484c45d122be15fa0231a08a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1a31061751c28b98484c45d122be15fa0231a08a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48929660063. Input annulus/moment-2.npz SHA-256 fc5aa8bd742f4378590c92588946a02967b40dfe060b66808174d2c614f473fb, archive 16596879967 SHA-256 c3dd3ebb58755a62cbc29fc95878b2aa29ae23ca4dbf7a11604941e2f80b8ece. Output archive 16597683424 SHA-256 920f078e07e6e83a220da2b5245e674f048a2ee43b1438ff22782a0cb18454be. moment-0.npz SHA-256 3a3bd84652cb9ae932f6ed89e40f8c84f31c089a284f1d1138ddccdfd02ae297, moment-1.npz SHA-256 3153cdd3502963d0b083ba90af865d87212d2d18ed0cefeb520a05c316016fb8, moment-2.npz SHA-256 4fa5340eb999326875070112e125029e33a98886461c081c58e2d862838633ea. 

|basis sizes|variables|peak Gauss error|peak polynomial|RMS of Gauss|absolute radial integral|max focus|area|turn moments|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|13, 19, 15|2034|0.493166276|0.493181359|0.0340965647|0.216350405|0.992877211|23.7311618|2.22044605e-16|
|16, 24, 18|3094|0.329142226|0.329145487|0.0290497248|0.162600065|0.989454098|23.8612808|1.55431223e-15|
|20, 28, 21|4190|0.280059697|0.280061499|0.0266839575|0.141539899|0.986301691|23.9092963|1.44328993e-15|

Worst best relative directional derivative difference 1.68405786e-9. The three maximum discrepancies of the actual transverse waist curvature from the eight-frequency law are .000203953, .000260422 and .000333959. These are higher modes. The last minimum turn sample is .0879524. The last marked opposite half-chord difference from integrating the derived turn is .89779562. The peak Gauss error is on the initial pose near $r=.0154985,\phi=0$. Relative to the input the RMS decreases from .1053061 to .0266840, the greatest absolute radial integral from .4254983 to .1415399. The remaining error is significant. The metric and waist both changed, so the computation gives no fixed-parameter convergence test. Use the actual last fields to evaluate the two-sided metric and six endpoint defects.

## Half-meridian physical metrics and all six joining errors

**Numerical evidence.** Use the [signed defect integrals](../results/R940-six-signed-integrals-test-the-pole-frame-and-the-actual-transported-metric.md). To avoid differencing physical positions or approximating their angle derivatives, express $w,v$ in their own transported orthonormal frame. With $A$ the radial frame matrix for unit meridian speed, the column vectors $u=U^t w,z=U^t v$ solve
$$
 u_r=-Au+P e_3,\qquad z_r=-Az+u\times e_2 .
$$
These two equations follow by differentiating the orthogonal change of basis. Start at zero independently from each end. At the midpoint, equality of the six local components is equivalent to the terminal test. In detail the zero data at the pole integrate backwards by this same system, and uniqueness gives zero terminal components for the waist solution exactly when the two solutions agree at the midpoint. No ambient frame rotation needs to be estimated to evaluate these components.

The source builds a fourth-order Runge–Kutta evaluator and the exact reverse derivatives of its discrete updates, charging the squared differences at the middle and the full two-by-two relative Gram on each half. No Gram is claimed for a splice across a positive mismatch. The fit uses 56 steps on each side. The independent check uses 112, a larger spatial grid and 55 half-clock samples.

[script](https://github.com/Rogerhu12/math-research-public/blob/6cb685f83364d3de509bae7b77cabeff15454cab/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6cb685f83364d3de509bae7b77cabeff15454cab/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48930691355. Input annulus/moment-2.npz SHA-256 4fa5340eb999326875070112e125029e33a98886461c081c58e2d862838633ea, archive 16597683424 SHA-256 920f078e07e6e83a220da2b5245e674f048a2ee43b1438ff22782a0cb18454be. Output archive 16597334272 SHA-256 3a1e2a325ad6dfcffc2ebdf6272ea167bd4f6210d55fcd1253c7e9e57a19f9b1. moment-0.npz SHA-256 76e5b927a1cf17ca8e17fdb034820ee0c15c36e58405889203b424fe5e10bdc4, moment-1.npz SHA-256 79ff792fb1ca5f17543286ae394cfb8cdca40cdc51bf09eaeb6c8ac68c8c8779. 

|basis sizes|variables|peak Gauss error|peak polynomial|RMS of Gauss|absolute radial integral|max focus|area|turn moments|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|20, 28, 21|4190|0.649385023|0.649382581|0.0483323616|0.220831342|0.996076566|23.9406833|1.33226763e-15|
|22, 31, 23|5062|0.850205830|0.850205235|0.0687420541|0.373741989|0.985685955|23.9478287|1.44328993e-15|

Worst best relative directional derivative difference 5.24696951e-8. The input working maxima were .1361551 in the angular frame defect, .0940994 in the second vector mismatch, and .200152 in the two separate position metrics. The two independent enlarged samples gave

|output|frame mismatch|second vector mismatch|max relative Gram on the halves|normal component divided by $a$|
|---:|---:|---:|---:|---:|
|0|.01213038|.00727094|.03019666|.00479211|
|1|.00579398|.00386952|.01502240|.00269600|

The last metric peak occurs near $(t,\phi)=(.09259259,.04665732)$. The marked sample is .89779559. The smaller signed position defects coexist with larger pointwise Gauss residuals. The new calculations still leave a substantial mismatch and the proposed focal values in the first table are for the prescribed form. Actual curvatures require the reconstructed derivatives. The next step is to control the full physical continuation and the residual together.

## A whole physical map after two ended transport

**Numerical evidence.** Use the last field of the six-integral calculation. Transport the position and orthonormal frame in both directions. At the waist use the full reconstructed turn, including its tail, and at the polar end the limiting Cartesian tangent frame. Translate the latter vertically until the mean heights at $r=H/2$ agree at each clock time. Use the [physical overlap formula](../results/R940-position-reconstruction-from-both-ends-with-integral-gauss-error-and-exact-patches.md) with a quintic smoothstep on a central interval of length $wH$. Evaluate both derivatives of the weight. The radial derivatives use the frame equations and the angular derivatives use periodic differentiation after the two reflections. Thus the focal calculation uses the resulting second derivatives of position on the joined disk.

[script](https://github.com/Rogerhu12/math-research-public/blob/8daeb5e26637be0a59b9064fa3b821c54da104a4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8daeb5e26637be0a59b9064fa3b821c54da104a4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48933967848. Input annulus/moment-1.npz SHA-256 79ff792fb1ca5f17543286ae394cfb8cdca40cdc51bf09eaeb6c8ac68c8c8779, archive 16597334272 SHA-256 3a1e2a325ad6dfcffc2ebdf6272ea167bd4f6210d55fcd1253c7e9e57a19f9b1. Output archive 16599867215 SHA-256 d999d95454f4a09dde7c22844b971b7fe93a1c61d348f97713d2d5806f7397d5. physical-0.json SHA-256 9d08f8fb0c714df5a0c83344912ca3effda5eb3f79603f462733637ee6c27319, physical-1.json SHA-256 02825aa81e1fd754c22b7e75a6f9e49e240aec8865837a8cbafdc65c466a0dde.

|radial steps|quadrant intervals|clocks|$w$|relative Gram|angular|mixed|radial|focal|initial radius|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|192|94|31|0.3|0.018556749|0.015026679|0.0040476722|0.018556749|0.97511763|1.5581756|
|192|94|31|0.52|0.015026710|0.015026679|0.0026934524|0.010720287|0.97511763|1.5579904|
|192|94|31|0.77|0.015030181|0.015030162|0.0024162442|0.0072606808|0.97511763|1.5578004|
|372|151|61|0.3|0.018407650|0.015021600|0.0039796228|0.018407650|0.98461122|1.5581688|
|372|151|61|0.52|0.015021633|0.015021600|0.0026524094|0.010634557|0.98461122|1.5579816|
|372|151|61|0.77|0.015024859|0.015024839|0.0023746159|0.0072022441|0.98461122|1.5577943|

The central choice in the second grid gives pole heights from 1.02682138 to 1.11449431, waist displacement .89779558 and largest relative Gram error near $(t,r,\phi)=(1/12,.33720430,.05201312)$. The maximal initial norm is near $(r,\phi)=(.83096774,.17684462)$. Antipodal symmetry puts the sampled diameter above 3.1159. At $r=2.09548387$ on the first axis at time zero, $-Q_z/a$ is about 2.16368 and the divided cylinder violation about 3.69415 for every tested overlap. The waist-side fitted form and a small sampled focal value do not certify the global tube. A wider overlap reduces the radial error here but leaves the angular peak and the geometric failures. The next implementation applies a hard meridian constraint directly to a thick Cartesian motion.
