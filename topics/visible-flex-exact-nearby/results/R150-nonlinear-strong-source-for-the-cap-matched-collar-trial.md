# R150. A cap-matched collar trial with a full ordinary and positive-graph body source

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Use the same full cut correction $d$ of [the actual cap-matched trial](R150-nonlinear-actual-full-frequency-cap-matched-core-trial.md) (MC). Its complete angular derivative has $\|d_\phi\|_{L^\infty_\phi(\ell^2)}<.012$. There is an explicit interior lift preserving this entire trace, the original negative/root/waist region and the selected cap, whose additional raw body force on the whole Fourier space satisfies
$$
       \|\Delta f\|_{L^2_rL^2_\phi}<.00112,\qquad
       \|\Delta f\|_{L^2_rH^{1/3}_\phi}<.05 .
$$
These are input norms for the true ordinary and positive strong body problems, including all frequencies above 96 and the actual even mean. They are finite enclosure sizes and do not certify contraction of the whole nonlinear iteration.

## The actual odd trace has a controlled angular derivative

Use the same $Q_b$, $b=B_*-B_b$, $a=\langle C_*\rangle-c_b$, $\gamma_b$ and normalized $U=2^{60}|D|^2 f_b$ of MC. Write $G_b=\gamma_b/10^{-9}$. In [M.1–16](R133-supplement-two-input-zero-width-cap-Phi-and-complete-inner-ports.md) use its original $h=2^{-15}$ and set $s=15h/8$. First freeze the normalized height to zero; this auxiliary map is defined on the actual full product. The function
$$
                 z\longmapsto V_z(T_zG_b,0),\qquad T_zG(\theta)=G(\theta+z),
$$
is holomorphic for $|\Im z|<2h$ with normalized output bound one. Here the actual *known* $G_b$ is analytic by [W.1](R133-supplement-known-finite-cut-Wiener-angle-and-sharp-low-curvature-entry.md), with norm $\le.0065$ on $1/4096>2h$. By M.13 and the identity theorem its complete $m$-th normalized curvature correction equals $e^{imz}$ times the same coefficient at zero. Take $z=\pm is$ and combine the two signs. For the fixed-height-zero trace $x^0_B=B_*(\gamma_b,0)-\widehat B$ we obtain
$$
            \|x^0_B\|_{A_s}\le2\rho=6\,10^{-6},
 \qquad X=\|x^0_B\|_{A^0}<2.876221\,10^{-8}
$$
by [RA.7](R133-supplement-actual-radial-weighted-cap-and-complete-left-receivers.md) on that same actual product and B parity. For $X>0$ use Jensen with weights $|\widehat x^0_m|/X$ and exponential $e^{s|m|}$, obtaining
$$
             \|\partial_\theta x^0_B\|_{A^0}
            \le (X/s)\log(2\rho/X)<.00269.                                \tag{1}
$$
The scalar on the right increases for $0<X<2\rho/e$. The zero case is immediate. There is no analytic claim about the genuinely selected $f_b$.

For the change to the actual $U$, [FHC.1](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md) bounds the original $H^{2963}$ height by $2^{-440-49999998}$, via the graph trace. Consequently $\|U\|_{A^0}+\|U'\|_{A^0}<2^{-120}$ by Cauchy–Schwarz on the fourfold Fourier series. On $|z|\le s$ subtract $V_z(T_zG_b,0)$ from $V_z(T_zG_b,U+zU')$. The argument is in the strict normalized ball of radius $1/4$; along its height segment Cauchy on a disk of radius $1/2$ bounds the first derivative by 2. Thus the difference has norm $<2^{-118}$. Its first derivative at zero equals the real angular derivative of $[x_B(\gamma_b,f_b)-x^0_B]/\rho$, by M.13 and the one real jet of $T_tU$. Cauchy's formula gives the angular cost $<\rho\,2^{-118}/s<10^{-12}$ in $A^0$. Only a polynomial jet of the actual height was evaluated at complex $z$.

For the known difference $B_b-\widehat B$, the actual pointwise bound is $\le10^{-9}$ by the physical estimate in MC. Both real charts are CH.1–2 backgrounds, one at $\delta_*$ and the other at zero. For either one $(u/v)_{\phi\phi}$ costs $<65$ and $(u/v)_\phi$ costs $<1/6$. Also $\|\Phi'\|_\infty\le64/63$ and $\|\Phi''\|_\infty\le(64/63)^3/16$. Hence each physical B second derivative costs $<68$. For a periodic $g$ with $\|g\|_\infty\le e,\|g''\|_\infty\le A$, integrate $g'$ over a one-sided interval of length $2\sqrt{e/A}$ to obtain $\|g'\|_\infty\le2\sqrt{Ae}$ (the zero cases follow directly). Here this is $<.000738$. Altogether
$$
                          \|b'\|_\infty<.00343 .                            \tag{2}
$$

## Return this bound through the exact inverse chart

Use MC's notation with $t=1$ and the physical old ratios $U_o=u_b\circ\Phi_b,\ V_o=v_b\circ\Phi_b$. Both have first derivative $<.52$, and second derivative $<200$ by CH.1–2 and the inverse-derivative inequalities just used. W.27 gives $\|C_b'\|_\infty<1/48$. The pointwise inverse-density change at fixed physical argument is
$$
 |c_1/C_1-c_b/C_b|
 \le 3.26\,|a|\,\|1-c_b/C_b\|_\infty
 \le(3.26/64)|a|.
$$
Indeed $c_b/C_b=j_b\circ\Phi_b$. The old function $c_b/C_b$ has derivative $<.07$. MC(4) therefore gives $\|\Theta_1'-\Theta_b'\|_\infty<.055|a|$. For either old ratio $A=U_o,V_o$, the derivative of $A\circ\Theta_1-A\circ\Theta_b$ costs at most
$[200(.023)1.02+.52(.055)]|a|<4.8|a|$. The remaining two increments before composition are exactly $(b-aU_o)/C_1$ and $-a/(C_bC_1)$. Their angular derivatives are bounded respectively by
$$
 3.26(.00343+.52|a|)+(3.26)^2(\|b\|_\infty+.02|a|)/48,\qquad
               2(3.26)^3|a|/48 .
$$
Multiply each by $1.02$ on composition. Combining with (1) of MC yields
$\|d_{u,\phi}\|_\infty<.0115$, $\|d_{v,\phi}\|_\infty<1.3\,10^{-7}$ and thus $\|d_\phi\|_{L^\infty(\ell^2)}<.012$. Along with MC this gives
$$
 \|d\|_2<D_0=2.28\,10^{-7},\qquad \|d\|_{H^1}<D_1=.012000001 .
                                                                            \tag{3}
$$
The standard $H^t$ norm uses $\langle4j\rangle^t$ and Euclidean Fourier pairs. Spectral interpolation on (3) bounds it by $D_t=D_0^{1-t}D_1^t$ for $0\le t\le1$. This argument has not differentiated a source measurement or taken a complex angle of an unknown nonanalytic height.

## A single full-frequency lift for both source norms

Fix $\ell=1/90000$, $A=300$, $s_r=L-r$ and $\chi=\max(0,1-s_r/\ell)$ for $0\le r\le L$. Use
$$
     H(r)=\chi\, e^{-A s_r |D_\phi|}d,\qquad Q_{\rm new}=Q_{\rm old}+H .
$$
On $[L,R]$ use the actual cap of MC. This is a different lift from its scalar ramp. The periodic Poisson kernel is a probability kernel, so the Euclidean sup norms of both $H$ and $H_\phi$ are bounded by those of $d,d_\phi$, respectively. The mean of $e^{-A s_r |D|}d$ is exactly its original mean. There is no jump of $H$ at $L-\ell$ or in the values joined to the cap at $L$. The new ordinary residual perturbation is $\Delta f=H_r-[F(Q+H)-F(Q)]$ with $Q=Q_{\rm old}$. The signs, both raw components and true metric are unchanged.

For completeness we evaluate both non-divergence source coefficients before integrating. Put $M=7.000001$, $J_1=6.000001$, $J_+=6.013$, $B=4.730$, $G=13.862$. MC bounds $Q,Q+H$ by $M$; the original core scalar fees give $\|Q_\phi\|_\infty<J_1$ and $\|(Q+H)_\phi\|_\infty<J_+$. The known degree96 bound gives $\|Q_{\phi\phi}\|_\infty<384J_1$ by its complete Wiener derivative bound. Use the field of NF.2 with its true signs. Its principal coefficient is $P_+=-\beta I(S_{Q+H})\mathrm{Id}+\langle v+H_2\rangle C_\nu$, satisfying $\|P_+\|_\infty<A_0=B(\pi/8)M^2+GM<189$ and $\|P_+'\|_\infty<A_1=2BM^2<464$. These are induced Euclidean norms. The principal difference multiplying $Q_\phi$ is $-\beta I(S_{Q+H}-S_Q)\mathrm{Id}+\langle H_2\rangle C_\nu$, with the mean included. The remaining terms are $\beta(-H_1,H_2)-\beta S_{Q+H}H-\beta(S_{Q+H}-S_Q)Q$.

On ordinary $L^2$, the source difference consequently costs
$$
       \|F(Q+H)-F(Q)\|_2\le 190\|H_\phi\|_2+890\|H\|_2.                  \tag{4}
$$
Indeed the zero-order coefficient is at most $J_1(BM/2+G)+B(1+3M^2)<890$. For the full $H^{1/3}$ norm, write $m(x,y)=[x^2(x+y)]^{1/3}$. A scalar, vector or rectangular matrix multiplier with pointwise operator norm $x$ and derivative norm $y$ costs at most $m(x,y)$: on $L^2$ it costs $x$, on $H^1$ it costs $x+y$ by the product rule and the Euclidean triangle inequality, and the Fourier Hilbert scales interpolate isometrically. This applies to each displayed radial coefficient at the same $r$.

The operator mapping $H$ to $\beta(S_{Q+H}-S_Q)$ in the pointwise polarization costs $K=B m(2M,J_++J_1)<82$ at this given background and correction. The primitive costs $1/4$ and its deleted coefficient is zero. Multiplying by the remaining known $Q_\phi$ costs $m(J_1,384J_1)$; this also bounds its $H^{1/3}$ norm acting on a constant. The full norm therefore satisfies
$$
 \|F(Q+H)-F(Q)\|_{H^{1/3}}
    \le 290\|H_\phi\|_{H^{1/3}}+2600\|H\|_{H^{1/3}} .                    \tag{5}
$$
In detail $m(A_0,A_1)<285$ and the zero-order coefficient is bounded by
$$
 m(J_1,384J_1)(K/4+G)+B+m(BM^2,2BMJ_+)+m(M,J_1)K<2600 .
$$
There is no complex angular argument here. The interpolation of multiplication operators is the ordinary linear Hilbert-scale inequality at fixed coefficients. The nonlinear force itself was subtracted exactly.

For $\sigma=0,1/3$, Parseval and integration of each exponential square give
$$
 \|H\|_{L^2_rH^\sigma}\le\sqrt{\ell/3}\,D_\sigma,\qquad
 \|H_\phi\|_{L^2_rH^\sigma}\le(2A)^{-1/2}D_{\sigma+1/2},\qquad
 \|H_r\|_{L^2_rH^\sigma}\le\ell^{-1/2}D_\sigma
                 +(A/2)^{1/2}D_{\sigma+1/2}.
$$
In the last two terms integration to infinity only enlarges the nonzero-mode integral, and the zero angular mode contributes zero there. In the first term and in the radial cutoff derivative the actual mean is present. Use $(A_\sigma,B_\sigma)=(190,890)$ or $(290,2600)$ from (4) or (5) to obtain
$$
 \|\Delta f\|_{L^2_rH^\sigma}
 \le [\ell^{-1/2}+B_\sigma\sqrt{\ell/3}]D_\sigma+
             (A+A_\sigma)(2A)^{-1/2}D_{\sigma+1/2}.                       \tag{6}
$$
Direct bounds from (3) are $D_{1/2}<.00005231$, $D_{1/3}<.000008545$ and $D_{5/6}<.001961$. Substitution gives the two stated strict bounds. The addition to the separate true scalar even-mean body source is included in (6). The original residual of $Q_{\rm old}$ is added separately. The lift is supported on the true positive side of the core, matches the physical cap in value, and does not solve the uncorrected interior forcing or automatically qualify the inverse at its changed coefficients. No shared spatial frame, period, or closed-surface conclusion follows from these source bounds.
