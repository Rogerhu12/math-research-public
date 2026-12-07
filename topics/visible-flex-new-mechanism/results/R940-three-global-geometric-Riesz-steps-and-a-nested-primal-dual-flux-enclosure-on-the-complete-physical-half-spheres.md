# Three global physical shape steps and a nested energy enclosure on each half-sphere

Starting from the retained sixteen-step physical sphere and the four previous global disk steps, three new full-surface updates reduce the registered two-disk objective from $.003342128259217255$ to $.00278649230941246$ (16.6252 percent). A nested solve on the last fixed triangle surface separates numerical discretization error from an actual positive Dirichlet obstruction for that polyhedral surface and its prescribed boundary trace. This branch leaves the ongoing twenty-step sphere and its coefficient sequence separate.

## Physical descent

Each half uses the harmonic map to the same boundary polygon together with its registered area moments. The shape derivative differentiates both physical face metrics and eliminates the variation of the harmonic solution with its disk adjoint. The new physical solve takes a geometric Riesz metric in the retained world basis, with curvature, displacement and gradient costs, and exchanges the most binding physical halfspaces. The recovered coefficients define true smooth ambient displacements and are evaluated through their full two-jets. The hard region stays fixed. The continuous functions can be evaluated on a different carrier; the disk solutions, shape derivatives and accepted steps then have to be recomputed on that carrier.

| Accepted step | Multiplier | Objective | Upper-half harmonic energy divided by trace area minus one | Largest retained nonradial moment |
| --- | ---: | ---: | ---: | ---: |
| 1 | .5 | .00314317152908 | .001343813612 | .01047765789 |
| 2 | .5 | .00294985522233 | .001261108003 | .01015237674 |
| 3 | .5 | .00278649230941 | .001189183519 | .00992054355 |

The independently differenced objectives gave relative directional discrepancies at most $8.07\,10^{-8}$. The three predicted works were $-.000412491$, $-.000400329$ and $-.000339118$. The physical radius and diameter epigraph stayed at $.9397557299830995$ and $9.387557299830995$. All $540930$ stations and $1081856$ faces passed the original finite guards. The minimum eigenvalues of the three final normalized geometry pencils were $.00021577$, $.00131096$ and $.32899214$. The worst point-diameter, inner-ball diameter and capsule-support scalar residuals were below $-.00029589$, $-.00028212$ and $-.08265916$. This is a finite physical guard check. It has not established the corresponding inequalities between stations. [Global pressure and geometry solve](../scripts/r940_use_the_geometric_Riesz_metric_and_full_capsule_exchange_on_the_combined_material_disk_pressure.py) · [Original accepted native run](https://github.com/Rogerhu12/math-research-public/actions/runs/47924557556) · [Complete accepted fields, 223721538 bytes, SHA-256 281a1544c82863474c14d90ca8418289abd37f25cebafbf0b6c1c0aea54b8276](https://github.com/Rogerhu12/math-research-public/actions/runs/47924557556/artifacts/16107791759)

## Directed primal and dual on the same physical triangles

For each half separately, keep its $270593$ vertices, preserve its real polygonal trace, and subdivide every physical face by its three affine midpoints. This produces $1082113$ vertices and $2163712$ triangles per half. The fine scalar gradients span more functions on the same physical metric. Let $U$ be the piecewise-affine admissible vector map and let $\psi$ be the two-component stream. The dual field consists of the rotated component gradients of $\psi$. Its normal flux agrees across every old and new interior edge, by equality of tangential derivatives of the common stream traces. Therefore for the exact Sobolev minimum with the given boundary trace, completing the square gives
$$
 \oint_{\partial D} \psi\,dU-E(\psi)\ \le\ E_{\rm min}\ \le\ E(U)
$$
with the stream and boundary orientation chosen consistently. The two boundary component integrals are summed. The directed interval kernel uses the binary64 world vertices as exact input data, evaluates the fine energy on their exact affine subdivisions and includes the roundoff of new boundary trace midpoints. Solved coefficients and stream values may be interpreted as exact binary trial functions. The enclosure does not rely on a numerical PDE residual.

| Half | Coarse primal energy | Fine primal energy | Certified continuum-on-triangles energy interval |
| --- | ---: | ---: | ---: |
| 0 | $[3.1450128060610,3.1450128060741]$ | $[3.1445064953078,3.1445064953210]$ | $[3.1441616202404,3.1445064953210]$ |
| 1 | $[3.1450128060607,3.1450128060744]$ | $[3.1445064953074,3.1445064953213]$ | $[3.1441616202401,3.1445064953213]$ |

The boundary polygon area is approximately $3.141277250932773$. It is the binary sampled regular unit polygon with 256 vertices; evaluation of its shoelace sum to $10^{-10}$ more than distinguishes the lower endpoints above. The coarse-to-fine energy drop exceeds $.00050631075$ on both halves. Even after arbitrary Sobolev refinement on the unchanged polyhedral metric, the remaining normalized Dirichlet gap exceeds $.00091821$. The positive gap uses the actual perimeter registration. A different registration or physical shape can change it. The smooth source's continuum energy still requires a comparison between its intrinsic tensor and the physical triangles, with genuine boundary correspondence; red refinement alone supplies no such comparison. [Directed hierarchical primal and equilibrated stream](../scripts/r940_enclose_the_harmonic_energy_on_both_entire_retained_polyhedral_disks_by_nested_world_elements_and_equilibrated_streams.py) · [Completed independent nested solve](https://github.com/Rogerhu12/math-research-public/actions/runs/47929724165/job/147014588900) · [Nested primal and dual fields, 66572973 bytes, SHA-256 5651dbc5eaaa82906515aad323575a972b73a6d49cb39e82ba1cd7bff5fef9cf](https://github.com/Rogerhu12/math-research-public/actions/runs/47929724165/artifacts/16107768432)
