# The first metric variation on the full nonreal cap with independent Cartesian velocities

The complete free cap fit uses **654 Cartesian coefficients**. On the 4,868 held-out points the largest initial metric rate fell from 39.97854 to 4.726997 and the area-weighted RMS from 5.20282 to 1.69910. Independent enclosures on the actual fixed smooth surface give a maximum in [3.6556936, 3.6556941] among 123 spherical test points and in [3.6995968, 4.1714372] among 253 other test points. These intervals are large enough to establish residual first-order strain in this physical velocity.

Prescribe the genuine material velocity \(F_u\) on the entire hard disk of the fixed smooth initial sphere. A world velocity \(v=B(X)\) on the remaining surface has
\[
 \dot g(e_i,e_j)=\langle DB\,e_i,e_j\rangle+\langle e_i,DB\,e_j\rangle.
\]
Here the pair \(e_1,e_2\) is any orthonormal tangent frame at the true initial point. The expression allows both normal and tangential motion. It uses the actual position and tangent plane and does not depend on an extrinsic shape-operator approximation.

Take the foot \(\eta\) on the genuine rim \(C(u)\) and \(\ell=(X-C(\eta))\cdot T(\eta)\), where \(T=F_s\) points out of the hard disk. Write \(U=F_u\). At the rim use the material extension
\[
 B_c=U(\eta)+\ell U_s(\eta)+\tfrac12\ell^2 U_{ss}(\eta).
\]
The radial lines are unit-speed surface geodesics. Their acceleration is normal, and \(C_u\) is tangent along the circle. Differentiation of \((X-C(\eta))\cdot C_u(\eta)=0\) thus gives \(\eta_s=\eta_{ss}=0\) there. At the same points \(\ell_s=1,\ell_{ss}=0\). Differentiating the identities around the entire circle supplies the mixed and angular traces. This extension joins the full hard velocity through order two in the material chart.

At squared rim distance \(d^2\) the cutoff is \(1-35z^4+84z^5-70z^6+20z^7\), \(z=\min(1,d^2/.445^2)\). It equals one with vanishing derivatives through order two on the rim and changes on its free side. The complete cap field combines the cutoff times \(B_c\) with its complementary weight times an independent Cartesian polynomial and compact radial basis in each of three world coordinates. A global rigid field supplies the initial free-side guide. The mathematical definition uses the true boundary functions. Numerical training evaluates their periodic spline representatives and reports the actual trace discrepancies. The distant directed evaluations involve only the polynomial, radial coefficients, and world tangent data.

For each independently tested distant point let \(h\) bound its position error and \(\eta_N\) its unit normal error. The source evaluates \(S=DB+DB^T\) on the nominal orthonormal tangent plane using directed arithmetic. If \(K\) bounds \(\|D^2B\|\) on the entire position ball, the uncertainty in the restricted spectral norm is at most \(2hK+2\eta_N\|S\|\). To see this, rotate the nominal normal to the true one through the shorter angle. The operator norm of that rotation minus the identity equals their Euclidean chord. The first term bounds translation of the derivative, and the second bounds conjugation of the fixed symmetric operator. The proof tests the complete rim before using the pure free-side expression. It also evaluates the independent set of actual C4 spherical patches, where both location and tangent uncertainties are much smaller.

## Actual evaluation

A fixed deterministic split used 19,467 training and 4,868 independent points. The training peak went from 39.88685 to 4.02385 and the training RMS from 5.52608 to 1.69024. Seven reweighted solves selected the fourth step using the training objective only. The cap velocity has RMS normal component 2.38672. A fit of rigid normal velocities on the training points left a held-out normal RMS of 1.80875. These are numerical initial-velocity measurements.

The numerical boundary checks on all 1,024 registered circle samples gave errors below \(5.2\cdot10^{-15}\) in world velocity, \(2.1\cdot10^{-12}\) in its radial derivative and \(2.5\cdot10^{-12}\) in its angular derivative. Ambient directional differences at steps \(2\cdot10^{-4},5\cdot10^{-5},10^{-5}\) returned Jacobian errors 0.000013367, 0.0000008356 and 0.00000003225. Some general-point position and normal boxes produce relatively wide intervals. The widest individual enclosure among those 253 test points is 3.2027814 in absolute rate. Among the 123 verified spherical points the widest is 0.0000005. No all-surface upper bound follows from either finite list.

The full disk keeps its exact analytic material generator in the definition. The attached exterior uses the genuine rim and its derivatives. The independently tested distant points require neither the numerical rim spline nor a shape-operator surrogate. Run `47790936451`, job `146532693951`, used source `b516365844ba5b34f1210e7bd96be009f2e8a5bd` and configuration `5b128942f5dfa7cb60416eb1e6a6dc02e4c125dc`. Artifact `16046148558` retains the full velocity, Jacobian, all coefficients, data split and directed test results. It has 3,116,754 bytes and SHA-256 `bfdd330bcfcbf31811a8675e0175d63ad1412802c7ccee38ce7847edcfd7c0ad`. Scientific wall time was 5.297597029 seconds.
