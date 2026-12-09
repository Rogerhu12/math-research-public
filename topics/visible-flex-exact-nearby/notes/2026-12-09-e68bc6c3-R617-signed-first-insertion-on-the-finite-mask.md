# The signed bulk first insertion on the three-band mask

At R607 use the R612 rotation and R609 physical labels. The first row of the [three-band count](2026-12-08-e68bc6c3-R617-measured-complex-jost-bands.md) retains 94,546 nonnegative magnitudes. A signed comparison on this entire finite mask acts in both directions on two independent Frobenius trace slots. The bound below compares the true and model first insertions uniformly over angular masks. The measured difference remains too large to certify the finite Schur gap.

## Inputs and observed matrix actions

The [measure](r508_physical_material_integral/r617_signed_optical_measure.py) takes the 97 original Möbius modes, five signed meridional quintics and three signed P6 fields. At nominal control zero the quintic weights are \((1,0,0,1,0)\); subtract the P6 fields with weights \((1/4,1/2,1/4)\). Every sample misses the narrow sleeves. Retain the third radial derivative, R607 enclosed metric-cell midpoints, and the 256-harmonic graded bare foot with its original 76-term northern label. In normalized physical \(X=3\theta\) the reference lifts are
\[
 u_+=H_0(g)-\pi\alpha,\quad u_-(X)=-u_+(-X),\quad
 z_0=(u_++u_-)/2,\quad s=(u_+-u_-)/6 .
\]
Thus \(r_\pm=(u_\pm)_X/Q,\ Q=-wC/\sqrt W\). Sample the signed geometric \(P/(r_+r_-)-(5/36)\Omega^2\csc^2(\Omega s)\), with \(\Omega=\pi/S,\ S=-\pi\alpha/3\). The comparison \(U_c\) is defined exactly by the stored binary64 Fourier coefficients \(0,\ldots,16\) and linear interpolation on 128 optical bins; taper outside normalized time \([.0703125,.9609375]\). The field sampling selects this model and does not assume these labels or this control equal the target.

For the true field put \(\ell=2\sqrt q\,r_+r_-/(r_++r_-)\); \(ds=\ell\,d\tau\) at fixed normalized flat angle \(z_0=3x\). The observed directed bound is
\[
 E=\int d\tau\sup_{z_0}|\ell(U-U_c)(s(\tau,z_0),z_0)|<16124.640126 .
\]
The [16 signed true time arrays](2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json) give the per-cell signed density from the [actual action proof](2026-12-08-e68bc6c3-R617-signed-action-and-shells.md). For each single foot transported from the north, \(r_\sigma=e^{\int_\tau^N H} f_N'/\bar Q_N\). The R592 positive and negative partial budgets are .006101509 and .255926759. R609 adds at most \(.0017(1.561)\) in either direction, including subarcs. With the R616 northern bounds \(.877642\le f_N'\le1.109188\) and the R612 northern \(\bar Q_N\) box, this gives \(.7369748<r_\sigma<1.216867\) on the whole true band. In each inward half \(A=\int\sqrt q\,|d\tau|\) gives \(.729 A\le s_e\le1.230 A\). Enclose \(U_c\) over all intersecting time bins and its full angular envelope. The two exterior differences cost 6807.537202 and 9214.680816. Add the four core terms, the full pure third derivative and the narrow-source fee from the [real-mass certificate](2026-12-08-e68bc6c3-R617-real-potential-mass.md). On both true cores \(U_c\) vanishes identically. The comparison's independent flat-time Wiener mass is below 3153.605697.

The [matrix consumer](r508_physical_material_integral/r617_signed_jost_action.py) keeps both angular signs, the mean and all four temporal branch pairs. It integrates \(\bar Y_{|3j|,\rho}Y_{|3k|,\sigma}\widehat U_{c,j-k}\) using the Euler amplitudes and Filon integration after removing each plane phase. The dyadic phase reductions use 128 bits through angular order \(2^{48}\). Recover the lower signed bands by adjunction before the different south and north endpoint transforms. This retains the reflected Fourier sums in the even sector. An apply mode accepts arbitrary two-slot south inputs and north tests. The saved numerical coefficients are comparison data; the two sampled Euler-order and hypergeometric checks do not certify quadrature error.

[Run 48192736273](https://github.com/Rogerhu12/math-research-public/actions/runs/48192736273) succeeded on all eleven jobs. The basis archive 16231924979 has ZIP SHA-256 faa5705e05cf534172d919872989c1b4396f7491536becbe274e04a49deb0b89 and its signed-measure member SHA-256 is 76a5c234d6e85b70c7f51c669f3984e1985409b5c1f142fac7c5fe67d49f9de5. Nine finite-jost-bands part archives hold the signed entries and indices, totaling 75,029,184 compressed bytes. The joined output 16232054949 has ZIP SHA-256 3a3e6a4dfdb256487e3327fde0ba92c4541455f82ccda417e925a49acf99d915. On its two specified test vectors the observed image norms are 39.06455260 and 23.23256400 and the real pairing is \(-7.991627749\). The transpose relative discrepancy is below \(9.84\,10^{-15}\), the reflection discrepancy below \(1.60\,10^{-13}\), over 189,091 signed angular indices.

## Dimension-independent target measure comparison

Write \(\nu=1/6,\ \kappa=|3j|/\Omega,\ w=e^{\pm2i\Omega s}\). The [exact Jost amplitude](2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md) is \(A_\kappa=\mathbb E_\kappa F_s(v)\), where
\[
 F_s(v)=((1-w)/(1-vw))^\nu,\qquad
 v\sim{\rm Beta}(\kappa+\nu,1-\nu).
\]
This includes zero by continuity; its two midpoint logarithmic derivatives still have opposite nonzero imaginary part. At each fixed material time both \(s\) and \(S-s\) vary by a factor at most \(1.230/.729\), by integrating \(ds/d\tau=\ell\) at fixed flat angle from each end. The same ratio bounds \(t=\sin(\Omega s)\) by monotonicity and concavity on \([0,\pi/2]\).

The beta laws increase in stochastic order with \(\kappa\) by the increasing likelihood ratio. Integrate \(F_s'\) against each survival probability. The differences of successive survival probabilities are positive and telescope. For any increasing finite retained orders,
\[
 \sum_i\sup_s|A_{\kappa_{i+1}}-A_{\kappa_i}|
 \le\int_0^1\sup_s|\partial_v F_s|\,dv,\qquad
 |\partial_vF_s|\le\frac{\nu(2t_{\max})^\nu}
 {[(1-v)^2+4v t_{\min}^2]^{(1+\nu)/2}} .
\]
The supremum is only over this slice. For \(v\le1/2\) the integral costs \(2^\nu(2^\nu-1)\). For \(v\ge1/2\) substitute \(y=(1-v)/(\sqrt2\,t_{\min})\) and use \(\int_0^\infty(1+y^2)^{-(1+\nu)/2}dy\le1+1/\nu\). The extra cost is at most \((1+\nu)(\sqrt2\,1.230/.729)^\nu\); the sum is below 1.487. For each fixed angular and temporal sign use Abel summation of the partial Fourier projections in the single foot \(u=3(x\pm s)\). They are contractions, and \(\sup|A_\kappa|\le2^\nu\); the amplitude cost is below \(1.487+2^\nu\). Changing coordinates costs at most \(\sqrt{(.729+1.230)/(2\cdot.729)}\), by \(du/d(3x)=2r_\pm/(r_++r_-)\). The single-sign norm is below 3.025. The four sign subspaces have squared input norms adding to the full norm, assigning zero to one angular sign. The full evaluation thus costs less than 6.05. Integrating the product of the two evaluations against the signed measure difference proves the **raw operator bound \(36.61E\)**, for any two masks and both orientations.

Let \(A,F\) denote the positive moduli of the inward slow and fast Jost coefficients. At the far end they undergo conjugation and unitary phase multiplication. Euler continuation gives the modulus ratio \(F/A=R_*\) of [R530](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md). The Gamma reflection formula gives
\[
 AF=\sqrt3\,\Omega\,\Gamma(\kappa+1)^2/
 [\Gamma(\kappa+1/6)\Gamma(\kappa+5/6)] .
\]
After removing \(A,F\), the two unit-phase rows each have squared norm two and mutual inner product of modulus one. Hence the least singular value is one. The map from the standard slow/fast coefficients to the two Jost columns has norm \(\sqrt{3/(2AF)}\). At zero this is \(\sqrt{\sqrt3 S}<1.091\). At nonzero order Gamma log convexity gives \(AF\ge\sqrt3|3j|\). Both endpoint transforms, even after multiplication by \(\sqrt{1+|3j|}\), cost less than 1.091. The two-sided standard estimate is consequently **\(43.59E\)** for the two exact first insertions. The numerical quadrature error of the saved comparison matrix is a separate term.

The material-time enclosure of the comparison alone costs 6147.767906 south and 7878.163864 north, identifying a large loss from the whole-slice optical time ranges. The complete finite Schur must also include higher insertions, ordinary-space feedback, both full physical polar graphs and the 710 meridional histories with material, phase and gauge rows. The signed crossing of the [two fixed trial fields](2026-12-08-e68bc6c3-R623-seventeen-neighbouring-polar-tests-and-a-positive-two-dimensional-material-form.md) supplies independent information on its material form.

## Measured angular content and material-time intervals

A [read-only calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48198340207) recovered the 129 by 17 real coefficient array by its SHA-256. On each normalized optical interval it integrated the absolute value of the linear interpolant exactly as a rational number. For endpoints \(a,b\) of opposite signs the normalized integral is \((a^2+b^2)/(2(|a|+|b|))\). Multiplication by the directed value of \(S\) gives the physical integral. The angular mean contributes \(168.42914715750\) in absolute mass and \(-24.16631915018\) in signed mass. Its peak is below 3642.403 and its total variation below 40514.915. Both signs of the sixteen nonconstant modes contribute \(2443.88905210846\) to the absolute Wiener mass, totaling \(2612.31819926596\). The earlier 3134.618446 charged the endpoint trapezoids of the absolute values.

The mean accounts for 6.4475 percent of this model's Wiener mass. The single coefficients at orders 1, 7 and 16 have absolute masses \(126.079162,\ 90.366868,\ 63.203012\) to the displayed upper rounding. The order-16 peak exceeds 1863.61. A scalar radial reference alone leaves most of the measured comparison. These values describe the stored interpolation; obtaining the physical angular distribution from the actual material panels remains necessary.

The same job retained both ends of each original exterior material-time interval and a signed binary64 midpoint of its full angular density enclosure. On the 6784 southern exterior intervals this time-only choice has integrated absolute size below 158.982 and remainder below 551.448. On the 6394 northern ones the two costs are below 1465.775 and 3320.513. The independent northern total bound 1336.516952 remains smaller. The initial root intervals and separately removed third-derivative term retain their own estimates. The complete seventeen masses, signed integrals, total variations and two material tables are in artifact 16235225280, ZIP SHA-256 22391d59aea1bf660f41300c0ef3e426f3c29a0dfbda811f4cb84d1a84baf0a4, job 147943882294.
