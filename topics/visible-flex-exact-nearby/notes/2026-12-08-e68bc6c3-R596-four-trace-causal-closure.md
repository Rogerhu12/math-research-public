# The four end traces, their signed opposite blocks and the causal interior correction

Use the [matched R596 field](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), the compact type-fixed divergence form and the [four independent Cauchy traces](2026-12-08-e68bc6c3-R596-four-independent-characteristic-traces.md). The following identity eliminates every remaining interior radial function from a forward/adjoint terminal pairing. It gives a computable signed center and an interval for the correction. The interval at the 355-meridian interface is still wider than the finite spectral margins.

Write \(A=-C/W^{3/2}, B=M/W^{3/2}, H=z/(wW),z=\sqrt{-k}\), \(c_\sigma=(B-\sigma H)/A\), \(V=w^2(2K+3F/W)/W^{3/2}\). Here \(K\) is the physical Gaussian curvature, \(k=w^2K\) and \(F=SC-M^2-KW\). The interior operator is \(\mathcal L U=\partial_\tau(AU_\tau+BU_\theta)+\partial_\theta(BU_\tau+D U_\theta)+VU\), \(AD=B^2-H^2\). Use normalized material angular measure.

**Exact feedback.** Give \(Y\) the desired south Cauchy data and zero north Cauchy data; give \(Z\) zero south Cauchy data and the desired north adjoint data. Formula (2) of the four-trace construction produces both fields, including the mean. Denote their differential residuals by \(r_Y,r_Z\). For the exact homogeneous waves \(y,z_0\) with these respective incident data, set \(\Omega(y,z_0)=\langle p_y,z_0\rangle-\langle y,p_{z_0}\rangle\). With \(G_b r\) solving \(\mathcal L(G_b r)=r\) and both terminal data zero, Green's formula gives
\[
 \Omega(y,z_0)=\mathcal A[Y,Z]+\int\langle r_Y,G_b r_Z\rangle\,d\tau .
 \tag{1}
\]
Indeed \(z_0=Z-G_b r_Z\). The wave \(Y-y\) has zero initial data and forcing \(r_Y\); its terminal Wronskian with \(z_0\) is \(\int\langle r_Y,z_0\rangle\). Both endpoint products from integrating \(\langle r_Y,Z\rangle\) vanish. The sign of the southern forward conormal is retained and the northern test must obey the actual adjoint graph. A substitution of the two complete cap conormals into (1) uses the entire outputs. The two parameter columns, gauges and prescribed rotation form other rows of the augmented system.

For a true ray coordinate \(q\) satisfying \(D_\sigma q=(\partial_\tau+c_\sigma\partial_\theta)q=0\), write \(J=q_\theta/3\). A single term \(U=a(\tau)u(q)/3\) has exact defect
\[
 r_U=\sigma J(aD_\sigma H+2a'H)u'(q)
       +[Aa''+\beta a'+Va]u(q)/3,\quad
 \beta=u_m(C-S)/W^{3/2}-(v_\tau/w^2)V,\quad u_m=(\log w)' .
 \tag{2}
\]
The transported density satisfies \(J_\tau+(c_\sigma J)_\theta=0\). The two first-order contributions to \(a'\) therefore have the displayed factor two. The identity for \(\beta=A_\tau+B_\theta\) follows from \(-C_\tau+M_\theta=u_m(C-S)+Kv_\tau\) and \(CW_\tau-MW_\theta=-2v_\tau(KW+F)\). These equalities can also be used distributionally across radial material knots. The \(u''\) coefficient vanishes. At either turn a possible \(z'\) singularity is integrable. There is no additional measure at a turn or an interior seam.

**Directed costs of the residual.** In the following table \(q=H_N(g_\sigma)\), with the appropriate constant translation at the southern end. Order the rows by the two signs in \(B-Ac_\sigma=\sigma H\) and the indicated end profile. (If the legs are instead indexed by southern return displacement, interchange both signs consistently.) Each pair \((l,h)\) bounds \(\int_{\rm half}\|r_U\|_2\,d\tau\le l\|u\|_2+h\|u'\|_2\).

| radial profile | south half \((l,h)\) | north half \((l,h)\) |
|---|---:|---:|
| \(L_S^+\) | 4.21513, 14.32789 | 2.28030, 1.29395 |
| \(L_N^+\) | 1.97006, 3.16516 | 3.87607, 1.18167 |
| \(L_S^-\) | 4.71354, 14.45762 | 1.68629, .77833 |
| \(L_N^-\) | 2.50561, 5.04524 | 3.28645, 1.33053 |

For the angular derivative term use \(\sqrt{\sup J}\), and for the value term use \(\sqrt{\sup J^{-1}}\), by changing variables in the two angular \(L^2\) norms. The 2952 retained R592 rows enclose \(J=Qr_\sigma\), \(1/1.358273<r_\sigma<1/.820988\). On each row use
\[
 |D_\sigma\log W|
 \le {2w(1.515)\over -C}\left({z^2\over w^2}+{.00061\over W}\right)
      +{2z\over\sqrt W}\big(1.515|M/C|+.515\big).
\]
This is the cofactor identity following (2), together with \(W_\theta=-2(v_\tau M+v_\theta C)\). For \(\int |z'|\), take the inward coordinate from the respective turn. Its total variation is bounded by \(.3951+\sup z\int[-(\log(-k))']_+\). The adverse log variation is a separate nonnegative summand of twice the logarithm of either physical [Perron gain](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md); use \(2\log(6.088852)\) and \(2\log(1.923982)\), respectively. Bound the cubic shapes and their two derivatives on each closed row including derivative extrema. The table rounds the computed \(l,h\) up after adding .00005,.025. These extra amounts also cover any change of clock less than \(5.1\,10^{-8}\) at the outer edge of a half: the two true turning germs have monotone \(-k\) with slope of absolute value below 21 there, and the middle is regular. For example the lost near-turn variation of \(z\) is at most \(\sqrt{21(5.1\,10^{-8})}\), with multiplier \(\sqrt{19.982}\,1.112/.627<8\). The actual root shifts are below \(4\,10^{-12}\).

Put \(r_i(Y)=\int_i\|r_Y\|_2\). The correction in (1) is bounded by
\[
 5543.577 r_S(Y)r_S(Z)+3031.433 r_S(Y)r_N(Z)+1797.880 r_N(Y)r_N(Z).
\]
The reversed pair is excluded by terminal causality. The other three coefficients are the [unweighted all-frequency transfer](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md); no radial residual or angular intermediate channel was projected away. The source norms and this comparison suffice for an enclosure, not for a finite inverse. A signed evaluation or more accurate incident fields remains necessary. [Defect consumer](r508_physical_material_integral/matched_four_trace_causal_defects.py) · [run 48037383348, artifact 16156228754](https://github.com/Rogerhu12/math-research-public/actions/runs/48037383348); JSON + LF SHA256 `96a1e451c5f0880e142e2796fcd866c362a970c49e7dfe98f5aa33e2564ae49c`.

**Signed opposite-direction center.** For bare north physical angles \(g_\sigma\), the form between \(a(\tau)u(g_+)/3\) and \(b(\tau)v(g_-)/3\) is the integral of \(-H\,d(au)\wedge d(b\bar v)/3\), plus \((Aa'b'-Vab)u\bar v/9\) with normalized material time/angle measure. The wedge convention uses \(X=3\theta\), normalized \(dX/(2\pi)\) and orientation \(d\tau\wedge dX\). This gives the two horizontal terms \(H(ab'u_X\bar v-a'bu\bar v_X)/3\), where \(u_X\) and \(v_X\) differentiate the compositions. The bare and true-label forms are related by inserting \(u\circ H_N,v\circ H_N\) and their appropriate translations in the angular slots.

The [eight-part signed integration](r508_physical_material_integral/matched_opposite_four_traces.py) uses all 8767 panels and the three barycentric exponential moments on both triangles of every one of 4096 angular intervals. Weight the vertices by the indicated profile products before taking moments. On a material cell the difference of interpolating a product \(FH\) and multiplying the interpolated \(H\) by \(F\) costs
\[
 \sup|H|\,\sup|F''|\,\Delta\tau^2/8+
 \mathrm{range}_{\mathrm{vertices}}(H)\sup|F'|\Delta\tau/4
\]
and its floating-point enclosure. For the first term this follows from the extremal variance of a variable in an interval, for the second from the covariance inequality. In the two horizontal terms integrate the differentiation of a coordinate error once in \(X\); this requires the full angular derivative of the linear interpolant of the weight. The cross term involving the differentiated other slot uses the strictly positive derivative ratio from the [complete signed Stokes bound](2026-12-08-e68bc6c3-R596-opposite-characteristics-at-355.md). The mass product uses the positive lower bound .10 for either chart derivative.

The error of the resulting angular form is at most \(e_{11}\|u'\|\|v'\|+e_{10}(\|u'\|\|v\|+\|u\|\|v'\|)+e_{00}\|u\|\|v\|\). The table gives outward upper bounds prior to arithmetic evaluation of specific characters. Its last column adds the complete directed exponential-moment error for the seven tested pairs, each normalized by \(1/(|jk|)\) and \(|j|,|k|\ge354\).

| plus / minus end | \(e_{11}\) | \(e_{10}\) | \(e_{00}\) | single-character disk |
|---|---:|---:|---:|---:|
| S/S | .000049775 | .000037310 | .000101523 | .000041463 |
| S/N | .000021180 | .000023070 | .000069327 | .000019117 |
| N/S | .000012860 | .000021561 | .000065229 | .000012404 |
| N/N | .000010355 | .000017619 | .000070069 | .000009823 |

In particular the two \(L_N\) profiles give genuinely nonzero opposite couplings at each adjacent test order. Their centers at \(j=k=354,355,356\) are respectively \((.00001899369,.00003687985),(.00001884872,.00003677632),(.00001871098,.00003667311)\), with real and imaginary coordinates shown separately. Their absolute values exceed .00003165, .00003149 and .00003134. These are entries of the first term in (1).

For the localized error ledger first remove each shared one-sided Stokes edge charge \(2H_{\min}e_{\min}/3\) from its own span and restore the certified full jump. On each span bound \(ab,ab',a'b,a'b'\) and the first two product derivatives by the absolute largest Bernstein coefficient on its closed time interval, expanded by \(10^{-9}\) in normalized time. Use the smaller of these and the original polynomial bounds. For the \(ab\) Stokes transport term this separately multiplies the original density derivative and the added \( (ab)'H\) term. For the interpolation remainder and its guard multiply by the maximum of the ratios of the derivative, second derivative, and \(1+\sup|F|+\sup|F'|\) to their original majorants. The maximum for \(ab'\) and \(a'b\) covers both orientations. Reinsert the common-edge jumps with \( |ab|\le1\). All scalar operations of degree at most six have nearest-binary rounding error below the \(10^{-10}\) coefficient allowance (binomial factors are at most 20; each bounded product expansion has fewer than 120 elementary operations). The final disks include \(10^{-9}\) for printed centers and aggregation. The [eight-span ledger](2026-12-08-e68bc6c3-R596-four-trace-opposite-prices.mjs) reproduces the table, and accepts the eight summary JSON files to print every signed center. [Run 48033932944, successful eight-span attempt](https://github.com/Rogerhu12/math-research-public/actions/runs/48033932944).
