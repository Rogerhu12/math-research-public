# An area test when the new baseline has no spatial symmetry

For the complete stored displacement \(D_s=F_s-F_0\), consider every movie \(B+aD_s\), with arbitrary embedded initial sphere \(B\) and nonzero scale \(a\). The normalized area must exceed \(0.01255585910\) if the actual tensors all lie within one part per million of a common metric. This necessary bound gives only \(\operatorname{diam}(B)/|a|>0.05292818765\) under the initial rolling requirement. The marked displacement allows diameters up to \(0.48631205690|a|\); the area test leaves that range open. The earlier stronger waist obstruction used an actual planar mirror circle.

In an orthonormal material frame of the round sphere, set \(W=dB/a\), \(P_j=dD_{s_j}\), and \(e=2\varepsilon/(1-\varepsilon)\). For temporal weights \(\omega_j\) put \(C=\sum_j\omega_j P_j^TP_j,\ J=\sum_j\omega_j P_j,\ \nu=\sum_j|\omega_j|\). Comparing the true upper and lower material tensors, then applying the quadratic Young inequality to the two cross terms, gives for either sign and each \(\eta>0\)
\[
 W^TW\succeq \frac{\pm C-\eta^{-1}J^TJ}{\eta+e\nu}.
\]
When the right side is positive definite, the square root of its determinant bounds the normalized area density below. The computation selects among rational temporal weights and positive powers of two for \(\eta\). The true displacement uses the three times \(1/2,3/4,1\). The lower matrices are evaluated on every original knot interval with four radial subdivisions and 128 angular sectors per quadrant. Contributions from 58 of the 65 intervals have positive lower area. The eight symmetric copies use symmetry of the prescribed displacements only. The proof places no restrictions on the positions of the new baseline.

For a thick initial sphere of diameter \(D\), use its signed normal tube up to \(r=.1D\). Its volume is \(2rA+8\pi r^3/3\), by the parallel area formula and Gauss–Bonnet. Its diameter is at most \(D+2r\). The spatial isodiametric inequality implies \(A\le(107\pi/75)D^2\). These estimates give the diameter number above.

Run 47593437244, job 145904879904, trigger `a3f9df5ecbdafc167ad3c67ccfc80393a0d30af7`. Artifact 15963921874 has 977 bytes and SHA-256 `4e84e3034f943e80c4bfaf413c297a3e2b23f7f72e54773a2af43da838c11c58`. It contains all 65 radial contributions. The frozen movie and its source remain those used in the whole normal-tube calculation.

[Area verifier](../scripts/r940_bound_the_area_of_every_initial_embedding_carrying_the_archived_spindle_displacement_by_temporally_combined_tangent_tensors.py) · [Configuration](../computations/area-of-all-unrestricted-baselines-that-carry-the-extended-spindle-displacement-20261206.json) · [Mirror-baseline theorem](../results/R940-three-time-tangent-differences-bound-the-initial-diameter-of-every-thick-mirror-spindle-carrying-a-prescribed-physical-motion.md) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/47593437244)
