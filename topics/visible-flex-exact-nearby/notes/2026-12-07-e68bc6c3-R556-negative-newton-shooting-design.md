# New negative-Newton trial for the physical P3 shooting problem

This is a numerical design for a sharper proof at the same complete material
problem. It does not replace either the original frozen \(q_3\) or the exact
R556 projected solution. Run 47805851412, job 146583453328, completed on the
verified physical input
`089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb`.

The new sampler uses 19,601 original material elements, 192 physical angular
nodes and the full 24-mode numerical polar Jacobians before taking \(m=3\).
The source contains the signed volume load, both original cap sources and
both gauges. The matrix is the positive physical derivative, so the new
solve is \(J\delta=-f\). It invokes no singular-vector selection or previous
certificate replay. Both derivatives at the amplitude anchor are replaced
by their shared averages before defining a C2 Hermite quintic.

The numerical product norm is \(1.924817927860407\,10^{-11}\);
\(\delta\eta=-8.328207681936617\,10^{-13}\),
\(\delta\kappa=1.46757532258261\,10^{-14}\).
The nodal hash is
`fa6c4c2c110d7306d6e6d8082344293d4b45db637f74f9cf678a70b205e2142c`;
the rounded quintic coefficient hash is
`9e048e471d47752341d89a5ed1e26bf5b0dd05728590cedd1a7fd97d0ee124f3`.
These identify a new trial, without claiming identity to any old \(q\).

The physical characteristic observer holds the original scalar fixed and
adds the new low material Fourier field; it varies the metric by the new
amplitude coordinate. It merges both radial grids and uses the actual
moving roots. With 256 initial angles, the paired new-minus-base foot
difference has maximum absolute value \(1.5218937221561646\,10^{-12}\).
Changing the number of steps per merged element from two to four changes
this paired difference by \(5.1958437552457326\,10^{-14}\).
The target-label fitted correction to beta changes from
\(2.4896002037866\,10^{-14}\) to \(2.3785395224236\,10^{-14}\).

The absolute fitted beta, however, changes by about \(9.224\,10^{-12}\)
under this refinement. Neither it nor the paired numerical comparison
certifies a true phase window. The observed polynomial uses rounded
coefficients; a continuous residual proof must define the exact Hermite
polynomial from its frozen endpoint jets and account for any comparison
to those rounded coefficients. The next quantitative step is a continuous
signed residual and a source-specific physical phase response, retaining
the full cap uncertainty and both parameter coordinates.

[New linear design](2026-12-07-e68bc6c3-R556-negative-newton-shooting-design.py)
and [new physical observer](2026-12-07-e68bc6c3-R556-negative-newton-shooting-design.mjs)
give the complete regenerable experiment. No nodal vector or large stream
is committed. The old first-Newton sign correction remains the one in
[R549](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md).
