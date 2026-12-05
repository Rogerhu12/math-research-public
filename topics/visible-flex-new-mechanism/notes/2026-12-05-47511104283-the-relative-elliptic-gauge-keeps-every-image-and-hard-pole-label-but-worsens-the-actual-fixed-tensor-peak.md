# The compact relative elliptic gauge preserves the exact physical images and polar labels, but every tested positive amplitude worsens the actual fixed-tensor peak

Run [47511104283](https://github.com/Rogerhu12/math-research-public/actions/runs/47511104283), job **145646322721**, used the complete physical family **47509175263** through its verified portable bundle. It kept one actual reference tensor throughout: the induced native tensor of its middle frame, at time .5. The reference definition SHA-256 is **c6fda4eee44eca1653e7bcdda439d109634051aad842eec2e7dae159f6e98ada**.

## One explicit map on the complete material sphere

Let \(I_t\) be the native induced metric and \(A_t=\sqrt{\det I_t}\,I_t^{-1}\). On 99 compact scalar cubic/Fourier basis functions \(b_i\), the calculation solved
\[
 M_{ij}(t)=\int Db_i^T A_t Db_j,\qquad
 M(t)c_t=-\int Db^T(A_t-A_{1/2}).
\]
There are 17 raw radial cubic controls, with the first and last three fixed to zero; 11 active radial controls times nine real angular waves give 99 scalar functions. Nine uniform time nodes share one not-a-knot cubic interpolant. Eight two-right-side systems were newly solved; the middle coefficient vector is exactly zero without solving a reference equation.

For a tested amplitude \(a\), the material map is
\(\chi_t(x)=x+a\sum b_i(x)c_{t,i}\).
Its full value and two spatial jets equal the identity on both polar open sets, because the compact support ends at
\(|s|=6.3021014085887135\).
The exact radial definition uses equally spaced rational knots derived from the binary rational cutoff; numerical evaluations round this same definition.

The actual common-coordinate tensor is \(H_t=J_t^{-T}I_tJ_t^{-1}\), compared with the same \(G(\chi_t(x))=I_{1/2}(\chi_t(x))\) at every query. This retains the target's position dependence. It does not substitute a flat cylinder tensor or rescale the reference separately at different times.

The matrix eigenvalue minima ranged from .4181920389 to .4217636136, with condition numbers at most 136.980787. The largest relative equation residual was **2.9582698169385586e-16**.

## Whole-time charts and actual tensor reads

Every tested chart was rigorously regular over the full time interval and entire sphere, using 23,040 rational Bernstein/interval boxes. For amplitude one the determinant lower bound is
\[
\frac{308227614690725229916136823956990001175}
 {340282366920938463463374607431768211456}
>.9057995495909405.
\]
The smaller amplitudes also passed. Compact support and identity at both ends give degree one and properness, so these local maps are global material diffeomorphisms.

| Amplitude | Working maximum relative Gram error | Sampled minimum chart determinant |
|---:|---:|---:|
| 0 | .11341718456229466 | 1 |
| 1 | .3039028720132668 | .9310240146619041 |
| .5 | .17635516881010127 | .9653565315259327 |
| .25 | .1288004794172959 | .9826375111458938 |
| .125 | .11865955452537391 | .9913085669186789 |

The new working field contains **17 times and 6,099 spatial points per time**. The separate **19-time, 7,259-point** field at the unchanged zero amplitude has peak **.1138003807698218**. No positive amplitude was selected. The outgoing selected material map is still the identity.

The equation has a correct zero solution when the native tensor is already the reference. Its right side does not make it the general harmonic-map equation for a spatially varying target tensor. This finite test rejects only the listed positive amplitudes of this newly solved direction. It is not an intrinsic obstruction to a different coordinate map or physical family.

All physical images at every time are unchanged at every tested amplitude. Consequently the existing same-endpoint image and diameter inequalities remain the same. Both specified material poles are fixed by these coordinate maps. The original material lower bound uses half the change of distance between exactly these two poles, so **\(\delta_{\rm mat}>2.288903162\)** is retained as well. [Original pole witness](../results/R939-the-entire-explicit-spindle-movie-has-a-rigorous-initial-diameter-and-simultaneous-material-and-unmarked-endpoint-motion-without-a-tube-assumption.md) [Current six-layout physical definition and strict endpoint bounds](../results/R939-two-independent-spherical-vector-fields-improve-six-complete-spindle-layouts-and-preserve-the-initial-body-and-both-endpoint-displacements.md)

No whole physical reach or \(10^{-6}\) metric claim follows from the positive chart determinants.

## Retained data and new cost

The portable bundle's **62 files** were verified by their saved hashes. No old spatial model, prior physical field or old coordinate equation was repeated. The new computation made **45 source six-jet evaluations at 282,932 points**, **64 new actual-reference six-jet queries at 390,336 points**, **40 exact reference-cache hits**, and **8 new two-right-side coordinate solves**. There are **67 distinct reference query files**, including the exact same-time source seeds. All matrices, right sides, source fields, actual queries, coordinate controls, actual Gram fields and certificates were retained.

Scientific wall time **49,351,454,606 ns**; outer time including imports **49,653,696,006 ns**. Summary **75,286 bytes**, SHA-256 **a9a62c6cfbdbf050bc58c6b4641410b215f46497f47071eb850d59ffac458112**. Artifact **15928587530**, **195,230,546 bytes**, SHA-256 **30089691a7b3a904bd764f20b4e961ced80c4578cac2c21f83a813dd7e4d0455**.

Entry blob **0a007f0ca7924ae88727e07cc71c05f893e73527**, trigger **14265315c42e56d7f7dd52eaa9c547448cd1ff52**, config SHA-256 **fd08673e4a153f3a8dca27a8d2256b5b193efe5a8c3039c543802d147daaeba6**. [Registration](../computations/registered-relative-elliptic-material-coordinates-on-the-unchanged-six-layout-spindle-20261205.json).

Continuation uses these same complete source fields, fixed reference and cached six jets to differentiate the actual full relative spectrum with respect to compact material controls. The failed elliptic systems will not be solved again.
