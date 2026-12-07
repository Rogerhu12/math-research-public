# Complete signed-shoulder and true Robin-cap cold sources

Session Astra-larger-6b811939-20261207, 2026-12-07 (Asia/Taipei). This records reproducible numerical inputs and returned failures, plus a reusable spherical-cap solver. It does not claim a closed isometric movie, a continuous numerical error certificate, or the missing full-body reach.

## Complete source set and independent inputs

The only shared solver dependency is the already published [larger_block_lobatto.js](../computations/larger_block_lobatto.js), Git blob 710c354b01026d712772930d88588ce726ceb6e6. The following complete UTF-8 sources contain their inputs and use only Node built-ins. No generated state, omitted seed, or unpublished function is needed.

| Source | SHA-256 |
|---|---|
| [larger_signed_layers.js](../computations/larger_signed_layers.js) | 8907469e16bbf20c9e5cebb281108c1f239bcec05abe7dc474263a5677e1c2d6 |
| [larger_signed_layer_branches.js](../computations/larger_signed_layer_branches.js) | 144660bd240ea608ff8de68a057215fa9a1454b90030eab7d4335b0394245398 |
| [larger_signed_layer_refine.js](../computations/larger_signed_layer_refine.js) | 0c96932946666aaf477be3d269b4c0bf776b063900f5b8736f9768ff4782b008 |
| [larger_signed_layer_reciprocal.js](../computations/larger_signed_layer_reciprocal.js) | 86cf7193b7a95e08bd7391027e1566efdf057ff55e16f86be6e609da33a6b6f1 |
| [larger_signed_metric.js](../computations/larger_signed_metric.js) | 90b78e47f30f0b2b3ac8ee825707e7786122578f52a6942a37124f4ca9c2b68c |
| [r1381_sphere_mixed.js](../computations/r1381_sphere_mixed.js) | d99b271d9c1160768c05210d1b6e1ff68d3b5e7af25c5eb96660466453b5b964 |

The four-layer input is exactly:

    {"waist_perimeter_radius":0.8590125446526646,
     "signs":[-1.4902658845794048,2.739145821936463,2.7844059749835544,-1.8912586296426508],
     "layers":[0.4247769677384407,0.23993915860099055,0.3152426782388129,0.03494115725860948],
     "polar_profile":[0,0,0,0],"ramp":0.044}

The cold initializer follows the small branch to the independent target gap 0.4093382921718692, temporarily freeing its first optical length. Before every fixed-word refinement it restores the entire literal word above. The degree/order sequence, quadrature evaluator, angular gauge, endpoint equations, and physical reconstruction are all in the sources. Changing a layer during the initial design is not counted as refinement of a fixed metric.

Run from the computations directory, with any output states placed in a runtime directory:

    node larger_signed_layer_branches.js --family five --gap .037476943506250006 --modes 6 --order 6
    node larger_signed_layer_refine.js --levels 9:8,12:9,16:10
    node larger_signed_layer_reciprocal.js --levels 9:8,12:9,16:10

The branch command reports both requested target and actually attained endpoint. Its curvature stop can end before the requested target; it never licenses reporting that target as attained.

## What the signed calculations actually returned

The ordinary n/m field uses negative physical hoop curvature n and the opposite sign for its stored mixed component. Its reciprocal formulation is R=-1/n, V=R m_code. Thus the physical components must be reconstructed as

$$
\ell=-KR-\frac{V^2}{R},\qquad m_{\rm physical}=-\frac VR,\qquad n=-\frac1R.
$$

The reciprocal waist has the exact full function R=rho(phi), V=0. In contrast, truncating the Fourier series of -1/rho in the old n variable introduced a true initial hoop error about 0.03686821 on this input. The new variables remove that particular mismatch; they do not remove the nonlinear Fourier tails or the mean boundary equation.

Completed numerical evaluations of the literal four-layer word gave:

| Formulation / degree | Actual Cartesian Gram sample | Sampled C times D | Material witness divided by D |
|---|---:|---:|---:|
| ordinary n, J=9 | .05209916 | 10.06984 | .15803313 |
| reciprocal R,V, J=9 | .00643293362 | 9.63127 | below .2 |
| reciprocal R,V, J=12 | .00730638845 | 9.89863 | below .2 |
| reciprocal R,V, J=16 | .00582012 | 10.46411 | .15650893 |

The ordinary J=12 homotopy stalled at fraction .12203125, so that stage did not complete. The reciprocal three-level sequence also does not establish convergence, ppm accuracy, or sufficient thickness. Its final physical weld has a second-jet discrepancy about .007695. The default five-layer coarse endpoint instead returned Gram .004654146666, D 2.263593532, sampled C 4.10499381, C D 9.29203744 and a material ratio .04648429. Its fixed-word J=8/10/12 successors failed the joint error/thickness requirements. A minimum evaluated normal chord is an upper bound on reach, not a lower bound.

The right boundary of the published reciprocal solver omits the R zero mode. That zero mode is not the original n mean in either normal-angle or material-angle measure. The missing original scalar condition and all nonzero complementary cap modes remain obligations. A finite root that matches every retained R/V row is not evidence that the original complete Gauss-Codazzi problem closes.

## One analytic metric, evaluated consistently

The legacy layerMetric evaluator in the first four sources uses 321 reference RK4 nodes and cubic Hermite interpolation. It supplies radius from that interpolation while evaluating p=tanh U and K from the optical formula. These are useful fixed numerical inputs for reproducing the reported failures, but the supplied r_s and K are not literally the derivatives of that Hermite interpolant. The old and the new evaluator must not be conflated in a claim of fixed-g convergence.

The separate integralMetric source defines one actual radial metric by independent literal data. At each transition, B changes between consecutive signed values by the cubic step 3v^2-2v^3 over its explicitly specified ramp; the final value is 1. Let

$$
U(\tau)=\int_0^\tau B(a)\,da,\quad
r(\tau)=r_0\exp\!\left(-\int_0^\tau\tanh U(a)\,da\right),\quad
s(\tau)=\int_0^\tau r(a)\,da .
$$

Then s is strictly increasing and this same definition gives

$$
r_s=-\tanh U,\qquad
r_{ss}=-\frac{(1-\tanh^2U)B}{r},\qquad
K=-r_{ss}/r.
$$

Sixteen-point Gauss quadrature and monotone inversion evaluate these functions. The numerical cell-size argument does not alter their analytic definition. The optional literal polar coefficients define the complete conformal polar function; they are not fitted on output samples.

The completed 202-station comparison between maximum optical cells .072 and .035 gave differences in r, p and K no greater than 4.44e-16, 8.88e-16 and 3.02e-14. The old Hermite evaluator differed by about 2.70e-9, 9.49e-11 and 9.18e-9. A pure spherical reference agreed with its closed formula to 1.33e-15 in curvature. These are floating-point checks, not outward-rounded interval bounds. The independent integral module is not silently substituted into the four legacy replay commands.


## True material curvature mass and one angular primitive

Two further complete sources are supplied:

| Source | SHA-256 |
|---|---|
| [larger_signed_layer_primitive.js](../computations/larger_signed_layer_primitive.js) | 6d1f39ca8382488d9da2668ee2bf63a7db0c56dbbadbf1830449f3941573ac89 |
| [larger_signed_layer_mass.js](../computations/larger_signed_layer_mass.js) | c53a8e724defeb6633abe034c884cd9dc5fe4872956e2f700b42f9cef246e1e5 |

The common base keeps the old evaluator as its default. The explicit word option radial_solver=gauss16 selects integralMetric and is used by the new mass command. The optional angular primitive and mass recovery are invoked explicitly; the old replay commands retain their original geometry. The base also fixes the raw unpatched Gram diagnostic to include its actual E-1 term, which is necessary once X_s is supplied by the angular primitive.

With w=dq/dphi=rho(phi)/r0 and material angular averaging, define

$$
C=r\left\langle\frac1R\right\rangle_q,\qquad
C_s=r_s\left\langle KR+\frac{V^2}{R}\right\rangle_q,\qquad C(0)=1 .
$$

Given C and the nonzero R Fourier coefficients, the constant R0 is recovered from the first equation. Its derivative is strictly negative, -<1/R^2>_q, on the branch R>0. Thus it uses the original physical hoop mean, rather than identifying that mean with the mean of R. The source differentiates this scalar recovery in the state Jacobian. The averages are implemented by the stated angular quadrature; no interval error estimate is claimed.

The complete cold entry point is:

    node larger_signed_layer_mass.js --levels 9:8,12:9,16:10

It starts from the independent four-layer branch, fixes the entire Gauss-defined target, and refines the original C evolution and nonzero returned rows. It outputs Ccap, Cshoulder and their physical hoop-mean residual separately. Its right boundary still contains only the nonzero R/V rows: the final condition Cshoulder=Ccap is measured, not imposed. Additional genuine design controls are being used to solve that missing condition; a partially completed design continuation is not a completed root or a fixed-g refinement.

For the Cartesian reconstruction, let E(s,q) be the hoop unit tangent obtained from the continuous radial Darboux initial-value problem. The D2 symmetries give zero angular mean. A single center is defined by c_z(s)=<X_radial,z(s,q)>_q, so c_z'=<S_z>_q and c_z''=<ell N_z>_q from that same initial-value problem. The new reconstruction is

$$
X(s,q)=c_z(s)e_z+r(s)\partial_q^{-1}E(s,q),
$$

with the zero-mean periodic angular primitive. Its first and second radial derivatives use E_s=mN and E_ss=m_s N-m ell S-m^2 E, together with the derivatives of this same center and radial metric. No frame identity is substituted for the Gram matrix of these actual positions. The implemented Fourier primitive, radial integration and cubic-state derivatives remain numerical approximations; neither a continuous certificate nor a reach lower bound follows from the sampled audit.


## A true spherical Robin cap with all prescribed mixed modes

The standalone spherical source implements the positive-cap scalar problem used in R1246. On the fixed round metric, S=Hess_g f+K f I and det S=K. The scalar potential represents the shape tensor. Its auxiliary support-surface immersion has first form S^2 g and is not used as the requested isometric cap. The actual spatial cap is reconstructed separately from the original g and S by the Cartesian Gauss-Weingarten equations.

The two boundary numbers are rim radius R=.8716683960546954 and outward polar slope p=.17139786264515475. They fix the spherical radius b=R/sqrt(1-p^2)=.8847611855308184, cap polar arclength b acos p=1.2373809627834038, and K=1.2774616645871484. The entire prescribed mixed function in the shoulder-toward-pole frame T is

$$
S(T,E)=-.20477403426685983\sin(2q)-.06285069611258032\sin(4q).
$$

All higher prescribed sine modes are exactly zero at every refinement. The outward polar frame U has T=-U with the same normal and angular E, so S(U,E)=-S(T,E). Both coefficient lists are explicitly returned. The source imposes the complete Robin boundary condition through its basis; it does not fit just two values while leaving the other mixed modes free.

    node r1381_sphere_mixed.js series .8716683960546954 .17139786264515475 -.20477403426685983 -.06285069611258032 --mesh /runtime/cap-mesh

An actual independent native run under Node 24.22.3 used precisely that command and completed all three levels:

| J / radial order / angles / radial steps | Actual spatial Gram sample | Independent sampled det S-K defect |
|---|---:|---:|
| 4 / 5 / 48 / 80 | 9.180072482406487e-6 | 5.136065365571874e-4 |
| 6 / 8 / 64 / 100 | 1.9412706220300897e-8 | 2.6189629231954115e-6 |
| 7 / 12 / 80 / 160 | 2.1132448889130107e-10 | 2.1287260842939304e-9 |

The complete stdout SHA-256 is f3e3e91a21a9bf9ce0b344a9c397ca9e9a54328c100ad831db22cb20c71d17b2. The third returned complementary hoop coefficients begin (1.1358998445514263, .21028932141052156, .0620918151337379). Sampled maximum principal curvature is about 1.4082461026. The actual Gram calculation differentiates spatial positions in the material angular variable; it does not substitute the formal orthonormal frame identity.

All three output meshes have the same 64 angular by 32 radial material grid, 2049 vertices and 4032 faces. Their UV coordinates are identical. The native byte/hash identities are:

| Mesh | Bytes | SHA-256 |
|---|---:|---|
| cap-j4.obj | 323119 | 59937fdf8668853bc4ad8e5820b740f642151582428bf0e3dcfcc7a5140a756e |
| cap-j6.obj | 323136 | f8b0f59d7f50faba8fef634069ed2201fbd3333e2e93a38791e35c4e61bf2621 |
| cap-j7.obj | 323135 | 7e3e294ecd1f35fc19e9d8ac6ae3f0a2352174fc0434bf6c17efe1e4122969be |

These are refinements of one open disk, not three movie times. Floating-point output from a different Node version has a separate identity. A continuous numerical cap certificate and refinement to the original approximately 1e-11 tolerance are still absent.

## The actual remaining closed-surface equations

The prescribed mixed word came from the strong-waist shoulder design, but its complementary hoop mismatch remains approximately (-.035824,+.018713,-.051198) in the first three rows. Its measured pole-placement error is about .204 and a trial completed diameter is about 3.95. None of these values satisfies the R1381 full-body budget D<=10/3.82. A weak-waist design with smaller diameter cannot supply this strong-waist geometry.

R1314/R938 already contain the auxiliary projected-area identity; its spherical specialization supplies the missing mean equation and is reused without a new result number. After every nonzero cap row matches, the remaining mean must still satisfy that identity. For the R1381 lambda family the actual required shoulder area transfer is

$$
W(\lambda)=\pi\left(\frac{555227}{3792360}
-\frac{392863}{62573940}\lambda
+\frac{12673}{100118304}\lambda^2\right).
$$

A static cap root does not give a nontrivial fixed-g movie. The current work therefore continues with the complete complementary function, the genuine mean equation, and actual fixed-metric parameter dependence. Any closed successor must separately retain the material lower bound, positive image change, full-body diameter and all cap/shoulder normal pairs.

The public workflow visible-larger-6b811939-cap-and-signed.yml runs the complete new curvature-mass cold chain, the exact-metric consistency checks, and the spherical cap and retains numerical returns and meshes as runtime artifacts. Its outcomes are recorded only after the complete job logs actually return.

## Actual completed public replay

Run [47778334206](https://github.com/Rogerhu12/math-research-public/actions/runs/47778334206), job 146490920123, completed successfully on 2026-12-07 at 08:13:36 UTC. Its actual pull read bace52133a09ad03159c5d996a24464d4b731fba and found empty differences in all three README files. Node 22.23.5 verified all eight complete source hashes above and the existing Lobatto dependency before starting from the independent literals.

The spherical-cap Gram samples were 9.180072481518309e-6, 1.9412706220300897e-8 and 2.1132448889130107e-10. The public check compared every UV and face row across the three 2049-vertex, 4032-face meshes. Its separate output identities are:

| Public mesh | Bytes | SHA-256 |
|---|---:|---|
| cap-j4.obj | 323136 | 690f565f8128ab996aafc091c0fda235d70eacbc798cba6d7b915ab9a0a66095 |
| cap-j6.obj | 323136 | f8b0f59d7f50faba8fef634069ed2201fbd3333e2e93a38791e35c4e61bf2621 |
| cap-j7.obj | 323136 | c19f5939fa273717fa8abe19c212b3cd0868db92f27d8081d869d14a88e47ab4 |

The independent metric check returned r/p/K differences 4.440892098500626e-16, 8.881784197001252e-16 and 3.0142555118573e-14 between the two quadrature cell sizes; K+r_ss/r was at most 4.440892098500626e-16 and the spherical closed-form curvature discrepancy was 1.3322676295501878e-15.

The complete new mass chain used precisely the same entire word, including radial_solver=gauss16, at all three resolutions:

| J / cap radial order | Actual Cartesian Gram sample | Sampled C D | Material witness / D | Original physical hoop-mean residual |
|---|---:|---:|---:|---:|
| 9 / 8 | .00039584378048873603 | 9.647068709523744 | .15501958869107213 | -1.3232343178499558e-6 |
| 12 / 9 | .0002516210827846605 | 9.930055650404451 | .15578204101125406 | -8.695043231350433e-7 |
| 16 / 10 | .00015679769118593447 | 10.445156464354055 | .1567414645578376 | -1.3017208708181939e-6 |

All retained homotopies reached fraction one. The final retained collocation residuals were 1.1336114338900135e-11, 2.98589450598043e-9 and 4.547031279921505e-9. The J16 physical seam discrepancies in position, first derivative and second derivative were .000011589855247182365, .00026845970303220144 and .009193116151609258. Its diameter sample was 2.59154495341246 and curvature sample 4.030474736932586. The J9 raw unpatched Gram diagnostic, including the corrected radial E term, was .000303816921480448.

Thus the actual spatial Gram improved across this sequence, but the original mean did not converge monotonically, the final thickness budget failed, the material ratio stayed below .2, and the second derivative seam remained substantial. None of these numbers is promoted to a whole-domain or full-time certificate.

The complete scientific returns and upload receipt were read. Artifact 16040868361 contains 15 runtime files, 360862 bytes, ZIP SHA-256 e9e2f9aa3fecaa5a666f206f6a7fcffe59111de725b7e1ebbb035d80ef4282eb. All generated states and meshes remain outside Git. These are completed cold computations with their actual limitations, not a completed research topic.
