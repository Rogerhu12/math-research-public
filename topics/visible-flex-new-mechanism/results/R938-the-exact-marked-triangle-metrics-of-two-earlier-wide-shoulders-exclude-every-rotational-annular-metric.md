# The two marked triangle metrics at the earlier wide shoulders exclude every rotational metric by a strict finite amount

**Proved for the exact piecewise flat annuli specified in the archive.** Each of the four full returned layouts of run 47448185579 supplies exact integer vertices at scale $2^{36}$. The maximum Euclidean change of a vertex from its stored spatial sample is less than $1.25\,10^{-11}$. Each quadrilateral strip was triangulated in four ways: either uniform diagonal and either alternating pattern. The two boundary circles use the original angular parameter with affine interpolation on their edges and allow independent constant phases.

| Physical field and layout | Triangles per pattern | Lower bound for relative metric error, all four patterns | Lower bound for marked quasiconformal dilatation, all four patterns |
| --- | ---: | ---: | ---: |
| $h=.82$, $43\times87$ | 7,308 | .02048 | 1.02069 |
| $h=.82$, $57\times127$ | 14,224 | .02503 | 1.02535 |
| $h=.66$, $43\times87$ | 7,308 | .06901 | 1.07156 |
| $h=.66$, $57\times127$ | 14,224 | .07009 | 1.07273 |

The two trials on each triangle are piecewise affine with exact rational nodal values. The degree-one angular trial uses period one; the two exact boundary means of the scalar trial are zero and one. For edge vectors $u,v$ of a triangle and scalar differences $b_1,b_2$ from its first vertex, the energy is
$$
 \frac{|v|^2 b_1^2-2(u\cdot v)b_1 b_2+|u|^2 b_2^2}{2|u\times v|}.
$$
In common integer position units the square root in the denominator was rounded down by integer square root. Every positive energy contribution was rounded up to a multiple of $2^{-53}$. The two exact sums $e_h,e_a$ bound the continuum Dirichlet energies on the indicated polyhedral metric. The [two marked energy theorem](R938-two-annular-trial-energies-test-both-marked-boundaries-against-every-rotational-metric-and-material-phase.md) applies facewise using weak gradients. With period one it gives $\varepsilon\ge\sqrt{1-e_h e_a}$; the square roots and the corresponding $(1+\varepsilon)^{1/2}/(1-\varepsilon)^{1/2}$ were rounded down. The strongest fine-grid bounds vary by less than $.000263$ and $.000040$ across the choices of diagonal for the respective bodies.

A smooth surface mapped from one of these annuli by a boundary-marked homeomorphism of dilatation at most $K_0$ would require $K_0 K_g$ at least as large as the entry in the final column. Here $K_g$ is the dilatation of its own comparison with a rotational metric. A bound for such a homeomorphism, with the same two physical boundary parametrizations up to phase, is still required for an exclusion on the smooth field. Proximity of mesh vertices alone gives no such bound.

Official run `47449013588`, job `145445706276`, main `80d276a9fae69d1bd310a70e35b62e02059a9b6f`, rc 0. Integer computation 1.273897564 s. Artifact `15900767650`, 603090 bytes, SHA-256 `e30270981aec1424705a62182769fc579a2d69de439fa0c6a5a21830374624bd`. Summary 10953 bytes, SHA-256 `6c83e7bd344a99cf3bb7fc5f1f90e1ae7e528fcd2b7da706ea0e2541c18e180b`. All exact trial and vertex integers, separate face counts, sixteen rational upper energy pairs and sixteen rounded-down comparison bounds are archived.
