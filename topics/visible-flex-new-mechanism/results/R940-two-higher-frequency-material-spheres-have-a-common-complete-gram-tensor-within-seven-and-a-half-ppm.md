# Two physical spheres with one common tensor within 7.5 ppm

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved by ball arithmetic.** There are two $C^2$ embeddings $F_0,F_1$ of one marked sphere with
$$
 D(F_0)<2.989,\qquad
 \min_i\operatorname{reach}(F_i)\ge .299,\qquad
 \delta_{\rm mat}>.901894879,\quad \delta_{\rm E}>0 .
$$
If $G_i$ are the actual first forms, the single tensor $g=(G_0+G_1)/2$ satisfies
$$
 -7.5\cdot10^{-6}g\prec G_i-g\prec7.5\cdot10^{-6}g
$$
on the full sphere for both maps. These are new maps. The assertion does not concern a transition or fixed-data convergence.

## Construction

Use [the physical refinement](https://github.com/Rogerhu12/math-research-public/blob/9cbf4a22b3c27c9c20f6d08506747f0920bbac42/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9cbf4a22b3c27c9c20f6d08506747f0920bbac42/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48835114147 with the [first pair](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md) as input. It produces the [second pair](../notes/R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#refined-parity-and-four-inserted-knots-on-the-paired-equations) after 38 and 62 more physical steps. Archive 16554000457 SHA-256 ef8d6e1cbb6f8d371f8b03587f112f7229304c1b840d94e747c4de518089376f. pair-0.npz SHA-256 0d25cdf63ab7725b6986ffb369d5188de8b90f0c3f1604c2f9acb17ae1590967, pair-1.npz SHA-256 bb83622c6c4da25f8b43f4084983b01cb5c1fa36fb1ded679b4c5f9674c45dd7. Use stage 1.

The formulas, material atlas, order of coefficients, decimal convention, half-turn and mirror extension are exactly those in the construction of the first pair, with the following changes. The radial knots are
$$
 0,0.008,0.019,0.041,0.054727,0.063,0.078,0.121,0.13492,0.175,0.206,0.242,0.254166,\quad
 0.319,0.331482,0.398,0.479,0.505,0.565,0.652,0.743,0.83,0.896,0.948,0.98,1.
$$
The first parity now uses $0\le j\le20$ and the second $0\le j<9$. The first 16 controls again specify the waist and the shared pole determinant. Each of the two remaining blocks has $3+3\cdot24\cdot30=2163$ entries. The exact Hermite two-jets are unchanged in form. Thus the proof of mirror and pole regularity applies verbatim.

## Entire-domain bounds

Use [the complete endpoint verifier](https://github.com/Rogerhu12/math-research-public/blob/4eef8cb8acaa1ba9cd48dea96f79475d7235df03/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4eef8cb8acaa1ba9cd48dea96f79475d7235df03/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48841161663 on this same binary64 vector. Archive 16554108422 SHA-256 225dd21a6d0f9df58526fcee2f1ae1861dd17052fbc168981e43d83d31ad8f49. The first trial with 512 angular panels left 5,366 focal test failures at its radial depth limit. The complete second trial used 2,048 panels per half-turn, Taylor order 12 with the last derivative evaluated on the entire interval, and 154-bit Arb operations. The reports **tube-512.json** and **tube-2048.json** have SHA-256 7a491c9d3a3cd4cd82becaa0c032467ae114fcd6a6a4c67c65c50e681659b10b and a7785ec3e2af282d9ca2a85109312fb23303723f4393866ffb85043b5e3148ae respectively.

The angular radius is now $\pi/4096$. The [Bernstein and Taylor enclosure proof](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md#whole-domain-verifier) uses degree five in the radial direction independently of both angular cutoffs. It applies up to harmonic 41 here. In particular the polar quotients remove only exact zero controls, the two normals use $T=V\times U$, and the two Gram differences are formed on the **same** material angular interval before applying a range enclosure. The verifier accepts **268,710** radial leaves with depth at most six and no unresolved region. Its successful tests are

* positive frame area and positive vertical velocity off the pole, including the positive divided limit,
* positive definite $|T|G_i\pm.299(T\cdot D^2F_i)$ in the scaled frames of the first proof, with tangent connection terms allowed,
* $|T|X_{\rm hor}\cdot T_{\rm hor}>.299|T_{\rm hor}|^2$ off the pole, with the common double zero divided out on the final radial span,
* pole height above .299 on each upper disk and $|F_0|<1.4945$ throughout,
* both matrices $7.5\cdot10^{-6}(G_0+G_1)\pm(G_0-G_1)$ positive definite.

Consequently the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) proves the two embedding and reach statements. The last test gives the asserted common metric inequality directly.

The half-chord difference is enclosed by $.901894879048782003420417493709322458801033\pm1.95\cdot10^{-43}$. Thus even the upper bound $2(1.4945)$ on the initial diameter leaves margin greater than .00519487 for either sign of the alignment. As in the first pair, vertical monotonicity and the saddle waist identify the equator up to a rigid motion, and the positive first curvature harmonics differ by $.004/C$. Hence the two images are noncongruent.
