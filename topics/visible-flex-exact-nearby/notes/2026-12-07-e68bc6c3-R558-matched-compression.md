# Inverting thirteen coupled material modes with both complete polar responses

On each of the two explicit R540 media let \(M\) be the bilinear material Wronskian evaluated on the corrected incoming height basis of R547, with the true raw Dirichlet-to-Neumann response from each complete positive cap. The angular mean and every intermediate frequency are retained during propagation. For
\[
 I=\{8,10,11,12,13,14,15,16,17,18,20,21,22\}
\]
the square compression \(M_{I,I}\) has Euclidean inverse norm \(<113.299\). Dropping \(22\) gives \(<69.443\). Here index \(j\) means physical angular frequency \(3j\). The two R540 media use the explicit \(+q_m\) trials. The nonlinear projected R556 field has a different coefficient operator. A Schur complement through the remaining incident modes still requires their cross couplings.

**Identifying the continuous trials.** The [input](2026-12-07-e68bc6c3-R558-matched-compression-input.json) gives the full radial coefficient digest, two sets of five physical norm bounds, the dual test norm, five integrals of the old-source norm and the endpoint-repair multiplier for each column. For the complementary trials run 47777777305 covers 18,113 radial panels and all angular frequencies, with degree 268 and 2,048 angular cells. The southern and northern endpoint runs 47796890306 and 47799464691 compare the first panel, last panel and full radial digest with those same trials. At the incoming root they compare with the compact R547 height and momentum numerator. At the other root they compare with the actual polynomial recording used in the [Gram and signed-Wronskian check](2026-12-07-e68bc6c3-R558-full-complement-endpoint-grams.md). The two R558 columns retain their original checks. No unmatched column enters this result.

Scale the linear endpoint repair of R547 by the indicated integer \(s\) to enclose all five discrepancies against the original template \((1.75\,10^{-14},1.56\,10^{-11},2.18\,10^{-8},2.14\,10^{-12},2.66\,10^{-9})\). The cost added to each geometric norm is \(10^{-7}s\), to the dual norm \(10^{-8}s\), to the reciprocal-square-root weighted body integral \(10^{-7}s\), and to the other body integrals \(10^{-9}s\). The repair is supported off both metric shells. At a root the true \(W\) changes by less than \(7.21\,10^{-11}\) relative to the original field and \(w\) is fixed. In converting each compact numerator to raw momentum via \(1/(w^2W^{3/2})\), \(\|P\|<33,\ w>.995,\ W>.63\) give a cost below \(10^{-6}\). Add this to every R547 incident conormal discrepancy. Both complete raw caps and propagation of all such discrepancies use R558.

**Interior calculation.** Write \(K\) and \(K_b\) for the actual and original material Hamiltonians and put \(b_L=L'-KL,\ b_R=R'-KR\). Let \(e_L,e_R\) be the true solutions minus their repaired trials, with zero data at their respective roots \(S,N\). At the common section \(m=5.45176731631273\), differentiation of the two mixed Wronskians gives
\[
\Omega(L+e_L,R+e_R)-\Omega(L,R)
=-\int_S^m\Omega(b_L,R)+\int_m^N\Omega(L,b_R)
 +\Omega(e_L,e_R)(m)+\int_S^m\Omega(e_L,b_R)-\int_m^N\Omega(b_L,e_R).
\]
The two first-order terms together with \(\Omega(L,R)(m)\) may be evaluated at either root. They give the trial Wronskian there, the signed action of \(K_b-K\), and either the whole old left source paired with \(R\), or the whole old right source paired with \(L\). The symplectic identity for \(K_b-K\) makes the coefficient action common to both expressions. Take the cheaper whole source per entry. Independent endpoint selection costs \(<10^{-7}\) in Frobenius norm on each block, by adding the squared complete endpoint Frobenius penalties.

Use \(E_\omega^2=\langle D h_\theta^2+a\pi^2/\kappa+\omega h^2/a\rangle\) and \(B^2(s,r)=\langle D s_\theta^2+a r^2+.65s^2\rangle\). In the previous identity the three remaining terms have combined absolute value at most
\[
 .3951 E_{1,L}E_{1,R}
 +4.74\left(E_{1,L}\int_S^m B(b_R)+E_{1,R}\int_m^N B(b_L)\right).
\]
The inward maxima \(E_{1,L},E_{1,R}\) control all partial intervals. At \(m\) use the two-dimensional skew form with \(\sqrt{\kappa_m}<.3951\). On the halves \(\kappa<.914,\ a>.63^{3/2}/7.54\) give the second factor. The actual inward multipliers from run 47772187701 are bounded by \(7.15553,2.09669\) for \(\omega=1\), and by \(6.05310,1.93250\) for \(\omega=4\). The old reciprocal integrals price \(B(1+1/\sqrt\kappa)\). For \(\omega=1,4\), add respectively \(4\int B,9\int B\) to enclose the new height weight. The R540 change in the old norm and weight costs a factor \(1.00201\). For the additional Hamiltonian source, the strongly tested height term is bounded by \(H_s+3.81 R_{\rm momentum}\) or \(H_s+7.8 R_{\rm momentum}\), using \(\sqrt{\omega/a-.65}\). The remaining momentum cost is \(H_{r,0}/\sqrt\kappa+\sqrt\kappa H_{r,\kappa}\). The calculator uses the signed coefficient action and source decomposition of [the R540 observer](2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs), evaluated on the verified narrower control sum \(0.0000005435\).

For blocks with southern incident set \(I_i\) and northern incident set \(I_j\), add the two static conormal errors multiplied by the corresponding arrived-height Gram norms. Price the two mixed errors by the [distributed conormal test](2026-12-07-e68bc6c3-R558-distributed-conormal-test.md), with the newly enclosed inward \(\omega=4\) norms. The term with both conormal errors costs \(85.826\|\Delta_S|_{I_i}\|\|\Delta_N|_{I_j}\|\). Here the incident error norm is bounded by the Euclidean norm of its individual physical \(L^2\) column bounds. These estimates retain angular modes outside the output compression.

**Verified matrix inversion.** Start with the integer R558 reference center on the selected modes. Its \(10,13\) principal four entries may vary independently over their four original complete R558 intervals. Price all other block discrepancies as above, obtaining a nonnegative block-norm matrix \(E\). At each of the sixteen vertices exact fraction-free elimination checks the adjugate and verifies a common nonzero determinant sign. Determinants and each adjugate entry are multiaffine in the four coordinates. Consequently the inverse at any interior point is a convex combination of the sixteen vertex inverses, with weights equal to the usual multilinear weights times their signed determinants divided by the interpolated determinant. Their block norms are bounded by the lesser of the Frobenius norm and the square root of the product of the absolute row and column norms. Let \(G\) collect the bounds. In the indicated partition the Q210 [checker](2026-12-07-e68bc6c3-R558-matched-compression.mjs) verifies \(GEw\le r w\) entrywise with a strictly positive rational \(w\). It explicitly sums the first 64 powers and majorizes the remaining geometric series to give the Euclidean inverse prices.

| Modes | Physical waves | \(r\) upper bound | Inverse norm upper bound |
| --- | ---: | ---: | ---: |
| \(I\setminus\{22\}\) | 24 | .624038 | 69.443 |
| \(I\) | 26 | .842784 | 113.299 |

The [receipt](2026-12-07-e68bc6c3-R558-matched-compression-receipt.json) records both partitions, their verified weights and the source runs.


## Fourteen modes including \(j=24\)

On both R540 media the additional \(j=24\) incident channel gives
\[
 \|(M_{I\cup\{24\},I\cup\{24\}})^{-1}\|_2<100.386.
\]
All constants here refer to the same genuine polar graphs at these two explicit media. The checker replaces the southern trial waves \(16,24\) and the northern trial wave \(11\) by radial quartics and adds \(24\) as a separate matrix group. Run 47801836381, job 146569588795, computes both complete physical height Gram matrices and the certified subgroup norms used in the comparison. These input subsets can be enclosed by the corresponding full interval of complementary indices. Both endpoints were evaluated against the original material recordings. The [numerical ledger](2026-12-07-e68bc6c3-R558-fourteen-mode-physical-compression.json) includes all 153 independent Gram coefficients at each root, their common error radii, the subgroup norm bounds, the three complete quartic body digests and all wave norm increments.

The northern \(j=11\) quartic used one job for its full cubic digest, quartic digest, 18,113-panel validation, five geometry norms and comparison at both moving-polynomial endpoints. For the two southern quartics the cubic digest matches the previous independently authenticated endpoint recording. The quartic addition on each time interval is \(u_j(\theta)x^2(1-x)^2\). At either actual root the relevant panel boundary is the stored time \(4.671418214845624\) or \(6.230920331077978\) and the boundary panel has width exceeding \(0.999\,10^{-7}\). The true root enclosures give distance \(<4\,10^{-8}\) in the normalized panel coordinate from its appropriate boundary. Consequently \(x^2(1-x)^2<1.61\,10^{-15}\). The five angular derivatives/values appearing in the repair have degree at most 271 in the Möbius angle and satisfy \(\|f\|_\infty\le24\|f\|_{L^2(dy/(2\pi))}\). Each published geometry increment exceeds \(.0625\) times that unscaled \(L^2\) norm. Every new endpoint fee is therefore bounded by \(6.19\,10^{-13}\) times its geometry increment. Their largest components are \(3.38\,10^{-9},2.84\,10^{-7},3.65\,10^{-5},1.19\,10^{-7},2.76\,10^{-5}\), respectively. One extra original linear repair unit covers all five at both ends. The entire radial geometry and dual test prices include the quartic increment before propagation.

Run the same directed matrix calculator on these inputs. It yields \(r<.820366\) and the stated inverse norm. The unmatched northern cubic fingerprints at \(j=9,19,23\) do not occur in this fourteen-dimensional square compression.

## Fifteen coupled incident modes

The same two explicit R540 media admit the compression on every index from 8 through 24 except 19 and 23. Its Euclidean inverse norm is less than **96.634**. In the previous partition enlarge the group `[8,11,12]` by index 9. The full-height Gram price for that group already covered the whole interval from 8 to 12. Use the authenticated original southern cubic at 9 and the northern quartic trials at 8, 9 and 12. Each northern run independently checks the incoming and opposite endpoint data of its quartic and the common cubic and quartic digests over all 18,113 steps. Take the maximum rounded-up multiple of the five endpoint repair tolerances. The four added rows and job IDs are in the `fifteen` field of the same input. The 16 inverse-vertex calculations and nonnegative block comparison give radius less than .813888. Coupling through incident indices outside this square remains open.
