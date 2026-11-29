# R150. The actual fixed-input tail residual has a tame second state derivative

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At each admitted physical curvature input $\gamma$ on SHL.1, freeze its actual 94-step second parameter, and keep the first parameter as its actual nonlinear function of the state. The canonical body residual at that input has a continuous second Fréchet derivative in the state, including the far boundary chart. The state-state contribution to the second *selected* ordinary forcing, evaluated on two actual Hilbert responses, is less than $2^{-7000000}$ at the source order 1794 needed in the low inverse. No second derivative of the selected state with respect to $\gamma$ is assumed.

Use [the real principal Hessian](R150-nonlinear-real-principal-counterterm-Hessian.md), [the selected Hilbert response](R150-nonlinear-selected-tail-compact-Hilbert-response.md), [E](R119-supplement-reference-graph-scale-exact-residual-and-angular-smoothing.md), [S](R119-supplement-nonlinear-far-boundary-straightening-and-complete-graph-Nash.md), [GF](R144-supplement-complete-parameter-forcing-for-the-selected-exact-tail-family.md) and [HL](R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md). Write $\mathcal F_\gamma(w)=\mathfrak f(\mathcal U_\gamma(w))$ for the nonmean source with the exact mean reconstruction. Graphs require the actual radial residual in addition to the four-state norm.

## 1. The second variation exists in the actual weighted ordinary source space

Use the radial reference at the fixed selected second parameter. The metric shift is $\psi=\sum_i\psi_{1,i}(m_i(p_i^*(u))-m_i(0))$ as in E.11. The real principal Hessian gives $|D^2p_i|\le2^{45}B^3 E_i$ on $\mathcal D_{20}$ unit directions, $B<2^{4416}$. Here $E_i=E_i^\ell$ of L.11. P.3 and a Cauchy circle of radius $\kappa_i/2$ in the original scalar $p_i$ disk give $|m_i'|\le2^{-18}/\kappa_i$ and $|m_i''|\le2^{-17}/\kappa_i^2$. The first-principal estimate L.16 gives $|Dp_i|\le2^{4512}E_i\epsilon$ on these directions. Since $E_i/\kappa_i\le B$, the two terms in $D^2m_i$ therefore give
$$
 |D^2(m_i\circ p_i^*)|\le2^{14000} E_i/\kappa_i.
$$
The constant $14000$ bounds both $45+3\cdot4416$ and $2\cdot4512+4416$, with room for their sum. Internally $\kappa_i^{-1}\le2^{28}J_j\delta_j^{-1}$, so the profile for $D^2\psi$ is bounded by $2^{19000}J_j^2\delta_j^{-1}C_j^\#$, using the same finite support-neighbor collection as L.17/E.18. Even the six-neighbor factor $2^{256}$ fits $14000+4096+28+256+8<19000$. The exceptional shallow row is finite and retains $\kappa_o^{-1}<2^{132}$. The four scaled broken bump derivatives and the one additionally unscaled $t$ derivative have exactly the respective multipliers of E.18. The latter is bounded by $2^{64}\delta_j^{-3/2}$ times the displayed profile on normalized directions. This gives two continuous metric derivatives on every fixed finite group of cells without differentiating a moving interface.

Here are details of passage from finite cells to a Banach second derivative. Use E.16–17 in $Z_s^{[3]}$ and differentiate after subtracting the fixed linear $\mathcal L_0u$. On finitely many cells the ordinary weighted graph operations are $C^2$: state jets are bounded linear readouts, the implicit scalar holonomy root has its uniformly nonzero M.9 denominator, the rational products use their convergent local power series, and the actual scalar principal rows are $C^2$ by the preceding result. This holds at any $20\le s\le8192$ with the original low gate and the imposed high graph norm finite (use its intersection with $E_{1856}$ when $s<1856$). The following are the tail controls on a bounded set of backgrounds and two direction unit balls in that domain.

* The graph term $(e^\psi-1)\mathcal L_0u$ and its first two derivatives contain one of $\psi$, $D\psi$ or $D^2\psi$ with its scaled jets. The factor $J_j^2\delta_j^{-1}C_j^\#$ tends to zero: from GF.19, GA.12 or the explicit $C_j^\#\le2^{256}2^{200}h_j^{-5}\zeta_j/(\mu_j\delta_j^2)$, it is bounded by a constant times the stronger decaying $J_j^3h_j^{-10}(\zeta_j/\mu_j)\delta_j^{-57/2}$ in the deep range. Use the $Z_s^{[3]}$ graph term for $\mathcal L_0$ at the actual linear state or direction.
* The scaled $c_0e^\psi\psi_t(k_0+U_0)$ and its two derivatives contain $\psi_t$ or a derivative thereof and a state or direction. The second inequality of E.19 has the same profile with the new constant above when the corresponding two low directions replace the original $\epsilon^2$. The deep-layer exponent is $102-10/256>0$.
* Every twice differentiated rational remainder in E.15 has at least two factors of local state, first direction or second state variation, counted with multiplicity. In particular its degree-two part after two state variations still contains two direction factors carrying the physical $C_j^\#$, even when the background vanishes. The mean root is a convergent implicit power series with its constant and linear nonmean-state terms zero. Differentiating its scalar coefficients in $\psi$ preserves these factors. Repeated Leibniz leaves the first E.19 profile with deep exponent $103-10/256>0$, or a smaller profile when extra factors are retained. In the convergent series two marked derivative slots cost at most $k^2$ in degree $k$; the low gate in E.10 dominates $k^{8192+2}$ by its geometric margin. These estimates concern complete sums and all three ordinary broken radial jets.
* For the full mean, use $\mathfrak F=\Pi_{A_W}\mathfrak f$, $A_W=JD^{-3/2}$. At zero state $A_W=1$. Every term in its state-dependent part or its first or second variation has a local small state or direction factor with the $C_j^\#$ profile, also after normalized radial differentiations. Acting on $\mathcal L_0u$ the constant projection correction vanishes by its actual nonmean property. Hence the nonlinear part of the full mean projection also vanishes uniformly on the deep tails, including its first two derivatives. Angular means require the genuine scalar pairings, not a high derivative of a scalar.

Thus the cell-output cutoffs of the nonlinear parts and their first two derivatives converge uniformly in the original weighted norms on these bounded sets. Integrating the finite derivative identities along local segments proves $C^2$ in the Banach spaces without a density assumption on a highest radial supremum. The ordinary holonomy-mean Hessian includes $\Pi D^2\mathfrak f$, each of the two $D\Pi D\mathfrak f$ terms, and $D^2\Pi\,\mathfrak f$. The last term vanishes on exact backgrounds. The normalized far chart is $w+\mathcal L_\partial q_\gamma(F_Bw)$. Its full series and its first two marked series converge in the indicated order by S.12–16: S.14 pays the four additional degree moments, far slope $H^{s+2}$ consumes the original physical trace $H^{s+3}$ and the $\gamma$ datum is held fixed in its allowed $H^{8193}$ ball. This proves the asserted twice differentiable composite at fixed $\gamma$. The independent additive height and prescribed charges retain their original outputs.

## 2. Quantitative tame cost on the actual two response directions

At the selected height $W_j=\|w_\gamma\|_{E_j^+}<2^{-49999998}$ through 4000 in its actual reference. Put $s=1794$, $H_i=\|h_i\|_{E_s^+}$ and $l_i=\|h_i\|_{E_{20}^+}$. Let $S_{12}=H_1l_2+l_1H_2$. First a diagonal estimate of the form $\|D^2T[h,h]\|\le 2K(lH+G l^2)$ implies
$$
 \|D^2T[h_1,h_2]\|\le 2K(S_{12}+2G l_1l_2)
$$
by normalizing the two directions to $l_i=1$ and polarizing with their sum and difference; zero directions are immediate. This step is made only after the actual second derivative is proved.

At the selected point $\|u=\mathcal U_\gamma w_\gamma\|_{E_j}<1$ for $j\le4000$ by GF.11. E.25 applied to its actual Taylor remainder, followed by the diagonal limit and the preceding polarization with $G=1+\|u\|_s\le2$, gives $\|D^2\mathfrak f[a,b]\|_{Z_s^{[3]}}\le 8\,2^{2097152}(\|a\|_s\|b\|_{20}+\|a\|_{20}\|b\|_s)$ for the canonical nonmean residual.

For clarity, the two factors of the nilpotent chart are bounded as follows. In S.14 the first marked series for the pure-height subfamily has one remaining height factor, and in the mixed subfamily every term keeps $\epsilon_L$. In the second marked series the pure term requires no background height. Assign the single high input to a direction or to an unchanged background in these same sums. With $K_\partial=2^{6291456}$ this yields on the selected set
$$
 \|D\mathcal U_\gamma h\|_j\le 2\|h\|_j,\qquad
 \|D^2\mathcal U_\gamma[h_1,h_2]\|_s\le 16 K_\partial S_{12}.
$$
Indeed the first correction costs $K_\partial[(W_{20}+\epsilon_L)H+(W_j+\epsilon_L)l]$ up to a factor 4. Both coefficients are $<1/16$ after that factor for $j=20,s$. The second correction, before dropping its low-low term, costs at most $4K_\partial[S_{12}+(1+W_j)l_1l_2]$: one high in a direction supplies $S_{12}$, one high on an unchanged slot gives the latter term. S.14 includes its factorial and physical normalization fees and S.15 already includes the high $\gamma$ norm times the screening and lift in these constants. $W_j<1$ and $l_i\le H_i$ imply the stated bound. The identical bound at order 20 uses $S_{12}=2l_1l_2$ there.

The full state Jacobian at $u$ satisfies GF's inequality before GF.29, $2^{4194304}[\|v\|_s+(1+\|u\|_s)\|v\|_{20}]$. Now take the actual chain rule
$$
 D^2_{ww}\mathcal F_\gamma[h_1,h_2]
 = D^2\mathfrak f[D\mathcal U_\gamma h_1,D\mathcal U_\gamma h_2]
       +D\mathfrak f[D^2\mathcal U_\gamma[h_1,h_2]] .
$$
The first term costs $32\,2^{2097152} S_{12}$ and the second at most $48\,2^{4194304}K_\partial S_{12}$. In the second use $2l_1l_2\le S_{12}$. Thus the complete canonical source of this partial Hessian is bounded by $2^{10485800}S_{12}$. This avoids paying three copies of the high boundary constant on both directions simultaneously.

For $h_i=V_\gamma e_i$ use the actual common norm bound $L_0=2^{-31222782}$ at 20 and $L_1=2^{23303175}$ at 2204. At 1794 complete graph interpolation gives the exponent $(-31222782\cdot410+23303175\cdot1774)/2184<13067076$. Each conversion to the selected reference costs $<2$. Therefore
$$
 |D^2_{ww}\mathcal F_\gamma[V_\gamma e_1,V_\gamma e_2]|_{1794}
 \le 2^{10485800+3-31222782+13067076}\|e_1\|_2\|e_2\|_2
 < 2^{-7000000}\|e_1\|_2\|e_2\|_2.
$$
This is a numerical upper bound on a full angular, three-radial-jet, **nonmean-coordinate** ordinary source. Its full physical mean has the exact projection formula in section 1. The formula does not impose an independent prescribed mean or height as zero.

Two other actual second-variation inputs are available now. On the auxiliary complex ball $\|G\|_{A^0}\le1/64$, HL.17–26 apply to the differentiated seed as an operator in a Hilbert direction; the cap module HL.8 and the mixed far bound still hold there. The sharper exponent in HL.26 is $-110397714$. A normalized Wiener direction circle of radius $1/256$ about $\|G\|\le1/128$ fits strictly inside. Operator-valued Cauchy yields $\|D^2_G\mathfrak q[e,v]\|_{\mathcal P_2}\le2^{-110397706}\|e\|_2\|v\|_{A^0}$. In the same way, at fixed $F_Bw$, the separated full slope in section 1 of the Hilbert-response result has $\|D_G p(e)[v]\|_{H^{s+2}}\le2^{65544}\epsilon_L(1+b_{s+1})\|e\|_2\|v\|_{A^0}$ through $s=3998$. These two mixed topologies are stated in normalized units; two arbitrary Hilbert inputs were not used in Cauchy's formula.

To infer a second derivative of the selected tail itself still requires the mixed source $D_{\gamma w}$ and the ordinary $D_{\gamma\gamma}$ including the nonradial principal dependence on the varying second design parameter. Their total must be received by the same a priori inverse, alongside the fixed-state term above. Ordinary mean, world endpoints, and the core do not close from this partial Hessian.
