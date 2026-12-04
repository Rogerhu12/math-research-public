# Four complete Cartesian annuli on the newly supported true core fail the metric and tube tests

[Run 47325936930, job 145016974130](https://github.com/Rogerhu12/math-research-public/actions/runs/47325936930/job/145016974130) constructed four different complete position functions between the restored native ruled shoulder and the new supported noncircular core. All four fail badly. Their exact open hard collars do not repair the large errors in their interior and in the transition to those collars. These results reject the four archived position functions. They do not reject all convex supports of the two hard rims.

## The actual function that was tested

The left source was the full 16,384-angle native finite ruling, at distance .008. The right source was the genuine analytic core with
\[
 S=.568036293251147,\quad \alpha=.7289686567971111,\quad
 h=.99,\quad H=1.20.
\]
The independent saved six-jet core data agreed with the new analytic rectangular jet evaluator to \(2.528\,10^{-15}\). The evaluator produces every mixed derivative through radial order two and angular order two from the same analytic position. No old shoulder evolution or old metric-clock search was repeated.

At 256 angular labels, each of seven offsets at each rim supplied a contracted center, for 3,584 centers in total. The auxiliary rolling radius was .26. At the left flat rim the radial acceleration was changed by \(-.2N\) in the auxiliary collar before taking its normals; the true original rim was retained separately. A log-sum-exp support used temperatures .0002 and .00002. Its positions and first two radial derivatives were evaluated at 73 Chebyshev radial knots and 1,024 angles. A quintic Hermite interpolant in the radial variable and a finite angular Fourier series defined the interior position. A frequency-dependent radial correction restored the Fourier representation of the three true hard radial traces, with two different base widths, .24 and .42. The minimum correction width was .0025.

Finally the actual native ruling and the actual analytic core replaced this finite field on open collars of width .0003. The transition ended at .0006, with all derivatives computed by the product rule from one position function. Thus the boundary condition here is an identity of functions on an open collar, rather than a replacement of sampled derivative arrays. This identity gives no curvature estimate for the transition.

The provisional reference was the single new quintic radial function on length \(L=1.05\), with
\[
 (P,P_s,P_{ss})_L=(.8193743055868251,.038052729489629455,0),
\]
\[
 (P,P_s,P_{ss})_R=(.3783694009168971,-.7458617773788708,
 -1.172637660365885).
\]
This was a diagnostic reference for the four new spatial seeds. It was not the failed long two-moment clock in run 47325028063, and it was not the earlier frozen 59903 reference.

## Results on the complete position functions

Both spatial layouts include independent interior labels and stations inside both exact collars and their transition intervals. Layout A has 65 radial stations and 151 angular labels; B has 93 radial stations and 223 angular labels. Curvature comes from the actual first and second derivatives of the finite position.

| Temperature | Width | Relative Gram error A / B | Maximum absolute principal curvature A / B | Maximum \(\lvert X\rvert\) A / B |
|---|---|---|---|---|
| .0002 | .24 | 1,304,390.52 / 1,123,166.91 | 79,672,625.7 / 187,688,544.1 | 3.26263 / 2.42271 |
| .0002 | .42 | 1,304,398.08 / 1,123,274.07 | 56,469,590.9 / 187,688,544.1 | 3.35294 / 2.50655 |
| .00002 | .24 | 3,614,796,171.2 / 2,392,139,898.9 | 51,254,318.1 / 303,984,099.2 | 228.07295 / 185.45234 |
| .00002 | .42 | 3,614,788,944.0 / 2,392,140,093.6 | 19,367,646.6 / 378,478,680.0 | 227.98787 / 185.53717 |

The smallest sampled normalized metric eigenvalue in each case was positive, but this finite observation does not establish immersion at all labels. The signed ball defects at radius .25 were respectively
\[
 (.06238363927,.06027537226),\quad
 (.06234361222,.06235892584),
\]
\[
 (.06241535547,.06241568537),\quad
 (.06239881247,.06181887613).
\]
Each pair reports the two normal signs on the same 1,804-point cloud consisting of the annulus, the two poles and reflection in the horizontal plane. It does not include every point in the retained shoulder and receiving core. Positive defects already reject those sampled pairs, and the much larger curvature violations independently reject the target tube.

## What the enormous spatial radius does and does not mean

For the raw analytic softmax support with centers \(C_i\), temperature \(\tau\), radius \(r\), unit normal \(n\) and normalized weights \(w_i\), the position is
\[
 X_{\mathrm{raw}}=\sum_i w_iC_i+
 \bigl(r+\tau[-\sum_iw_i\log w_i]\bigr)n.
\]
Consequently
\[
 |X_{\mathrm{raw}}|\le \max_i|C_i|+r+\tau\log M.
\]
Here \(M=3584\) and the recorded center radius is .8881584877952521. Thus the exact raw support stays below 1.150 in radius for either tested temperature. The radius 228 in the table cannot belong to that raw convex surface. It is introduced by the subsequent radial/angular representation, hard-trace correction, or collar transition. The existing result does not isolate their individual contributions, so it is not a proof that radial interpolation alone caused the failure.

The selected index zero only means the least bad value under the recorded diagnostic score. It is not an admissible whole carrier. Narrowing the softmax temperature while keeping this finite Hermite-and-correction construction is especially unsuccessful. A next actual construction should retain a single support or a single position as its definition and derive all spatial derivatives from it. Direct homogeneous support coordinates and the two-moment hard-collar restoration lemma give new constructions to test, with their own convexity, metric, and distant-pair obligations.

## Reproduction without repeating the paid work

The main trigger was 1462058373062ac6f613f5a67160beed4c710000. Source
scripts/r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars.py
has Git blob 7db01d77213ba460b0eee46d8811b33ffb00a6e6 and SHA-256 b73055fd27aba8a983e72f19f7c4575a7a41b755ef4be68a9ce8278f50de34f5. Config blob ba2577fbc348fa308527db7c0b34657b25efa00d has SHA-256 01d8ae4961d39ac677af7894aaca478f67f2e74c90c282ae825abf9bc77d0f67; workflow blob is 46690fb2b02b874247ff1daabdbacb028ff6c136.

Input native archive 15834020473 supplied native-taper-state-16384.npz, 1,694,816 bytes, SHA-256 7203919ed9a517cd47e048475f67c87d735e568c5672c0e6c942afb833f4fb15. Core archive 15833067791 supplied genuine-new-core-selected_maximum_port.npz, 515,614 bytes, SHA-256 81f26ef175cc25e6c1b5cbbb079d0b23b42852fc8e3ee7d2d373796d58f7d8dc.

Output archive **15837475074** is **23,876,606 bytes**, SHA-256 **075d95719fb034bcc5f2bb0e9aec63efca73a375b3b73371acd7c745e5e395b2**. It contains the complete finite definitions, so no preceding grid needs to be replayed:

| File | Bytes | SHA-256 |
|---|---:|---|
| new-supported-core-whole-cartesian-annulus-0.npz | 5,810,943 | a0bb2de33fd3e01290b3eda4e3d2bfc9ed1c047f863846b57a240c713b2e2821 |
| new-supported-core-whole-cartesian-annulus-1.npz | 5,810,943 | 85ec6c57245927bd079360fba529a4ed609eb77452a00a56201a462e533adb5c |
| new-supported-core-whole-cartesian-annulus-2.npz | 5,827,107 | 58a13e60f93e160e7d00fb39fb0531c9aa00353372fb98c7abcb2517e91010ae |
| new-supported-core-whole-cartesian-annulus-3.npz | 5,827,107 | 9f2d64307831a2ab8c6453b8adb6768ac1a9fb78ed9d11ce190b0bad9ba73e49 |
| whole-supported-core-hard-primary-coefficients.npz | 592,238 | 8ca985b4e9846a766bc99c7ae7034893df39c3378bbadb17a26f09c0f899af89 |
| summary.json | 7,762 | 129a38b0083a3ef8e4cb2be908354bf9df69d9c4aef249493c4652e3e14c5370 |

Scientific elapsed time was 42,151,922,939 ns. The outer time including imports was 42,609,138,727 ns. The artifact definitions are analysis objects, not final meshes.
