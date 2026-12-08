# Unweighted physical impulses between any two latitudes of the matched field

Let \(T_{12}(t,s)\) on the negative band of [R596](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) take *zero height and physical conormal impulse* at material latitude \(s\) to physical height at \(t\). The following \(L^2(d\theta/(2\pi))\to L^2(d\theta/(2\pi))\) bounds are uniform in **both** times, including the two true turns. There is no factor of \(z_s=\sqrt{-k(s)}\) or \(z_t\) in this statement. A cutoff in the left column is imposed on both exterior material angles \(X=3\theta\); the response propagates through all angular orders. The halves meet at \(\tau_m=5.45176731631273\).

| Least \(|j|\) | Both south | Opposite halves, either order | Both north |
|---:|---:|---:|---:|
| 0 | 5543.577 | 3031.433 | 1797.880 |
| 1 | 4094.042 | 2108.916 | 1114.626 |
| 8 | 541.790 | 327.584 | 220.244 |
| 256 | 87.959 | 38.366 | 20.484 |
| 1024 | 48.072 | 22.445 | 12.084 |
| 16384 | 9.326 | 6.097 | 4.324 |
| 524288 | 2.932 | 1.980 | 1.364 |

**Launch at the specified material time.** Use the material momentum Hamiltonian with \(D=\{w^2(-C)\sqrt W\}^{-1}\), \(a=W^{3/2}/(-C)\), drift \(c=-M/C\), and \(\kappa=-k\). Orient time and momentum toward the common section on each half. The [signed Perron estimates at the matched coefficients](2026-12-08-e68bc6c3-R590-interior-graph-impulse.md) give inward gains \(G_1<6.088852,1.923982\) and \(G_0<6.646967,2.180195\), respectively. They apply on every suffix since the integrated upper rates are nonnegative. The strong energy has terms \(D|y_\theta|^2+a|p|^2/\kappa+4|y|^2/a\); the primitive energy has terms \(|y|^2/a+|\phi|^2/(\kappa D)\) and \(|\langle p\rangle|^2/\kappa\), with \(\phi_\theta=p-\langle p\rangle\). The [common-anchor inclusions](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) preserve these medium coefficients and the actual metric/germ intervals.

For \(2^i\le |j|<2^{i+1}\), put \(n=2^i\). Write \(\Xi\) for the drift from the **actual impulse time** and \(J=\Xi_x\), where \(x\) is the initial physical angle. For a chosen length \(\ell>0\), lift the unit input \(f\) by the zero-height state with momentum \(\Xi_* f\). At \(s+\ell\) in inward time remove this lift instantaneously. Up to that time the discrepancy has zero initial state and only a height source \(a\,\Xi_* f\) (up to sign). At the switch its momentum gains the transported density. Define upper bounds \(A_+\) for \(a/J\), \(D_+\) for \(D/J\), \(D_-\) a positive lower bound for \(D/J\), and \(A_x\) for \(|\partial_x(a/J)|\), along that launch. Let \(k_\ell\) be a lower bound on \(\kappa\) at the switch. Dividing the estimated energies at the middle by the corresponding whole-half gain, the strong and nonconstant weak bounds are
\[
 S=\ell[\sqrt{D_+}(A_x+6nA_+)+2\sqrt{A_+}]+\sqrt{A_+/k_\ell},
 \qquad
 W=\ell\sqrt{A_+}+(3n\sqrt{D_-k_\ell})^{-1}.                         \tag{1}
\]
These follow by changing integration from \(\theta\) to \(x\) in the two source energies. The primitive at the switch can be chosen as \((\partial_x^{-1}f)\circ\Xi^{-1}\), with its available additive constant. For the mean omit the strong \(6nA_+\) term and replace the last weak term by \([1+\ell\sup|c|/\sqrt{\inf D}]/\sqrt{k_\ell}\): the primitive of the transported unit density minus one is \(\Xi^{-1}-\theta\). Away from a turn one may also use the direct zero-height energies at \(s\), giving \(S=\sqrt{\sup a/\kappa(s)}\), \(W=\sqrt{\sup D^{-1}/\kappa(s)}/(3n)\); for the mean \(W=1/\sqrt{\kappa(s)}\). Minimize each energy bound independently for the same exact solution.

**Enclosures on a moving start.** The existing [2952 closed coefficient rows](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) enclose \(Q=w(-C)/\sqrt W,\ 1/Q,\ |\mathcal H|,\ |M/C|,\ \inf W,\ \inf(-C)\). They cover physical \(|\Im\theta|\le .0037\): the Möbius material angle of \(X=3\theta\) has ordinate at most \(2.57(3)(.0037)<.030\). In particular one physical angular Cauchy derivative costs \(1/.0037\). Both acoustic drifts and \(c\) have the same derivative of \(Q c\) in material angle. Indeed their flux differences are the angle-independent quantities \(\pm\sqrt{-k}\). Thus \(J=Q_s\exp(\int\mathcal H)/Q\) holds for the required density drift. In particular
\[
 a/J=wW e^{-\int\mathcal H}/Q_s,\quad
 D/J=e^{-\int\mathcal H}/(wW Q_s).
\]
The absolute exponential factor in either orientation costs at most \(1.292>e^{.256}\); the local \(\ell\sup|\mathcal H|\) bound can reduce it. In differentiating the first formula, multiply its upper bound by
\[
 \sup J\sup |W_\theta/W|+
 {\sup_s |Q|\,\sup_s |1/Q|\over .0037}
 +{\ell\sup J\,\sup|\mathcal H|\over .0037}.
\]
Here \(W_\theta=-2(v_\tau M+v_\theta C)\), with \(|v_\tau|/w<1.515,\ |v_\theta|/w<.515,\ |M|<1.142,\ |C|<7.526\). No derivative bound at an old fixed launch alone is used. All real start bins cover closed intervals. Compare their switch points with the [clipped actual curvature table](2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs) from artifact 16143803530; on inward distances at most .000145 the moving germ supplies \(\kappa\ge 20d\) south and \(\kappa\ge2.19d\) north. The two enclosures overlap. The consumer expands each selected time interval by \(2\,10^{-10}\) for the actual turning time. It retains direct launches near the middle, where extending the lift beyond that section would be invalid.

For the infinite tail \(i\ge24\), outside the bin \(0\le d\le.00007\) use direct initial energy. In this innermost bin use a length \(\ell_i=\ell_{24}2^{-2(i-24)/3}\) with \(.00007+\ell_{24}<.000145\). The switch curvature is at least \(\mu\ell_i\) for each starting point in the bin. Formula (1) gives \(S_i\le S_{24}2^{(i-24)/3}\), \(W_i\le W_{24}2^{-2(i-24)/3}\), independently in each half. All nonconstant finite bins and the mean also retain the least of 24 admissible lengths and the direct bound.

**Two-sided pairing.** Propagate each of the two zero-height impulses to the same middle point. Even on the same half the conserved Wronskian there equals the desired signed pairing in absolute value. At the middle it costs at most .3951 times the strong energy of one leg times the primitive energy of the other (\(a_m<3.099,\kappa_m<.156073\), with strong height weight 4). For each exterior dyad pair retain the smaller of the two possible products, with actual gains restored. Cauchy–Schwarz on the external dyadic amplitudes bounds this scalar majorant by its Hilbert–Schmidt norm. A finite-to-tail squared sum costs \(1/(1-2^{-4/3})\). For tail-to-tail use the geometric mean of the two products, whose summed squared factor is \(1/(1-2^{-1/3})^2\). Orthogonality is used on the initial and testing data only. The input/output primitive estimate with explicit source \(H^{-1}\) and both critical weights remains available wherever it is smaller.

[Shifted-launch and all-dyad consumer](r508_physical_material_integral/matched_shifted_interior_momentum.py) · [Successful run 48035860996, artifact 16156388364](https://github.com/Rogerhu12/math-research-public/actions/runs/48035860996). Complete output including its line ending has SHA256 `61c94fcbdc7882eb5f47d88223fba32f7be475e71dfddab86a5d6acb5ca978aa`.
