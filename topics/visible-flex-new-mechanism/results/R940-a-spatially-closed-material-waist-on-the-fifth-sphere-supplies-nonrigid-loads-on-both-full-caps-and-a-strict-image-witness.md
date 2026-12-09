# A space waist and two complete cap responses on the fifth controlled sphere

The specific base object throughout is the finite C² sphere with coefficient SHA `6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae`, constructed from the fifth accepted controlled field `81789f38`. Its original complete normal tube and fixed original material estimates are in the [carrier certificate](../notes/2026-12-09-an-explicit-material-interface-for-whole-finite-Fourier-cap-certificates.md). Its two reflected caps meet its genuine, generally noncircular cylindrical waist at heights $v=\pm0.025$.

## Exact boundary load

Use the [closed rectifying strip](R940-the-two-boundary-circles-of-the-free-upper-sleeve-are-linked-by-a-closed-rectifying-developable-of-exact-material-metric.md) on the actual closed curve. Write $s$ for true arclength, $T,N,e$ for its positively oriented Frenet frame, $a=e'\cdot N/\kappa$, $d=e-aT$, $x=s-va$, and $D=1-va'$. The surface $Y=\gamma(s)+v d(s)$ has $Y_x=T$, $Y_v=e$. Its three second jets in those material coordinates are $\kappa N/D$, $a\kappa N/D$, $a^2\kappa N/D$. They are the actual boundary data wherever $D>0$.

Take a vertical displacement $h(\theta)$ with modes $2,4,6$, both sine and cosine. Normalize each perturbed curve to the length of the actual initial curve and invert its arclength. The first perimeter variation vanishes. Differentiating the fixed-material map gives
$$
W=h e_z+v B,\qquad B=-h_sT-\frac{h_{ss}}{\kappa}N .
$$
Indeed $\dot T=h_s e_z$, $\dot N=(h_{ss}/\kappa)e_z$ and $\dot e=B$. The two terms $v\dot aT$ from the implicit longitude and the ruling cancel. At the upper cut, in the saved cap's $y$ chart, the prescribed jets are $h e_z+.025B$, $2m(0)B$, and zero. Reflecting the lower copy and changing the sign of the perturbation gives the exact corresponding lower boundary data. Angular differentiation gives the tangential and mixed traces. The actual waist angular coordinate carries speed $|\gamma_\theta|$ throughout. A rigid velocity restricted to its centerline has vertical component $c+a\gamma_x+b\gamma_y$. The antipodal parity of the horizontal coordinates excludes every nonconstant half-turn-even $h$ in this bank. The nonzero normal component $-v h_{ss}/\kappa$ also excludes a purely material velocity.

## Whole-cap linear experiment

Use the single position field consisting of the clamped lift $(1-y^3)^3[h e_z+(.025+2m(0)y)B]$ and independent world-vector corrections with vanishing boundary jets through order two. A degree-five radial spline times $r^{\min(m,3)}$ supplies each angular mode $m$ and a Cartesian C² pole. Solve the three components of $2\operatorname{sym}dF^T dW$ simultaneously in the frame of the fixed prescribed material; the reflected cap gives the same norm. Select the lowest training singular response within the six actual boundary motions and price on a separately shifted and denser grid, including the pole and a near-pole ring. The adjacent columns report the smallest held RMS over the three stated damping values and its own held operator peak.

| Radial spans | Angular order | Held RMS | Held peak |
|---:|---:|---:|---:|
| 15 | 9 | .14773697 | .72666915 |
| 29 | 15 | .02844320 | .16103062 |
| 41 | 19 | .01249205 | .07528051 |

The nonzero final residual leaves infinitesimal compatibility unresolved. These finite spaces give trial upper values on the sampled objective. The returned full coefficients and all three ridge trials are in run `48431979940`, job `148760711775`, artifact `16347354795`, ZIP SHA `cf5d752d9faa7643ab597fd5f7e3066118d98cd9581f5878e0ddd5d34380ad6c`, source commit `8fd99a2a1375b42f5d207ecea27d380471e33abe`.

## A strict image witness independent of the free cap continuation

On each of the 512 open radial cells the original position and its Gaussian-curvature numerator are real analytic in both variables. An Arb evaluation at one interior rational $y$ and $\theta=0$ per cell proves that numerator nonzero. Every open subset of a cap contains part of an open cell, so neither original cap contains any open flat patch. Moreover the closed original waist curve has everywhere positive curvature, with lower bound $.9483670594$. Every open flat patch in the interior of the original cylinder has a unique ruling direction, parallel to the same vertical axis. Seam points cannot be interior to an open flat region meeting a cap.

In the perturbed space curve, subtracting an affine plane equation at $\theta$ and $\theta+\pi$ would force its two horizontal coefficients zero because the planar waist spans a plane; nonconstant $h$ then violates the remaining equation. Thus the closed perturbed curve is spatial for $t\ne0$. A closed space curve of positive curvature cannot have constant $a$ unless it is planar: $d'=-a'T$ would make $d$ constant, then $0=d\cdot\oint Tds=-aP$ and $e=d$ is fixed. Consequently some open flat patch of its strip has $a'\ne0$ and varying unique ruling $d$ (the derivative $-a'T$ is not parallel to $d$). No Euclidean motion, with either orientation, takes that patch to the old surface. For every complete embedded candidate containing this admissible patch the compact-image distance modulo rigid motions is strictly positive. This result gives no macroscopic material lower bound. For small enough $t$ the C²-continuous whole field inherits embedding and the strict tube-to-initial-diameter margin by C² openness; a numerical endpoint requires its own stated range or a quantitative estimate.

The 512 directed tests left zero unresolved cells. The two determinant factors had absolute lower bounds $8.2934\cdot10^{-7}$ and $.0261243$ at the selected points. The outward sign was positive in 459 tests and negative in 53. The sign counts concern the chosen points only. See `scripts/r940_check_every_analytic_fifth_cap_cell_for_a_nonflat_point_before_spatially_bending_its_only_open_flat_waist.py` at `d66d8601b5a9345a752a130026b050aa99697f54`, run `48432489871`, job `148762538633`, artifact `16348465581`, ZIP SHA `c68f156d284aca5283eb714c3f8b0cb9ad05e03d45ab82920f0aca5b1de14e2c`.

## A full registration phase cannot supply the material amplitude on this initial sphere

For every circle phase $\alpha$, align the original embedded image by the single ambient rotation $R_z(\alpha)$. In a cap the horizontal frequency $1$ and the angular mean of its height cancel exactly in $F(y,\theta+\alpha)-R_z(\alpha)F(y,\theta)$. The norm of the remaining terms is at most
$$
2\sqrt{r^2\Big(\sum_{n\ne1}|H_n(y)|\Big)^2+y^{14}(1-y^4)^2\Big(\sum_j|B_j(y)|\Big)^2}.
$$
The reflected cap has the same bound. On the cylinder the angularly constant height cancels, and the horizontal bound at $y=0$ applies. For each Hermite span of length $b$, enclose each coefficient by its six exact Bernstein controls: $c_0,c_0+bc'_0/5,c_0+2bc'_0/5+b^2c''_0/20,c_1-2bc'_1/5+b^2c''_1/20,c_1-bc'_1/5,c_1$. The sum of absolute values is bounded by the maximal sum of absolute controls at one Bernstein index. All 512 actual spans give the simultaneous upper bound $.0538926851656860$ on the material displacement modulo rigid motions, for all phases and all points. The same original opposite waist pair gives $D_0>2.01148603632649$, so every phase gives less than $.026792472924202D_0$.

Let $\eta$ be the uniform distance of an actual endpoint map from the original embedding after an arbitrary common rigid alignment in the stored material coordinates (or its infimum over such alignments). Composing the new embedding with any source phase can contribute at most $\eta+.0538926851656860$. A macroscopic endpoint meeting $.3D_0$ consequently requires **$\eta\ge .5495531257322617$**, independently of the phase. This is specific to the actual initial $6294025b$ world. Source `e58e233a9835069c2e05e8af91d6324b188373fe`, run `48433909638`, job `148767501537`, artifact `16348077201`, ZIP SHA `4c7e0e138a0e455bc5b7df4c2346346915b870919d093b4a4a1d4c9f5713f40c`.

## Finite complete spatial endpoints

The finite input uses the same six-mode selected centerline $h$ and the entire fitted 41-span cap field. Normalize each spatial centerline to the original closed length. Invert $s_t(u)-v a_t(u)=s_0(\theta)$ at each material label and $v=.025$. Use the differences in position, $y$ derivative and $yy$ derivative of this true nonlinear seam from the original boundary, denoted $B_0,B_1,B_2$. Add $(1-y^3)^3(B_0+y B_1+y^2B_2/2)$ plus the complete clamped $tW_{\rm free}$ to the saved original cap. Exact matching of the three edge jets and their angular derivatives gives a single C² surface wherever the material inverse is regular. Use the reflected construction at $-t$ on the other cap. Curvature and embeddedness of the evaluated large endpoints remain to be tested. The arclength integrals and inverses in this finite numerical evaluation have no directed error bound.

On the independently shifted 273-by-337 cap grid, $t=10^{-5}$ gave a largest relative operator error $7.96375\cdot10^{-7}$ and a sampled pair lower witness $.0000682627$. At $t=.08$ the corresponding values were $12.0710$ and $.546006$. At $t=.12$ they were $27.23445$ and $.818893$, the latter above $.3D_0$ even using the certified upper $D_0<2.078080$. The best small error and the macroscopic witness refer to different actual endpoints. The nonlinear three-Gram error grows rapidly with amplitude. The analytic inverse strip formula and its boundary lift define the same candidate independently of the evaluation grid. The tabulated endpoint prices alone certify neither a fixed-metric flex nor the large endpoint's reach. Source `2b4957cf5870e2487903c9edf13d75179ef44290`, run `48433102024`, job `148764673784`, artifact `16348046533`, ZIP SHA `734db50690f6f032d25e8f1e84bc56b622abcbcb9b9304a6bc72331e7a7b5815`.
