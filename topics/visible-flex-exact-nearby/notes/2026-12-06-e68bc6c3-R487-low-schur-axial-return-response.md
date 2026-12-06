# The material return derivative of the physical axial field

Use the transported field $U=ry$ of R504 on the actual final scalar. Keep the metric fixed. The negative strip lies strictly inside the annulus. Put $s=\sqrt W$, $a=v_\theta$, $C=B_{\theta\theta}$, $M=B_{\tau\theta}$, $\Omega=w^2 C$ and $c_\pm=(-M\pm\sqrt{-KW})/C$. Both turning times are fixed by the metric. Write $D_\pm=\partial_\tau+c_\pm\partial_\theta$, $e$ for the scalar component of $D_\theta E$, $\epsilon=r e$, and $H=\langle E,\nu\rangle$. The transported direction obeys $D_\tau E=0$. For the cone tangent $T_X$ one has
$$
dU=\langle E,T\rangle+\epsilon\,d\theta,\qquad
\nabla_X\langle E,T_Y\rangle=(H/s)B(X,Y)+\langle D_XE,T_Y\rangle,\qquad
U-\langle dv,\langle E,T\rangle\rangle=sH.
$$
Consequently at fixed physical material coordinates
$$
 w^2[\delta M-(H/s)M]=(\partial_\tau-u)\epsilon,\quad
 w^2[\delta C-(H/s)C]=\partial_\theta\epsilon+\langle D_\theta E,T_\theta\rangle,\quad
 \delta W=2sH-2a\epsilon/w^2 .
$$
Here $u=w_\tau/w$. The terms proportional to $H$ cancel identically on differentiating $Cc_\pm=-M\pm\sqrt{-KW}$. Hence
$$
 \Omega\,\delta c_\pm=-D_\pm\epsilon+
 (u\mp a\sqrt{-K/W})\epsilon-c_\pm\langle D_\theta E,T_\theta\rangle .
$$
Fix an initial point on a fixed material section of the lifted itinerary and denote the angle variation on each successive leg by $z$. The fixed-time equation with meridian $\tau$ as the independent variable is $z'=(\partial_\theta c_\pm)z+\delta c_\pm$. With
$$
 A_\pm=D_\pm\log|\Omega|+\partial_\theta c_\pm,\qquad X=\Omega z+\epsilon,
$$
one obtains the single transmission equation
$$
 D_\pm X=A_\pm X+
 \epsilon(u\mp a\sqrt{-K/W}-A_\pm)-c_\pm\langle D_\theta E,T_\theta\rangle . \tag{1}
$$
All coefficients extend continuously up to each turn from each leg. No derivative of $\sqrt{-K}$ in the meridian was taken. The transported $\epsilon$ and $\Omega$ have a common value at each turn. This proves that the auxiliary $X$ transmits without an added source, for both legs including reversal of the meridian orientation. The same calculation holds for a root-splitting signed time change by its monotone parameter on each open leg, then by continuity at the joining endpoint.

Let $R$ be the actual return and $J=R'$ its angular derivative at the original section and sheet. The initial point is held fixed, so $z_{\rm in}=0$. Variation of constants in (1) gives the identity in the original material angle
$$
 \delta R(x) = R'(x)\,g(x)-g(Rx)+\Omega(Rx)^{-1}
 \int_{\rm path}\exp\!\left(\int_\xi^{\rm out} A\right)
 \{\epsilon[u\mp a\sqrt{-K/W}-A]-c\langle D_\theta E,T_\theta\rangle\}\,d\tau,\quad g=\epsilon/\Omega .
$$
Indeed $\exp\int_{\rm path}A=|\Omega(Rx)|R'(x)/|\Omega(x)|$, including both legs; this cancellation is exact even if $J$ is far from one. The first two terms are the infinitesimal conjugacy by $x\mapsto x+t g(x)$ with the displayed sign convention. In particular the estimate below concerns the return modulo that explicit conjugacy. At a true smooth invariant coordinate the corresponding average annihilates this conjugacy derivative. No invariant coordinate, fixed rotation number, or chosen density is used to bound the actual material map.

## Costs at the measured physical section

Use the actual base $\tau=5.44979216741113$ and the complete ordered itinerary used for the 2952-cell scalar and metric estimates. Their positive $\Omega$ denotes $-\Omega$ here. Their $m=\pm\sqrt{-k}$ corresponds to $c=(-M-m\sqrt W/w)/C$ because $k=w^2K$. Write $P_1=p/w$. The exact previously verified flux formula gives
$$
 A=u(1+B_{ss}/C)+m(a-cp)/(w\sqrt W).
$$
Consequently the coefficient of $\epsilon$ on the right of (1) is exactly $-r_2$, where $r_2=u B_{ss}/C-mcP_1/\sqrt W$ is the third component of the previous first-derivative scalar integrand. The complete signed integral from **every location to the final base** satisfies $\int_\xi^{\rm out} A<.829237$. This is the metric suffix exponent in the previous receipt. It is a bound for the path integral, before dividing by the final $|\Omega|>.63234425828$.

The sharper annular angular connection bound from the [actual south mouth and annular curvature](2026-12-06-e68bc6c3-R487-low-schur-signed-axial-compatibility.md) is $d<1.249650\,10^{-8}$, before the north transmission. Thus $|\epsilon|\le 2.105d$ and $|\langle D_\theta E,T_\theta\rangle|\le 1.722d$. Use $|c|<26.8$, the two-leg length $<3.12$ and $|r_2|<190$. The regular source involving $c\langle D_\theta E,T_\theta\rangle$ costs $<6.520641\,10^{-6}$ in supremum norm after transmission. The other part is the same integral operator as the third component of the earlier scalar kernel. That proof uses weighted Cauchy–Schwarz on an arbitrary three-component $L^2(d\tau\,d\theta/(2\pi))$ input; its norm bound $24.582827$ applies to $(0,0,\epsilon)$ without solving for a scalar having a prescribed gradient. The strip length is less than $1.56$, and hence this part costs $<8.076711\,10^{-7}$ in normalized angular $L^2$. The regular response modulo the stated explicit conjugacy is bounded by
$$
 \|\delta R_{\rm reg}\|_{L^2}<7.328313\,10^{-6},\qquad
 \|\delta R_{\rm reg}\|_\infty<6.303101\,10^{-5}.
$$
The supremum bound uses $|r_2|<190$ directly. For the unadjusted return, the initial term $R'(x)g(x)$ equals $\exp(\int A)\epsilon(x)/\Omega(Rx)$, so the two raw endpoint terms together cost less than $1.369273\,10^{-7}$ independently of a pointwise estimate on $R'$. For a **unit increment of the actual center gauge** divide by $G(U)>4.20525946$. This gives
$$
 \|\delta R[U/G(U)]\|_{L^2}<1.775215\,10^{-6},\qquad
 \|\delta R[U/G(U)]\|_\infty<1.502118\,10^{-5}.
$$
The normalized regular $L^2$ price alone is $1.742654\,10^{-6}$. These are full physical angular return derivatives at this unmatched scalar, for the one measured itinerary. They can be used in the remaining field and phase border after eliminating the center block. They do not furnish a label inverse, a spectral gap, or an exact zero of the closed system.

[Full physical foot identity, measures and old itinerary](2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md) · [Signed 2952-cell optical integral bounds](2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices-receipt.json) · [Complete R504 transported physical field](../results/R504-a-physical-axial-jacobi-direction-and-an-invertible-center-kw-block-at-the-unmatched-final-scalar.md) · [Directed prices](2026-12-06-e68bc6c3-R487-low-schur-axial-return-response.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-axial-return-response-receipt.json)
