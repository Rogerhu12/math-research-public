# Actual fixed-clock, potential and material-orbit returns

All results below are actual output reads. They remain incomplete.

## World-coordinate fixed metric and separate design

Actions47196206294, sourceb82fec68cbeec9253546a5f107ac5236f86a876e, has three completed arms. The fixed reference spectrum.0141574351 became.0944589635 after J30→33 and.0526867980 after J33→39. The final ABC maxima were(.0477371555,.0306928889,.0091079920). Its analytic derivative check was1.3446e-10 and reference angular-doubling change at most2.35e-11. Neither small check makes the failed geometric solve a convergence result.

Fixed artifact15770319369 has ZIP SHA256 `70cc8350257c57283ba857655bc79646b175b10ce114ff27d91986d6261e6467`. Actual fixed24/fixed28 JSON hashes are `fbb0a61c570566972a0d9b09138687b75841fd2525347693e8e769243b8d74bf` and `eeb469b849bd07fac1fdf68ed60ef09b90f993dc28e97013913a7858abdfecb3`. A new exact nested start checks all six spatial fields before optimization; it does not repeat a different projection and call it refinement.

The independent design26 output has arc spectrum.00909394671175, material/Dsample=.20293090750, kappaDsample10.00994533, support.2370233760 and sampled reach upper.2571211863. Artifact15769712850 ZIP SHA `9800b5ba6a8175c1899671d31139bab6c374c41ece31dbad21da24254fa06f5a`; design26.json SHA `d2a6f0da2f892d53528ac755ed6f30599c13cd06aa5770bb821fcb794deb8308`. This is a changed radial metric, with worse support.

The saddle arm finishes at spectrum.0527123464, Dsample3.03236100, curvatureDsample23.27265329. Its fixed-weight five-point ratio.1709162 can be strengthened by feasible reweighting, but still does not solve the metric/thickness problem. Artifact15769618197 ZIP SHA `43a9e0340c42215ab7121d3b174384cb68dd84822ab59488e5e4d97c0a7b286f`. No repeated solve of that failed terminal map is scheduled.

## Active material latitude

Actions47196658352/job144576547554 ends with the active latitude still at the mirror waist. Actual arc spectrum.0134649939733, material/Dsample=.2004754593, curvatureDsample9.949987538, support.2518353848. All-angle arclength witnesses locate the same .512632575543 bound; no unmeasured amplitude reserve is asserted.

Artifact15768909356 ZIP SHA `173d8777e812a81eb7d96c96eb588cd66c337c06d4ca6a96140c3b223a40d23d`; orbit.json is31526B, SHA `356260e6a75d19bcb8e9554b4c492cc2eb33d43ade6cbd34af48ed50bdd83e6a`. The next distinct input change allows the three actual cylindrical profile parameters to vary jointly with the complete shoulder.

## Whole-potential first run and actual development

Actions47198806249, source9c424da6754f8d4df96ba71b1feedc7aea206b47:

|Arm /job|Scalar MA maximum|Spherical curvature defect|Actual world Gram|Actual cap position seam|
|---|---:|---:|---:|---:|
|fixed /144584341373|.2288721624|3.324020680|6.498063711|.02775163693|
|design /144584341903|.05274035724|4.427764446|1.554669716|.03978411896|

The measured equation derivatives pass relative checks5.08e-7/4.84e-7. The sampled material/diameter readouts drop to.18804/.17981, and local curvature/diameter rises to13.8174/14.4848. None is a solution. The actual world coordinate error is materially larger than the scalar residual, exactly as the independent development was intended to detect.

Fixed artifact15769554681 ZIP SHA `7a71d8b3efb065b284b65c712c8e382e0f3fdad6893b7a52e3ada66d2857bb70`; solved.npz SHA `f3c2bb0e875dd9a4cb402091eb88602bf40e7e3f92bd8b8dd4f74a6a2632c485`. Design artifact15770194339 ZIP SHA `64737b58b0076bf3c6d77c5890973effdc6ab0eb35e8eb5c3f3c192056ff8466`; solved.npz SHA `f1dbc1ecfa00d9d35ce14d825be2b98edfa97307e026e6c90aac2218b44f0a8e`.

The two independently prepared metrics differ in last floating bits. Fixed's identity b57e1b19b31c4c808aaedff4afa87020e897b569c2c7a680c2f61006797f73e9 stays unchanged inside its branch. Design starts from4913bbe6edcd5bc9ccf5caea1e2f08fe036511628616b18645e8b80cb89808b2 and changes it. Future exact cross-run comparisons must reuse one actual NPZ rather than independently prepare it.

## Direct angular world transport

The new diagnostic integrates the actual angular frame defect v, using the same squared-distance field and only its two-jet. With the coframe a,b,c and radial connection omega,

```
v_t = v cross (-omega,0,a) - (MA L r R/W³,0,0)
v(0) = (0,c(0)(1-2pi/T),0)
B_world = R² a v_z/(L r)
C_world = R²(2b v_z-2c v_y+v_y²+v_z²)/r².
```

T is the original equatorial spherical length. These are the world Gram entries of the same period-normalized spatial development, rather than a substitute scalar equation. The isolated module carries all parameter derivatives through the same RK4 stages, including radial-metric and log-length changes. Before it is used in the optimizer, its outputs are compared pointwise with the saved actual161×192 developed maps from both failed arms, and both fixed/design derivative directions are independently checked. Radial-step and angular errors remain to be refined. No full C² cap weld follows from checking only its position seam.
