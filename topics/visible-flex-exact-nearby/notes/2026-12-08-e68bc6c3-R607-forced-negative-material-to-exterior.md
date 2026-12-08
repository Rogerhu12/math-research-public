# Volume loads on the complete negative band and the true exterior traces

At the particular [R607 rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), a source at any material time on the negative band acts on both exterior traces. For each observing end, start from zero Cauchy data at the opposite end, propagate every volume impulse up to the observation circle, and read forward conormal minus the full positive-wing Poisson conormal on the arriving height. Use the actual R609 label and the R616 half weights. The observation is restricted to \(|j|\ge J\); all intermediate orders of the wave and its positive wing are retained. The cut map may have the admitted perturbation of norm at most \(10^{-8}\).

For a source \(\ell_0-\partial_t\ell_t-\partial_\theta\ell_\theta\), each slot may be an arbitrary function of material time with material angular support \(|j|\le354\), including zero. The input norm is the \(L^2(dt\,d\theta/(2\pi))\) norm of the three slots together. The second pair of columns instead uses the actual *unprojected* bulk density \(w^2FW^{-3/2}\) on the whole negative band.

| Exterior threshold \(J\) | Three slots S | Three slots N | Actual Gauss S | Actual Gauss N |
|---:|---:|---:|---:|---:|
| 65536 | .342541 | 3.295230 | \(4.567\,10^{-14}\) | \(4.394\,10^{-13}\) |
| 73728 | .000336174 | .003497832 | \(4.482\,10^{-17}\) | \(4.664\,10^{-16}\) |
| 81920 | \(3.282\,10^{-7}\) | \(3.691\,10^{-6}\) | \(4.376\,10^{-20}\) | \(4.921\,10^{-19}\) |
| 98304 | \(3.091\,10^{-13}\) | \(4.053\,10^{-12}\) | \(4.120\,10^{-26}\) | \(5.403\,10^{-25}\) |
| 114688 | \(2.875\,10^{-19}\) | \(4.389\,10^{-18}\) | \(3.833\,10^{-32}\) | \(5.852\,10^{-31}\) |
| 131072 | \(2.650\,10^{-25}\) | \(4.706\,10^{-24}\) | \(3.533\,10^{-38}\) | \(6.274\,10^{-37}\) |

At \(J=131072\) the separate complete negative-band **direct physical parameter columns** have the following bounds. The northern polar homothety and volume sources on either positive wing belong to the corresponding positive subproblem. The [whole-positive proof](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md) prices its weak and cut loads. A source in the opposite positive wing can also generate incident data at the initial turn. It enters the full shooting construction through the separate incoming Cauchy operator.

| Negative-band physical column | South exterior | North exterior |
|---|---:|---:|
| \(16\dot\eta=1\) | \(8.524\,10^{-28}\) | \(1.514\,10^{-26}\) |
| \(\dot\kappa=1\) | \(1.457\,10^{-29}\) | \(2.588\,10^{-28}\) |
| \(\dot\xi=1\), with held field \(dA_3\) | \(8.421\,10^{-31}\) | \(1.496\,10^{-29}\) |

By adjunction, testing the transposed full wave with a unit exterior vector and the associated true positive-wing boundary condition gives the same three-slot bound for the material \(P_{354}\) projection of its value and both weak derivative slots in \(L^2\) on the entire negative band. Incoming free boundary data, contact terms between two nonzero time-derivative loads and the two gauges have their own rows as in [R615](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md).

## A common varying angle

Use the physical period \(2\pi/3\). Write \(Q=-wC/\sqrt W,\ q=\langle Q\rangle,\ x_\theta=Q/q,\ c=-M/C,\ b=x_t+c x_\theta,\ z=\sqrt{-k}\), with any smooth real origin for \(x\). Then
\[
 q'/q=\langle H\rangle_Q,\qquad b_x=H-\langle H\rangle_Q,\qquad v=z/q .
\]
These identities follow by differentiating \(Q_t+(cQ)_\theta=HQ\). Both characteristic velocities \(b\pm v\) have the same angular derivative. The real weighted mean belongs to the range of real values of \(H\) at that time. On each closed time cell of the [R592 calculation](2026-12-07-e68bc6c3-R592-forty-seven-complex-domain.py), the entries \(d_-,d_+\) bound the real part on the whole complex angular circle. Its two sums are \(\sum dt\,[-d_-]_+<.255926759\) and \(\sum dt\,[d_+]_+<.006101509\). Add twice the R609 pointwise difference .0017 over length \(T<1.561\), including the aligned-time allowance. Thus for either direction in time, through any number of switches,
\[
 \int D<.267335669,\quad
 D=[\sup\Re H]_++[\sup(-\Re H)]_+,\qquad
 |\Im x(t)|\le|\Im x(s)|e^{\int D}.
\]
Indeed integrate \(\Re b_x\) vertically from the real circle. This is a bound before switching, obtained from cell envelopes. From the [actual reciprocal density enclosure](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md), \(|1/Q|<1.976(1.000230)\). Integrating \(q'/q\) from \(q_N\in(.919527,.919528)\) gives \(.9115114888<q<1.190871837\). Therefore \(|\theta_x|<2.353704\), and on initial \(x\)-width \(r=.000759\) the physical ordinate is less than .001786462. This inverse exists by continuation from the real circle and the reciprocal derivative bound, strictly before the physical width .00235 is reached.

Let \(Y\) be material height and \(P\) the conormal density in \(x\). The shifted physical conormal includes \(\ell_t\) as in R615. In curvature angle the equation is
\[
 D_bY={wW\over q}P+\Gamma_y,\quad
 P_t=-\partial_x\left(bP-{z^2\over qwW}Y_x\right)-V_\Phi Y+\Gamma_P,\quad
 V_\Phi={q\over Q}(-2z^2+3w^2F/W)W^{-3/2},
\]
\[
 \Gamma_y=-a\ell_t,\quad
 \Gamma_P=(q/Q)\ell_0+\partial_x(c\ell_t-\ell_\theta),\qquad
 a=W^{3/2}/(-C),\quad D_b=\partial_t+b\partial_x .
\]
The source slots on the right are composed with \(\theta(t,x)\). The positive-wing jump observes the shifted conormal, with its distributional endpoint convention. The formula extends from smooth interior loads by \(L^2\) continuity on this one-sided graph. No point trace of an arbitrary \(L^2\) coefficient is required.

## Central evolution

Remove depth \(d=.00014\) at each end. Put \(m=z/(wW)\), \(D_\sigma=D_b-\sigma v\partial_x\) and \(U_\sigma=(P+\sigma mY_x)/\sqrt m\), with the positive square-root branches. Direct differentiation using \(v_x=0\) gives the homogeneous system
\[
 D_\sigma U_\sigma=-b_xU_\sigma-\tfrac12D_{-\sigma}\log m\,U_{-\sigma}
                     -V_\Phi Y/\sqrt m,\qquad
 D_\sigma Y=v U_{-\sigma}/\sqrt m .
\]
Put \(u_*=\max(\sup|U_+|,\sup|U_-|),\ y_*=\sup|Y|\) on the admitted characteristic domains, with positive constant \(\lambda=1.11\). Use \((u_*^2+\lambda^2y_*^2)^{1/2}\). The real exponent of the scalar integrating factor for \(-b_x\) costs \(\int D\). The other entries enter in absolute value. Iterating the two characteristic integrals therefore covers all off-diagonal returns, with the same total time exponent. Reversing time does not change the bound. A volume impulse gives \((\Gamma_P\pm m\partial_x\Gamma_y)/\sqrt m\) in the two traveling components.

The [actual curvature variation](2026-12-08-e68bc6c3-R617-explicit-optical-impulse.md) gives \(z_\mathrm{sw}<.396\) and negative variations of \(\log z\) in the inward coordinates below .933661 and .3501011. At the two interfaces \(z^2\ge(20.35,2.1964)d\). On each half use \(\int|(\log z)'|=\log(z_\mathrm{sw}/z_\mathrm{in})+2\int[-(\log z)']_+\). In total this gives less than 7.695. On the complete central interval \(z\ge z_c=\sqrt{.000226}\) by the actual clipped clock outside depth .000145 and \(z^2\ge2\,\mathrm{dist}\) on the remaining collars. Also \(z<.961,\ |u|<1.003,\ .89<w<1.726\).

The two exact identities
\[
 D_b\log W=-2p(k/w^2+F/W)/C,\qquad
 W_\theta=-2(pM+v_\theta C)
\]
follow by differentiating \(W=2v_{\rm field}-(p^2+v_\theta^2)/w^2\); the \(v\) in the transport speeds denotes \(z/q\). On physical width .005 the actual R608 enclosures give \(\Re W>.612,\ |W|<7.278,\ -\Re C>.242,\ |M|<1.477,\ |p|/w<1.531,\ |v_\theta|/w<.708\). On the characteristic contours \(\int\sup |F|<4.014875\,10^{-8}\) by the [time-resolved, full angular Gauss bound](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md), since \(3|\Im\theta|<.0054\). For a sharper integrated price, the original R592 metric estimate was formed by multiplying the following positive sum by \(e^{I_+}\ge1\):
\[
 45.458+\int(1.2351\,A_{\rm conf}+|g'|A_{\rm grad})<51.239937 .
\]
See the actual [coefficient calculation](2026-12-07-e68bc6c3-R592-forty-seven-complex-variation.py). The conformal slot contains \(2w(|M/C|+z|1/Q|)/\sqrt{|W|}\) with nonnegative other terms. The actual [R609 coefficient transfer, §3](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) permits \(A_{\rm conf,new}\le1.003\,A_{\rm conf,old}+.00003\) on these contours. Include the aligned time Jacobian \(1.00000001\). Hence \(\int A_{\rm conf,new}<4.695443\). The same comparison gives \(\Re W>.64763,\ |W|<7.011,\ |p|/w<1.516,\ |v_\theta|/w<.516\). Add the two contributions to \(D_{-\sigma}\log W\) before charging their common \(M/C,z/Q\) terms. With \(z_*=.961\),
\[
 \int (|D_b\log W|+v|(\log W)_x|)
 \le {z_*\,1.516\over .89}\int A_{\rm conf,new}
 +{2z_*\, .516T\over\sqrt{.64763}}
 +{2(1.516)\sup|1/Q|(1.726)^2\int|F|\over .64763^{3/2}}
 <9.609879 .
\]
In particular \(u_*,y_*\) are dominated by the positive two-component Volterra system with diagonal entries \(a_*=|\Re b_x|+\tfrac12\sup|D_{-\sigma}\log m|\) and zero, and off-diagonal entries \(B=\sup|V_\Phi/\sqrt m|,\ C=\sup|v/\sqrt m|\). Take the maximum over the two signs in \(a_*\). This scalar comparison follows by iteration along each of the two characteristics; the time-only majorant then applies to their suprema. The Euclidean logarithmic norm for \((u_*,\lambda y_*)\) costs at most \(a_*+(B/\lambda+\lambda C)/2\). The regular term in \(B\) has integral at most \(\sup(q\sqrt{z_*}/\sqrt{.89\cdot.64763})\int A_{\rm conf,new}<7.220126\). Meanwhile \(\int C\le T\sqrt{z_*\,1.726\cdot7.011}/\inf q<5.840000\). The residual in \(B/\lambda\) has integral at most \(3(\sup|q/Q|)\sqrt{1.726}(1.726)^2\int |F|/(\lambda\sqrt{z_c}\,.612^2)\). Adding it in full, the regular off-diagonal price and \(\int D+(7.695+1.003T+9.609879)/2\) costs less than **16.196147**, using the unrounded factors. The central multiplier is below \(1.081178\,10^7\). Converting the input maximum norm to the two-component Euclidean norm costs \(\sqrt2\), once.

## Two genuine turning layers

On a short layer follow the \(b\)-flow and pull back conormal as a density. The flow Jacobian and its reciprocal cost \(B<1.010289\) by \(|b_x|\le2(1.003\cdot8.218+1.726\cdot1.531\cdot.14/.612)/.242\). Its angular ordinate growth still uses the real exponent \(\int D\). In these coordinates the equations are \(Y_t=A\ell,\ \ell_t=\partial_x(z^2D_0Y_x)-VY\). The three coefficient bounds are \(A_c=Bw_{\max}W_{\max}/q_{\min},\ D_c=B/(q_{\min}w_{\min}W_{\min})\) and
\[
 V_c={B q_{\max}\sup|1/Q|\over W_{\min}^{3/2}}
          (2Kd+3w_{\max}^2\,.14/W_{\min}).
\]
Use \(K=20.573/2.288,\ W_{\max}=2.2,\ W_{\min}=.53/.94\) south/north on physical width .0024 from the [actual root comparison](2026-12-08-e68bc6c3-R607-wide-joint-feet.md). Integrate \(q'/q\) locally from the actual root mean to bound \(q_{\min},q_{\max}\) as in the source. Other radii and the whole signed \(V\) use the same [root system](2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.md).

In the norm of \((\lambda_eY,\rho_eY_x,\ell)\) take \(\lambda_e=\sqrt{V_c/A_c},\rho_e=\sqrt{KdD_c/A_c}\). The zeroth and differentiated rows cost \(k_0=\sqrt{A_cV_c}\), \(k_1=\sqrt{A_cKdD_c}\). Derivatives act on the *products* \(A\ell,z^2D_0Y_x\). Divide an available strip loss \(\delta\) evenly among the \(j\) differentiations in the ordered product of degree \(j\), and use \(j!\ge(j/e)^j\). The resulting series costs at most 4 when \(ed(k_0+k_1/\delta)\le.75\). The necessary losses \(\delta_e=ed k_1/(.75-ed k_0)\) are below .000056457/.000015512. Conversion from the straightened circle at either endpoint of the step multiplies its loss by at most \(B\). Composing the actual ordinate changes and losses leaves final curvature width
\[
 r e^{-\int D}-B(\delta_S+\delta_N)>.00050824195 .
\]
The coefficient contours stay inside the original .00235 physical domain even with the local \(B\) enlargement. This construction applies also to any substage inside a single layer. It does not divide by \(z\) at a root.

At the two interfaces set \(m_-^{1/2}\le|\sqrt m|\le m_+^{1/2}\) from \(Kd\), the two lower slopes and the actual \(w,W\) boxes. Transfer from a source layer into the center costs at most \(4\max(\lambda/\lambda_e,B(m_-^{-1/2}+m_+^{1/2}/\rho_e))<52.077/114.285\); terminal transfer into a layer costs \(4\max(\lambda_e/\lambda,\rho_e/m_-^{1/2},m_+^{1/2})<4.972/2.792\). A source starting in the same terminal layer may instead use the direct factor 4. The source takes the larger admissible bound at each stage. It keeps \(Y_x\) in the propagated state, so the full positive map can test its arrived height without a further Cauchy loss.

## Injection, Fourier tails and the Poisson read

Write \(g_y,g_p,g_x\) for the three instantaneous bounds on \(\Gamma_y,\Gamma_P,\partial_x\Gamma_y\). In the center the injected norm costs \(\max(\lambda g_y,\max|m|^{-1/2}g_p+\max|m|^{1/2}g_x)\). In a layer it costs \(\max(\lambda_eg_y,g_p,\rho_e g_x)\), before the indicated transfers. For the three finite angular slots let \(n=3N,\ N=354,\ T_\theta=2.353704\,r,\ S=\sqrt{2N+1}\exp(n T_\theta)\); this last factor bounds point evaluation for the normalized material \(L^2\) norm. Put \(i=\sup|q/Q|\), \(g=.005-T_\theta,\ a_0=\sup w|W|\sup|1/Q|,\ a_1=7.278^{3/2}/(.242g),\ c_0=1.477/.242,\ c_1=c_0/g\). Then
\[
 g_y\le Sa_0,\qquad
 g_p\le iS\sqrt{1+(c_1+nc_0)^2+n^2},\qquad
 g_x\le iS(a_1+na_0).
\]
Apply Cauchy–Schwarz in time, contributing \(\sqrt T\). For the full actual density use only the pressure slot with integrated magnitude \(i(1.726)^2 \int\sup |F|/.612^{3/2}\). For an analytic parameter triple \((p_t,p_\theta,p_0)\) from the [actual parameter columns](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) use
\[
 g_y=a_0p_t,\quad g_p=i[p_0+(c_0p_t+p_\theta)/g],\quad
 g_x=i\,7.278^{3/2}p_t/(.242g).
\]
Here Cauchy differentiates each full product on its admitted strip. The compact control has support length below .0141661; the computation uses .014166, since the closed certified support \([6.215780,6.229946]\) has exactly that length. The other two columns use the full length \(T\).

**A physical analytic multiplier on the three slots.** The same bound accepts an \(L^2_tL^2_\theta\) triple \(f=(f_1,f_2,f_3)\) supported in \(P_{354}\), with rows \(\ell_t=A_tf,\ell_\theta=A_\theta f,\ell_0=A_0f\) before the wave. Write \(d_t,d_\theta,d_0\) for vectors of componentwise moduli of the rows on physical width .005 and \(a_*=7.278^{3/2}/.242\). With the same \(n,S,i,g\), use
\[
 g_y=Sa_0\|d_t\|_2,\quad g_p=iS[\|d_0\|_2+(n+1/g)\|c_0d_t+d_\theta\|_2],\quad
 g_x=iS(na_0+a_*/g)\|d_t\|_2.
\]
This bounds the derivative of each full analytic coefficient by Cauchy and the derivative of each physical input by its finite frequency. Products are retained before propagation. In particular let \(f=(h_t,h_\theta,h)\) for any \(h=P_{354}h\), normed by its material \(H^1\) energy. The actual compact type-fixed differential has the coefficient moduli
\[
 d_t=(D,S_1,0),\quad d_\theta=(S_1,G,0),\quad d_0=(0,0,V),\qquad J_0=.612^{-3/2},
\]
\[
 (D,S_1,G,V)=J_0(12.252,1.477,8.218+.14/.242,\;
 2(.961)^2+3(1.726)^2(.14)/.612).
\]
These follow from \((-CJ,MJ,-(X-F/C)J)\) and the true potential on the negative band. Thus for the **complete products** in the distributed field row the two exterior reads at \(J=81920,98304,114688\) cost respectively \((8.726\,10^{-6},9.813\,10^{-5})\), \((8.217\,10^{-12},1.078\,10^{-10})\), \((7.642\,10^{-18},1.167\,10^{-16})\). This also applies when the slots are independent; it requires no radial second derivative of \(h\). When both fields in a symmetric pairing are actual homogeneous solutions, the separate boundary Green identity remains available.

Finally write \(s=.000284/.000281\) for the southern/northern contour in the optical period \(2\pi/3\). From the [four-head, full-tail conjugacies](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.md), the curvature ordinate of \(\psi(3x_{\rm label})/3\) on either contour is bounded by \(s\sup|\psi'|\), with the local derivative below 1.774240/1.282310. Both fit .00050824195. If \(L\) bounds the terminal layer norm, the label height, its derivative and conormal density cost
\[
 h=L/\lambda_e,\qquad h'=\sup|\psi'|BL/\rho_e,\qquad
 p_\psi=\sup|\psi'|BL .
\]
There is no extra curvature-density factor in \(p_\psi\) because \(P\) is already density with respect to the instantaneous curvature angle. Write \(l,k_t,M_U,m_e,C_{\rm can}\) for the complete positive-port constants in that proof at the same \(J,s\), with \(C_{\rm can}\) the coefficient before the Fourier exponential. The full half-weighted price is bounded by
\[
 e^{-3Js}\left[M_U C_{\rm can}
  \sqrt{(l^{-1}+l/3)h^2+k_t l^2(h')^2/12}+
  (3/2)^{1/3}\,1.05\sqrt2\,(3J)^{1/6}m_e\,p_\psi\right].
\]
The first term solves the entire target positive problem with the arrived scalar height. The second observes the transported conormal in the same label. Both retain the real Frobenius weights, including the slope coefficient of the normalized energy read. The [Q160 source](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.mjs) pins the previously verified whole positive operator and exposes its undamped multiplier before applying this exponential. It returns each upper endpoint as an integer mantissa times a power of two, including outputs smaller than the fixed grid.

The source also returns `incident` for zero initial height and incoming conormal density of supremum norm one on curvature width .000759 at the opposite turn. It needs no time-integration factor. This is the interface for a separate incoming forced positive wing.
