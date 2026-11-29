# R150. The genuine fixed-exterior negative solution attains the prescribed full rotation and a smooth conjugacy

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** For every original $p=t\cos(4\phi)$, $|t|\le10^{-9}$, take its actual negative solution and whole positive root collar. Keep that entire exterior fixed from $b=9/50$ outward, and solve the original supported nonlinear metric Cauchy branch of [the finite averaged-phase theorem](R150-nonlinear-unique-finite-supported-parameter-for-the-genuine-averaged-phase.md) backwards. For some $|\kappa|<7\,10^{-6}$ its **actual folded two-ray lift** $P_\kappa$ satisfies
$$
 P_\kappa\circ g=g\circ R_\star,\qquad R_\star(x)=x+\Omega_{15},
 \qquad {\Omega_{15}\over L}=
 {5831714953207175+\sqrt5\over21212218271020390},\qquad L=\pi/2,          \tag{1}
$$
with a smooth increasing degree-one $g$. The additive lift and phase are genuine; $g$ may be normalized by its free rotation. Its derivative is positive on the circle. A quantitative bound $1/2\le g'\le2$, the previous analytic-strip Wiener budget, and a continuous selection of the rotation parameter in $t$ are not obtained here. This parameter is selected by the true dynamical rotation, distinct as a condition from the signed average in the frozen old chart. The full waist planarity, positive body and simultaneous common-metric family remain separate constraints.

Use the original [W conjugacy and its rotation](R133-supplement-actual-physical-Wiener-conjugacy-strip.md), [RP](R144-supplement-full-off-constraint-principal-return-Hessian.md), [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), [NPTRUE](R150-nonlinear-true-off-constraint-phase-pivot-with-fixed-outer-core.md), and the finite theorem above with its actual 739-window consumer. Fix $k=9\,10^{-6}$. Write in the fixed *old* conjugacy coordinate
$$
 f_\kappa=\mathcal H P_\kappa\mathcal H^{-1}
               =\mathrm{id}+\Omega_{15}+w_\kappa,\qquad
                     O(\kappa)=\Pi w_\kappa .
$$
We first establish the following simultaneous estimates on $|\kappa|\le k$:
$$
 \|w_\kappa\|_\infty<2.06\,10^{-6},\qquad
 \|w_\kappa'\|_\infty<.000083,\qquad
 \|w_\kappa''\|_\infty<.022 .                                           \tag{2}
$$
The angular derivatives in this display are with respect to the $\mathcal H$-conjugated moving angle on the circle of length $L$. No Sobolev derivative of an unmeasured high-mode root trial enters.

## Whole chronological two-leg comparison

Let $V_b$ be the full folded velocity from the old selected $Q_b=Q_0+\delta_*Z$, for which $f_b=R_\star$ exactly. Let $V$ be the actual folded velocity at $Q_\kappa$. Signs on the second leg and the identity at the initial label are kept as in NPTRUE. Over the whole two-leg interval, write $d_j=\int\|\partial_\phi^j(V-V_b)\|_\infty$ and let $X$ denote a uniform upper for the flow differences at the same starting point. Put $H=7.17\,10^{-7}$, $H_t=1.64\,10^{-6}$ and
$$
 B_S=.02522(2(1.912)+H)H+.001878(6.2)H_t .
$$
For the base true solution before the parameter move, NPTRUE's independent ordinary-mean estimate gives the integrated two-leg velocity change
$$
 A_0=2[(\pi/8)B_S+.412(1.225\,10^{-7})
                          +.005(1.26)(.724)(1.54\,10^{-7})]<1.717\,10^{-7}.
$$
The finite theorem, using its measured (10), bounds the subsequent combined velocity integral by $.188|\kappa|$. Gronwall with the old angular Lipschitz integral $<.074$ gives
$$
               d_0\le A_0+.188k,\qquad X\le1.078d_0<2.010\,10^{-6}.
$$
In the notation of its product rules, $x_1(.237)<1.116$. Since $(V-V_b)_\phi$ only contains the drift, whose angular derivative uses $P_\perp S$, we have $d_1\le4(B_S+kx_1(.237))<.0000406$. The flows' angular Jacobians and their reciprocals are all $< e^{.074+d_1}<1.078$. Comparing their logarithms on common initial points over any elapsed time interval from the start costs
$$
                         D_J=d_1+19X<.000079,                             \tag{3}
$$
where the term with 19 integrates the change of the old velocity slope at two different angles (RP.11).

For the second velocity derivative write $U=(u,qv)$ in the metric of the respective state. It is the signed expression $2\beta U^t\operatorname{diag}(1,-1)U_\phi$, up to the leg sign. On the whole strict interval the base true/old scaled amplitude difference is $H$ and its first angular difference is $<.000448$. With the supported parameter active, the first maximum bound is increased by at most $k[1.031(.237)+9.9(3.59)]$ using the finite theorem's (10) and $|q_\kappa-q|\le9.9|\kappa|$. In the differentiated *true* characteristic estimate (7) there, the actual speed integral per parameter is $<.188$ and $2x_1(.237)<2.232$; keep the old whole coefficient $42$ and integrated curvature log difference $222$. Thus the strict scaled first angular difference from $Q_b$ is at most
$$
 D_L=.000448+3.85k[3300(.188)+5.3(6(2.712)(42)(.02522)+2.232+222)]
                                                        <.06630 .
$$
The increments just used are zero beyond the compact shooting interval; their strict bounds may be integrated to the larger strict cut. Let $D_R=H+k[1.031(.237)+9.9(3.59)]<.000323$. On the final segment use the original OT true/old scaled $H_t,.047$ and $\int\beta<.001878$. Both old and new weighted radii are bounded by $1.92$ on the strict part and $3.1$ on that last part. This gives
$$
 d_2\le 4[.02522(1.92D_L+3.704 D_R)
                        +.001878(3.1(.047)+6.181H_t)]<.0141.              \tag{4}
$$
The third angular derivative is required only on the *old* finite background. Its scaled Fourier angular slope has sup $<6.181$ and support through physical frequency $384$. The real trigonometric Bernstein inequality on each scalar projection gives $\|(U_b)_{\phi\phi}\|_\infty\le384(6.181)$ in scaled Euclidean norm. Consequently
$$
 \int\|(V_b)_{\phi\phi\phi}\|_\infty
 \le4(.02522+.001878)[6.181^2+3.1(384)(6.181)]<810 .                  \tag{5}
$$
The parameter-dependent velocity need not have this finite degree.

For a common initial label $x$, the spatial derivative of the logarithmic terminal Jacobian is $\int V_{\phi\phi}(s,X_s(x))J_s(x)\,ds$. Compare on the entire two legs. The new/old difference at common Eulerian angle costs (4), the evaluation shift on the old field costs (5) times $X$, and the Jacobian difference has sup $<1.078D_J$ by (3). The resulting difference is at most $1.078[d_2+810X+19D_J]<.0186$. The old $\mathcal H'$ has constant coefficient one and physical Wiener norm $<1.016385$ at width $1/128$ by W.5. Therefore $H_1=\|(\log\mathcal H')'\|_\infty<.80$, $H_2=\|(\log\mathcal H')''\|_\infty<151$ by the elementary multipliers $(128/e),(256/e)^2$, and $\inf\mathcal H'>.9836$. In the input coordinate $z=\mathcal H(x)$,
$$
 \log f_\kappa'(z)=\log\mathcal H'(P_\kappa x)+\log J_{\kappa,T}(x)
                                                   -\log\mathcal H'(x).
$$
Its old value is identically zero, so $\|\log f_\kappa'\|_\infty\le .80X+D_J$. Differentiating in $z$ and again subtracting the identically zero old derivative gives
$$
 \|f_\kappa''\|_\infty
 \le{e^{.80X+D_J}\over .9836}
          [.0186+1.078(151)X+1.078(.80)D_J]<.022 .
$$
The displacement costs $1.016385X$ and $\|f_\kappa'-1\|_\infty\le e^{.80X+D_J}-1$. This proves every component of (2).

## An explicit signed rotational bound from all 331 target translates

Write $\alpha=\Omega_{15}/L$. The exact formula in (1), for example using $2.23606<\sqrt5<2.23608$, implies $-.000671<331\alpha-91<-.000669$. Take $n=-165,\ldots,165$. The $331$ points $x_n=n\Omega_{15}\pmod L$ have the cyclic order of $91n/331$: if the adjacent rational index increases by one, the representative $n$ changes either by $-40$ or $291$, since $91(-40)\equiv1\pmod{331}$. The true two possible gaps are therefore $L[1/331-40(\alpha-91/331)]$ and $L[1/331+291(\alpha-91/331)]$. Both are positive and both are $<g_0=.004875$. This also proves the cyclic ordering, without sampling phases.

Give each $x_n$ its exact trapezoid weight $\omega_n=(g_{\rm before}+g_{\rm after})/(2L)$. These weights are positive, sum to one and obey $\omega_n<g_0/L$. For any $C^2$ periodic $w$, set $Tw(x)=\sum\omega_n w(x+n\Omega_{15})$. On each actual unwrapped gap the integral error of linear interpolation is bounded by $g^3\|w''\|_\infty/12$. Summing, including the last gap, gives
$$
                \|Tw-\Pi w\|_\infty\le(g_0^2/12)\|w''\|_\infty.          \tag{6}
$$
There is an explicit periodic coboundary $W$ with $W(x+\Omega_{15})-W(x)=Tw(x)-w(x)$. For positive $n$ add $\omega_n\sum_{j=0}^{n-1}w(x+j\Omega_{15})$ and for negative $n$ subtract $\omega_n\sum_{j=n}^{-1}w(x+j\Omega_{15})$. Each summand telescopes. Since $\sum\omega_n|n|<(g_0/L)165(166)<86$, its derivative has sup $<86\|w'\|_\infty$ when the latter is nonzero. For $w=w_\kappa$, the lift $H=\mathrm{id}+W$ is increasing, since $86(.000083)<1$. Direct substitution at the true input $f_\kappa(x)=x+\Omega_{15}+w(x)$ yields
$$
 \|H(f_\kappa(x))-H(x)-\Omega_{15}-\Pi w\|_\infty
       \le (g_0^2/12)\|w''\|_\infty+86\|w'\|_\infty\|w\|_\infty
       <5.9\,10^{-8}.                                                     \tag{7}
$$
All these are full real-circle bounds. The correction in (7) is used only for a sign bracket and is not declared to be a conjugacy.

At $\kappa=\pm7\,10^{-6}$ the finite theorem's $|O(0)|<1.94\,10^{-7}$ and secant $>.0365$ give opposite signed averages with absolute size at least $.0365(7\,10^{-6})-1.94\,10^{-7}=6.15\,10^{-8}$. Equation (7) shows a strict sign at **every initial label** on each of these parameter endpoints. Summing the strict inequalities along the orbit, then dividing by the iteration count, brackets the true lift translation numbers on opposite sides of $\Omega_{15}$; the periodicity of $H-\mathrm{id}$ removes its telescoping endpoint. The translation number of an increasing circle lift is continuous in the uniform topology. For instance the infimum and supremum of $f^n(x)-x$ differ by at most $L$, their normalized bounds bracket the translation number, and fixed iterates vary continuously. The actual Cauchy solution depends continuously on $\kappa$. An interior parameter therefore has the true translation number in (1).

The target $\alpha$ is a real quadratic irrational and is Diophantine: evaluate a nonzero integer multiple of its quadratic minimal polynomial at $p/q$ to get a numerator of absolute size at least one over $q^2$, and bound its factor from the other root on any fixed neighbourhood of $\alpha$. The physical return is a $C^\infty$ orientation-preserving circle diffeomorphism: the angular ODEs have positive Jacobians, the genuine hyperbolic interval is smooth in angle, and the unchanged outer negative interval reaches the turning circle with all ordinary angular jets by OT/AC. Yoccoz's global differentiable conjugacy theorem consequently gives a $C^\infty$ degree-one conjugacy to this rotation. Invert and compose with the original $\mathcal H^{-1}$ to obtain $g$ in (1). The equality is for lifts because the actual lift translation number has already been fixed. A constant input rotation fixes the desired additive phase of the lift (for instance its displacement mean). The same conjugacy in the genuine material chart is obtained by the *current* $\Theta_0$, as in RP.8. See J.-C. Yoccoz, *Conjugaison différentiable des difféomorphismes du cercle dont le nombre de rotation vérifie une condition diophantienne*, Ann. Sci. École Norm. Sup. 17 (1984), 333–359, theorem and corollary, p. 335. [Original paper](https://numdam.org/articles/10.24033/asens.1475/), [original PDF, p. 335](https://www.numdam.org/item/10.24033/asens.1475.pdf).

Thus the nonconstant conjugacy equation as well as the rotation can be solved on an actual inner field with its prescribed unchanged exterior. The averaged root in the old chart need not coincide with this dynamically selected root. Selecting one design metric for a nontrivial closed family and matching its planar waist and distant outer positive data still require the rest of the coupled construction.
