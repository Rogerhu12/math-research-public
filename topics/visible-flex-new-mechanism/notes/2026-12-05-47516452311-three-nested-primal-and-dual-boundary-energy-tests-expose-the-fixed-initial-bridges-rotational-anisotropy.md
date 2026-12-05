# Three nested boundary-energy calculations expose rotational anisotropy in the unchanged initial area-shaped bridge

The physical initial support is exactly frame zero of run 475127, with the original 475117 meridian and free two-coordinate labels. Its shape byte hash is `6187925e820d6ade93321ba047514f0ae24648645e8cfb43f3900de9b3579928`; its original free-label hash is `80b67b115f8e28f3b67fddcd4cd1daac24a054603d1dd0cb13793a299a5dadfc`. Reconstructing the saved area equation gives zero coefficient difference. The physical image and actual initial metric are unchanged.

This is a quantitative test of the [simultaneous boundary rotations forced by the moving spatial reflections](../results/R939-moving-spatial-reflections-force-a-circle-of-intrinsic-isometries-and-test-the-initial-nonrotational-metric-on-both-hard-circles.md). It applies to the specified reflection-preserving family with fixed hard markings. It does not constrain a family after its free spatial bridge breaks those complete reflections.

## A common boundary problem on every refinement

Use the registered material annulus \(0\le x\le1\), \(u\in\mathbb R/(2\pi\mathbb Z)\), between the true shoulder circle and polar rim. For its actual initial first form \(G\), the scalar conductivity is
\[
 A=\sqrt{\det G}\,G^{-1},\qquad \det A=1.
\]
For hard boundary trace \(f\), the Dirichlet energy is
\[
 {\cal D}_0(f)=\inf_{v|_{\partial}=f}\int \nabla v^T A\nabla v\,dx\,du.
\]

Nine boundary modes are used: the opposite constants on the two rims, and the first two cosine and sine modes on either rim separately. Their saved values on 64 angular nodes define periodic piecewise-linear boundary functions. All later angular meshes prolong these same functions; they do not replace them by new trigonometric samples. Rotations by \(\pi/4,\pi/2,3\pi/4,\pi\) are exact shifts by 8,16,24,32 of the original boundary cells. Both rims rotate together.

The radial partitions have 20,40,80 cells, with additional original breakpoints near the hard collars. The angular partitions have 64,128,256 cells. The two-triangle cells use three interior quadrature points each. The resulting three actual reference integrations use 7,680, 30,720 and 122,880 physical points.

## Primal potentials and admissible fluxes

The conforming piecewise-linear Dirichlet solve supplies a primal trial potential. Independently, use a continuous periodic piecewise-linear stream \(\psi\) and a constant period \(c\) to define
\[
 q=(\psi_u+c,-\psi_x).
\]
This flux has zero distributional divergence. Across an element edge, its normal component is the common tangential derivative of the continuous stream. The constant term supplies the radial flux period that a single-valued periodic stream cannot represent.

For an exact boundary trace \(f\), any such flux has the complementary-energy value
\[
 {\cal L}_f(q)=2\int_{\partial}f\,q\!\cdot n
              -\int q^T A^{-1}q.
\]
Integration by parts and completing the square give
\[
 {\cal L}_f(q)\le {\cal D}_0(f)
       \le {\cal U}(v):=\int\nabla v^T A\nabla v.
\]
Thus a lower trial for the rotated boundary problem divided by an upper trial for the original problem gives a lower bound on the true rotational energy ratio, once these **same fixed integrals** are enclosed. This does not require an exact PDE solve or an eigenvector error bound.

For this two-dimensional conductivity, \(J^TA^{-1}J=A\), where \(J(a,b)=(b,-a)\). Both trial integrals can therefore use the same local conductivity coefficients. The calculation saves the potential, stream, period, exact coarse boundary definition, rotation, triangle geometry and numerical mean conductivities. For a directed proof, set the primal boundary nodes from the saved coefficient combination and coarse boundary values exactly, accounting for the final floating-point linear-combination roundoff.

## Observed rotation ratios

The largest effect occurs at \(\pi/2\), corresponding to physical time .5 in the registered mirror clock.

| Radial by angular cells | Primal-matrix ratio | Dual rotated trial / primal original trial | Conditional lower bound for fixed-reference relative error |
| --- | ---: | ---: | ---: |
| 20 by 64 | 1.074587014842 | 1.056209194341 | .027336320884 |
| 40 by 128 | 1.077722413643 | 1.072285195489 | .034881876127 |
| 80 by 256 | 1.078355959943 | 1.076998499708 | .037072005453 |

On the finest mesh the \(\pi/4\) and \(3\pi/4\) dual/primal ratios are about 1.053803. The half-turn primal ratio is one to \(2.1\times10^{-13}\), as expected from the actual initial central symmetry. The largest free-node primal residual is \(8.68\times10^{-14}\). These algebraic residuals do not bound the coefficient quadrature error.

If a continuous rotational energy lower ratio is \(r>1\), the mirror theorem requires
\[
 \varepsilon\ge\frac{r-1}{r+1}
\]
when the actual \(I_0\) is the fixed reference. If both initial and later tensors are compared to an otherwise unrestricted common \(g\), it requires
\[
 \varepsilon\ge\frac{\sqrt r-1}{\sqrt r+1}.
\]
Inserting the finest numerical dual/primal value gives .037072005453 and .018542375770 respectively. **These are conditional numerical bounds, not certified continuous exclusions.** The physical conductivity integrals have not yet received directed enclosures. The saved finest \(\pi/2\) witness has a substantial observed energy gap, so its fixed integrals can be checked without resolving any of the three Dirichlet systems.

The [three-layer material optimization](2026-12-05-47515427329-three-globally-positive-two-coordinate-layers-reduce-the-five-fixed-body-tensor-error-on-two-independent-annular-layouts.md) leaves this intrinsic boundary-energy test unchanged because its new maps fix both hard collars. The current test distinguishes a physical input restriction from a failure of a particular free registration. A new initial intrinsic metric or a physical family without the complete mirror symmetries changes its hypotheses.

## Actual execution and retained recovery data

Public run [47516452311](https://github.com/Rogerhu12/math-research-public/actions/runs/47516452311), job 145662969091, attempt 1, trigger `4b96eb6ffe075d56ee07627630806f311cfb690d`. Entry blob `08e939c6ccd4ef5254a405598a7669167de8ac11`; input SHA-256 `d21849d009926160b292d486a6b443c80e15df660d735481d4ced7bf7333a761`.

The run performs 20 new actual initial first-jet reads, 161,280 points, three new primal systems and three new dual systems. It repeats zero physical steps, area roots or meridian equations. Scientific time is 19,653,638,873 ns; total time including imports is 20,288,827,278 ns. Summary SHA-256 `9ba913c34ffd538be7b60d52cc5adc3636c23e0abd260690daf27f53908aa42c`.

Artifact 15930997199 contains 6,106,015 bytes, SHA-256 `9f727df971bdb6937263b160509b33c882135381f52853c1dcaf10e3ca75b50e`. The finest quarter-turn witness is `witness-level-2-rotation-16.npz`, 1,139,927 bytes. The shared actual boundary definition is `one-exact-boundary-definition.npz`, 4,094 bytes. Three small Dirichlet matrices and all twelve selected primal/dual witnesses are retained.
