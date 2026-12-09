# Every retained torus material coefficient enters the physical and metric differential

The sparse differential passed an independent finite perturbation test on seven real torus slices. It has 5,265 world coefficients, 162 shared metric coefficients and 7,812 tested scalar rows. The test uses the original raw chart in the returned world archive. The proposed subsequent shape update has its own globally centered chart and independent 97-phase mesh.

## Physical derivatives

Write $T$ for the $2\times3$ material tangent matrix, $G=TT^\top$, $n$ for the oriented unit normal and $B_{ij}=n\cdot X_{ij}$. For a symmetric test matrix $M$, the differential of $\langle M,G+s r B\rangle$ uses

$$
\delta n=-T^\top G^{-1}(\delta T)n,\qquad
\delta B_{ij}=n\cdot\delta X_{ij}+X_{ij}\cdot\delta n,\qquad s\in\{-1,1\}.
$$

Each point supplies all three coordinates of each signed $2\times2$ focal matrix in its frozen orthonormal tangent frame. For two distinct points, $d=X_q-X_p$, the complete rolling function used for the derivative is $(2s r n_p\cdot d-|d|^2)/|d_{\rm base}|^2$. Its denominator is a frozen positive row scaling. The finite acceptance test evaluates both signs at the actual points with the new normal.

Let $L$ be the inverse of the lower Cholesky factor of the current common metric at a point and $C=LGL^\top$. A spatially varying shared correction $S$ acts in this frozen normalized frame. The matrix whose log spectrum is measured along the finite variation is

$$
(I+S)^{-1/2} L G_{\rm new} L^\top (I+S)^{-1/2}.
$$

At zero, its derivative is $L\,\delta G L^\top-(SC+CS)/2$. The implementation applies the symmetric Fréchet derivative of the log, including the repeated-root limit. Raw support rows multiply the actual periodic quintic values and spatial derivatives, then the two time interpolation weights. The shared matrix uses the Frobenius coordinates $(S_{11},\sqrt2 S_{12},S_{22})$.

## Independent return

The stored parent is run 48179323042, artifact 16225958217, SHA-256 `6d7ddf9b67bb1f861bf18b9c8b3b3684e2edbc437ca0d36d240187a674567617`. The test reads 93 genuine world labels and time indices 0, 5, 12, 24, 35, 42 and 48. At each label it uses the stationary arithmetic average of the seven raw tangent metrics solely as the local reference for the derivative. It preserves the actual world six-jets. The assembled matrix has 1,638,513 nonzero entries. The test evaluates the nonlinear quantities after each signed finite change in all 5,427 columns.

| Quantity | Maximum normalized central-difference error at step $1.21327\times10^{-5}$ |
| --- | ---: |
| Full logarithmic matrix | $6.110\times10^{-11}$ |
| Both signed focal matrices | $3.687\times10^{-11}$ |
| Both ordered rolling functions | $1.249\times10^{-10}$ |
| Marked Euclidean chord | $1.452\times10^{-10}$ |

The zero-step row discrepancy is $4.157\times10^{-16}$ and the sparse transpose error is $7.152\times10^{-18}$. The return also records steps one third and one ninth as large. The code fixes the material duration, all spatial controls, radius and source data throughout each finite difference.

The native run is 48196972194, job 147939186040, artifact 16232928208, 772 bytes, SHA-256 `b5f865e72b790bb425a49f0f93c43d8a2ddcf78421e953c06794e85fbb078b9e`. Trigger `600b734cd1e9b520c9579f3ea0fd3ecd0bdb1de6`. The row assembler and 97-phase solver are in commit `dcd14316e173d2a5632c16127d4919ad2adffe7f`. The independent finite-difference driver is in `f711c598a88218117f11b2bb70d0e70909f77e88`.

The output certifies the reported numerical algebra tests. An accepted material-coordinate deformation still requires nonlinear evaluation of the physical field, the shared tensor, the rolling and focal conditions and the two macroscopic motions. This result supplies no new common-metric accuracy for the surface family.
