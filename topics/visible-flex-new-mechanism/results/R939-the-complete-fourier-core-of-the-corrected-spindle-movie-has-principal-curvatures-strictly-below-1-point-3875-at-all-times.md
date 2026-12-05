# The complete Fourier core of the corrected spindle movie has principal curvatures below 1.3875 at all times

The directed passes beginning with the atlas of 474989 and ending in [47503312951](https://github.com/Rogerhu12/math-research-public/actions/runs/47503312951) certify \(\max(|\kappa_1|,|\kappa_2|)<1.3875\) on **every entire radial source interval contained in the pure Fourier part** of the explicitly corrected 474956 family, for every material coordinate and every time. The chain retains the physical compact normal corrections wherever their supports intersect an original box. Before the common-control and projected-normal steps, the earlier pass verified that the correction vanishes on every surviving address. The initial atlas assigns an entire source interval to the collar whenever either endpoint crosses the threshold \(|s|=s_{\rm pole}-.86S\). Thus the remaining collar boxes include any pure-side fraction of the two source intervals that straddle this boundary. The full global rolling-ball test and the later physically changed families are separate questions.

The preceding [common Bernstein-control test](../notes/2026-12-05-47501894420-common-bernstein-weights-certify-463118-more-curvature-cells-on-the-explicit-spindle-family.md) reduced its 537,968 input boxes to 74,850. [A higher-precision reconstruction](../notes/2026-12-05-47502508729-the-last-74850-pure-fourier-curvature-cells-all-lie-in-one-source-radial-interval.md) recovered these same boxes in the single original radial interval \([0.5405159909420056,0.674568639995382]\). Increasing coefficient precision produced no additional certificates. The final pass uses a bound on **the actual surface normal of each whole box** to suppress tangential acceleration.

Within one box let \(P=X_s,\ U=X_u,\ N=(P\times U)/|P\times U|\). Enclose \(P,U\) over all 48 common controls and use interval cross products to enclose \(W=P\times U\), with a positive lower length. Choose one fixed dyadic vector \(n\), with \(0<|n|\le1\) and \(n\cdot W>0\) throughout. Two valid upper bounds for \(|N-n|\) are
\[
 \sqrt{2-2\,n\cdot W/|W|},\qquad
 1-|n|+\sqrt2\,\frac{|n\times W|}{|n|\,|W|}.
\]
The second follows from \(2\sin(\theta/2)\le\sqrt2\sin\theta\) when \(\theta\le\pi/2\). Choose the smaller directed upper bound \(e\). Across the full run \(e<0.012923\).

Fix a nonsingular dyadic tangent change and connection coefficients \(\Gamma_{ij}\) on the whole box as in the common-control test. Put \(H_{ij}=X_{ij}-\Gamma_{ij}\cdot DX\), \(a_{ij}=n\cdot H_{ij}\). For one control tuple a bound \(m\) for \(\max(|H_{11}|,|H_{22}|)+|H_{12}|\) bounds \(|H(v,v)|\) for every unit \(v\). At each control strictly certify both real matrices \(B L\pm a-e m I\) positive, using the same affine lower first form \(L\) from the preceding note. For the actual common convex combination, the corresponding convex combination of the \(m\)'s bounds the true vector acceleration. Its normal component differs from \(n\cdot H(v,v)\) by at most \(e\,|H(v,v)|\). Finally \(L(v,v)\le |DXv|^2\), and subtracting the connection leaves the normal acceleration unchanged. This proves the signed curvature inequalities for the actual whole box, with regular immersion.

All 74,850 inputs passed, leaving zero pure-core addresses. The smallest of the checked directed diagonal and determinant margins was greater than 0.0936164. The largest numerical midpoint curvature on the same collection was 1.281496. The continuous certificate uses the matrix inequalities on complete boxes. The two mixed collars formerly counted as 36,864 atlas boxes are outside this pure-core conclusion.

Official job 145621955049, trigger 2ec08959bdf8cc6c28e92d75deeaf43292d781c2, source scripts/r939_enclose_the_normal_cone_of_the_one_remaining_spindle_radial_interval_before_bounding_its_normal_accelerations.py at blob 33973746693c9ac2396a1444deab3a29ca41407b, config SHA-256 27bfb841b5132bd5f5742432fc12b5876cd0d46f762be75720357545c4b7a79b. Wall 24.459333563 seconds including import. Artifact 15925632576, 1,394 bytes, SHA-256 6d079dd1381f96d7fc2c2c3ac2571a6cc018392b4e651e3aaebe2d61459c259f. Summary SHA-256 bcbbdd5cf9ec1995c6abbda0c105142e4959d463c0051fe626fdd49564044a85.

## The two source cells crossing the actual polar gate

Runs 47506224309 and 47506590716 finished the two portions omitted from the original statement. Consequently **the absolute values of both true principal curvatures are strictly below 1.3875 at every time and angle in the entire closed pure Fourier region, including its boundary at the stored outer angle .86**. The final two clipped intervals refer to the original 474956 physical surface, including its compact Cartesian correction.

Write \(b=s_{\rm pole}-S\theta_{\rm outer}\). For either original radial interval crossing \(-b\) or \(b\), intersect it with \([-b,b]\) before applying the earlier curvature criterion. In a unit source interval let the resulting endpoints be \(l,h\). The \(j\)-th restricted control of a degree \(d\) Bernstein polynomial is its blossom at \(d-j\) copies of \(l\) and \(j\) copies of \(h\). All weights are nonnegative rationals with sum one. The implementation encloses the restricted coefficients using numerator scale \(2^{27}\), the inherited per-mode error, one final integer division, and at most \((d+1)\max|q|/2^{27}\) for replacing the weights by floors. The two radial endpoints, with their exact rationals, are recorded in the first summary.

The three physical position derivatives share one time and radial Bernstein grid after degree elevation. The two endpoint weights of each circular cell are shared by all five curvature jets. The angular interpolation remainder is the same directed second-order bound used for the original full cells. Each intersecting compact correction contributes an interval for its actual derivative on the cell, added to every virtual control. The normal-cone and signed positive-definite tests therefore apply to the full original surface on the clipped material interval. The approximate midpoint eigenvalues, including the coarse value 1.45275, were used only to select tangent directions and do not enter the upper certificate.

| Adaptive level | New checks | Certified | Pending |
| --- | ---: | ---: | ---: |
| 0 | 1,536 | 33 | 1,503 |
| 1 | 12,024 | 10,996 | 1,028 |
| 2 | 8,224 | 6,527 | 1,697 |
| 3 | 13,576 | 11,873 | 1,703 |
| 4 | 13,624 | 13,507 | 117 |
| 5 | 936 | 936 | 0 |

Every pending cell was split into eight closed children. The second run restored exactly the last 117 cells and completed their 936 children in 1.351097408 seconds. The earlier 19.044285868 seconds cover the two new clipped intervals through level four. The open transition belts on the other side of each polar front remain separate. [The two certified strips adjacent to the hard rims](R939-two-directed-all-time-collar-strips-extend-the-curvature-certificate-beyond-the-true-spindle-rims.md)

| Run / job | Source blob | Config SHA-256 | Archive and SHA-256 |
| --- | --- | --- | --- |
| 47506224309 / 145631003000 | 598e3b90106f0e8597a71337baf9d0eb6c2ef309 | ac2a0a078a67c15d084f3b37efe804edd54a60d371b1bbec77b43b590b8a61d4 | 15926543349 / c408d870b845af83ca0aa8d2dbfeebf4dfa8b37acab66d0ea735ae2d8a81f608 |
| 47506590716 / 145632148420 | 2bfa456e9ce7816b6b770c27de03bf541a45dc00 | e94834cb0d6bf364513ab39cb29cbcea58271f26de712401d31b3902c5f2d55a | 15927450261 / 7b34a6770469b5648211470cb06f9733cba0a7caa4712c7420bf1d7f1cbfcd87 |

The two summary digests are 4cc90fa31257af73d1aabd6759e802f83dad11f013bb2b598d8ae2a126bff1b9 and a3487ad2120b4ace21fe18570ee6a00f9972ba5da880c08d7cef69eb3b0e328a.
