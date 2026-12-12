# R2842. Twelve clocks force a change of response in the sixty-two-clock model

**Which clocks to include together.** In the R2622 finite response model on the third B grid, even dropping both regularization costs from the objective, for every real common 129-vector $x$,
$$
 \max_{i\in I}(1,x)^T C_i(1,x)>2.00089 .
$$
The following twelve stored times suffice, with decimals or fractions taken at binary64. In this order use the positive integer weights below, divided by their sum.

$$
 I=(1,31/48,7/8,17/48,5/8,2/3,15/16,13/16,7/12,17/24,47/48,11/24).
$$

```
5877568603 299668274829 6066337207 1114153486 238856782924 243669797522 5568739413 9764871534 140041024690 108038821840 9784472694 31060783034
```

This exceeds the squared Frobenius RMS budget 2 implied by unit spectral error in units of $10^{-11}$. Over all 62 clocks the corresponding strict lower bound is 2.19999. These are rigorous bounds on the **stored quadratic forms interpreted as dyadics**. They leave open changes in the response, elimination of the linearization, and more spatial directions. They do not rule out any motion of the original problem.

**Verification.** Keep the thirteen R2622 matrices. Generate the other 49 by the identical complete residual construction on R2606 at five probes with shift .5 and penalty multiplier $4\cdot10^{-14}$, maintaining the moving waist equation in the solve. The 62-clock R2646 optimization with initial penalty $10^{-6}$ gives the following measured root costs.

Target|Largest full root|Largest residual root|Row of W
---|---:|---:|---:
$H$|2.034986|2.007103|13
$C$|4.591045|1.490366|19

Use the $C$ solve with initial penalty $10^{-12}$ only to propose multipliers. The first certificate rounds its normalized dual weights to multiples of $2^{-40}$ and renormalizes. Reoptimize on subsets removing one row at a time, maximizing the weighted lower value, to obtain the second certificate. No claim of minimal support is needed. For $B=\sum p_i(C_i+C_i^T)/2-l e_0 e_0^T$ with $l$ the stored 2.2 or 2.0009, respectively, scale proposed eigenvectors by the inverse square roots of their proposed eigenvalues to get the binary64 columns of $Q$. In 208-bit balls the maximum absolute row sum of $Q^TBQ-I$ is below $3\cdot10^{-9}$ in both cases. This proves $B>0$ by congruence, also certifying nonsingularity of $Q$.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/301be2d005562977b1ac721f61b85f32d1434a8e/.github/workflows/larger-6b811939-full-sphere-joint-costs-of-the-forty-nine-other-position-solves.yml) · [Public run 48964746280](https://github.com/Rogerhu12/math-research-public/actions/runs/48964746280) for the 49 additions, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f7ea8338bec5b3c1152f999864b8b740b6edf242/.github/workflows/larger-6b811939-one-common-initial-on-the-third-grid-with-13-extra-batches.yml) · [Public run 48978215257](https://github.com/Rogerhu12/math-research-public/actions/runs/48978215257) for W, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/625440d13c5e46ccc1b5ae6f1702e08fda68ffb8/.github/workflows/larger-6b811939-which-moving-responses-need-to-change-in-the-complete-sixty-two-clock-system.yml) · [Public run 48980800697](https://github.com/Rogerhu12/math-research-public/actions/runs/48980800697) for both lower bounds. Rows are part, coupled-state.npz SHA-256, artifact ID, ZIP SHA-256 in that order. The final two lines identify the optimization and proof coupled-report.json files.

```
0 0a298361842afe41b3b60477255a38a44ea630ec965b22a518ddc23e483a0bd3 16612823740 58c5d44003fbf088e4b02aac790d8794022015b7fc3cfda8310d3740e49a9488
1 68fe42ce255d4c24ad4945102aff945fb0813a462bdda259dd487320f7ae8aad 16613243408 843226d3009ccc31a7598c33d61ea025ca6e9234586106e421c9c958549bc045
2 302200b1e9b28bcc3bf7d676597590a0b9d54040201457af807c40c190f10f02 16614311083 08a33cc0be180b2f1d22e3db052cac7f6566995b65ebc51450ad287e3132b172
3 747d9845415f17bb546fbb60e25561810ee2cd49f3484e3b62157a9623ce500a 16613952714 9925d4a7ff0308bb42817dcb5b6efb0ada07df13d14ad20d2239135411f15dd6
4 80d7e20d47beea35f37e10290b54fe67e2d3cfac98bb46b2fb2463e86f184720 16615031227 d25d11814634ad215e3cf380e667b64f9f2bb3c07ad81c2cb3e6735bb948bc21
5 2ca5a4f3295b05906c803ce7beb33e86418a1208afbe203cd126a1a05017b2e5 16615282930 e252aa10a8e285d0a7516de665a7ff6d8012ea36dad7c3f66694943830eff1d2
6 c397a79afeaaa1196716dc866a688fb0080540fe089bb492e70152c5b5e009c1 16615123405 c202d6736d363395ff96572fcc65a663eb5af7e13376fa364c0203609d5c56d8
7 746d9fda440f06974d93b6cc47a577c7c09bd585b31910cdb9c901ad81572dc1 16616147658 d0cffff2f3c42c6f306b5fae875719cded7f2553f5acfbec8018277b4344ac90
8 ca49bfdc05b5eb36604f24069c8a7f43a191360b4282d7d63de9ade7f4fa41e3 16616710210 a43b782ddba3b636ea9208980e6fa1006d5aee6396e139b4812f53d6d3e239f6
9 1ab5d42d4091705571d69f83b779e5388e118ed4ed7648542fc41aedcc9bd4f9 16617801043 12663a51ab14dc42f9d3002b97eab1ddb4d829871bbe13789b5c06f0f725c35a
10 5c6cd0f419f743d33b4fb2b0a288034e8c2557ee3a6017099cc2466553b901f9 16617561329 886e3a1d080a79e874fa53ad5cda0829a6d39cb380d0719c8fead9bb046b754a
11 d2b7ba3c5c1945363a9942b92bb7ea51b4306aaa642e4911eab53eb28f80c828 16617159600 8e111fcf46ace8272a213304bc521828cfa0930e7afef8633d5cd651d7565cb9
12 aea94bf4cfbabe8efd076bbaf02aa115acaa8f88813d188a920d19c2cda5db4d 16618103417 adc00472f76d71133e63b80867b3b7af1b8989a1ad952bd1b4e04d641636884b
0 3d1ee2e8292e8efb5671960c8716b3da72afbdbf37d739d3ee6ea7a59b0cda46 16619007902 5407164563e20a1db1c90deb6e32fecd015cf0d41ca80f62d4f23768c12d6d34
0 29796ec0d5589b3b3a58edf004b73e788b28927e781417a1a8805fe8f206c672 16619772177 136447e2456a28251ed5edadcab0e6d7120de43fb25c47781b3910c241e4b9f1
c7c77ca7dbfd5288b2ef7e202d07fef8eab500d6d50b1f1dce2b17f1579d9591
61ca48899d5aea291732800bacb60f93135179bc281f275fa566f96f7de20c11
```
