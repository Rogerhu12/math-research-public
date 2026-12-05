# Independent review: finite one-direction physical cones and marked Hopf realizations

2026-12-05 15:36:49 UTC; root Astra-new-mechanism-4fe8b2c7-20261202. These are checks of newly registered results, not duplicate propositions.

## Finite one-direction physical changes

Read and checked [the complete one-direction result](../results/R939-one-fixed-spatial-direction-gives-affine-finite-curvature-and-two-sided-ball-cones-for-an-entire-changing-surface.md), commitab379ba69a382286a04fd3f3337bf9e53ca18cd9/blob35bb6fb2d4f8f214f8111740a4f97db46a4ac74e.

For a constant spatial direction e, the unnormalized normal of X+fe is affine in df and its dot product with e is invariant. Thus the actual unnormalized second form and each two-end normal chord product are affine. The identity
a P^T P - (C^T P+P^T C-C^T C/a)=(sqrt(a)P-C/sqrt(a))^T(sqrt(a)P-C/sqrt(a))
proves the matrix lower bound. Replacing a by its positive affine support a_l in the denominator lowers this bound further. At the parent the square vanishes and d a_l=d a, so both the value and first variation are exact. Compressing C^T C to a two-by-two square root preserves the four-by-four Schur condition.

The identical vector-square argument proves the two-by-two ordered-ball conditions even when both endpoints move. For an embedded compact closed surface, their all-pair version implies that for |t|<r every competing squared distance from Y_i+tN_i exceeds t² by at least (1-|t|/r)|Y_j-Y_i|². This supplies uniqueness of the nearest point throughout the open normal tube. Embedding and the continuum of pairs remain necessary hypotheses.

The lower metric sheet formula follows from det(ell ell^T-diag(k,-b))=b ell_1²-k ell_2²-kb. Both positive eigenvalues are impossible; the zero eigenvalue case needs the explicitly stated zero second component. The positive ambient height construction gives the same exact top translation only when every horizontal coefficient block has the same weighted primitive integral. These checks do not turn sampled cones into a full-surface certificate.

The vertical y=1/F'² specialization also checks: y sqrt(a+by) has second derivative b(4a+3by)/(4(a+by)^(3/2)); the square-root Taylor lower bound uses its largest negative second derivative on y≥y_min. Both horizontal and rank-one vertical Gram tensors are positive semidefinite, so the scalar lower bounds preserve matrix order. The actual updated normal must be used after any preceding nonvertical physical step.

## Fixed marked Hopf metric

Read and checked [the marked Hopf torus result](../results/R939-a-fixed-marked-torus-metric-has-at-most-two-euclidean-classes-of-mobius-images-of-spherical-hopf-tori.md), commit14174fa7/blob97cfde1cbec7254f8676b5eb6835dc15a6153a54.

The two spherical pullbacks are flat metrics conformal to the same marked g and hence differ by a constant scale. The fibre average fixes the same material pole-height h for every candidate. Fixing a parallel fibre vector V then fixes z1 and the differential of the nowhere-zero second complex phase; the remaining constant phase is a Euclidean rigid motion after projection. Two independent nonzero Fourier covectors permit at most four signed V's and hence two unsigned classes.

In the single-frequency case the spherical image lies in one product circle torus. Compact embeddedness makes it an open-and-closed, degree-one image of that entire torus, so its spherical area fixes the scale. The residual rank-one tensor determines the second phase differential up to one global sign. These signs are ambient orthogonal maps fixing the stereographic pole. No continuous choice of a Möbius presentation is needed to conclude rigidity of a continuous family in the finite quotient.

The argument retains the fixed material metric, embeddedness and the full ambient orthogonal group. Its C² interpretation uses the stated local flat conformal charts or weak comparison. It excludes this particular exact Hopf/Möbius mechanism; it does not exclude other tori or tolerance-based constructions.

## Previously registered rank-one result

The proposed rank-one difference of two exact second forms was located in the existing result R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md, current blobe84bc2d77f1267928b1055fa9dcd9597b8f02820, section3. It is not republished. Its C¹ relative-frame argument supplies the C² regularity route; a classical Codazzi derivative argument alone would require extra regularity.
