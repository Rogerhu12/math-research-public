# Positive-cap flux residuals for the order-eight through order-twenty-four designs

Both fields of [R540](../results/R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) equal $v_b+q_m$ on the positive annuli, with the original metric, $m=3,7$. Use the material probability measure $d\theta/(2\pi)$ and let $t=\sigma(\tau-\tau_e)$ increase from a turning circle toward its pole, $\sigma=-1,+1$ respectively. The degree-96 field $v_b$ has the state hash beginning `27cddcef` specified in [R542](../results/R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md). This note gives a complete-cap error bound for compact trial columns and an effective change-of-coefficients estimate for both current fields. The finite-element values in the last section are numerical.

## A paired error bound

Write $b=-B_{\theta\theta}$, $M=B_{s\theta}$, $A=b/W^{3/2}$, $c=\sigma M/b$, $D=1/(w^2 b\sqrt W)$ and $V=(2k+3w^2F/W)/W^{3/2}$. On the support $0\le t\le1.25$ one has $\chi=1$. The bilinear density of the positive-cap equation there is
$$
 A(\partial_t+c\partial_\theta)h\,\overline{(\partial_t+c\partial_\theta)z}
     +kD\,h_\theta\overline{z_\theta}-Vh\bar z.
$$
Extend a trial $h$ and an auxiliary flux $P$ identically by zero before reaching the old polar cut. Assume $h,P$ are continuous and piecewise smooth in $t$, smooth in $\theta$. A jump in $h_t$ is allowed. Define
$$
 s=A(h_t+c h_\theta)-P,\qquad r=P_t+\partial_\theta(cP+kD h_\theta)+Vh .
$$
Let $\|\cdot\|_0$ be the natural energy on zero-turn tests from [R542](../results/R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md). The same-turn zero-test residual for both the adjoint and the forward raw cap has norm at most
$$
 R(h,P)=\left(\int\|s/\sqrt A\|_2^2\,dt\right)^{1/2}
    +\int L(t)\{\|r\|_2+z_{\max}\|s\|_2\}\,dt ,
$$
where one may take $z_{\max}=1.276,3.043$, $m^{-1}=2.49,4.30$, $E=1.00002,6.80$, south and north in order, and
$$
 L(t)^2=24.1E\min\left\{\frac{e^{(1+2z_{\max})t}-1}{1+2z_{\max}},\ m^{-2}(e^t-1)\right\}.
$$
In particular there is no factor involving $1/k$ at the simple turning circle.

Indeed $f$ is the positive radial supersolution normalized to one at the small cut, $m\le f\le1$, $|(\log f)'|\le z_{\max}$. The ground-state identity controls the squared $L^2$ norm of $f\sqrt A(\partial_t+c\partial_\theta)(z/f)$ by $\|z\|_0^2$. Along its flow with Jacobian $J_t$, the true identity is $Q(t)J_t=Q(s)J_s\exp\int_s^t H$ with $Q=wb/\sqrt W$, $H=\sigma(u B_{ss}/B_{\theta\theta}+F v_\tau/(B_{\theta\theta}W))$. For $0<s<t$ the upper bound for $\int_s^t H$ is the negative-portion budget in the reversed cut-to-turn clock of [R544](../results/R544-the-complete-raw-polar-graphs-at-both-moderate-double-locks.md). The entire unfavorable portion is bounded by positive integrals, so the same number bounds every subinterval. The two exponent losses are $.000002000,1.913367853$. Cauchy–Schwarz for $z/f$ along each flow gives a squared trace constant bounded by the supremum of
$$
 \int_0^t \frac{f(t)^2}{f(s)^2}\frac{J_t}{A(s)J_s}\,ds
 =\int_0^t \frac{f(t)^2}{f(s)^2}
   \frac{w(s)W(s)\sqrt{W(t)}}{w(t)b(t)}e^{\int_s^t H}\,ds.
$$
Use $W<4.425$, $b>.38822$, $|u|\le1$, $f(t)/f(s)\le\min(m^{-1},e^{z_{\max}(t-s)})$ to obtain $L(t)$. Thus $\|z(t)\|_2\le L(t)\|z\|_0$. Integration by parts with $P$ then gives the zero-test residual as the sum of the two pairings with $sf(\partial_t+c\partial_\theta)(z/f)$ and $\{(f'/f)s-r\}z$. Radial jumps of $P$ vanish, as do the test at the turn and the trial and flux at the far end. Density extends both formulas to the complete energy space.

If $\mathfrak b$ is the full raw form and $\Lambda$ its actual turning response, two such columns give
$$
 \left|\langle\Lambda h(0),g(0)\rangle-\mathfrak b(h,g)\right|
 \le R(h,P)R(g,P_g)/(1-\delta),\qquad
 \delta_S<.047797,\quad\delta_N<.036196 .
$$
To prove this let $B$ be the raw zero-turn realization on the natural Riesz space. Its inverse has norm at most $1/(1-\delta)$ by R544. The exact trial is obtained by subtracting $B^{-1}\mathfrak b(h,\cdot)$ on that space. The graph error is its pairing with the independent adjoint residual $\mathfrak b(\cdot,g)$. The additional nonsymmetric raw form has zero pairing whenever one argument is one of the compact columns. All intervening angular orders and both regular inner caps remain in $B$.

## Both moderate fields from the base computation

Fix the same physical functions $h,P$ when changing $v_b$ to $v_b+q_m$. In the following table each entry is an upper bound for the absolute coefficient change throughout the two active collars.

|Coefficient|Uniform cost|
|---|---:|
|$A,\ Ac$|$4.502\,10^{-9},\ 2.384\,10^{-9}$|
|$c,\ c_\theta$|$1.022\,10^{-8},\ .000260948$|
|$kD,\ (kD)_\theta$|$2.126\,10^{-8},\ .000602440$|
|$V,\ Ac^2+kD$|$5.174\,10^{-7},\ 5.151\,10^{-8}$|
|$|\Delta A|/\min A$|$1.080\,10^{-7}$|

For example, the increments of $s,r$ are bounded in $L^2(d\theta/(2\pi))$, respectively, by
$$
 |\Delta A|\|h_t\|_2+|\Delta(Ac)|\|h_\theta\|_2,\qquad
 |\Delta c_\theta|\|P\|_2+|\Delta c|\|P_\theta\|_2+
 |\Delta(kD)_\theta|\|h_\theta\|_2+|\Delta(kD)|\|h_{\theta\theta}\|_2+
 |\Delta V|\|h\|_2 .
$$
For $\mathfrak b(h,g)$ one uses the four entries $\Delta A,\Delta(Ac),\Delta(Ac^2+kD),\Delta V$ against the corresponding first derivatives and zero orders. For its $L^2$ coefficient $1/\sqrt A$ use the actual bound $<4.897$ and the relative $A$ entry when transferring the base $s/\sqrt A$ term.

Here are details of the outward arithmetic. The R542 two-jet fees are $\epsilon=1.006\,10^{-9}$, $e_W=7.012482\,10^{-11}$, $e_F=1.824046\,10^{-8}$. The perturbations of $b,M$ have physical frequencies at most $21$, hence their first angular derivatives are bounded by $21\epsilon$. In the base Möbius variable $y$ the corresponding degrees are at most $98,97$, and $|dy/d\theta|<7.53$. Real Bernstein gives $|(b_b)_\theta|<5554$, $|(M_b)_\theta|<835$. The exact identity $W_\theta=-2(v_\tau M+v_\theta B_{\theta\theta})$ gives $|\Delta W_\theta|<7.164\,10^{-9}$. Apply the mean value inequality on the full segment using $b>.38822,\ W>.63157,\ |M|<1.142,\ b<7.526$, and differentiate $c=\sigma M/b$, $kD=K/(b\sqrt W)$. For the latter the absolute first derivative bounds of $f=1/(b\sqrt W)$ are $b^{-2}W^{-1/2}, b^{-1}W^{-3/2}/2$; its three second derivative bounds are $2b^{-3}W^{-1/2}, b^{-2}W^{-3/2}/2,3b^{-1}W^{-5/2}/4$. For the potential one bounds $\Delta(F/W^{5/2})$ by $e_F/W_{\min}^{5/2}+(5/2)|F_b|e_W/W_{\min}^{7/2}$ using difference of the exact endpoint products. The [integer source](r508_physical_material_integral/finite_cap_form_transfer.mjs) and [outward values](r508_physical_material_integral/finite_cap_form_transfer_receipt.json) give the remaining products. No high angular derivatives of a newly reconstructed $q_m$ are assumed.

## Numerical design

The [finite-element generator](r508_physical_material_integral/finite_cap_response_design.py) uses 259 radial elements, 64 angular cosine orders in the Möbius coordinate and 480 angular points. It uses a spherical inner boundary comparison to design the trial functions of the base field. The complete variational proof above allows any trial, including one with this origin. The refined projected $10,13$ blocks have diagonal/cross entries $(16.663099,20.012702,-.751312)$ south and $(3.397072,3.938985,-.149764)$ north. All 17 incident orders $8,\ldots,24$ are recorded in the [design reference](r508_physical_material_integral/finite_cap_response_design_reference.json). To construct compact columns, multiply their angular coefficients by the quintic smooth cutoff falling from one to zero on $[.55,1.25]$. In the preliminary floating [independent flux diagnostic](r508_physical_material_integral/finite_cap_flux_residual.py), the sampled values of $R$ on the $10,13$ columns were $.04842,.05482$ south and $.05097,.02105$ north. These samples leave the continuous numerical enclosure of these particular columns open. The independent raw interface bound, the analytic trace estimate and the coefficient transfer above already hold on the two actual fields.
