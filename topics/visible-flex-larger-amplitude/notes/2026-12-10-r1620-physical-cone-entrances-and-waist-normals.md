# Coupled meridian and cone-entry tests on the fixed matched sphere

[The full-width entrance inequality](../results/R1620-a-cone-entry-obstruction-to-the-pole-stroke-on-the-matched-sphere.md) gives a directed necessary condition on the true first cone. Six frozen R1616 registrations fail that test. This file records the separate full-meridian comparisons that led to it. The entries below use the nominal root. A sampled or quadrature-based upper envelope here is a diagnostic until bounded over the exact root and all intermediate parameters.

## Mean travel and physical curvature

Let $W$ be the uniform angular mean of the proper meridian tangent projected on the pole chord direction, taken inward from each pole with the corresponding direction sign. At a point write $\xi=U\cdot e$, $\zeta=N\cdot e$. From the angular and radial Gauss–Weingarten equations,
$$
 W'=\langle\ell\zeta\rangle,\qquad pW/r=\langle n\zeta\rangle,\qquad
 \langle|\zeta|\rangle\le\sqrt{1-W^2}.
$$
The two bounds $|\ell\pm n|\le C\pm K/C$ yield $W'\le C\sqrt{1-W^2}-|(p/r)W-(K/C)\sqrt{1-W^2}|$. [mean_pole_speed_envelope.py](../scripts/r1511-explicit-outer/mean_pole_speed_envelope.py) completed 24 comparisons. At $C=10/11.386$ the whole chord envelope is $10.898506$ against a nominal target of $10.202193$; imposing the true R1616 polar bound $C_{cap}=.844$ gives $10.883950$. [Original complete returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48599282519/artifacts/16430022120).

For a flat cone whose inner angular normal curvature never vanishes, let $A$ be the signed inclination of the generator and $k=r_i/r$. Transport of the normal gives
$$
 \langle|\ell|\rangle\le C k^3\max_{0\le x\le1}x\sqrt{(1-x)/(1-k^2x)}.
$$
[ruled_cone_mean_acceleration.py](../scripts/r1511-explicit-outer/ruled_cone_mean_acceleration.py) ran the 36 combinations of three cone choices, three cap bounds, two diameter bounds and two integration resolutions. At the conservative diameter lower bound, both cones with general curvature yield $10.579687$, and the $.844$ cap gives $10.558859$. The second cone alone retained $10.898506$ and $10.883950$, respectively. The $.72$ cap is a separate hypothetical input. [Original complete returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48599985823/artifacts/16430007734).

[fixed_generator_centroid_moment.py](../scripts/r1511-explicit-outer/fixed_generator_centroid_moment.py) used the same initial curvature and normal at every point on a generator, allowing both signs of the projected normal. For $f_k(y)=\sqrt{y(1-k^2+k^2y)}$, subtract a multiple of the known entrance moment $y=1-A^2$, estimate the signed remainder uniformly in $y$, and maximize over the allowed entrance speed. All sixteen cases completed. Taking both cones on the fine grid lowered the corresponding two envelopes to $10.330625$ and $10.311954$. [Original complete returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48600952713/artifacts/16432450187).

## The common normal at the waist

The positive-curvature interiors of the two terminal turns have the same elliptic sign when the whole surface normal is chosen consistently. Indeed the waist is a closed geodesic, and its angular normal curvature cannot vanish everywhere. Otherwise its unit tangent would be constant. At a point with nonzero angular curvature, continuity fixes the matching signs on the two connected turns. Choose the normal there giving positive shape. Average the two projected normal components using $e$ and $-e$ from the opposite poles, and call the result $B$. Then $B(S)=0$ at the common waist, independently of extrinsic mirror symmetry.

For each radius fix $W,B,W',B'$, and $D=pW/r$. The pointwise support function of the convex hull of the possible contributions to these five moments is
$$
 \sup_k\sqrt{(a_0-a_3 k)^2+(a_1+a_2 k+a_4 K/k)^2}
$$
for test coefficients $a_0,\ldots,a_4$, with the permitted signed principal curvatures $k,K/k$. At $K=0$ use both positions for the zero principal curvature. To verify the formula, write $\ell=h+d\cos(2\theta)$, $n=h-d\cos(2\theta)$, $m=d\sin(2\theta)$. The squared length against the freely projected orthonormal frame is convex in $\cos(2\theta)$ since its quadratic coefficient is $(a_2-a_4)^2d^2$. Its maximum is therefore at a principal direction. This explains the use of common pairs of directional components across the five rows. The first-moment relaxation retains the initial pole condition $W(0)=0$ and the actual waist condition $B(S)=0$.

[paired_hemisphere_shape_projection.py](../scripts/r1511-explicit-outer/paired_hemisphere_shape_projection.py) completed twelve shape and sign budgets. At 107 cells and 24 directional inequalities per latent mass, the $.844$ cap gave $10.948123$ for a prescribed sign only at the waist, $10.946566$ when the positive regions were both prescribed positive, and $10.880194$ when the cap was prescribed negative. These numerical values come from cell centers. [Original complete returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48601536380/artifacts/16431372160).

[common_entrance_measure_and_waist.py](../scripts/r1511-explicit-outer/common_entrance_measure_and_waist.py) coupled that full-meridian calculation to one common entrance distribution along each chosen cone. The integrated Codazzi estimate of [R1608](../results.md) bounds the mean absolute angular curvature when it has constant sign on each entrance. The R1616 complex-distortion bound also tightens the maximum physical trace on the positive polar disk. All eight cases completed. At the fine resolution the first cone alone gave $10.256953$ with a general cap and $10.216295$ with the R1616 cap; both cones gave $10.246265$ and $10.205606$. In the last case the numerical excess over the same quadrature's required stroke was $.003354$. These results do not exclude the full polar data family. [Original complete returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48603091653/artifacts/16432661115).

## Directed entrance data

[finite_cone_entry_vectors.py](../scripts/r1511-explicit-outer/finite_cone_entry_vectors.py) instead uses the true parameter box, elementary interval integrals, and an exact dyadic mean of the original finite position and tangent fields. The complete 32/32, 128/96 and 384/160 computations with seven multipliers are separate from the trajectory optimizations above. The theorem gives the signed continuum error allowed between the measured samples and a surface of the required reach. [Complete directed returns](https://github.com/Rogerhu12/math-research-public/actions/runs/48606198500/artifacts/16433092846).
