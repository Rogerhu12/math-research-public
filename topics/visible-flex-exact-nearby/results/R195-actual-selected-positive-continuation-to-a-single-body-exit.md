# Original selected positive continuation to a single body exit

2026-11-30, Astra-exact-e4c2051d-20261130. Fix the original selected positive metric, the entire nonmean even root and the independent mean and odd root outputs. There is a continuous genuine branch from \(T_0=Q_b\) on which
\[
 (T_r-F(T),r_B(T),r_C(T))=(1-t)(g_b,r_{B,b},r_{C,b}).
\]
The Robin and independent mean equations use the true physical terminal angle and the actual selected far height at the current physical cut. This branch reaches \(t=1\) or reaches the single equality
\[
 \sup_r\big[893\|T-Q_b\|_{A^0}+80\|(T-Q_b)_\phi\|_{A^0}
                   +4500|\Pi(T-Q_b)_2|\big]=8\,10^{-4}
\]
at \(0<t<1\). No cut equality is left. The terminal \(Z\) remains \(<5.70\,10^{-10}\). Only the unbridged \(s=0\) residual is asserted. Whether the remaining body exit occurs, and the global negative matching, are open.

## A convex norm for the physical cut and its unconditional body bound

Use unnormalized physical complex Fourier coefficients with their two signed copies and the normalized circle \(L^2\). Let \(h=2^{-23},\,s=2h\) and define
\[
 \|\gamma\|_*=\sum_{k\in4\mathbb Z}\min(e^{s|k|},128)|\gamma_k|.
 \tag{1}
\]
This is a norm on the original physical nonmean even circle. For every \(\gamma\in H^1\),
\[
 \|\gamma\|_*\le\|\gamma\|_{A^0}+.024\|\gamma_\theta\|_2 .
 \tag{2}
\]
Indeed take \(K=4/s=2^{24}\). For \(0<|k|\le K\) the quotient of the excess weight by \(|k|\) is at most \(s(e^4-1)/4<13.5s\) by convexity. There are \(K/2\) signed fourfold modes there. Above \(K\) the sum of the squared quotients is \(\le127^2/(2K)\) by the integral test. Thus their combined \(\ell^2\) norm is \(<.024\). This does not assume a finite Fourier cut on the unknown field.

Let \((\hat u,\hat v)=Q_0(c)\) be the original repaired centre at \(c=.9\), and \(d=T_2(c)-\hat v,\ x=\|d\|_{A^0},\,y=\|d_\phi\|_{A^0},\,z=|\Pi d|\). The body inequality and \(Q_b=Q_0+\delta_*Z_{\rm dir}\) give
\[
  893x+80y+4500z<.000811,\qquad y\ge4(x-z).
 \tag{3}
\]
Here the original SPN bounds \(19,83\) on the full direction and its first derivative are multiplied by \(|\delta_*|<9.369\,10^{-11}\); its mean also costs at most \(19|\delta_*|\). We retain that entire cost.

Use \(\hat m=\Pi\hat v,m=\Pi v,\hat j=\hat v/\hat m,j=v/m\). From [FHC.1](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md), at the repaired centre \(|\hat m|>3.207,\ \|\hat j-1\|_{A^0}<.013335,\ \|\hat j_\phi\|_{A^0}<.054057\). Equations (3) and \(j-1=(\hat m/m)(\hat j-1)+d_\perp/m\) give \(|m|>3.2,\ \|j-1\|_{A^0}<.013336,\ \|j_\phi\|_{A^0}<.054062\). The geometric series for \(D=1/(\hat v v)=\hat m^{-2}[\hat j(\hat j+d/\hat m)]^{-1}\) gives
\[
 \|D\|_{A^0}<.101,\qquad \|D_\phi\|_{A^0}<.012 .
\]
Indeed both inverse factors cost at most \(1/(1-.013336)\) and the two logarithmic angular derivatives cost together at most \((2\cdot.054057+y/3.207)/(1-.013336)\). The stated small bound (3) applies also to \(y\).

Write \(\vartheta=\theta_T^{-1}\) for the actual inverse angular coordinate. Since \(\|\vartheta'-1\|_\infty<.01352\), for every real periodic scalar \(H\) with finite first Wiener derivative,
\[
 \|H\circ\vartheta\|_{A^0}\le\|H\|_{A^0}+.00614\|H_\phi\|_{A^0}.
 \tag{4}
\]
On each single input exponential remove the shift by \(e^{ik\theta}\). The remaining unit-modulus factor has mean at most 1 and its nonmean Wiener sum is at most \((\pi/\sqrt{48})|k|\|\vartheta'-1\|_\infty\) by normalized fourfold Cauchy--Schwarz. Also \(\|\partial_\theta(H\circ\vartheta)\|_2\le1.007\|\partial_\phi H\|_2\) by its actual Jacobian.

With \(\tau=\hat\theta-\theta_T\), its zero-mean primitive convention gives \(\|\tau_\phi\|_{A^0}\le(x-z+.013335z)/3.2\). Consequently \(\lambda=\tau\circ\vartheta\) satisfies \(\|\lambda\|_{A^0}<.0801x,\ \|\lambda_\theta\|_2<.315x\), allowing non-strict inequalities if \(x=0\). The true physical difference before removing its mean is exactly
\[
 (-dD)\circ\vartheta+\widehat C(\theta+\lambda)-\widehat C(\theta).
\]
The repaired-centre physical \(\|\widehat C_\theta\|_{A_{1/64}}<.020270\) by [C.6 and the complete measured centre](R133-supplement-continuous-centre-physical-cap-and-residual-conjugation.md). Since \(\|\lambda\|_{A^0}<1/64\), the second difference costs \(.020270\|\lambda\|_{A^0}\) in \(A^0\), by expanding each known exponential. Its real derivative costs at most \(.020270\|\lambda_\theta\|_2+(64/e)(.020270)\|\lambda\|_\infty\). For the first term apply (4) to \(dD\), whose derivative costs \(.101 y+.012x\). Thus
\[
 \|\gamma\|_{A^0}\le.103x+.00063y,\qquad
 \|\gamma_\theta\|_2\le.058x+.103y .
\]
Only the final physical nonmean is removed. It follows from (2) that \(\|\gamma\|_*\le.104392x+.003102y\). In (3), regard \(x-z,\ z,\ y-4(x-z)\) as three nonnegative expenditures. Their rates give
\[
 \|\gamma(T(c))\|_*<
 .000811\max\{(.104392+4\cdot.003102)/1213,\ .104392/5393,\ .003102/80\}
 <7.82\,10^{-8}. \tag{5}
\]
In particular this estimate uses only the original body gate, even at contact.

## A genuine open two-input cap in the same physical parameters

In the original [two-input cap M](R133-supplement-two-input-zero-width-cap-Phi-and-complete-inner-ports.md) set the whole curvature input radius to \(R_\gamma=8.5\,10^{-8}\) and the bulk ball to \(\rho=3.5\,10^{-6}\). Keep its terminal bound \(\zeta=9.9\,10^{-10}\), true open \(r_Z=10^{-9}\), normalized height radius \(r_B=2^{-60}\) and output \(r_f=10^{-8}\). All other data and maps coincide with the original. We verify the new closed ball on the whole complex periodic product, since both the kernel and the actual selected construction use auxiliary complex tests.

Read the unclosed reference columns in [E.3--E.23](R133-supplement-weighted-Q-endpoint-invariance-and-small-analytic-cap-ball.md) and [I.5--I.9](R133-supplement-actual-cap-inner-Poisson-perturbation-and-complete97-interface.md). Use the original fixed-source estimate \(3.23\,10^{-7}\), conservatively retaining even its former inner allowance. The inner column is \(<3\), the Gauss column \(<16\) and the measured *joint* coefficients have maximum \(<.051432066\) on the known \(1/64\) strip. The right Robin lift \(<10\) and C-mean lift \(1\) multiply their true long differences \(<.006\zeta,\ .00075\zeta\). The unit C-mean lift also follows from its homogeneous scalar ODE in the original rotational Green. The true additional periodic B-mean lift is \(<2^{-80}\) from M.5/F.4--7. Thus the complete bulk image costs
\[
 3.23\,10^{-7}+3R_\gamma+16(.051432066)\rho+
 208\rho^2+.062\zeta+2^{-80}<3.461\,10^{-6}<\rho.
 \tag{6}
\]
At the genuine nonmean terminal the known ordinary/affine sources cost \(<3\,10^{-14}\), the inner contribution \(<4\,10^{-9}R_\gamma\), and the true exterior secant costs \(<\zeta/200\). Use the measured \(q_w<3.562\,10^{-6}\) with the full E.9 kernel \(K_e<5\), *before* replacing that gain by the older \(10^{-4}\). The complete linear Gauss term is at most \(2K_eq_w\rho\); the quadratic term is \(13K_e\rho^2\). Thus the whole image is
\[
 3\,10^{-14}+4\,10^{-9}R_\gamma+
 10(3.562\,10^{-6})\rho+65\rho^2+\zeta/200
 <9.260\,10^{-10}<\zeta . \tag{7}
\]
Both (6) and (7) are value estimates on the actual closed set. E.15 holds through \(\|x\|<10^{-3}\), so E.20's Lipschitz factor is \(<.879+416\rho+2^{-49}<.881\). The whole ball is inside the original long domain since \(\zeta+\|Z_0\|<10^{-9}\); no extension of that right-hand map has been used.

M.5--M.12 now give exactly the same normalized outputs and the genuine holonomy mean, up to the explicit replacement of \(\rho\) in the bulk normalization. For example \(6\rho<.0000211\) still gives all denominators and the \(21,42,7,3,44\) coefficients by the same geometric series (for the Gauss output, \(2|\hat u|+2+13\rho<3\)). The image \(\||D|^2 f_*\|_{A^0}<r_f\) uses only the unchanged true \(Z,f_B\) ranges. M's complete known-only translations remain valid for \(|{\rm Im}\,z|<2h\), with the input bookkeeping below. The bounds on \(Q_B,Q_C,q_w\) here are the originally weighted known-only bounds: the measured \(q_w\) was paid on width \(2^{-13}\), which exceeds \(2h\). Every Fourier degree and the independent B and C means are included.

## Local parameter coordinates for the same selected tail

Define the closed, convex set in real nonmean even \(L^2_\theta\)
\[
 {\cal D}_*=\{\ \|\gamma\|_*\le8\,10^{-8},\
             \|\gamma/10^{-9}\|_{H^{8193}}\le2^{1048576}\ \}. \tag{8}
\]
Closedness follows by finite Fourier partial sums. Fix any \(\gamma^0\in{\cal D}_*\). Let \(a\) be its finite Fourier projection to \(e^{s|k|}\le128\). Put
\[
 R_a^{\rm loc}=R_\gamma-\|a\|_{A_s}\ge5\,10^{-9},\quad
 G=(\gamma-a)/R_a^{\rm loc},\quad U=|D|^2f_B/r_B .
\]
The defining split gives the exact equality
\(\|a\|_{A_s}+128\|\gamma^0-a\|_{A^0}=\|\gamma^0\|_*\).
Thus \(\|G^0\|_{A^0}<1/128\) with strict margin even at the boundary of (8), and \(\|G^0\|_{H^{8193}}\le2^{1048576}/5\). For nearby points of any straight segment in (8) these two original far admissions continue to hold in this single chart. In particular the high norm here is of the entire actual remaining parameter. Its finitely many removed coefficients are present as the fixed known trigonometric polynomial \(a\). No finite-mode approximation to the physical input is made.

Consider the actual map at input \(a+R_a^{\rm loc}G\). When obtaining mixed kernels only, translate the *known* polynomial \(a\) together with the other known data, leaving \(G,U\) in their zero-width spaces. For \(|{\rm Im}\,z|<2h\), \(\|a(\cdot+z)\|_{A^0}\le\|a\|_{A_s}\); hence \(\|a(\cdot+z)+R_a^{\rm loc}G\|_{A^0}<R_\gamma\) on the full unit ball of \(G\). The fixed reflected real equations at \(z=0\) use exactly the original physical angle; auxiliary translated coefficient calculations use the general periodic cap including both means. Real translation covariance for this complete map gives the same M.13 derivative and signed lag \(m-\sum n_i\) for \(G,U\). The uniform bounded holomorphic outputs of (6)--(7) therefore give M.16 with \(h=2^{-23}\). This step includes the actual physical dependence on all coefficients of \(a\). It evaluates a finite known polynomial at a complex angle and never requires complex angles for the remaining unknowns.

We spell out why the actual S/T selected family and its height bounds can now be used in these coordinates. This is a re-instantiation of their proofs, since their original *statement* was restricted to the smaller curvature domain. In [T.C.1--3](R119-supplement-continuous-exact-tail-selection-and-true-second-phase-response.md), every occurrence of \(\gamma\) in the full [incoming contraction and 94 ordered updates RG.3--26](R119-supplement-rough-inner-curvature-data-and-true-smoothed-B-seed.md) goes through the actual map \(\Phi_\gamma(f)\), its \(\dot A^2\)-output \(r_f\) and the half-\(f\)-ball Cauchy bound \(2r_f/r_B\). All three hold on the whole local product, including the auxiliary \(\|G\|<1/64\). T's parameter Cauchy circle has raw radius \(R_a^{\rm loc}/256\). The long interval, its zero cap-end width, separated-end gain, both true reflections, mean, height and actual metric quantities are identical. Thus RG/T's actual values, parameter estimates in the normalized \(G\), and the uniquely determined second seed and radial first compensation are supplied. The far incoming width \(7L/16\) and the other long test widths come from its two-ended equation and are independent of the known cap lag \(h\).

The subsequent fixed-reference body and high graph estimates consume the complete lag kernels, also in the true adjoint, in [O.11--O.26](R133-supplement-actual-two-input-cap-long-tame-forms-and-physical-Poisson.md) and [S.11--27](R119-supplement-nonlinear-far-boundary-straightening-and-complete-graph-Nash.md). The zero-width operator hypotheses in O.3--O.10 follow from the same bounded \(\Phi\); e.g. the raw curvature Cauchy cost \(4r_f/R_a^{\rm loc}\le8\) is below the original 40. Its pure \(f\) long self term has the same quadratic zero, and *every* other far-slope term at \(f=0\) costs the original \(e^{-7L/4}\), including the nonzero fixed input \(a\), because O.6/GA.3 are uniform for all \(\|\Phi\|_{\dot A^2}<r_f\). The other short-side inputs and their true metric/reference-height terms are retained. The same covariance gives O.12 on the new width, including both input and output signs. The only angular lag cost affected in each complete Young/Schur bound is \(h^{-p-1}\); the increase is \(8(p+1)\) bits. Explicitly:

* In M.18--M.22 the previous \(64(\lceil q\rceil+8)+8192\) single bound can be increased by \(8(\lceil q\rceil+5)\); it is still below the advertised \(112(q+32)+18432\). The normalized output graph uses the new \(\rho\), and the only raw curvature inverse scale is \(1/R_a^{\rm loc}<10^9\).
* In O.14--O.15 with \(p\le q+32\) use \(56(q+32)+8200\) per kernel, including its genuine adjoint. Six of these plus \(4(q+8)+256\) are below \(384(q+32)+262144\) throughout the original window. Thus the original *actual* O.18--O.23b estimates and network transfer hold. In O.13,O.21 the remaining high \(g_q\) is measured in \(G\); the known polynomial's high lag is fully paid by the smaller \(h\). The fixed comparison outer row is the same actual reference as in O.23a.
* In S.14 \(p\le r+4\le8197\). Replace its per-kernel \(64(r+32)+8192\) by \(72(r+32)+8200\); six copies together with the former fixed terms still lie below \(512(r+32)+262144\). More explicitly the original finite remainder after six kernels may be bounded as in O by \(4(r+8)+256\) for weights and finite sums, with the two finite differences and their four degree factors already included in S's \(64(r+32)+8192\) per kernel. Even adding another \(16(r+32)+8192\) leaves the stated strict S.14 bound. For the enlarged normalized high input, the explicit S.15 exponent is now \(4473344+1048577+120+8192+32=5530265<6291456\), so its graph lift, same reference approximate inverse and actual ordered Nash estimates persist. All full three radial source jets, four state jets, true right boundary form and two design parameter responses remain in that construction.

The original strong graph uses these one-high and true adjoint-window estimates, not a weak cap inverse as a substitute for O.18. If a four-commutator weak readout of M.24 is used, one can retain its old \(2^{144}(1+J_4)^4\) in raw units as well: for that finite derivative take the *total* angular jets of \(\gamma/R_a^{\rm loc}\) in \(J_4\), including \(a\), together with those of \(U\). Translate the old known centre and use the fourth Taylor polynomial in the actual physical input, without separately translating \(a\). Here the base variable is \(G\), while the Taylor increment uses the total input; moreover the total high norm \(\|\gamma/R_a^{\rm loc}\|_{H^{8193}}\le2^{1048576}/5\) follows directly from (8). At \(|z|<2^{-15}/(1+J_4)\) the input change is smaller than \(2\cdot2^{-15} R_a^{\rm loc}\), inside the local product margin for \(\|G\|\le1/16\). Real covariance identifies the first four jets with those of the true total translate. The original Cauchy/Schur bounds then apply. The original physical scales continue to fit, in particular \(64\rho/r_B<2^{48}\).

Finally the height feedback requires an actual Hilbert parameter direction. In [HL.5--HL.8](R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md), \(\|K_h\|_1<2^{25}\) now gives the genuine raw normalized-\(G\) cap-height gain \(<2^{29} r_f\), including its independent mean outputs in the preceding kernel. For the designated \(f_*\) component, \(2^{29}r_f<6\). In each subsequent use compare with the *actual* downstream thresholds: HL.16 uses \(3e^{-E'}2^{21}r_f\) with \((3/2)e^{-E'}<2R_a\) and target \(2^{23}R_a\); replacing \(2^{21}r_f\) by 6 stays inside it. The HL.19--HL.23 affine input \(2\cdot44\,2^{21}r_f/16\) is still \(<2^{24}\) after the same replacement. HL's far analytic-probe amplitude \(44\,2^{21}r_f\) remains \(<2^{27}<2^{32}\). These are the uses of the raw cap-height column in the original full seed and far mixed-slope source. Thus its proved estimates for the real second seed, first-principal metric feedback and the complete source \(<2^{-48000000}\|\Delta\gamma/R_a^{\rm loc}\|_2\) have their original constants. The Wiener [GA mixed far estimate](R144-supplement-separated-end-A0-parameter-forcing-with-complete-mixed-height.md) uses the full local \(G\)-product Cauchy circle, \(\Phi\)'s same \(r_f\), and the genuine width-one *far probes* with cap-end width zero, so its positive-excess kernel and all genuine source terms also persist. GF's three distinct dependencies are exactly \(q_\gamma(f)\), \(\Gamma_2^*(a_{94}(\gamma))-\bar\Gamma_2\) and the ordinary metric scalar, as in [GF.2](R144-supplement-complete-parameter-forcing-for-the-selected-exact-tail-family.md). No derivative of a bare value bound is used as the Hilbert cap derivative.

[SRG](R119-supplement-higher-regularity-of-selected-tail-and-local-uniqueness.md), SLIP and [SHL.4--SHL.11](R119-supplement-L2-response-of-the-actual-selected-tail-and-physical-readouts.md) now give the same \(E_{2960}^+\) small background and the genuine relative \(H^{23}\) selected-height difference bound \(2^{-31223222}\|\Delta\gamma/R_a^{\rm loc}\|_2\) on each local chart. The latter is at most \(10^9\,2^{-31223222}\|\Delta\gamma\|_2\). These estimates follow by their actual source, common-reference inverse and finite-difference bounds above. Changing the centre is purely an input-coordinate operation. At a common physical \(\gamma\) the cap integral equations have their unique solution in the single ball (6)--(7); on its overlap with M's original ball this solution equals the old one. The incoming fixed point, each of the 94 individual label updates, the exact resulting \(\Gamma_2^*\), radial first compensation, fixed cutoff sequence, complete proxy inverse, first-principal normalization and hence every Nash iterate in T.C.1--2 are **identical** in the two charts, including the original chart wherever applicable. Therefore their selected heights coincide, independently of any assertion of uniqueness of arbitrary far solutions. Every segment in the convex (8) is compact in its own parameter and locally contained in strict charts, as above; partition and add the local \(L^2\) difference bounds along that segment. This yields the same FHC scalar \(\omega=10^9\,2^{-31223222}\) uniformly on (8). The selected \(H^{2963}\) height bound and hence the true \(b=|D|^2f_B\) and its derivative have the identical FHC bounds there.

## Returning to the actual positive continuation

Use the nonexpansive Hilbert projection onto (8) only for the temporary finite shooting extension in [PC](R150-nonlinear-actual-selected-positive-residual-continuation-and-true-cut-admission.md). The strong far background, the genuine Hilbert return bound just proved, and the original fixed trace/high cut admissions yield the same finite existence/compactness estimates as [R159](R159-charged-positive-continuation-through-both-pinned-bridges.md) and [R185](R185-actual-selected-positive-continuation-without-a-terminal-exit.md). More explicitly the signed coercive factor is still \(.768H_b\); on the actual cap \(Z\le9\,10^{-10}\) use R185's unprojected-then-projected Robin/mean comparison and the same sixth-order boundary sign. The same selected return absorption uses .11 on the raw cut and \(\omega\). R159's full analytic collar bound provides the original high physical cut margin at **every** finite solution satisfying the body gate. Independently (3)--(5) give the strict low hybrid bound, also on those same finite solutions. Both statements use only the actual cut of their moving state; the temporary projection is therefore the identity on every finished solution. The root odd and independent mean remain the \(N+1\) free original shooting values and all prescribed nonmean even root values are kept. Uniform compactness, genuine limiting data and uniqueness on overlaps give the same branch on the intersection with R185.

For a genuine limiting solution the complete physical two-ended cap equation used in R185 has the identical body perturbation bound \(d_0,d_1,d_m\), derivative and finite-quadratic source, actual affine Robin and holonomy mean, and original measured \(D\Psi_T[(1-t)g_b]\). Its sole changed numerical term is \(3.702\,10^{-9}\|\gamma\|_{A^0}\), now \(<3.702\,10^{-9}\cdot8\,10^{-8}\) by (5). The increase is \(<3\,10^{-16}\); hence its terminal \(Z\) is \(<5.70\,10^{-10}<9\,10^{-10}\). This again excludes a true terminal contact after compactness. The high and low contacts at the physical cut are both already excluded strictly by the body estimates. The continuation alternative leaves only the actual body equality or the desired unit residual parameter. The construction gives no extra fixed-metric surface or closed negative matching from this positive-sector conclusion.

The 25 newly used scalar combinations above were independently checked in exact integer/rational arithmetic, including a rational Taylor upper for \(e^4\), the hybrid square sum, the full original-centre shift, all physical composition coefficients, all three allocations in (5), (6)--(7), the raw normalization and enlarged height/source exponents. This is arithmetic on the displayed bounds; no earlier scientific target was rerun.
