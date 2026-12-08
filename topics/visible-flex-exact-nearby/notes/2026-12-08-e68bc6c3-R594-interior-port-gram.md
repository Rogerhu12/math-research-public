# Recovering both material Cauchy variables inside the finite optical border

At the [R590 projected rotation root](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md), fix a material latitude \(s\) in the negative band, at least .0008 from either turn. This includes the interior section near \(\tau=5.2448885\) used by the [material terminal construction](2026-12-07-e68bc6c3-R581-finite-terminal-meridians.md). Let \(T_e(s)\) take the two independent normalized Frobenius coefficients at either turn to the physical height and conormal at \(s\). The material norm is \(H^{1/2}\oplus H^{-1/2}\), the optical norm is \(\ell^2\oplus\ell^2\), and \(P_K\) is projection on \(|k|\le K\) in each material slot. Let \(H\) be any projection onto a set of optical magnitudes at least \(J\) acting on both free slots, and \(F=I-H\).

| \(J\) | \(K\) | \(\|P_KT_e(s)H\|\) | \(\|HT_e(s)^{-1}P_K\|\) | \(\|I-P_KT_e(s)FT_e(s)^{-1}P_K\|\) on the material head |
|---:|---:|---:|---:|---:|
| 20480 | 46 | \(3.392\,10^{-8}\) | \(1.656\,10^{-12}\) | \(5.616\,10^{-20}\) |
| 20480 | 354 | .010733 | \(5.241\,10^{-7}\) | \(5.625\,10^{-9}\) |
| 22528 | 354 | \(4.269\,10^{-6}\) | \(1.895\,10^{-10}\) | \(8.088\,10^{-16}\) |
| 24576 | 354 | \(1.694\,10^{-9}\) | \(6.893\,10^{-14}\) | \(1.168\,10^{-22}\) |
| 65536 | 4119 | \(2.183\,10^{-10}\) | \(3.331\,10^{-15}\) | \(7.270\,10^{-25}\) |

The final column uses the unrounded products. For the retained optical projection of [R594 with the compact output](2026-12-08-e68bc6c3-R594-compact-output.md), the first two rows apply. In particular all 355 physical heights and all 355 physical conormals in reflection symmetry admit exact reconstruction from the finite complementary coordinates at either end, with a change in the reconstruction factor below \(6\,10^{-9}\).

**Interior estimate.** Use the full propagation and .00397 launch contour from the [sharp negative-band volume calculation](2026-12-08-e68bc6c3-R594-material-optical-bridge.md). The previous estimate integrated in time to obtain a weak-source bound. At the prescribed section use its actual pointwise three-density estimate instead. Its squared wave speed is \(z_s^2>.00175\). Recovery of \((y,y_\theta,p)\) costs below \(130/\sqrt{z_s}\) per unit density. Indeed the existing height and angular derivative recovery costs at most \(120/\sqrt{z_s}\). The actual momentum is \(p=f(T_++T_-)/2\) with \(f^2=z/(wW)\), \(|wW|>.99(.64)\), \(z<.96\). The \(L^2\) estimates on the first two slots control \(H^{1/2}\) of the projected height and the last controls \(H^{-1/2}\) of the projected momentum. The Jacobian of angular testing, both signs, both incident slots and both orientations are included in the original prefactor 128. Put \(d=10^{-9}\), \(N=1+j\), and \(I_j=2.4\,10^7 N^{1/6}+13500N^{5/6}\). From the initial short-layer injection, its density recovery, the integral regular exponent \(10.7\), and the singular propagator \(2.443/\sqrt{z_s z_d}\), the first column of norms is bounded by
\[
 {128(1550)I_J\; 2.443(130)\,
 e^{10.7-.00384J+.04112K}
 \over (2d)^{1/4}\sqrt{.00175}
 \sqrt{(1-e^{-2(.00384-1/(1+J))})(1-e^{-.08224})}} .
\]
This [Q160 calculation](2026-12-08-e68bc6c3-R594-interior-port-gram.mjs) applies to the unchanged negative equation of either output cutoff.

**Conserved pairing and an exact lift.** Write \(\mathcal J_m\) for the canonical Wronskian pairing in the material pair of spaces. It is an isometry into the dual because the two weights are reciprocal. The material equation preserves this pairing between all latitudes of the negative band. In the triangular turn trace matrix of R573 the term involving \(\sigma\) cancels. Its determinant before multiplying the two Fourier normalizations is, up to orientation,
\[
 Auv=A\,b\,wW/\sqrt{\mu}=(2/3)Qr,\qquad
 Qr=\partial_\theta\lambda_e .
\]
Here \(\lambda_e\) is the physical incident angle and the period-normalized measures obey \(Qr\,d\theta=d\lambda_e\). The slow and fast diagonal factors have product \(3(1+|j|)/2\). Thus
\[
 T_e(s)^*\mathcal J_m T_e(s)=\pm (I+|D|)\mathcal J_o
\]
on the nonzero optical orders, with \(\mathcal J_o\) the canonical two-slot skew matrix. For analytic data the smooth material Cauchy evolution and its reverse give the trace identities by uniqueness. The turn trace map on the constant pair is its ordinary nonsingular two-dimensional Cauchy map. Only the nonzero rows of the inverse identity enter \(H\). Testing against finite material data and then using the first bound gives the second, at cost \(1/(1+J)\), by duality. This argument does not require a whole-space bounded map from unweighted optical data to the material pair.

Set \(B=P_KT_e(s)F\), \(A_F=FT_e(s)^{-1}P_K\). Then \(BA_F=I-P_KT_e(s)HT_e(s)^{-1}P_K\) on the finite material head. The price in the last column bounds the error on the right. Consequently \(L=A_F(BA_F)^{-1}\) is a finite lift with \(BL=I\), and \(LB\) is a projection in the independent finite optical port space. It gives the direct sum \({\rm im}\,L\oplus\ker B\). The price \(1.000000006\) for \(K=354\) multiplies the actual forward lift \(A_F\). All components of this finite decomposition use the same physical section as the material tests.

**The remaining finite operator.** Write \(S\) for the augmented matching system in independent finite and retained optical variables after the chosen high graph normalization, and \(S_{HH}\) for its invertible retained block. Choose bases \(W_X,W_Y\) on the two finite spaces using the above lifts and their complements, with the exterior scalar parameters and gauges kept as separate finite slots. The finite trial and test matrix is
\[
 W_Y^*\bigl(S_{FF}-S_{FH}S_{HH}^{-1}S_{HF}\bigr)W_X .
\]
For a finite trial vector \(f\), reading the *reconstructed* physical Cauchy head also includes \(P_KT_e(s)Hh(f)\), where \(h(f)\) is the recovered free high pair after solving the retained equations. For the homogeneous scalar high variables the elimination is \(-S_{HH}^{-1}S_{HF}f\) followed by their cap-graph lift and any inhomogeneous finite-to-high cap terms. The bounded projection \(B\) alone reads only the independent finite part. The matrix displayed here keeps the eliminated contribution in both testing directions. A complete material Galerkin inverse by itself does not give its low submatrix. In the material P6 construction, 710 coordinates on each element are the two sets of 355 *Dirichlet* endpoint values. The two 355-dimensional half-domain responses used at the common interior section are obtained after all radial eliminations and require the actual polar and auxiliary data. Their transport to this nonlinear field and the complement through the full medium are separate from the finite basis construction.
