# R150. Full mixed second forcing of the selected tail and a small physical B-height Hessian

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At every strong-interior point of the original SHL.1 domain the complete canonical second forcing of the actual selected tail is less than $2^{-25532000}$ in $Z_{1794}^{[3]}$, per unit product of one normalized physical $L^2$ and one normalized physical Wiener direction. This includes the moving second-seed parameter, the complete nonradial first-parameter response, both chart/state mixed terms and the full nonlinear positive far chart. Its true B-height Hessian is less than $2^{-8754000}$ in $H^{23}$ in those units. All bilateral extensions below are extensions of derivatives on the original strong value domain.

Use [the actual second derivative](R150-nonlinear-selected-tail-second-derivative-with-moving-metric.md), here SS2, [KNJ](R150-nonlinear-selected-small-ordinary-Jacobian.md), [WS2](R150-nonlinear-fixed-input-tail-state-Hessian.md), [CHR](R150-nonlinear-selected-tail-compact-Hilbert-response.md), [PH2](R150-nonlinear-real-principal-counterterm-Hessian.md), and their original source references. In particular [GF](R144-supplement-complete-parameter-forcing-for-the-selected-exact-tail-family.md), [E](R119-supplement-reference-graph-scale-exact-residual-and-angular-smoothing.md), [HL](R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md) and [J](R119-supplement-three-radial-source-jets-four-state-jets-and-1734-loss.md) fix the actual ordinary-source units. Let $u$ denote the physical coordinate at the argument of the body map $M(b,u)=\mathfrak f_{\mathfrak q}(u)$ in GA.13, with $b=2^{524300}\mathfrak q$. Work at a selected height $w$, where $u=w$ in this term, and all needed graph norms through 4000 are $<2^{-49000000}$ in its reference. The other term involves $u=w+l$, $l=\mathcal L_\partial q_\gamma(F_Bw)$, on the positive collar. Both use the same common-reference angular coordinate.

## 1. An explicit second marked metric bound on the genuine source

We first quantify SS2 sections 1–2 in the independent $b$ coordinates. For $1794\le j\le2203$, unit $E_j^+$ state directions and unit $\mathcal P_2$ directions in $b$, the selected ordinary derivatives satisfy
$$
 |D_b M|_j,\quad |D^2_{bb} M|_j,\quad |D^2_{bu}M|_j\ < 2^{25000000}.          \tag{1}
$$
This intentionally wide bound concerns the graph-normalized, physical body source at the selected background. It does not apply the body inverse to any of these three columns.

Details of its constants follow. Keep $g_i=\kappa_i/4096$, $E_i=E_i^\ell$ and $\sup E_i/g_i^2<2^{4416}$. For the scalar-parameter disks of SS2 section 1 all amplitudes of $e^{\pm\Psi}$ are $<2$, $|q_{\rm ph}|<1$, and the absolute angular reference translation difference on any subinterval is $<4$ in standard angle. The latter follows from O.7/K.15 and the two disjoint bump square-root bounds there, including the factor four in standard angle. Each normalized scalar directional derivative of this translation through order two therefore costs $<2^{12}$ by two radius-$1/8$ circles, without evaluating any angular state along a complex translation.

Here is a ledger for the fixed-real-angle coefficient before its real translation. The normalized four local reference states have $H^{20}$ size at most $N_i\epsilon$ (and $N_i$ per unit state direction), with $(j_{\rm cell}+5)N_i\le2^{140} (j_{\rm cell}+5) C_j^{\rm P}$ internally by the neighbor collection in P/L and the declared finite weight at $o$. The same bound on the actual integrated unit, after multiplication by $32(j_{\rm cell}+5)$ or the exterior $2^9$, is $<2^{150} E_i$; removing one duplicate $j_{\rm cell}+5$ uses $E_i=2^{4096}(j_{\rm cell}+5) C_j^{\rm P}$. In particular $N_i\le 2^{512}$ (the exterior weight is $<1$, and internally $C_j^{\rm P}\le 2^{4416-4096}/(j_{\rm cell}+5)$). Vary the four unmultiplied local states on an $H^{20}$ ball of radius $2^{-1024}$. On this ball the two coefficients $d,v-1$ have $H^{20}$ norms $<1$, uniformly in the complex scalar disks. Indeed the $H^{20}$ product constant is $<2^{23}$ by the two-term Fourier convolution and $H^1\to A^0$; the radial multiplier costs $<2$. In P.9, $D-1,J-1$ and $B-1$ have weighted geometric-series ratio $<1/8$ after this constant, and M.8–11 give $|\kappa|\le2^{10}n^2$ on the same complex low ball by the actual scalar contraction. Expansion of the two reciprocals and the square root leaves both stated coefficients below one. They vanish at zero state. Banach Cauchy with radius $2^{-1026}$ for two independent state slots and radius $1/8$ for up to two scalar slots bounds coefficient derivatives of total order at most two by $2^{2100}$ times the physical local slot sizes. For purely scalar differentiated terms reinstate a state factor by integrating the first state derivative along the state segment; allowing even three marks with one state circle and two scalar circles still fits $2^{3100}$. $H^{20}\hookrightarrow C^{18}$ costs $<4$. The speed $\sqrt{Q_\alpha}$ has the pointwise bound $2\sqrt{Q_{\rm ref}}$ on the same disks, so this Cauchy estimate holds with the same integrable majorant for the speed-weighted coefficient. Two physical state slots have at most one additional $N_i\le2^{512}$ beyond the factor already in the integrated unit. The coefficient, its first two parameter/state variations and its needed real angular derivatives thus cost $<2^{4000}E_i$ after integration, before real translation. The coefficient and its spatial derivatives with no state insertion additionally carry the background size when used in the Volterra propagator.

Translation by the real scalar primitive, with first and second scalar derivatives $<2^{12}$, uses at most two extra spatial derivatives. Real composition on the actual $C^{16}$ displacement ball costs $2^{338}$ by P section 3. Each $C^{16}$ product costs $2^{16}$, and the linear Volterra inverse costs $<2$ by that same small-state contraction. Thus a first unit variation of the actual displacement costs $<2^{8000}E_i$. For its second variation the displayed Volterra equation in SS2 section 1 gives a bound $2^{8000} E_i(1+2^{8000}E_i)^2$: this pays both possible state derivatives, both translation insertions, two $C^{16}$ products, the finite sum, the Volterra inverse and the $C^{16}\to H^{16}$ factor $2^8$. Its exponent is $<50000$ after using $E_i\le2^{4416}$. The source at the terminal angle subtracts the original radial translation exactly. Using PH2.(3) now gives
$$
 \|D\mathfrak T_i\|\le2^{8001}E_i,\qquad
 \|D^2\mathfrak T_i\|\le 2^{50001}E_i+2^{16042}E_i^2/g_i .
$$
All joint directions here are measured by the sum of the three normalized norms. Dividing by $\kappa_i$ gives bounds $2^{13000}$ and $2^{60000}$ for the infinite Jacobian and Hessian respectively. The sharper $\|D_p\mathfrak T\|<1/2$ remains the original L.14 bound. The actual fixed-point differentiation yields $\|Dp^*\|<2^{14000}$ and $\|D^2p^*\|<2^{90000}$. Substitution into the individual rows above gives $|D p_i^*|<2^{23000}E_i$, $|D^2p_i^*|<2^{101000}E_i$ using $E_i/g_i\le2^{4416}$. This computation uses the full inverse before taking individual physical rows.

In $(p_i/\kappa_i,2^{34}\mathfrak q_i)$ coordinates the radial scalar $m_i$ has modulus $<1$ on independent radius-$1/8$ direction circles by SS2 section 1, so first and second derivatives cost $<2^8$. Since $2^{34-524300}W_i<1$ and $E_i/\kappa_i<2^{4416}$, the chain rule preserves one factor $E_i/\kappa_i+2^{34-524300}W_i$ even in its quadratic term. With $\kappa_i^{-1}<2^{28}J_j\delta_j^{-1}$, all physical local shift coefficients and their joint derivatives through two have norm at most
$$
 2^{200000} J_j^3\delta_j^{-5}C_j^\# .
$$
Indeed $101000+4416+4096+28+256+32<200000$, including the support-neighbor and product costs; the shallow row instead uses $\kappa_o^{-1}<2^{132}$ and $W_o=1$. For the zeroth-order shift one integrates the first row from the radial reference, or uses GF.19 and the original selected smallness directly. The four scaled bump jets add the $2^{64}$ of GF.19, and one unscaled additional $t$ derivative has its GF.19 $\delta_j^{-3/2}$ multiplier.

For precision about the narrow units in (1), freeze these **already differentiated real** scalar coefficients. On two complex circles $|z_i|=2^{-10000000}$ put
$$
 u(z)=u+z_1h_1+z_2h_2,\qquad
 \Psi(z)=\Psi+z_1\Psi_1+z_2\Psi_2+z_1z_2\Psi_{12}.
$$
Set the $h_i$ equal to zero in a pure $b$ slot. This polynomial has exactly the required mixed metric jet. Evaluate the ordinary expression GF.20 with this artificial radial polynomial and the actual physical state formula (including its holomorphic local mean root). Its $z_1z_2$ coefficient is the desired real mixed source. No complex angular flow, complex principal selector or independently solved tail is used.

Here are uniform bounds for that evaluation. The geometry profile in the last display before the circles, without $2^{200000}$, has supremum $<2^{263300}$ by GF.19/T.C.13 and the neighbor bound there. Thus the variation of the four scaled radial jets of $\Psi(z)$ is $<2^{-9500000}$, and the selected background has its original GF/E smallness. The corresponding graph directions give $\|u(z)\|_{E_j}<2^{-9999996}$ and the same bound at 20. Terms $e^\Psi\mathcal L_0u(z)$ use its actual graph source. The normalized scalar-derivative coefficient of $c_0e^\Psi\Psi_t$ acting on one local state satisfies the GF.22 bound with $200000$ bits added to its original exponent, which is $<2^{500000}$ after the full profile supremum and the fixed factors. The three scaled derivatives of its product retain that bound up to $2^{10000}$ for the fixed binomial factors and the small scaled exponential jets. Thus its entire contribution is $<1$. For the rational quadratic term use E.19 on the $1+|Q_{\rm ref}|$ contribution and the same GF.22 estimate on a $\Psi_t$ insertion. There the extra local state is bounded using $N_i<2^{512}$, or the coarser $\sup C_j^\#<2^{160020}$. The complex local rational expansions are those of E section 6, with $k^j$ controlled by the $2^{-9999996}$ low graph bound even after the physical local weight. The one-high geometric and three radial Leibniz costs are $<2^{655360}$ including the marked scalar in the coefficient. The complete finite connector and the shallow case are bounded by the original $2^{212992}$ shallow cost and $2^{440}$ connector weight; fixed polynomial units and the preceding bounds apply there also. Even adding $500000+10000+160020+655360+212992+440<2000000$ bits before the factor $2^{-9999996}$ leaves this term below one. These estimates use $Q=\bar Q-\Psi_t$ **linearly**, so no two narrow-source ratios are multiplied. Scalar coefficients and the mean root remain on their original denominator branch. In particular a conservative bound for the entire canonical ordinary source on both circles is $2^{1000000}$. Cauchy costs $2^{20000000}$ on the mixed coefficient, proving (1) with room to spare. The first variation uses a single circle. This method bounds the mixed source of the selected graph at $j=1794$ by the input $E_{1794}^+$ direction size even though differentiability was constructed on a larger domain.

## 2. All mixed ordinary terms on the two actual Hilbert responses

Take initially $e,v\in Y$, $\|e\|_2\le1$, $\|v\|_{A^0}\le1$ in normalized units. In particular $\|v\|_2\le1$. At $j=1794,2203$ use GA.13 as the identity
$$
 \mathscr R(G,w)=M(b(G),w)+\mathfrak f_0(w+l(G,w))-\mathfrak f_0(w).
$$
For fixed $w$ the independent label and normalized metric columns of HL.26, WS2 give
$$
 \|b_e\|,\|b_v\|,\|b_{ev}\|<2^{-109400000}.
$$
The second bound with two slots is specifically a Hilbert direction differentiated on the auxiliary Wiener circle, so the second input carries its Wiener norm. At both orders the actual lifted slope and its pure parameter Hessian satisfy
$$
 \|l_e\|_j,\|l_v\|_j,\|l_{ev}\|_j<2^{-56932000}.
$$
For the second use the additional 8-bit circle and S.12: $65536+8+2048+3-57000000<-56932000$. For the mixed height slot HL.36, differentiated in the linear normalized far input, gives
$$
 \|l_{ew}[h]\|_j,\ \|l_{vw}[h]\|_j \le 2^{-56860000}\|h\|_{j+1}.
$$
In fact $\delta b_{j+1}\le2^{-380}\|h\|_{j+1}$ by the physical added trace, all unchanged $b_{j+1}<1$, and $131072+2048+4-57000000<-56860000$ even before this $2^{-380}$ gain. The derivative with a Hilbert direction exists by normal convergence of the marked height series in HL.29–36. The metrics lie off the lift support, so none of these terms differentiates the first-principal selector on the collar.

The terms other than $D^2_{ww}\mathscr R[V_e,V_v]$ are precisely
$$
 M_b b_{ev}+M_{bb}[b_e,b_v]
 +M_{bu}[b_e,V_v]+M_{bu}[b_v,V_e]
 +D\mathfrak f_0(u)(l_{ev}+l_{ew}[V_v]+l_{vw}[V_e])
$$
$$
 {}+D^2\mathfrak f_0(u)[l_e,l_v]
 +D^2\mathfrak f_0(u)[l_e,D_w\mathcal U_\gamma V_v]
 +D^2\mathfrak f_0(u)[l_v,D_w\mathcal U_\gamma V_e],
 \qquad u=w+l.
$$
By KNJ the ordinary canonical $D\mathfrak f_0$ has norm $<2$ at these points. WS2 gives its second derivative bound $8\,2^{2097152}$ times the sum of the two low-high products and $\|D_w\mathcal U_\gamma V\|_j\le2\|V\|_j$ on this selected ball (its proof uses only $W_j$ and the S.14 moment at $j+1$). All $V$ needed through $j+1\le2204$ have actual norm $<2^{14371177}$ by KNJ. Thus every displayed mixed term is $<2^{-39000000}$, including the finite sums after a further 5-bit widening to $2^{-38999995}$ for their sum. For example the widest body-metric exponent is $25000000-109400000+14371177<-70000000$, the widest mixed lifted Jacobian exponent is $1-56860000+14371177<-42000000$, and each differentiated-body product exponent is at most $2097152+6-56932000+14371177<-40000000$. At $j=1794$ KNJ bounds the remaining state-state term by $2^{-25533000}$. At $j=2203$ repeat precisely WS2 section 2 with $t_{2203}<14346209$, $L'_0=2^{-40154782}$ from KNJ and $W_{2203}<2^{-49000000}$; its exponent is at most $10485800+3+14346209-40154782<-15322000$. This proves the complete canonical bounds
$$
 |C_G(e,v)|_{1794}<2^{-25532000},\qquad |C_G(e,v)|_{2203}<2^{-15321000}.       \tag{2}
$$
No use is made of an isolated source being individually in the range of the full linearization.

On these full actual tangents the physical ordinary second source is precisely $\Pi_{A_W}C_G$. Indeed $\mathfrak f=0$ and $D_{\rm total}\mathfrak f=0$ at the selected base and tangents, so all other projection derivatives cancel in the full sum, not in its separate terms. A conservative three-broken-jet bound for this projection is $2^{524288}$. To check it, J.9 bounds the three scaled jets of $q_{\rm ph}$ by $2^{4096}$ (internally by its logarithmic identity and on the connector by its finite comparison). The small metric perturbation has the GF.19 scaled scalar jets. The four true state jets are bounded by E.3, the metric exponentials and M.9–13; with the selected graph below $2^{-47000000}$ even the original local factor $2^{160020}$ and three scalar radial factors $2^{4096}$ preserve the strict pointwise gates. In $A_W=J D^{-3/2}$ and its three scaled derivatives the geometric-series/product/mean-root fee is less than E section 6's $2^{524288}$ even at angular order 8192. Here only the low angular pairing is needed: the three derivatives of the rational factors and the implicit scalar root cost at most $2^{65536}$ each in total at angular order 2, since at most three marked radial factors of $2^{4096}$ occur, all real $B,D,J$ denominators are $>1/2$, and M.10 gives $\langle A_W\rangle>3/4$. Thus the scaled $L^2$ angular norms of the first three jets of $A_W$ are bounded by $2^{65536}$. The three jets of the scalar reciprocal of its mean cost at most $2^{196620}$ by the ordinary third derivative formula. The product with the scalar pairing and its three binomial sums costs $<2^{262200}<2^{524288}$. This proves the asserted projection bound also for arbitrarily large canonical source directions. Off shell the complete WS2 projection Hessian remains necessary.

Finally (2) and SS2.(7) imply
$$
 \|D^2w_G[e,v]\|_{20,c}<2^{-8754000},\qquad
 \|D^2w_G[e,v]\|_{469,c}
 \le 2^{1+16777216-15321000}+2^{1+71303172-25532000}.
$$
The true fixed $B$ trace therefore obeys $\|D^2 f_B[e,v]\|_{H^{23}}<2^{-8754440}$, as well as the corresponding $2^{-440}$ times the displayed high bound into $H^{472}$. These inequalities on the dense original strong directions extend the bilinear responses uniquely to $L^2\times A^0$ (and the exchanged slots by symmetry). They do not enlarge the nonlinear value domain. The ordinary holonomy mean has been paid; the independently prescribed outer means, span, waist and world geometry have separate equations.
