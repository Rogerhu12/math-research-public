# The complete round-sphere residual on the seventh actual embedding

The [seventh physical parent](R940-the-open-polar-ring-yields-a-seventh-accepted-shape-and-the-two-measured-weak-stresses-are-negative-on-common-open-patches.md) was restored at its exact material IDs. The [full round-sphere scalar](R940-one-weighted-Green-test-on-the-whole-reflected-sphere-controls-its-uniform-rotational-metric-without-prescribing-the-two-interior-traces.md) includes its true hard flat cylinder, its complete free annulus and its analytic Enneper polar disk. The equatorial Riesz boundary is Neumann. The two internal circles have free Riesz traces and both transmit the force from the physical Green potential. Reflection accounts for the lower hemisphere.

| Material grid | Free vertices | Vertices of completed upper Riesz mesh | One-point price | Three-point price |
|---|---:|---:|---:|---:|
| Coarse | 127872 | 155520 | .048594406386 | .048596725460 |
| Fine | 455424 | 542976 | .046342560734 | .046343183075 |

For each saved periodic piecewise-linear Green trace, the native code uses its Fourier coefficients including the squared sinc factor of the true linear hat. It continues the waist in sinh modes with its linear mean, and the disk in regular radial powers with its logarithm. It samples respectively four and six periods of Fourier aliases on the two meshes. At $t=8$ the polar Riesz terminal uses the harmonic Steklov form, including the null constant. The dual source beyond $t=8$ is bounded by $1.27\times10^{-10}$ on both grids, conditional on the supplied piecewise-linear traces. The unbounded remainder of the domain is included with its regular terminal form. The soft triangles determine both cut orientations independently. Both orientation factors were +1. The fine quadrature change was $6.23\times10^{-7}$; the mesh dependence of the two three-point prices is much larger. These numerical estimates do not enclose the continuum scalar.

The upper Riesz residual was below $1.74\times10^{-13}$ and the parent Green adjoint residual below $6.43\times10^{-15}$ on both grids. For a compact physical trial with both interface jets fixed, recomputing both real Green continuations and the whole Riesz equation on each sign gave a centered difference of .000211883171425. The full shape adjoint gave .000211882883585, an absolute difference of $2.88\times10^{-10}$. The two stored full-sphere world load arrays act on the zero-order physical positions at the published material IDs.

Run [48027086750](https://github.com/Rogerhu12/math-research-public/actions/runs/48027086750), job 147342354770, took 80.987017194 scientific seconds. Trigger `2bcda1f17e991f6fb9d68f3f232802ea50c1f32c`, source `f2c5dec25030cc794d58f8813c0b05c4e4687326`, config SHA-256 `77403d4342eef0b7a66dc233e041182625dba06298b33b4dc4d4334977e2c1f7`. Artifact 16153021571 contains 23798267 bytes with SHA-256 `70ae080cdc1cd6ddc09eb1a05079068852a47bddfe749e93db7aef09f61002a2`. The [physical descent from these two loads](https://github.com/Rogerhu12/math-research-public/actions/runs/48027840522) directly restores both parent evaluations.

## A limit on stationary pressure when the two hard pieces stay fixed

Let $E_{\rm tr}$ denote the *full* Dirichlet energy of the two nonconstant hard Green trace extensions together. Thus the reported half-trace price in this project is $E_{\rm tr}/2$. In the true hard conformal cylinder coordinates $(\theta,t)$ write $u=t+c+e$, with $e$ of mean zero on each circle; select $c=0$ in the flat waist. Let $B$ bound the two true radial material conformal factors there, and put $W=\sup_A\operatorname{sech}(u)/|du|$ on the free material annulus. These constants are dimensional length bounds.

Suppose the full-sphere Riesz potential $\psi$ has nonnegative conformal pressure on the full free annulus, with orientation chosen as in the variational formula. This is necessary for a physical local minimum if each compact free patch admits both signs of the physical high-frequency variations; the same density conclusion follows on a dense accessible open set by continuity. Stokes gives
$$
0\le\int_A du\wedge d\psi\le\sqrt{E_{\rm tr}}\;\|d\psi\|_{2,\rm hard}.
$$
Indeed each boundary integral is unchanged on subtracting the constant mean of its Green trace; integrate the nonconstant harmonic extension against $d\psi$ in the corresponding hard piece. Its trace vanishes at the equator, and its regular part decays at the pole. Cauchy–Schwarz on the disjoint pair of hard pieces proves the inequality.

The hard contribution for the purely radial field $t+c$ vanishes for every single-valued test, by angular integration. In flat hard conformal coordinates the source vector is a ninety-degree rotation of $b(t)\operatorname{sech}(u)\nabla u/|\nabla u|$. Compared with $t+c$, its pointwise difference is bounded by $b(t)(2|\nabla e|+|e|/2)$ since $|\operatorname{sech}'|\le1/2$ and the reference gradient has unit norm. Angular Wirtinger gives $\|e\|_2\le\|de\|_2$ over the hard cylinder and the punctured polar disk. Thus the magnitude of the weighted hard work is at most $(5/2)B\sqrt{E_{\rm tr}}\|d\psi\|_{2,\rm hard}$. On the free annulus positivity bounds the weighted work by $W\int_Adu\wedge d\psi$. For an even full-sphere Riesz solution $J_{\rm S}=\|d\psi\|_{2,\rm upper}^2$, so altogether
$$
J_{\rm S}\le (W+5B/2)^2 E_{\rm tr}.
$$
If $E_{\rm tr}=0$, a positive stationary value under this free-annulus sign condition is excluded. Without such a sign condition the full-sphere criterion is still valid but this extra inequality need not hold. The measured trace prices and finite gradients are not a continuous variational certificate.
