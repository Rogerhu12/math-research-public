# Material jets for a complete optical cap reaction

At the R607 rotation lock, let \(B_e=D^{1/2}E_eD^{1/2}\) be the full normalized cap remainder of R616 and R619, at either true turn. An angular cutoff in this note is in the **optical end label** \(Z\), including both Fourier signs. The initial and terminal curvatures, mean, and actual two-cap graphs are the same as in R634. We give bounds for each term of the full material Wronskian with at least one \(B_e\), for the 64 ordered pairs of finite end intervals tabulated below. An angular projection occurs only where its indicated spectral band is applied.

## The two traces of one material launch

Use length \(2\pi/3\) and normalized angular measure at both ends. Let \(z=Z/3\), let \(\psi_e(Z)\) be the actual normalized inverse optical-to-curvature chart, let \(J=\Xi_z(t,z)>0\) for the material drift started at that chart, and put \(q_e=\langle Q_e\rangle,\ p=\psi'_e(Z)\). Write \(w_0,W_0\) for the endpoint metric and scalar coefficients and
\[
  m=p^{1/6}\sqrt{\frac{q_e\beta}{w_0 W_0}},\qquad
  d_j=(2/3)^{1/3}R_*(3|j|)^{1/2}/\sqrt{\max(1,|j|)}.
\]
The angular variables of multiplication by \(m,p,W_0,\sigma\) are \(Z\). The diagonal \(d\) acts in this variable. Inverting the two true Wronskian-one reads of [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md), or directly equations (8), (13), (16) of [R530](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md), gives the following separate initial states:
\[
\begin{array}{c|c|c}
 &Y& \text{conormal density in }z\\ \hline
 B_e x &0&m\,d\,B_e x\\
 \text{reference line }x &m^{-1}d^{-1}x&
       m\,dD\,x +m\,p^{2/3}\sigma\,d^{-1}x/\beta .
\end{array}                                                    \tag{1}
\]
The conormal is a density: a curvature-chart momentum \(\Pi\) contributes \(p\Pi\) in \(z\). Thus the determinant of the reciprocal half-height and half-pressure multipliers is one. Inward momentum reversals at the two roots do not affect the estimates. Do not replace the second line of (1) with an isolated pressure or a zero-pressure height. Use both terms even when only the opposite end has a cap remainder. The two R518 standing columns each carry \(1/\sqrt{2\sqrt3}\) before propagation; the outside raw normalization has modulus 2. The product in the physical Wronskian is consequently divided by \(\sqrt3\). No additional factor arises from the two spatial or temporal signs.

## Perron energy in the launch coordinate

Use the signed material coefficients \(a=W^{3/2}/(-C)\), \(D_p=1/(w^2(-C)\sqrt W)\), \(Q=w(-C)/\sqrt W\). As \(QJ=q_ep\exp(\int_0^t H)\) along the actual central drift, one has
\[
  a/J=\frac{w W}{q_ep}\exp(-\int_0^t H),\qquad
  D_p/J=\frac{\exp(-\int_0^tH)}{wWq_ep}.
\] 
The root input is evaluated in \(z\), and the field at the switch is evaluated in the true material variable. The Jacobian in both identities is essential. On \(0\le t\le .0003\), \(wW/(w_0W_0)\) and its reciprocal are at most \(e^{.0004}\). Indeed integrate \( |(\log W)'|\le 2|v_\tau|(\kappa/w^2+|F|/W)/|C|\) on a drift, using \( |v_\tau|<2.65,\ |C|>.386,\ w>.89,\ W>.630,\ \kappa<.009,\int\sup |F|\,dt<3.122\,10^{-8}\) from the [actual signed propagation proof](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md); include the metric rate \( |(\log w)'|<1.003\). The direct-complex whole root data and fourth-jet receipt bound \(|H|<.044,|H_\theta|<1\) on both cores. For all switches here the measured kinetic clocks satisfy \(\kappa\ge20t\) south and \(\kappa\ge2.19t\) north. The reader uses the following outward enclosures; \(g_1,g_0\) include the actual R607 suffix gains of the full strong and primitive equations.
 
|Side|range of \(p\)|range of \(q_e\)|range of \(\beta\)|upper \(w,W\)|lower \(w_0,W_0\)|\(g_1,g_0\)|
|---|---|---|---|---|---|---|
|South|(.81038798,1.52922261)|(1.007003,1.007005)|(2.65,2.75)|1.010,1.671|.995,.644|6.092,6.651|
|North|(.90156110,1.13941657)|(.919527,.919528)|(1.34,1.41)|1.61,1.745|1.58,1.124|1.926,2.183|

In particular define \(b_0=1.002\sqrt{\beta_{\max}}p_{\min}^{-1/3}\), \(b_1=1.002\sqrt{\beta_{\max}}q_{\min}^{-1}p_{\min}^{-4/3}\), and \(v_0=1.002\sqrt{w_{\max}W_{\max}q_{\max}p_{\max}}\). These bound \(\sqrt{a/J}\,m,\sqrt{D_p/J}(a/J)m,\sqrt{J/D_p}\) respectively; the correlation of \(wW\) at the root and switch keeps their ratios. Also \(J<10\) by \(Q>.16\), \(|W_\theta/W|<31.2\). In \(z\) the derivative of \(\log p\) costs \(3|\psi''|/p\). Differentiating both formulas and \(\log m\), using \(|\psi''|<40.54,25.01\), and \(\int |H_\theta J|<.003\), gives \(|\partial_z\log((a/J)m)|,|\partial_z\log m|<900\). From the real root symbol (including the order-zero shift) \(|\sigma|<6\); on the complete physical \(Z\)-strip .00079, \(|m^{\pm1}|<3,|p|<1.73,|\sigma|<10000\). In the pressure impulse with extra factor \(p^{2/3}\sigma/\beta\), its product with \(m\) thus costs 45000 there; its own real \(z\)-derivative costs \(1.8\,10^8\) by Cauchy. This prices the shift before evaluating either energy.

For a pure conormal \(m v\) in \(z\) with \(j\le|n|\le k\), introduce a switch \(0<\ell\le.0003\). The impulse decomposition of [R556](2026-12-07-e68bc6c3-R556-critical-momentum.md) follows by transporting a static conormal as density to that switch: the induced height source before it is \((a/J)mv\), and the remaining conormal is \(mv/J\). The strong Perron norm of their sum costs
\[
  g_1\left[\ell\{b_1(3k+900)+2b_0\}+b_0/\sqrt{\mu_{\min}\ell}\right]\|v\| .
\]
The primitive Perron norm costs
\[
  g_0\left[\ell b_0+
  \frac{v_0\,\|\partial_z^{-1}P^\circ(mv)\|+(1+2.1v_0)|\langle mv\rangle|}
       {\sqrt{\mu_{\min}\ell}\,\|v\|}\right]\|v\|.
\]
The indefinite material primitive of the switch pressure minus its physical mean is the \(z\)-primitive of \(mv-\langle mv\rangle\) plus \(\langle mv\rangle(z-\Xi)\). Its additive constant can be chosen for the energy comparison. This is an admissible primitive (compare the explicit nonzero-mean primitive in [R580](2026-12-07-e68bc6c3-R580-two-material-primitives.md)). The latter degree-one lift difference has oscillation at most \(2\pi/3<2.1\). Thus no small-frequency estimate has omitted the mean. For the shifted impulse replace \(m\) by its product with the shift and pay its separate derivative. For the pure reference height the strong price is \(g_1[(3k+900)/(q_{\min}\sqrt{\beta_{\min}}p_{\min}^{2/3})+2p_{\max}^{1/3}/\sqrt{\beta_{\min}}]\,\|d^{-1}x\|\), and the weak price is \(g_0p_{\max}^{1/3}\|d^{-1}x\|/\sqrt{\beta_{\min}}\). These follow by the same change of angular measure in the two initial norms. Add the prices of the three actual reference inputs in (1).

The diagonal bounds are \(d_j\le\min(2,(2/3)^{1/3}\sqrt{.956}(3j+1)^{1/3}/\sqrt j)\) for positive \(j\), \(d_0\le2\), \(d_k^{-1}\le.83 k^{1/6}\) for \(k\ge16\), and \(d_kD_k\le1.236(k+1)^{5/6}\). Indeed \(R_*(n)=\omega^{2/3}r_c\Gamma(\nu+5/6)/\Gamma(\nu+1/6)\), \(\nu=n/\omega,\ 3<\omega<6,\ .955<r_c<.956\). Log convexity bounds the gamma ratio above by \((\nu+1/6)^{2/3}\), and below by \((\nu+1/6)/(\nu+5/6)^{1/3}\). For \(\nu\ge8\), the latter divided by \(\nu^{2/3}\) is at least \((1+1/48)/(1+5/48)^{1/3}\); for all smaller nonzero orders the global bound \(R_*^{-1/2}<1.05n^{-1/3}\) suffices. At zero \(R_*^{-1/2}<1.69\) is independent. These estimates on each order also bound each of the displayed increasing upper envelopes at the top \(k\) of the reference bands, which start at 48000. See [all-order cap normalization](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md). For the optical primitive split the output at \(p=\max(1,\lfloor.95j\rfloor)\). Each smaller interval \(l\le |n|<h\) has norm at most
\[
 (3l)^{-1}\min\{\|m\|_\infty,\sqrt2\|m\|_{.0007}e^{-.0007(j-h+1)}\}.
\]
Translate the positive and negative **inputs** in opposite directions, and project onto the lower output; the two input norms combine by Cauchy–Schwarz. The output intervals are orthogonal, giving a square sum with the outer price \(\|m\|_\infty/(3p)\); intersect with the global \(\|m\|_\infty/3\). The constant output has its separate price with gap \(j\). This uses holomorphy of the multiplication factors only at the physical end. Each trial switch is an explicit dyadic at which the complete price is evaluated by Q160 arithmetic. A floating minimizer only selects that dyadic.

## Ordered Wronskians and complete caps

For two full inward states with bounds \((S_N,W_N),(S_S,W_S)\) in the strong weight 4 and primitive weight 1 energies, the conserved normalized reaction is bounded by
\[
  \frac{.3951}{\sqrt3}\min\{S_NW_S,W_NS_S\}.
\]
This is the actual R607 common material latitude \(5.45176731631273\). All intermediate angular orders evolve, including the mean and both true temporal branches. The positive half graphs retain their complete polar extensions. Split cap output \(B_ex\) only at its end. On each output band take the better of the full R616 square and either oriented separated cap bound when the two ends are disjoint. Apply the impulse formulas for the strong and weak slots separately, and take valid minima across partitions. For each single cap an alternative on the **same** shell is the original full-wave price \( .817\,t_b(6000+3\operatorname{repeat}(b,c))/\max(1,b)\) plus 1.155 when its shell meets the free reference band; \(t_b=100\) for \(b<1024\), including zero. Retaining the minimum before summing is valid because both bounds include the complete Wronskian on that shell. The two caps both acting are bounded using their two independently computed complete states. This accounts for the base, first and repeated waves of that term; no second double-cap leading term is added here.

For the unbounded outputs let \(K\) be the upper incident order and \(m_0=K+180000\). On dyads \([m,2m)\), \(m\ge m_0\), the separated full graph costs \(2m\,10^8e^{-.00075(m-K)}\); monotonicity of the R619 differentiated tent supplies the \(10^8\) from the single endpoint \(20000,16384\). The impulse strong and weak bounds on the dyad are at most \(2m\) and \(10^5\) respectively, directly at \(\ell=.0003\) using \(d\le2\). Each successive majorant is at most \(4e^{-.00075m_0}<1/2\) times the preceding one. Both full geometric tails cost less than \(10^{-25}\). The table stores the two energies and the separate cap partitions, and the two hybrid single-cap partitions in every ordered pair. Bounds here apply to any sub-band of the corresponding two external bands; their uncompressed middle evolution remains unchanged.

## Actual input and readout

The following upper bounds are outward-rounded. The complete stored table contains **64 ordered rectangles**. The outer intervals in the three columns of each line agree. The single-cap columns include the chosen complete free-plus-repeated comparison on each cap shell.

|End order on both sides|Northern cap only|Southern cap only|Both caps|
|---|---:|---:|---:|
|48000–54999|61880.347|5350.997|13.046130|
|55000–57999|31029.947|2868.543|3.216883|
|58000–59999|27777.906|2573.193|2.553318|
|60000–63999|25400.813|2221.909|1.897700|
|64000–65999|19525.297|2035.386|1.574964|
|66000–68499|8817.706|1144.052|1.520570|
|68500–74999|2377.342|326.218|1.504877|
|75000–89999|70.326|13.576|.422339|

[Directed computation](2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs), commit `90d8562ef5a0da2c254959108d411f47931e97d7`, SHA256 `2de028bba58a3e3d3c1a362ec17a06da85a57dc41672d179b89354b68d4262a9`. [Workflow and original inputs](../../../.github/workflows/exact-nearby-e68-r634-material-cap-reactions.yml), commit `86dcc981521937897d0fa793ca83021e754cb214`. Run 48346825216, job 148456103758, artifact 16305342573 (ZIP SHA256 `d1e50e28ff15121d27d7a162a2e00e8068008174ff47801792e9031c9ec07270`, expires 2026-12-16 16:21 UTC) contains:

- `actual-three-cap-reactions.json` SHA256 `b1111559f7508677507875e3f8cbe66f09accfa8c1424fca07e2e161db981f77`, the 64 material rectangles, both pure and reference states, and all per-band choices.
- `two-complete-cap-price-tables.json` SHA256 `e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829`, the complete 23 R616 thresholds on both wings with all five parts.
- `signed-radial-boxes.json` SHA256 `aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8`, the original 64 signed radial boxes.
- `material-cap-reaction-receipt.json`, with the two original input payload hashes. The actual positive forms are from 48079016666/16176081441, SHA256 `6ee092fe55e31a1cb4f3f19e5f72c106c25d4c01009ccf4b80f3434a27c5cfc1`; the two actual turning symbols are from 48073824027/16174101216, SHA256 `af5e9c34dcc9f9540270818193a6da57b113c0b7ce918d84921903610cb4f09c`.

The actual pull on 2026-12-09 at 16:16:14.046249 UTC returned `86dcc981521937897d0fa793ca83021e754cb214`. The root and topic README blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`. This result estimates the three cap-containing terms. The remaining bare wave, its signed free diagonal and mean, all ordered coupling rectangles, previous exterior inverse, and the three physical controls remain part of the finite matching problem.
