# Two smaller finite physical systems from the joint material and optical estimates

At the explicit R607 rotation lock the complete physical matching equation admits either of the two reductions below. Each uses the full raw wave with the same two complete caps, both temporal branches, the constant angular mode, all original controls, the two gauges and the phase equation. The two reductions give different tradeoffs between the dimension of the finite system and the weak inverse norm on its exterior.

| Retained slow traces | Finite dimension with three controls | Removed from the original 91313 traces | Positive and negative signs | Raw exterior inverse | Four-derivative exterior inverse in the R619 graph norm |
|---:|---:|---:|---:|---:|---:|
| 76393 | 76396 | 14920 | 7466 and 7454 | \(<1/.070<14.286\) | \(<51.091535\) |
| 76371 | 76374 | 14942 | 7477 and 7465 | \(<50\) | \(<51.091535\) |

The common 11377-trace block of the [preceding complete physical reduction](2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.md) lies in each removed block. The two alternatives eliminate respectively 3543 and 3565 further traces. The following bounds apply to the principal blocks of the original finite Schur operator, after eliminating the original exterior, and to the joint raw exterior before its elimination. An inverse on the remaining finite coordinates and quantitative continuation of the nonlinear problem are still open.

## Complete physical rectangles

Write \(B_e=D^{1/2}E_eD^{1/2}\) for the signed cap remainder in the optical label \(Z\) at end \(e\). For either input orientation of a rectangle \([J,K]\times[l,h]\), a finite or infinite upper endpoint specifies an **external** projection. All the intermediate frequencies in the true positive- or negative-side solutions remain unrestricted. A cheap bound on a subrectangle may be obtained from a covering rectangle. Bounds on distinct cap terms must be added after pricing each term.

For cutoffs \(H=\max(J,l)\) and \(L=\min(J,l)\), use the [R616 two-cut estimate](../results/R616-complete-physical-caps-at-the-explicit-rotation-lock.md) for each of the five actual pieces. The 46 square entries restored in [the complete material-band comparison](2026-12-09-e68bc6c3-R634-the-three-material-wave-cap-reactions.md) use the improved conformal and angular columns on the same physical caps. Denote their positive-form, Airy moment, angular remainder, scalar radial and principal bounds by \(P,Q,A,T,C\). For every cutoff \(c\) use a tabulated cutoff \(c_-\le c\); for \(g=\sqrt{HL}\) check \(g_-^2\le HL\) by integer multiplication. One admissible rectangle price is
\[
 \sqrt{P(H_-)P(L_-)}+Q(g_-)+A(L_-)
 +\sqrt{T(H_-)T(L_-)}+C(g_-).
 \tag{1}
\]
The energy factors enter the first term through the actual full positive energy space. The scalar factors of the fourth term share a Sturm frequency and the estimate follows from the polar decomposition of the scalar spectral multiplier. The Airy and principal estimates use the two outside powers at their geometric mean. The angular square at \(L_-\) compresses to the required rectangle. Intersect (1) with the entire R616 square at \(L_-\). When there is no such square, use the [separated full-cap bound](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md) on disjoint bands. It also applies to either separation elsewhere, with the R619 optical-label rate .00075, including the zero frequency.

On the northern arm, for \(J\ge H_0,\ 1\le l\le h\le L_0\), replace only the fourth summand by its minimum with the following true scalar-impedance price. The ranges and the other cap pieces in the single and double terms retain their own estimates.

| \(H_0\) | \(L_0\) | Common-Sturm bound on the radial summand |
|---:|---:|---:|
| 60000 | 36000 | .161765 |
| 64000 | 36000 | .026907 |
| 64000 | 40000 | .221695 |
| 65536 | 45000 | 1.218333 |

The [common-Sturm source](2026-12-09-e68bc6c3-R634-common-sturm-finite-band.mjs) uses the signed radial impedance with the same intermediate Sturm spectrum on both legs. It includes the Sturm zero channel and all higher intermediate indices. Its stated incident optical band has lower endpoint 1. The optical mean in the present calculation uses (1) on applicable squares or the complete separated graph with its own \(r_0,c_0\) normalization.

Let \(u_j,v_j,w_j\) be the three directional end estimates for the bare first leg and retarded history in the preceding raw proof. Its alternatives are complete upper bounds on the same respective quantities, so each component can be minimized on its own. The reader adds \(k=750,1500,\ldots,16500\) where \(35000\le j\le120000\), as well as the bound for a lower threshold \(\lfloor j/1024\rfloor1024\). These choices alter the sum used for a bound and leave the evolution unchanged. Write \(R(i,j)\) for the resulting bound on the repeated bare wave.

For finite low-latitude endpoints use the states and material Wronskian at the common physical latitude certified in the material-band comparison. Denote the strong and weak numbers of an input by \(x^1,x^0\), including its physical conormal and density factors. A full pairing has price
\[
 \frac{.3951}{\sqrt3}\min(x_N^1 x_S^0,x_N^0 x_S^1).
 \tag{2}
\]
The reference leg uses its full height, impulse and order-zero shift. The cap input uses its full impulse. The positive solutions include the actual polar extensions. In a single term one can intersect (2) shell by shell with the original optical bound
\[
 1.155{\bf1}_{\text{shell meets free band}}+
 \frac{.817\,t_b}{\max(1,b)}(6000+3R(b,c)),\qquad
 t_b=100\ (b<1024),\quad t_b=1\ (b\ge1024).
 \tag{3}
\]
The leading free part contributes at every actual band overlap. Both sides retain the low/mean conversion when needed. In a double term use (2) on the two cap states. The finite cap-state construction prices all orders beyond \(K+180000\) by its previously proved \(10^{-25}\) strong and weak tails.

The high exterior can have an infinite upper endpoint. With a cap input on \(j\ge J\), partition its output into closed integer intervals \([b,h]\), including a last \([b,\infty)\). For each shell, multiply the actual cap rectangle by the **weak** impulse price \(x_e^0(b)\). This price is independent of the upper angular edge. The primitive estimate depends on \(b\), its mean, and the analytic end multiplier. The factor \(3h+900\) occurs only in the strong price. Thus the last interval can use the same bound without a finite upper cutoff. For a single term pair this sum against the opposite finite strong reference, with the alternative (3) allowed on each shell before summing. For a double term pair it against the complete strong state of the opposite finite cap. If it is the free line which is high, (3) applies to all shells of the finite cap, including its final unbounded shell; the last cap price uses the separated high-output estimate. A bounded high reference allows the further alternative (2). The strong reference price on the restricted chunks evaluated by the reader uses finite endpoints below \(2^{28}\).

We take the minimum over directed shell partitions by adding the norms of the consecutive pieces. For a bounded interval of **external** angular coordinates a partition into disjoint chunks admits the further outer estimate \((\sum_k c_k^2)^{1/2}\). On the input side this is Cauchy–Schwarz over orthogonal input pieces, and on the output side it is orthogonality of the projected outputs. All these bounds also apply on an arbitrary subset of the indicated external band. In a chunk with \(j\ge2^{24}\) opposite an upper edge below 90000, the raw full off-cone bound is below \(10^{-8}\) in either direction. Indeed the decay exponent exceeds \(.000060\,2^{24}-.000795(90000)>935\), the prefactor at this edge including normalizers is below \(2^{380}\), and the product decreases thereafter. When the removed bare first variation has already been set aside for the joint form, restoring it here costs 2126, giving **2126.00000001** for this remainder chunk. This prevents a small off-cone bound for the full row from being spent a second time on its individual terms.

## Six ordinary groups and the exceptional group

The ordinary lower edges are \(64000,68500,75000,2^{19},2^{28},2^{34}\). Below \(2^{48}\) the reader applies the original R612 interval test to \(d(j)=j\operatorname{dist}(j\alpha+b/j,\mathbb Z+\tfrac12)\). The retained coordinates include every \(j\) at which the test can fail for any original admissible \(b\). The original exceptional subset \(E\) and its separation beyond \(2^{48}\) remain as in R634. In ascending group order the thresholds are
\[
 (7047,6299,850,425,100,45),\qquad
 (6888,6298,850,425,100,45).
 \tag{4}
\]
Orders \(0,\ldots,63999\) remain in both finite systems. For \(\Delta_j=2j\cos(\pi j\alpha)-2\pi b\sin(\pi j\alpha)\), an exterior group of lower edge \(L\) and threshold \(t\) has
\[
 |\Delta_j|\ge 2L\sin(\pi t/L)-10^{-8}.
 \tag{5}
\]
The reader uses \(x-x^3/6+x^5/120-x^7/5040\) at \(x=3.141592\,t/L\le\pi/2\), a lower bound by the alternating Taylor series. Its square-root reciprocal gives \(w_i\). Even the last ordinary group has lower bound \(>282\). Thus all the signed eliminated free rows have the sign of the exact corrected diagonal. Each sign is decided by directed evaluation of \(\lfloor j\alpha+1/2\rfloor\).

The following matrix bounds the ordered contributions \(p_{ij}\) to the remainder on the six ordinary groups. Displayed numbers are rounded **up**. Rows are northern and columns southern. Both signs of the two physical angular variables are included. With \(\epsilon=10^{-8}\),
\[
 (p_{ij})<
 \begin{pmatrix}
 13820.464&8699.420&7243.375&996.637&\epsilon&\epsilon\\
 5988.916&3556.643&2176.572&299.534&\epsilon&\epsilon\\
 3084.814&1578.145&1204.254&231.391&\epsilon&\epsilon\\
 404.451&207.029&210.972&62.204&297.745&\epsilon\\
 \epsilon&\epsilon&\epsilon&332.066&96.138&62.173\\
 \epsilon&\epsilon&\epsilon&\epsilon&62.201&59.399
 \end{pmatrix}.                                                    \tag{6}
\]
In the upper left \(4\times4\) square we pay the remainder of the bare wave and both single-cap terms and the double-cap term. On the **union** of these four groups the actual bare first operator after removal of the diagonal mean has norm \(<2126\) by R617. We pay this once on each diagonal of the quadratic comparison. The six previously priced far-group rectangles that touch groups 4 or 5 include the add-back of 34.2 for their mean-zero directed symbols; the other separated rectangles there use the original raw off-cone bound. Only group 5 can interact substantially with the exceptional group \(E\). Its two directed mixed arms have the same R634 reciprocal bound for the reached ordinary divisor,
\[
 d_* =4\left[(2^{48}-K_*)\left(\frac1{6\sqrt3K_*+846.5}
                   -\frac{65.708}{2^{48}}\right)-.708\right]-10^{-8},
 \qquad K_*=150000000 .
\]
The exceptional diagonal has lower bound \(.57145549-c_{EE}-\epsilon\), with the true \(c_{EE}<.362944\). These bounds use the unaltered exceptional separation on the complete R607 field.

Normalize each ordinary group by \(|\Delta|^{-1/2}\), dephase the rows exactly as in R634, and multiply each row by the sign of its diagonal. For the real part of the quadratic form the cross between \(i,j\) costs at most \((p_{ij}+p_{ji})\|z_i\|\|z_j\|\). This is valid for nonsymmetric transfers with independently bounded orientations. The six-by-six part of the symmetric lower comparison is
\[
 F_{ij}=\delta_{ij}-w_iw_j\left((p_{ij}+p_{ji})/2
                       +2126\,{\bf1}_{i=j<4}\right).
\]
The mixed entry against \(E\), with negative sign, costs \(w_i\epsilon\) for \(i<5\), and
\(w_5(c_{5E}+c_{E5})/2+34.2/\sqrt{d_*}+\epsilon\) for \(i=5\).
The exceptional diagonal and these six mixed entries finish the seven-by-seven comparison. Put \(D_w=\operatorname{diag}(w_0,\ldots,w_5,1)\). The directed lower pivots in order are

| Finite dimension | Compared matrix | Strict lower bounds on all seven pivots |
|---:|---|---|
|76396| \(F-.070D_w^2\) | .63256, .80406, .13099, .08640, .16284, .65600, .00892 |
|76396| \(F-.005I\) | .62756, .79866, .12369, .07556, .05986, .42132, .00174 |
|76374| \(F-.020D_w^2\) | .62442, .80224, .12246, .07733, .08272, .52671, .02711 |
|76374| \(F-.001I\) | .62342, .80116, .12098, .07501, .05811, .41436, .00235 |

The certificate uses the full directed values before display rounding. Positive real part on the Hilbert sum and the same estimate on its adjoint give invertibility of the closed raw exterior on its diagonal graph domain. Each first comparison gives the weak inverse in the first table. For a vector \(z\) on the newly removed finite coordinates put the old exterior residual equal to zero and solve its actual equation. The same normalized coercivity applies to the resulting joint vector. Dropping the old zero-residual rows yields
\[
 \Re\langle (\operatorname{sgn}\Delta)U S_{ZZ}z,z\rangle
 >r\sum_{j\in Z}|\Delta_j|\,|z_j|^2,\qquad
 r=.005\ \text{or}\ .001 .
\]
Here \(U\) is the R634 row dephasing and \(S\) is the original finite Schur operator. This proves the joint block inversion in the original matrix. The smaller system has the exact Schur matrix \(S_{YY}-S_{YZ}S_{ZZ}^{-1}S_{ZY}\) with right side \(f_Y-S_{YZ}S_{ZZ}^{-1}f_Z\). Recover \(z=S_{ZZ}^{-1}(f_Z-S_{ZY}y)\), then recover the original exterior by its true affine solution. Both mixed arms, the controls, the associated conormals, the two gauges and the phase row enter without truncation.

For either choice the finite complement is contained below \(2^{48}\). The [strong two-port comparison](2026-12-09-e68bc6c3-R619-four-derivatives-after-both-full-cap-eliminations.md) then gives
\[
 \max(51.091534,\|A_{\rm ext}^{-1}\|)
   +2^{-36}(51.091534)\|A_{\rm ext}^{-1}\| <51.091535 .
\]
The weight is precisely \(g=\sqrt{1+2^{-880}(1+2^{-120}D)^8}\). In the single shifted weight \((1+2^{-230}D)^4\) the cost is \(<817.465\). Using ordinary \(D^4\) costs the further factor \((1+2^{230}/64000)^4\). These are fixed-point estimates on the two exterior operators. The remaining finite matrix and a uniform strong nonlinear inverse require additional estimates.

## Reproduction

The [directed consumer](2026-12-09-e68bc6c3-R634-the-joint-material-and-optical-exterior.mjs) reads the two complete cap tables and the ordered material terms from run **48346825216**, job **148456103758**, artifact **16305342573**. The two input member SHA-256 values are `e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829` and `b1111559f7508677507875e3f8cbe66f09accfa8c1424fca07e2e161db981f77`. The input study and the new scalar Sturm bounds were jointly read back in run **48350336405**, job **148468799167**, artifact **16307431886**. The [finite exterior workflow](../../../.github/workflows/exact-nearby-e68-r634-joint-material-exterior.yml) verifies current rules, evaluates the directed estimates, and emits two signed lists, two retained lists, their joint rectangle matrix, and all pivots. In both retained lists the smallest and largest angular orders are 0 and 278828105029535. The member counts and signed partition are verified in the consumer.

The checker was committed at `24814b348c2a7e25aa267991f9e98c9b40b2b91a`. The post-conflict actual pull at 2026-12-09 16:47:51.597027 UTC reached `56b0f10348a6739708ee5e0af9025a705b546d57` in [job 148480406556](https://github.com/Rogerhu12/math-research-public/actions/runs/48227060959/job/148480406556). The root and topic rule blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`.


### Independent execution and exact lists

Run [48354891718, job 148485260356](https://github.com/Rogerhu12/math-research-public/actions/runs/48354891718/job/148485260356) completed both checks. Its actual pull at 2026-12-09 16:54:45.139043 UTC reached `8397e8776a8fa6aa3ad4ab7e8fc8745539b8f423`. The two rule blobs were the values above. The SHA-256 of the scientific source was `09946dd125c351f83cfcf6710626ae53d3c5b2f192a3d707f811c381933e7ad4`. [Artifact 16310136161](https://github.com/Rogerhu12/math-research-public/actions/runs/48354891718/artifacts/16310136161) has archive SHA-256 `a7c1ad3edd6f3e5538ea7dba1549eb706c907947222766f8efec6f47bf68ed3e`. Its joint rectangle matrix and both directed pivot tables have member SHA-256 `533a73d1035faa1897701fe23fbbf76c4251032c994de9b4e62305e10626541b`.

| Dimension | Actual retained-trace list SHA-256 | Actual removed signed list SHA-256 |
|---:|---|---|
|76396|`8267e098694a86d14cdc01dbc831ad1dd2a29cfea522c4a9ec7f0bdbca69dc0c`|`72ac08323c914591fc05ee267b9e8dad7574263bcbae5e6f86ed5426ba37ddc8`|
|76374|`f9da1a3d35383d019b8e0b9f964efcd4d12d02649dfa8936a05209098120532f`|`49756de6094f627944699eb680efc248c09c174914721833c103c1953388b9e5`|

In original group order the two signed complements have cardinalities \((3543,5356,0,5338,291,392)\) and \((3565,5356,0,5338,291,392)\). The job verified that each union with its corresponding retained list equals the same 91313 original trace coordinates, using the three controls separately in each reported finite dimension.
