# R2546. All-time embedding and amplitudes of the solved two-resolution position fields

**All-time geometry of the actual fourth layers.** Start at either three-layer predictor in R2530, with its own R2506 initial embedding. Hold the complete three-layer time rule fixed. For that input and each of its two resolutions, take the thirteen solved position increments of R2530, append the zero increment at time zero, and form the cubic not-a-knot interpolant. In the vector space of physical position fields on the sphere take the convex hull of zero, all solved increments and all Bernstein controls of the cubic pieces, including **both** resolutions for this input.

Every continuous time selection from that finite convex hull, vanishing initially, added to its predictor gives a continuous path of spatial $C^2$ embeddings with
$$
 D_0<3.306938,\qquad \delta_{\rm mat}>.6632605>.2D_0,\qquad
 \delta_E>.0649605.
$$
Reach truncated at .3308 equals focal radius truncated at .3308. Thus the curvature test $\max_i|\kappa_i|\le3.0238$ would suffice for the required reach. These statements include the two cubic and two broken linear interpolations per input and arbitrary continuous time blends between them. The metric of a blend requires its own estimate.

**Enclosure.** Use the stored dyadic spatial knots of the fourth layers, unlike the analytic grading rule for the previous three layers. Use the exact endpoint equations of R2506 on these actual knots. They are strictly increasing, begin at zero and end at the exact chart lengths. They give a common two-jet at the seam, reflected waist and Cartesian pole. Earlier layers use their original R2506 definitions. Treat each binary64 time and input coefficient as dyadic. Apply the Bernstein and Fourier hull proof in R2506, including its checked Arb midpoint error, endpoint matrix error, angular second derivative remainder and outward final allowance. There are 14 time columns with absolute Bernstein weights below 7, angular mode counts at most 83 per component, and seam matrix entries below 200 in absolute value. In particular the roundoff estimates there apply unchanged. The following bounds cover the nodes and the cubic controls together, in microunits for position and milliunits for derivative columns. Each block uses all three R2530 archives for its row.

Input and grid|Shoulder|$x$|$q$|Disk|$r$|$q/r$
---|---:|---:|---:|---:|---:|---:
A lower|17.54|.202|1.205|2.702|.01497|.00422
A higher|17.40|.200|1.197|2.684|.01490|.00419
B lower|.712|.00739|.05102|.09211|.000889|.000150
B higher|.703|.00748|.05214|.08943|.001536|.000432

These are norms of physical fields and their derivatives. Hence the bounds persist under spatially constant convex weights even when the two resolutions have different knots. Add the appropriate R2506 row, then combine the two derivative columns in quadrature. Relative to R2151 the position change is below .000197, with derivative operator norms below .00418 and .0082 respectively. The R2159 minimum singular values .22777 and .86250 therefore give immersion and oriented unit normal change below .0186 by continuity on the straight homotopy. Indeed the sines of the plane angles are bounded by the derivative prices divided by the respective minimum singular values. The weighted support margin from R2155 stays positive since
$$
 .11476-.000197-(1.987947+2\cdot .3308)\,.0186>0 .
$$
Its flow proof gives embedding and the stated equality of truncated radii. For the diameter use the unchanged R2506 initial value. Charge twice .000197 to the two R2151 displacement bounds. Finally $3.0238\cdot.3306938<1$. This proves the reduction to a curvature test without inferring the curvature from sampled values.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/92b50be2ee04a73bea010227a2a530089a0142c8/.github/workflows/larger-6b811939-all-time-position-and-angle-of-the-two-nested-physical-solves.yml) · [Public run 48949728169](https://github.com/Rogerhu12/math-research-public/actions/runs/48949728169). In table order, part, coupled-report JSON SHA-256, artifact and ZIP SHA-256.

~~~
0 7f55f59786d6c35fcb3fcf9c469f83361b4c4299745ab39392d7f4ee12c00fa6 16606059263 578395a37612e914c68318e72c1c4c97a00ac91d0f9f301161533a02d541bc9e
1 6c2e91df400555d597b4f67ae60c3d8c98dc5ea469514af1507372439a1ffdcc 16606417828 c54b631d6dffb85f2638625558f2962e1ab23caf4dde94bedbf7396a67a77ca9
2 b92da05f940fd10db2ca5495776e277a91b96ddb1be6d1d3852b7a723d77d4b7 16606346998 5922bcde993c81a74bdcc300ade745fc880b708bb69a6c68dafb8598932e3118
3 703b29ec2edff1252b9ca80ec9ea976b4451f5d7d5a8f74231a9f6a52ac04752 16606273707 89ba57f2bbe69004d3f7fb168bf365828a35bacc0358d727c049146cf1826e50
~~~
