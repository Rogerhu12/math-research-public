# Exact angular-mean propagation on the four-mode meridian

On the [four-mode nonlinear radial zero](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) with its [true characteristic labels](R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md), take the angular mean **at fixed optical time** \(0<s<S\). The angular period in \(x\) is \(2\pi/3\). The full wave admits a reference propagation by independent one-dimensional equations for every \(n=3j\), including zero. In the three variables below each remaining coefficient has zero angular mean. Along every causal path, with any changes among the three characteristic velocities, the integral of the maximum absolute row or column sum of the entire remaining matrix is **less than 30.875**. This bound prices the first-order equations in their stated variables. Their time propagator, Frobenius traces, and external weights enter separately when using them in the matching operator.

## The exact scalar equations and all three initial data

Write \(z=\sqrt{-k}\), \(Q=w(-C)/\sqrt W\), \(r_\pm=\partial_\theta(x\pm s)/Q\). The scalar in the physical Hamilton system is \(y\). Put \(Y=fy,\ P=\log f=\frac12\log[z/(wW)]\). In the actual optical equation the potential is
\[
 {\cal V}=-P_{ss}+P_{xx}-P_s^2+P_x^2+G,\qquad
 G={w^3 W\over z^2 Qr_+r_-}
       \left({2K\over W^{3/2}}+{3F\over W^{5/2}}\right).
\]
In particular the off-shell \(F\) term remains. Denote the normalized angular mean by brackets. Set \(K_\pm=P_s\pm P_x,\ m=\langle P_s\rangle=\langle K_\pm\rangle,\ g=\langle G\rangle,\ \phi=\exp\langle P\rangle\). In \(Z_\pm=(\partial_s\pm\partial_x)Y-K_\pm Y,\ Z_0=4Y\), direct differentiation gives
\[
 (\partial_s\mp\partial_x)Z_\pm=-K_\pm Z_\mp-(G/4)Z_0,\qquad
 \partial_s Z_0=P_s Z_0+2(Z_++Z_-).
\]
Replace \(K_\pm,P_s,G\) by \(m,m,g\) in this displayed system. This defines the reference on all three slots. If \(v=Y/\phi\), \(\pi=\phi(Z_++Z_-)/2\), \(c=(Z_+-Z_--2Y_x)/\phi\), its equations for each signed Fourier index are exactly
\[
 c_n'=0,\qquad v_n'=\phi^{-2}\pi_n,\qquad
 \pi_n'=\phi^2[-(n^2+g)v_n+in c_n/2].
\]
Indeed \(Z_+-Z_--2Y_x\) has derivative \(m(Z_+-Z_--2Y_x)\). The forcing proportional to \(c_n\) keeps an arbitrary full-wave trace in this reference propagation. The \(n=0\) equation keeps both radial initial values. The difference \(B\) between the two first-order systems consists just of \(K_\pm-m,\ P_s-m,\ (G-g)/4\) in the indicated positions and signs. Its \(n\)-to-\(n\) matrix element vanishes at every time for every \(n\).

Alternatively, taking the angular mean *after* producing the second-order scalar wave gives
\[
 \langle{\cal V}\rangle=-\phi''/\phi+g-
       \langle(K_+-m)(K_--m)\rangle.
\]
This identity follows from the mean of \(P_{xx}\) and the product \(K_+K_-\). Thus the two possible scalar reference equations differ by an explicit covariance. The first-order construction retains the exact mean of each of its coefficients through arbitrary repeated interactions. It needs no curvature derivative beyond the ones estimated below.

## An integrable bound for each null derivative of the Liouville factor

Take \(k_0(s)=(\omega/6)\cot(\omega s)\), \(\omega=\pi/S<4.59,\ S<.69\). We prove, uniformly on every causal path crossing any part of the band,
\[
 \int\max_{\pm}|K_\pm-k_0|\,ds<12.949819,\qquad
 \int |G|\,ds<4.974873.                                             \tag{1}
\]
Let \(D_0=\partial_\tau+c_0\partial_\theta,\ g_1=-u-D_0\log W,\ l=(\log W)_\theta/Q\). The two material null derivatives of \(2P\) are \((\log z)'+g_1\mp zl\). To convert either to \(2K_\pm\) divide by its optical time rate \(zr_{\rm opp}\). The designation “opp” refers to the density of the changing null coordinate when the other stays fixed. Every causal path satisfies \(z\min r_\pm\le ds/d\tau\le z\max r_\pm\), by convexity. Thus comparing its optical time rate with either null rate costs at most \(R=1.38518/.80624\) by the [current whole-band density](../notes/2026-12-07-e68bc6c3-R566-five-current-angular-bands.md).

Remove both collars of inward material length \(t_0=.0008\). On what remains the contribution of \(\max|K_\pm|\) to (1) is bounded by \(R(2.715+\operatorname{Var}(\log z)/2)\). The [full three-density estimate](../notes/2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md) prices \(\int\sup_\theta(|g_1|+z|l|)/2\) within its positive regular-column bound of 2.715. On each half use \(z_{\rm switch}<.396\), collar endpoint \(z\ge\sqrt{\mu_{\min}t_0}\), and count adverse log variation twice. This gives total variation \(<5.945791\), with \(\mu_{\min}=20.35,2.1964\) and adverse variations \(<.933661,.3501011\). The optical distance \(s_e\) from each end is at least \((2/3)\sqrt{\mu_{\min}}t_0^{3/2}/1.38518\) at its collar boundary and beyond. Integrating \(1/(6s_e)\) from these two lower distances up to \(S/2\) bounds the exterior \(|k_0|\) integral by 3.137820. These estimates allow a different point on each material latitude.

Here are the collar estimates, with \(t\) the inward material depth and \(\mu=z^2/t\). The [aligned root calculation](../notes/r508_physical_material_integral/nonlinear_optical_root_mass.py) gives the following bounds. The quantity \(h\) is the common rate in \(\partial_\tau Q+\partial_\theta(Qc_i)=hQ\).

| End | \(\mu\) | \(|\mu'|\) | \(|h|\) | \(|g_1|\) |
| --- | --- | ---: | ---: | ---: |
| S | \([20.35,20.54]\) | 115.62 | .009282 | .119864 |
| N | \([2.1964,2.27355]\) | 47.861 | .024094 | .394009 |

On the whole band \(|l|<23\). Along either null leg let \(Y_1=\sqrt{\mu}r_{\rm opp}\), so \(s_e(t)=\int_0^t\sqrt{\sigma}\,Y_1(\sigma)d\sigma\). In the normalized constant angle \(u=3(x\pm s)\), the opposite density is \(H'(g^0(u_0))b^0(u_0)\), \(u=H(u_0)\), with immaterial real shifts. The derivative of this density relative to \(u\) has magnitude at most
\[
 [7.56(1.81)(1.898)+1.0258(2.168/.038)]/.9744<88 .
\]
Here \(H\) denotes the true correcting label, whose two real derivative bounds are from R561. The finite-foot and strip bounds for \(g^0,b^0\) occur in the five-band density proof and the full three-density proof cited above. Reflection yields the other launch. Each density transported by its own foot satisfies \(D_i r_i=-hr_i\). Changing the transporting velocity contributes at most \(6z r_{\rm own}|\partial_u r_{\rm opp}|\) to that derivative. Consequently
\[
 |(\log Y_1)'|\le L_e={|\mu'|\over2\mu_{\min}}+|h|+
                    6(88)R\sqrt{t_0\mu_{\max}}.
\]
The resulting bounds are 119.135 and 49.608. Compare \(3s_e/(2t^{3/2})\) with \(Y_1(t)\) by integrating the log-derivative bound against \(\sqrt\sigma\). The first moment of \(t-\sigma\) in the normalized weight is \(2t/5\). Bounding the inverse of the mean as well yields
\[
 \left|{1\over4t}-{\sqrt{t}\,Y_1(t)\over6s_e}\right|
       \le L_e e^{2L_e t_0}/10 .
\]
This cancels the root pole on each actual leg before estimating the difference on any observation path. On the short collar \(|\omega\cot(\omega s_e)-1/s_e|<\omega\). With \(z_0=\sqrt{\mu_{\max}t_0}\) the whole collar contribution is at most
\[
 Rt_0\left[L_e e^{2L_et_0}/10+
  (|\mu'|/(2\mu_{\min})+|g_1|+23z_0)/2\right]
 +{\omega z_0 t_0\over9(.80624)}.
\]
This is below .023939 and .015836 respectively. At the north, \(K_\pm\) and \(k_0\) have the common negative pole in the forward optical clock. Adding the exterior and two collar bounds proves the first inequality of (1).

For \(G\), the identity \(K=-z^2/w^2\) and \(Q=w(-C)/\sqrt W\) give, using the actual whole-band \(\int z<.669,\int z^{-1}<5.156\),
\[
 \int|G|ds\le1.38518
 \left[{2(.669)\over.385}
       +{3(1.724)^2(.00061)(5.156)\over.385(.627)}\right]<4.974873 .
\]
Indeed \((ds/d\tau)/(zr_+r_-)\le\max(1/r_\pm)\). The \(\int z\) input also has an independent material evaluation in [R573](R573-exponential-frequency-separation-for-the-complete-two-ended-wave.md).

## The full remaining matrix and the reference at the turning circles

Constant optical \(x\) gives an admissible timelike path. Integrating (1) on these paths and averaging gives \(\int|m-k_0|<12.949819,\ \int|g|<4.974873\). On any causal path the same two integrals price the horizontal coefficients. Every row sum and every column sum of \(|B|\) is bounded by \(\max|K_\pm-m|+|G-g|/2\), since \(P_s=(K_++K_-)/2\). Its integrated value, including both reflected directions and the full third slot, is below **30.874510**. The material exterior and collar estimates above use only scalar envelopes in \(\tau\) times \(d\tau\), with the trimmed cosecant and horizontal means integrated in \(s\). They therefore apply across an arbitrary number of switches with the same total, including across the physical polynomial seams.

For the reference at any fixed Fourier order, the diagonal transport \(in,-in,0\) is skew-Hermitian. The symmetric part of the remaining matrix has norm bounded by \(|m|+\sqrt2(1+|g|/8)\). Both directions of the reference evolution between interior times \(s,t\) therefore have Euclidean operator norm bounded by
\[
 e^{14.806}\exp\left|\int_{\min(s,t)}^{\max(s,t)} |k_0(v)|\,dv\right|.
\]
The exponential involving \(k_0\) equals \(\max_{[s,t]}\sin(\omega v)^{1/3}/[\sin(\omega s)\sin(\omega t)]^{1/6}\), with the interval taken in increasing order. These bounds apply simultaneously to all signed modes; sharper finite modal propagators can instead be evaluated from the displayed one-dimensional equations.

There is a stronger bound at arbitrary interior times in terms of the geometric mean \(\zeta(s)=\exp\langle\log z(\tau(s,x))\rangle\). On a path of constant \(x\), the material velocity is between the two null velocities. Since \(2P=\log z-\log(wW)\), one has on that same path
\[
 |P_s|ds\le\tfrac12|(\log z)'|d\tau+
          \tfrac12(|g_1|+z|l|)d\tau .
\]
Apply the actual R564 log-variation estimate on the material subinterval of this path. Its two endpoint factors are exactly \(\sqrt{z_{\rm in}z_{\rm out}}\), and its largest constant is 2.442052 over all same-half and crossing intervals. Average the *logarithmic* inequality over \(x\) to obtain
\[
 \sqrt{\zeta(s)\zeta(t)}\,e^{\int_s^t|m|}<2.442052 e^{2.715}<36.887
 \quad (s\le t).
\]
Consequently multiplication by \(\sqrt{\zeta(s)\zeta(t)}\) bounds both directions of the full three-slot modal evolution by **235.830**, uniformly also at \(n=0\) for interior traces. On the compatible two-slot subspace at \(n\ne0\), substitute \(Y=(Z_+-Z_-)/(2in)\). The Hermitian part of the resulting generator has zero diagonal and off-diagonal entries \(-m\pm i g/(2n)\). Its norm is at most \(|m|+|g|/(2|n|)\). For a unit scalar derivative impulse, the input is \((1,1)\) and the output functional is \((1,-1)/(2in)\). Thus the modal retarded Green function \(G_n^{\rm mean}\) of the reference scalar equation for \(Y\), with unit derivative jump, satisfies
\[
 |n|\sqrt{\zeta(s)\zeta(t)}\,|G_n^{\rm mean}(t,s)|
 <36.887\, e^{4.975/(2|n|)} .
\]
This bounds all frequencies of the exact current radial reference, with its two propagating components coupled throughout the band. In particular it needs no pointwise smallness hypothesis on the complete second-order optical potential.

For explicit root data let \(r_e=r_+=r_-\) at the root, \(\lambda_e=(2/3)\sqrt{\mu_e}\,r_e\), \(d=s_e\). The root germs give \(d=\lambda_e t^{3/2}(1+O(t))\) and
\[
 f=f_0(x)d^{1/6}(1+O(d^{2/3})),\qquad
 f_0={\mu_e^{1/4}\lambda_e^{-1/6}\over\sqrt{w_e W_e}},\qquad
 \phi_0=\exp\langle\log f_0\rangle .
\]
The fixed optical \(x\) path tends to the common material drift. If \(h_e=y|_e\), \(p_e=A(\partial_\tau+c_0\partial_\theta)y|_e\), \(A=-C/W^{3/2}\), use the forward material orientation for \(p_e\) at both ends. For smooth physical data the three reference variables at that endpoint are
\[
 v_e={f_0\over\phi_0}h_e,\qquad
 \pi_e={2\over3}\phi_0 f_0\lambda_e^{-2/3}A_e^{-1}p_e,\qquad
 c_e=-2{f_0\over\phi_0}(\partial_x\log f_0)h_e .
\]
Indeed \(v=Y/\phi\), \(\pi=\phi f\,y_s\), and the actual wave gives \(c=-2 P_xY/\phi\) identically. Both \(s\) and \(\tau\) increase toward the north, so the two inward signs cancel in \(\pi_e\). The outward momentum of the central strip is \(-p_e\) at the south and \(+p_e\) at the north. Root data in this formula are pulled to the actual root label before Fourier transformation. Since \(\phi^{\pm2}\) and \(\phi^2|g|\) are integrable, the scalar Volterra system for \((v_n,\pi_n,c_n)\) has a unique solution for each endpoint triple, including \(n=0\). Thus singular reference coefficients do not remove any prescribed smooth Cauchy component.

## A bounded scalar equation across the entire interval

Define the monotone clock \(\eta=\int_0^s\phi^{-2}\). Each reference component has the following regular equation, with ordinary derivative data \(v_n,\pi_n=dv_n/d\eta\) from the preceding endpoint formula:
\[
 \partial_{\eta\eta}v_n+[a(\eta)n^2+b(\eta)]v_n
            =a(\eta)in c_n/2,\qquad a=\phi^4,\quad b=\phi^4g .
\]
Its total interval length is below **23.484**, \(0\le a<2.383\), and \(|b|<111.358\) everywhere. At either end \(a=(2/3)\phi_0^6|\eta-\eta_e|+o(|\eta-\eta_e|)\). The off-shell term in \(b\) has a finite limit because \(z^2=\mu_e t(1+O(t))\) and \(d^{2/3}/t\to\lambda_e^{2/3}\) in the smooth root angles. This regular formulation gives a one-dimensional initial value problem requiring only bounded coefficients for every finite angular mode.

For the clock length use \(\phi^{-2}\le1.724(7.04)\langle1/z\rangle\) by the geometric-mean inequality. Along \(x\) fixed, \((ds/d\tau)/z\le1/.80624\) on the physical band of length less than 1.56. Also \(\phi^2\le\zeta/(.992\cdot.627)\) and \(z<.96\). To bound \(b\) it suffices to compare two \(z\) values on a horizontal optical slice. From the same physical root, the two material actions \(\int z\,d\tau\) have ratio at most \(R\), by integrating \(zr_{\rm opp}\) along the foot. If both points lie in one collar, their \(z\) ratio is at most \(R^{1/3}(\mu_{\max}/\mu_{\min})^{2/3}<1.226\). If the first lies inside the collar and the other outside, then
\[
 z_{\rm first}^6\ \ge\ (\mu_{\min}t_0)^3(\mu_{\min}/\mu_{\max})/R^2
                       >(.0344)^6.
\]
This follows by bounding the two material actions with the integrals of \(\sqrt{\mu_{\min}t}\) and \(\sqrt{\mu_{\max}t}\) up to \(t_0\) and the first depth, respectively. Exterior points already have \(z>.04\) by R564. Thus \(\zeta/z<28\) on the whole band, including horizontal slices cutting a collar edge. Substitution in the exact \(G\) gives
\[
 |b| \le \left({1.38518\over.992\cdot.627}\right)^2
  \left({2(.96)^2\over.385}
        +{3(1.724)^2(.00061)28^2\over.385\cdot.627}\right)
  <111.358.
\]

The [directed arithmetic](../notes/2026-12-07-e68bc6c3-R574-angular-mean-wave-prices.mjs) uses 144 fractional binary bits and outward arithmetic throughout. Conversion of the remaining multiplications and exact reference propagation to a sharper weighted all-frequency matching bound is a further estimate.

The [physical impulse on two optical material graphs](../notes/2026-12-07-e68bc6c3-R574-full-optical-graph-impulse.md) has weighted norm at most \(730.259/J\) with either incident or tested optical frequency restricted to \(|j|\ge J\). Above \(J=8192\) the numerator is at most 10.352. The [seven-band calculation](../notes/2026-12-07-e68bc6c3-R566-seven-current-angular-bands.md) bounds the low output generated by the exterior potential factors and applies that estimate inside the entire repeated response.
