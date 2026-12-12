

# Full-disk continuations with moving reference and physical velocity


## A moving middle disk linked to its odd velocity and a nonzero physical excursion

**Numerical evidence.** Use [the two parity systems](R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#infinitesimal-and-higher-order-metric-equations-on-the-adjusted-middle-disk) for the initial velocity, and retain the actual other disks at slots 0 and 9 and the adjusted first span in the entire experiment. Normalize velocity by unit variation of the first turn coefficient. For block amplitude $a$, use the true parameter excursion from the center in the direction of the normalized odd coefficients, i.e. reconstruct the arclength oval, reciprocal turn, seam jets and polar exponentials after adding those increments times $a$. Keep the common waist curvature and the polar determinant shared. In particular the shifted position includes nonlinear terms of orders two and higher even though its parameter line is straight.

The objective includes the three components of the normalized metric derivative, the actual two-sided tensor errors of all three noncentral positions and the geometry penalties on the four positions. Its local Jacobian includes the derivative of the velocity field with respect to the moving middle map, specifically the variation of the arclength integrand and the first two angular derivatives of the reciprocal turn times normal. The first-order field from the time recursion and this differentiated field differ by at most 1.2079227e-13 on the first fitting grid. Eliminate each noncentral block independently and solve for a single middle correction. The first harmonic increment and the linearized weight by stage are (0.004, 0.014), (0.008, 0.031), (0.014, 0.051).

Use [script](https://github.com/Rogerhu12/math-research-public/blob/b755111c569b4532e1079906d33bc1a0bdf29262/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b755111c569b4532e1079906d33bc1a0bdf29262/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48920707278. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16594416172 SHA-256 31181a3e560703a630d54eb47c5f29383cdd1ca24be4e65ee4eafab9589e79fe. Files bend-i.npz contain the actual position data x, rows, K, the normalized odd coefficients and the amplitude. Their SHA-256 in order are b983373f5d84865631ec6bf28a46a924ee4f188ab23a1cffde8cfcfa7ee90772, b378f077c38a2d32394e2290b9bf12dcd3ab6b718233e0e8f85c9db9abe5d2cd, e005a41dd989ee748b66c45aa2170526e25301ec06d5f5a38982c8437cb537e3.

These are the checks at 175 angles and 17 sites per span including the left boundary. First comes the spectral peak of the normalized metric derivative, its location and rms. The next two columns use the nonzero excursion. The three original positions then give the two complete errors and worst focal ratio among the three. The last two entries use slot zero alone. Use radius 0.29869 in all focal ratios.

|stage|derivative|$v$|angle|rms|excursion error|focus|slot 0|slot 9|three-pose focus|radius|waist witness|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|0.025693411|0.030814000|0.61126676|0.0041670229|0.00010374900|1.0843256|0.00055753527|0.00058056406|0.99883001|1.4930749|0.89779558|
|0|0.024999031|0.030814000|0.62034651|0.0039265553|0.00010103068|0.99812215|0.00059385572|0.00065183052|1.0117439|1.4932509|0.89779871|
|1|0.023629932|0.029439000|0.93813768|0.0031623230|0.00019390474|1.0027085|0.00048241847|0.00055730022|1.0011461|1.4930944|0.89779672|
|2|0.022328102|0.029439000|0.63850601|0.0027891678|0.00033050264|0.98737749|0.00044410007|0.00052992912|0.99344437|1.4931246|0.89779235|

For the last coefficient vector the same velocity at other amplitudes gives the following. A failed input test is left blank.

|amplitude|metric|focus|min turn|cylinder margin|height margin|
|---:|---:|---:|---:|---:|---:|
|0.001|0.000022396859|0.98547687|0.087369676|0.19548435|0.091591749|
|0.003|0.000067614766|0.98572396|0.084673592|0.19547864|0.091591377|
|0.005|0.00011351234|0.98598688|0.081977508|0.19547182|0.091590890|
|0.01|0.00023192330|0.98671367|0.075233081|0.19544986|0.091589174|
|0.016|0.00038115188|1.0012251|0.066853363|0.19541427|0.091586174|
|0.025|0.00088968378|1.2531475|0.054083481|0.19534200|0.091579748|
|0.04||||||
|0.06||||||
|0.1||||||

The largest of the best directional cost-gradient discrepancies is 3.3119666e-9. The reference moves in the fit. This is a local direction together with two distant positions. The connecting motions and convergence at a fixed comparison are additional requirements.

## Repairing the actual waist in the moving diagonal reflection family

**Numerical evidence.** Continue [the physical diagonal family](R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#physical-disks-through-a-moving-diagonal-waist-harmonic) with central first sine coefficient .032 and then .046. Preserve both the sine and cosine sections of the turn and the shared curvature. The old interior fit missed a waist focal ratio above 1.053. Now include the signed waist inequalities themselves in the nonlinear solve. In $\theta=2\phi$ take the 768 nodes, $m=767-10=757$, $h=\pi/(m+2)$, and divide harmonic $j$ of both the turn $q$ and waist curvature $K$ by
$$
 \rho_j=\frac{(m+1-j)\cos(jh)+\sin((j+1)h)/\sin h}{m+2}.
$$
This is the normalized autocorrelation at lag $j$ of the sine vector with entries $\sin(ih)$, $1\le i\le m+1$, by the product-to-sum formula. Its nonnegative Fourier power kernel has mean one and degree $m$. Discrete convolution of the corrected nodal values against this kernel divided by 768 recovers every original coefficient without aliasing since $m+10<768$. Write $Q,J$ for the two corrected nodal arrays. Penalize negative parts of $Q-.085,\ .9765 C/R-Q,\ .9765 Q\pm RCJ$, with multiplier 1.1. This is a soft objective. The final comparisons against unity and strict positivity are what matter geometrically.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/ffaf4d1aa3597638f0abdf5b4520341793f2bcb5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ffaf4d1aa3597638f0abdf5b4520341793f2bcb5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48916215953. Input annulus/pivot-1.npz SHA-256 e357cdc2459ad48bcc84dfec14fc761a1506892ac0b8ac09744ac16c73d89696 from archive 16591300605 SHA-256 5d7553df6fea9be76fdbbf311b115b72d5404f8560167b99ade3b0f42b580174. Output archive 16593377136 SHA-256 85d241cdd8c93ad6fc210f229f59dd051e0be9477c9a9600eeb183c1c28bb921. pivot-0.npz SHA-256 ba908b109124c7eca1a1beb4ebdee0c61fe061e3caf84f97ada36e456d534156, pivot-1.npz SHA-256 646ecebdce2623d277bcbcce654ace9b42f6d167c50e099cacf37eefedbd6770. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 315 angles and 16 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00066784797|0.030347286|0.20696371|0|1.052856|5.600000e-7|1.531853|1.493152179|0.8977944971|
|0|9|0.00063715911|0.030347286|0.20696371|0|0.9909034|0.1463587|0.4880008|1.493153513|0.8977928219|
|1|9|0.00064427752|0.030347286|0.20696371|18|0.9921778|0.02091871|1.431482|1.493149417|0.8977880123|

Maximum of the best relative directional gradient discrepancies 3.049305e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.276198972,-0.477507184,0.374822984,0.178570347,-0.119460409,0.0301123352,0.0391017982,-0.0387488811,0.0313703642,0.0460624960,-0.0229135596,0.285016845)$. The smallest sampled divided area is 0.35197816. Finite stages give neither an all-time path nor a reach bound.

Taking all three maps in the first and second stages, the extrema of the corrected nodal tests are as follows.

|center sine|min $Q$|max $RQ/C$|max $RC\,\lvert J\rvert/Q$|
|---:|---:|---:|---:|
|.032|.08402556|.97682572|.97842542|
|.046|.08384490|.97706363|.97967939|

These values have ample margin against zero and unit curvature ratio, even though the tighter optimization targets are missed. No rounding enclosure or complete interior tube test was carried out. Keeping the first sine mode nonzero removes the previous two-axis condition at the middle, while the interior error remains above the desired tolerance.
