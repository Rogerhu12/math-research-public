# Both original Frobenius means on the two true material mean launches

At the R607 lock, launch the exact two columns \((y,p)=(1,0),(0,1)\) at the regular section \(m=5.45176731631273\), with the increasing-\(\tau\) material momentum on both halves. Take the normalized label mean of either Wronskian-one coefficient in R530, at either genuine turning circle. Each of the six ways of choosing two different rows gives an invertible map on the two launch coordinates. The determinant uses the row order in the table and the indicated order of launch columns.

| First and second original rows | Determinant | Lower singular bound |
|---|---:|---:|
| South slow, south fast | \((.51405806,1.60544218)\) | .08407282 |
| North slow, north fast | \((-1.35927270,-.63067954)\) | .05590960 |
| South slow, north slow | \((.64610711,8.62406674)\) | .13467581 |
| South slow, north fast | \((-44.27383990,-3.98517900)\) | .33482238 |
| South fast, north slow | \((-8.04592589,-.92606446)\) | .19323997 |
| South fast, north fast | \((5.56329450,40.28448808)\) | .46749298 |

The eight individual entries have the following enclosures. In particular this measures both original slow and fast means, including their zeroth-order mixing at the physical root.

| End and row | Midpoint height launch | Midpoint momentum launch |
|---|---:|---:|
| South slow | \((.65955130,2.85484144)\) | \((-3.25084220,-.75930603)\) |
| South fast | \((-2.23606154,-.78884693)\) | \((1.33593665,3.69706494)\) |
| North slow | \((.35835578,1.12188516)\) | \((.56706036,1.74335257)\) |
| North fast | \((-4.87202375,-1.86282418)\) | \((-9.96050403,-3.89768822)\) |

## Physical formula for the two label means

Use normalized measure on each of the material angle \(X=3\theta\), the curvature angle \(\Phi\) and the true label \(Z\). At an endpoint let \(q=\langle Q\rangle_X\), \(Q=-w C/\sqrt W\), \(\Phi_X=Q/q\), and \(\psi(Z)=\Phi(X(Z))\). Let \(t\) increase from that endpoint into the negative band, so \(-w^2 K=\mu_0t+\mu_1t^2+O(t^3)\). The positive-side first two coefficients in R530 are \(\kappa_1=\mu_0,\ \kappa_2=-\mu_1\). Set \(\epsilon=+1,-1\) for south, north, respectively, and \(\beta=(\mu_0/q^2)^{1/3}\). The physical momentum used here satisfies the inward-velocity conversion \(\epsilon a p\) in the R530 face formula, with \(a=wW/Q\).

At the root write \(D_0=\partial_\tau-(M/C)\partial_\theta\). For radial \(u=w'/w\), in the convention of R530 the positive-side coefficient jets are
\[
 A_1=-\epsilon(D_0\log Q-u-D_0\log W+c_\theta),\qquad
 D_1=-\epsilon(-D_0\log Q-u-D_0\log W-c_\theta),\quad c=-M/C.
\]
Consequently the zero-order shift in the second row is
\[
 \sigma_0={3A_1\over10}+{D_1\over5}+{\kappa_2\over5\kappa_1}
 =\epsilon\left[{u+D_0\log W\over2}-{H\over10}\right]-{\mu_1\over5\mu_0},
 \qquad H=D_0\log Q+c_\theta .
\]
The actual signed material identities give \(H=uX_b/C+v_\tau(CX_b-M^2)/(CW)\) at the turn and
\(D_0W=-2(v_\tau X_b+v_\theta M)-(M/C)[-2(v_\tau M+v_\theta C)]\).
Here \(X_b\) denotes the radial Hessian slot on the actual field; its symbol is distinguished from the material angle \(X\). Both identities are evaluated on the full R607 field. The ranges obtained are \(1.14070387<\sigma_{0,S}<1.15358430\) and \(4.01484841<\sigma_{0,N}<4.01880955\). These numbers include the signed curvature quadratic.

The face coefficients of R530 are \(L\sqrt\beta\,y\) and \(L(\epsilon ap-\sigma_0y)/\sqrt\beta\), \(L=\sqrt{q/(wW)}\). The changes of label multiply by \((\psi')^{1/6}\) and \((\psi')^{5/6}\). Changing the integration variable by \(dZ=Q\,dX/(q\psi')\), and using the actual multipliers at mode zero, gives
\[
 \langle c_1\rangle_Z=d_1\langle b_1y\rangle_X,\qquad
 \langle c_2\rangle_Z=d_2\langle \epsilon b_p p-b_2\sigma_0y\rangle_X ,
\]
where
\[
 b_1={Q(\psi')^{-5/6}\over q\sqrt W},\quad
 b_2={Q(\psi')^{-1/6}\over q\sqrt W},\quad
 b_p={w\sqrt W(\psi')^{-1/6}\over q},
\quad
 d_1=(2/3)^{1/3}\sqrt{R_*(0)q\beta/w},\quad
 d_2=(3/2)^{1/3}\sqrt{q/(R_*(0)\beta w)}.
\]
The same-end determinant therefore carries exactly \(d_1d_2=q/w\). The individual entries and two-end determinants keep separate positive factors. R615 gives \(\Gamma(v+2/3)/\Gamma(v)\le v^{2/3}\). At \(v=1/6\) this gives \(R_*(0)<2\) from \(\Omega<6,\ r_c<2\). The complementary lower bound \(R_*(0)^{-1/2}<1.69\) is equation (4) of the separated cap bands proof.

[Original cap faces and unit Wronskian, R530 (8), (13), (15)–(17)](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) · [Original normalization and flow, R615](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [Mean-inclusive reference bounds](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md)

## Whole-angle verification and error of the actual solutions

The R625 root reader supplies the true scalar and its differentiated root values on both parameter-dependent circles. It uses the R497 scalar and the complete regular, sleeve and low perturbation bands, checked against the original time nodes and the entire true root interval. Both fixed pulses have support separated from the respective root. Angular derivatives are taken in \(\theta\). The bounds used on \(\psi'\), \(|\psi''|\) are \([.8103879867,1.529222600],\,11.363128\) and \([.9015611125,1.139416560],\,3.363889\), respectively. The independent intervals for \(q\) are \([1.0070042414,1.0070042440]\) and \([.9195273948,.9195273975]\). Thus \(\partial_\theta\psi'=\psi''\,3Q/(q\psi')\). All three weights and the complete product \(b_2\sigma_0\) are differentiated before taking their norms.

Divide the permanent Möbius angle \(v\) into 2048 closed equal arcs. On each arc
\[
 e^{iX}={e^{iv}+.43\over1+.43e^{iv}},\qquad
 {dX\over dv}={1-.43^2\over1+.43^2+2(.43)\cos v}>0 .
\]
Use the verified root-of-unity table for the centers. Balanced complex products enclose all 257 cosine modes there; their variations cost at most \(j\sup(dX/dv)\pi/2048\) on the arc. The printed entry uses every signed binary64 coefficient of the even unit-mean-launched solution. Odd angular data stay invariant under reflection, and the mean input is even. The interval angular integral includes the positive Jacobian on each whole arc. The computation applies the same integral to squared norms of the full weights and their angular derivatives.

For any single test \(b\), write \(m_b=\|b\|_2,\ d_b=\|b_\theta\|_2\). For each true-minus-trial column the prior physical endpoint proof bounds its pairing with this test by
\[
 \min\left\{e_{-1}\sqrt{m_b^2+d_b^2},
       \min_{r=1,2,4,8,12,16,24,32,64,128,256}
                   e_r\max(m_b,d_b/(3r))\right\}.
\]
Indeed the bound at \(r\) in the original energy proof holds for every test with \(m_b\le1,\,d_b\le3r\). Its construction in terms of the cutoffs and Green identity only uses these two inequalities. This homogeneous use also bounds a full nonlinear label weight with infinitely many Fourier modes. The zero-norm test reads zero. The column cost at \(H^{-1}\) uses the untruncated material \(H^1\) norm. All omitted angular orders of the true solution are thereby included.

For the determinant at a single end, temporarily strip \(d_1,d_2\), add \(\gamma\) times row one to row two, then use any two of the trial column directions \((1,0),(0,1),(1,j/8),(j/8,1)\), \(1\le |j|\le20\). Each \(\gamma\) ranges over quarters between \(-10\) and 10. These are exact dyadics. For the second row the error uses the single combined height multiplier \(\gamma b_1-b_2\sigma_0\), together with the signed momentum multiplier \(\epsilon b_p\). The two columns are combined before the material integration. Source-error radii receive the absolute coefficients of the input combination. Divide the interval determinant by the exact determinant of the two chosen input directions whenever its modulus exceeds \(1/8\), multiply by \(q/w\), and intersect all resulting bounds. This leaves the determinant of the same original pair unchanged. For mixed ends use the original row factors with the actual corresponding endpoint. Finally \(\sigma_{\min}\ge|\det|/\|A\|_F\) in the stated Euclidean two-coordinate norms.

[Signed endpoint geometry, R625](../results/R625-the-signed-turning-profiles-and-both-finite-core-corrections.md) · [True material endpoint estimates and energy tests](2026-12-09-e68bc6c3-R634-canonical-data-at-the-two-physical-turns.md)

## Reproduction and boundary scope

The [reader](r508_physical_material_integral/r634_wronskian_one_mean.py) takes an input directory and an output JSON path. Use the four canonical NPZ members of run 48377426831, job 148565873600, artifact 16322696546, ZIP SHA256 c524a926358542b5bf754e93a0b479b6d06dd92f9db504c1db92c2fa87184e20. The joint physical reader at 6956998bb7767e0d1df5322773b02d0d29b2d6cc fixes their four individual SHA256 values. The original scalar metadata, scalar jets, and actual perturbation NPZ come from run 48202072911, artifact 16236731880, ZIP SHA256 3cd1245cc08f4fa045fb827fd3724297567b7d0c3d12c4190036b7f839302bf4. Their SHA256 values are ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b, 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5, and d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59.

Write the exported `point` array of [the original root metric generator](2026-12-09-e68bc6c3-R617-signed-turning-density.mjs) to `point.json` as UTF-8 `JSON.stringify(point)+"\n"`, with the actual newline byte. Its SHA256 is 894cfedc51c4fe36883102ddbac3d38e221e5babb71b403745440a7e8de60d0e. The local replay with one BLAS thread checked these inputs and produced the six comparison rows and eight entries in 1355 bytes, SHA256 4994db16d1b2ee125452e832db82ca12b725caa7716279660d1428baec8b0fae. Scalar, determinant, derivative and singular bounds above are rounded out from that output.

The rows give directly usable columns of the original boundary data on the propagated subspace. A whole positive wing imposes \(c_2=(I+E_e)c_1\), with its full nonlocal graph. The signed mean of \(E_ec_1\), all other label rows, the complementary material midpoint propagation and the three parameter columns still enter the actual finite system. Matching the two reported free Cauchy means alone does not enforce either cap graph or the full 61970-coordinate Schur condition.
