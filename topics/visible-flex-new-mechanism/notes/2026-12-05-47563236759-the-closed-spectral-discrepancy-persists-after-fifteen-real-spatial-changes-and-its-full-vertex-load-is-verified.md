# The closed spectral discrepancy persists after the fifteen physical changes

On the fine meshes the largest terminal closed-spectral quotient moved from 1.038731164 to 1.038768503 while the largest terminal material error fell from .980380 to .889150. The two quantities respond to different changes of the physical surface and its chosen material labeling. At physical time .8202819 the fine unmarked quotient was 1.033023273 after the change. At half time it was 1.013353010.

| Time | Coarse quotient | Fine quotient | Ordered mode | Larger direction |
|---:|---:|---:|---:|---|
| .5 | 1.012197745 | 1.013353010 | 1 | initial lower / moving upper |
| .8202819 | 1.030820229 | 1.033023273 | 3 | moving lower / initial upper |
| 1 | 1.036255190 | 1.038768503 | 3 | moving lower / initial upper |

For a face with the two physical edge rows $T$, let $I=TT^\top$, $A=\sqrt{\det I}/2$, $w=I^{-1}d$ with $d$ the gradient of the test mode in reference-face coordinates, and $m$ its mean squared value on the face. If $\Lambda$ is the whole-mesh Rayleigh quotient and $M$ the whole-mesh mass of this mode, its face contribution to $d\Lambda$ is
$$
Q:dI,\qquad Q=\frac{A}{M}\left[\tfrac12(d\cdot w-\Lambda m)I^{-1}-ww^\top\right].
$$
For conforming P1, $m=((\sum v_i)^2+\sum v_i^2)/12$. For Crouzeix–Raviart, $m=\sum v_i^2/3$ in the edge-mean basis and $d=-2(v_1-v_0,v_2-v_0)$. Distribute the two rows of $2QT$ to the two nonbase vertices and their negative sum to the base vertex. The corrected lower value is $\Lambda/(1+c h_{\max}^2\Lambda)$, with $c=1/\pi^2+1/48$. The physical load also differentiates the selected longest edge in this formula. A tie among longest edges generally requires the directional maximum over the tied edges. The symmetric finite-difference test moved the conjugate edges by equal amounts. The retained load at an isolated eigenvalue gives the eigenvalue derivative; within a multiple eigenspace one must compress the shape form to the entire eigenspace to differentiate an extremal branch.

Run 47563236759, job 145809087767, solved twelve **new** weak spectral pencils after the [fifteen spatial changes](2026-12-05-47562299775-fifteen-actual-spatial-steps-improve-the-material-spectra-at-three-times-of-the-resealed-spindle.md), using existing physical vertices at the three times and two resolutions. The previous initial eigensystems were restored. The leading frozen-mode shape derivative passed an actual two-sided vertex finite difference on all six meshes, with maximum scaled error $2.44\times10^{-10}$. The norm of the leading load paired with rigid rotations was below $7.56\times10^{-17}$. These are floating-point checks. The smooth physical eigenvalue bounds and closed projected-area bounds remain open.

The run took 11.522552951 scientific seconds. Artifact 15950617858, 53,757,067 bytes, SHA256 `90debbf71cf452c7e0afb307fac8ce4f892a595b9957202d97317816c11f1fd9`, contains each new closed mesh, both full approximate eigenspaces and the five leading ordered vertex loads for each mesh. [Shape derivative source](../scripts/r939_compute_two_sided_unmarked_closed_spectral_shape_loads_on_the_repaired_spindles_and_check_the_vector_vertex_derivatives.py)
