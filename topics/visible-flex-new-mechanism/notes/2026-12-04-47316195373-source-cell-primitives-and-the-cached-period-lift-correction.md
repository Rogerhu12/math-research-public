# Source-cell integration resolves the old angular alias, and the periodic lift is corrected without re-integration

The four selected latitudes of the old periodic frame now have numerically consistent angular primitives. Six- and ten-point Gauss rules on every source cell agree within \(1.50\times10^{-15}\) after the material lift correction. The corresponding best relative Gram errors over every positive scalar meridian ratio are approximately **.01017869, .00957618, .00853605 and .00968252**. Thus the previously observed .02–.29 errors of uniform-grid primitive models were substantially contaminated by angular aliasing, while the resolved values remain far above \(10^{-6}\). These are numerical quadrature results, not directed error bounds for the continuous frame.

The first calculation is [run 47316195373, job 144983764693](https://github.com/Rogerhu12/math-research-public/actions/runs/47316195373/job/144983764693). A subsequent correction uses its stored cell integrals only: [run 47317958542, job 144989741013](https://github.com/Rogerhu12/math-research-public/actions/runs/47317958542/job/144989741013). Neither refits the old frame, changes its metric, optimizes a new physical position or repeats an earlier angular transform.

## Integrals in the actual material coordinate

Let \(x\) be the fixed radial parameter and \(u=U(x,\Theta)\), \(j=U_\Theta>0\). The prescribed orthonormal frame obeys
\[
 T_u=-t e-(N_u\cdot T)N,\qquad
 e_x=-(N_x\cdot e)N .
\]
For the zero-material-mean angular primitive \(J=\mathcal I_u e\),
\[
 A=\mathcal I_u[(N_u\cdot T)N]=\langle T\rangle-T-tJ,\qquad
 C=\mathcal I_u[(N_x\cdot e)N]=-J_x .
\]
Consequently the complete position selected by one positive speed \(\lambda\) has
\[
 X_u/P=e,\qquad
 X_x/\lambda=V-qC,\qquad
 V=\langle T\rangle-tJ,\quad q=P/\lambda>0 .
\]
This avoids integrating the large angular normal derivative to obtain \(V\). The remaining \(C\) integral still uses the derivative at fixed material \(u\); its implementation obtains that derivative from the full stored field before changing the integration variable.

The new integration uses \(du=j\,d\Theta\), all original piecewise-polynomial source knots, and the already saved material target angles. These give 5,112 intervals at each of the four stations. Six and ten Gauss nodes per interval produce 327,168 new integrand evaluations in total. The original 1,024-angle values of \(e,T\), their labels and their inverse longitudes are read from the paid array 33dd08da8aafcca3de0e5ae6061942651d9143cd390c5cba0056b1a9e6b8f862; they are not re-evaluated.

For a vector source \(f\), set
\[
 E(\Theta)=\int_0^\Theta f\,j\,d\theta,\qquad
 B=\int_0^{2\pi}f\,j\,d\Theta,\qquad
 M=\int_0^{2\pi}(U-U_0)f\,j\,d\Theta .
\]
With the lifted degree-one material period \(2\pi\), its mean centre is \(B-M/(2\pi)\). The primitive is \(E-B+M/(2\pi)\). This computes the mean with ordinary first moments, rather than nested integration of partial primitives. The vector sources \(e\), \((N_x\cdot e)N\), and \((N_u\cdot T)N\) are integrated together. The last provides an independent check of the frame identity.

## The endpoint lift correction

The first source-cell script queried the lower-level periodic station helper at \(\Theta=0,2\pi\). That helper evaluates the periodic part and deliberately returns the same local angle at both ends. The script omitted the integer lift, reported a material-period error of \(2\pi\), and used that wrapped period in its mean-centre formula. This is an error in that read, not a degree-zero change in the saved frame.

The stored vector period integrals have norms at most \(6.28\times10^{-14}\). Thus replacing the wrapped period by the lifted \(2\pi\) changes each centre only by that vector integral. The correction read restores the integer lift, compares it against the independent nonperiodic antiderivative of the positive density, and adjusts all eight saved primitive arrays algebraically. It performs **zero source-cell integrations**. The density antiderivative gives \(2\pi\) to within \(4.09\times10^{-14}\).

| Station \(x\) | Maximum centre correction among \(J,C,A\) | Maximum difference between corrected six- and ten-point primitives | Corrected frame-identity residual |
|---:|---:|---:|---:|
| .037498433011 | \(6.272\times10^{-14}\) | \(1.494\times10^{-15}\) | \(4.54\times10^{-15}\) |
| .039569285406 | \(4.526\times10^{-14}\) | \(1.020\times10^{-15}\) | \(3.60\times10^{-15}\) |
| .077606170493 | \(3.961\times10^{-14}\) | \(1.476\times10^{-15}\) | \(7.44\times10^{-15}\) |
| .039180671224 | \(4.845\times10^{-14}\) | \(9.870\times10^{-16}\) | \(5.68\times10^{-15}\) |

The corrected identity residual compares the independently integrated \(A\) with \(\langle T\rangle-T-tJ\). The earlier uniformly sampled \(A\) differs from the source-cell integral by up to .07093102. The separate \(C\) discrepancy reaches .01577402. Those are integration discrepancies, despite frame orthonormality being near roundoff on every old angular sample.

## Complete scalar-ratio tests

For each fixed corrected pair \(V,C\) the two-by-two Gram test is the quadratic interval intersection described in the [historical-peak and alias read](2026-12-04-47314260346-historical-peaks-persist-and-free-speed-gram-tests-need-resolved-angular-primitives.md). The search includes \(q=0\) only as a limit, making the numerical infimum no larger than the best attainable value for a strictly positive speed.

| Station | Corrected numerical infimum | Representative \(q=P/\lambda\) | Original \(q=1\) relative error |
|---:|---:|---:|---:|
| .037498433011 | .01017868756 | tends to zero | 5.50497222 |
| .039569285406 | .00957618386 | tends to zero | 1.70929141 |
| .077606170493 | .00853604927 | .010170273885 | 2.28456381 |
| .039180671224 | .00968252100 | tends to zero | 2.30477029 |

The forty bisections leave interval widths below \(9.2\times10^{-13}\) for these finite sampled models. They search all nonnegative ratios at the supplied material points. They do not assert that the representatives are mutually compatible with the two end moments, one smooth speed, one positive radius, actual principal curvatures or the entire tube. Nor does the agreement of two quadratures by itself bound the error of the continuous integrals.

A separate read uses only pairs of already saved normals, avoiding differentiation and the primitive altogether. Adjacent material angles have distance \(2\pi/1024=.00613592315\).

| Station | Spherical distance of a saved adjacent pair | Distance divided by material arc | Excess over \(6.65\) times that arc |
|---:|---:|---:|---:|
| .037498433011 | .11413796 | 18.60160 | .07333407 |
| .039569285406 | .10608472 | 17.28912 | .06528083 |
| .077606170493 | .09045461 | 14.74181 | .04965072 |
| .039180671224 | .12265620 | 19.98985 | .08185231 |

These large numerical margins reinforce the decision to change the angular input. A true field within spherical error \(\eta\) of each saved endpoint would retain the two-point violation whenever \(2\eta\) is below the last column. No such directed endpoint error is newly certified here. The 6.65 gate has the hypotheses and actual-normal interpretation in the [one-speed theorem](../results/R938-one-free-meridian-speed-selects-a-rotational-metric-and-the-complete-physical-position-from-registered-gauss-directions.md).

Further geometry fitting on this old angular assignment is not the next construction. The source-cell primitive method can now be used on the genuinely new single-turn inputs, where the complete position and its own actual normal must still be tested.

## Recovery and exact execution accounting

The integration trigger was 1931d6a6d982567c4f6259f7db7cad7e92ac4387, original source blob 3b89f2933475d80a3537ab30588b5cf2efa559b8, configuration 2a5b6e9cbeb2fb438c245f52cb093b01231beddb, workflow e2b5bdd5acd9434ec6fdc6fce671aa3de99e747e. The 12,838-byte summary has SHA-256 b595094bee65acf6b0b8179f1e18db363dc1b83334568d0ca5c6e9c5b3023527. Its artifact 15831685282 has 10,549,175 bytes and SHA-256 a580e9e9dad196bd7729c58d318ca3335f8f816da9c6780f5dd96a70f56fcbc9. The outer 1,905,801,114 ns includes 1,489,664,610 ns inside the scientific entry.

The repaired source helper is blob 6f250b10e7d5013a5a6831e9242513418e1b5904. The cached correction entry is 37009adf6982462c9b67ed268dc9a3e5ce1d25fc, configuration 1ffca24ac4268c1b7770ca272c5d75f50685a395, workflow 8ff2b81607813ec20192ebf96eb07443232efbee, trigger 2f5ee15739273407e120b9f0487c9ec95f374cde. The 7,854-byte corrected summary has SHA-256 84ee2dfa1a32a09c586b6ebae4860444b33ba4e801e40b1c1548e32bae7fdb08. Artifact 15831731970 has 10,542,932 bytes and SHA-256 f8ffe4c739225e9f8604f10cca99137361e247f2f01fc21e7fd71e425648f69c. Its outer 1,387,597,271 ns includes 957,384,905 ns of correction work. This second run used zero old quadratures, uniform transforms, physical-peak reads, LPs or amplitude trials.

The four corrected ten-point files, in the table's station order, are:

| File | Bytes | SHA-256 |
|---|---:|---|
| lift-corrected-0-10.npz | 1323887 | 7bfbc81251ab6b9e6f2ec06d1c9f2145d6cb6fb8386e15f3fbdf0bab10e109d5 |
| lift-corrected-1-10.npz | 1323516 | 48b8b44c50a9aa2766f9b60916da4c04fed42ccb3d7db2365769ba841b76cef3 |
| lift-corrected-2-10.npz | 1316422 | 3f1bd8ad9776614a151a151fd9ddc04da03c6e7c8b61af23b2aac8478d0d4ca9 |
| lift-corrected-3-10.npz | 1323134 | ab6b79167de4bde81cebc328a1ce6ac9b0c25cf693f2144bc930aa563aedfb6c |
