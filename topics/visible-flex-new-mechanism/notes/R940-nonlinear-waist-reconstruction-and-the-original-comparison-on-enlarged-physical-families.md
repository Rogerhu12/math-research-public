

# Nonlinear reconstruction of the waist and the shared tensor on physical disks

## A free common curvature function and five physical positions

**Numerical evidence.** Use a new shared seam field
$$
 K_0(\phi)=\sum_{j=0}^5 k_j \cos(4j\phi)
$$
in the physical position of [the straight-chord family](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md), with no sign constraint. Differentiate the product with $\rho n$ through both angular derivatives. The transverse waist acceleration yields this common Gauss curvature exactly because the normal curvature of the waist is $-1/\rho$ and its torsion is zero. Use one shared log polar scale $u$, so each map has polar curvatures of magnitudes $\exp(u\pm b_j)$ in the chosen frame with $b_{18}=0$. Move every independent coordinate of the middle physical disk including all symmetric Cartesian entries. Use positions 18, 0 and 9 of the frozen linked family, fixing only the first waist harmonic at position 9. Quarter shifts supply the two mates. The limits on gap, radius, speed and focus use penalties. The three independent disks have 4613 unknowns together. In the exact block elimination of each damped Gauss–Newton system, eliminate each noncentral disk against the entire symmetric disk and the seven common scalars. The reference is the actual central first form including its variation in this linearization.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/2e91bd47dd1a35df9fba28f260177120a4bfc5cc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2e91bd47dd1a35df9fba28f260177120a4bfc5cc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48902299135. Input annulus/half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf from archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. Output archive 16584638237 SHA-256 3b5d11c227974e6ff21d2323211dc9a992efd2077a3af93fe950f200fbca822d. pivot-0.npz SHA-256 95c2656ef5b856a9a720db561df389d06585343f5bda67133d26e8fd53dff124, pivot-1.npz SHA-256 44a892cef976002bfc20f7b3703ad868f39079c40e94ab7b7ae7d0f6c6a901b0. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 195 angles and 15 radial sites per span. Focal checks use 0.29866. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|0|0.0027217498|0.26941496|0.20987629|18|0.9912318|0.01498720|0.000000|1.492836303|0.8981650114|
|0|0|0.0020466989|0.14902944|0.21801514|9|1.097936|0.002948267|0.7795952|1.493492886|0.8974275698|
|1|9|0.0014363771|0.15150944|0.23429282|9|1.004281|0.009853867|0.000000|1.493276959|0.8974139625|

Maximum of the best relative directional gradient discrepancies 2.381834e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.204099757,-0.283339046,0.314262894,0.149194189,-0.0741471947,-0.0179884364,0.0775117093)$. The smallest sampled divided area is 0.53170690. Finite stages give neither an all-time path nor a reach bound.

The new waist curvature changes sign. The largest focal sample on the last test is still greater than one despite training peaks below one. Continue directly from the last saved state with smoothed activation of the constraints and extra shoulder samples.
