# Letting the spatial waist move independently of both signed lid positions

The [script](../scripts/r940_free_the_spatial_slope_of_the_swept_waist_and_its_gauss_curvature_between_two_true_lids.py) and [parameters](../computations/20261211-lid-positions-and-true-spatial-waist-waves-with-a-reserved-swept-sector.json) for run 48692089604 start from intrinsic-transport-2.npz of run 48674862617 with SHA-256 c71b73f50f49e82c86ad62d63d9df3cec8f16e2c823c153bbc98ea74b5d169d5. Use the parameter path followed by an output directory with the configured input at its specified path. The saved wave-0.npz through wave-2.npz have SHA-256 digests

- 5bbdce0579f45fd440ec837168ceae828b3921aaad66efbdc08c5620b3aa33db
- 435676bfb5c5724f46f6371c53942aeebc91469c3e98fcc079bd8b8c11f8b0bb
- 60a6b2da67bc005ae4c7cca3ec94863ebac96b7cc7bccc4f4541530e17d4a650

The [starting fit](../notes/2026-12-11-intrinsic-transport-on-the-entire-pair-of-signed-lids-with-a-literal-sweep.md) coupled the inclination and intrinsic geodesic curvature. Here the projected seam is fixed but its height changes. With $a$ the horizontal normal angle and $\rho$ the horizontal radius of curvature, the slope multiplying $\rho$ in the height derivative is
$$
 \left[-.115z_0\sin a+\sum_{j=0}^2 z_{j+1}\sin((2j+1)a)\right]
 \left[1-S_9(a/a_*)\right]
$$
using the clamped ninth-degree step with the existing cutoff $a_*$. The prescribed geodesic curvature parameter is $.115z_0$. The fifth parameter $z_4$ sets the Gaussian curvature used in both normal second jets. The slope vanishes throughout the swept circular part. At the other mirror it has vanishing even derivatives through order four by the sine factors and order-five departure of the step from zero. Thus the spatial rim reflects with the same regularity and the horizontal semiaxes retain their difference $.8845$. Recompute the clock, frame, signed second jet, meridional circumference target and both physical collars.

Write $f$ for the full residual with Jacobian $J$ in the two lids and their radial targets. Centered differences of rebuilt shapes give the additional five proposed columns $T$, scaled by the parameter rates. With positive diagonal damping set $H=J^TJ+\mu D$, $M=T^TT+\mu E$, $B=J^TT$. The reduced solve is
$$
 (M-B^TH^{-1}B)a=B^TH^{-1}J^Tf-T^Tf,\qquad
 d=-H^{-1}(J^Tf+Ba).
$$
This block elimination takes six solves with a common sparse factorization. Each trial uses the actual changed waist and both actual lids. Shape bounds and auxiliary residuals restrict this fit and furnish no lower bound on general accuracy.

## Physical results

At each stage the independent grid has 139929 sites on each lid at the final check. Relative peaks use the generalized spectrum of the Gram difference against the radial target, focal ratios use $.2948$ times the maximum absolute principal curvature. The last two columns give the maximum chord and minimum tangent ball radius in the separate sampled full-body comparison.

|stage|north peak|south peak|north focal|south focal|chord|ball|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.07197904|0.07075608|1.16004694|1.10282291|2.93132556|0.29664236|
|1|0.05882771|0.05881786|1.02767571|1.00705073|2.93241251|0.29449921|
|2|0.05715984|0.05564738|1.02572241|1.00882503|2.93501203|0.29630527|

All twelve waist updates decreased their own joint objectives. The last vector in the order above is $(-0.1970084461,0.0008172030,-0.0013597542,-0.0000862280,-0.2588471283)$. The effective waist radius is $C=1.0724712085$ with circular-sector reserve $.0466584555$ before subtracting the $.011$ inner buffer and $.032$ transition. The two sampled literal sweep errors are below $10^{-15}$. That is only a local property of the prescribed patch.

The largest final northern metric error is at normalized radial coordinate $.162179$ and angular coordinate $.153809$ in the quadrant of length two. The northern focal maximum is instead at $.98737,1.571777$, near the pole. The largest southern metric error is at $.09474,.144531$, the focal maximum at $.256,.182617$. The maximum absolute angular and mixed transport discrepancies are respectively $.57429,.64226$ north and $.55823,.64619$ south rounded up. The minimum outward radial support on the north side is still negative at $-.02153$ approximately. No star-shapedness is claimed.

The independent relative peaks are smaller than on the starting physical pair, but both focal tests now fail. Even with the sampled diameter $2.935012$ as the scale, both observed focal ratios exceed one after rescaling by $2.935012/2.948$. These changes of the spatial slopes at fixed projection do not supply a converging isometry.