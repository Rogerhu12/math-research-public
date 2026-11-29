# R150. An exact principal-field-preserving negative-core family on the cap-matched trial

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved on one fixed selected metric.** Over the [full-frequency cap-matched trial](R150-nonlinear-actual-full-frequency-cap-matched-core-trial.md) (MC), or its [strong-source lift](R150-nonlinear-strong-source-for-the-cap-matched-collar-trial.md) (CS), arbitrary real odd negative-core controls on the interval specified below, with sup norm at most $10^{-7}$, give an explicit family preserving the two complete characteristic fields, the exact physical phase equation, the actual matched cap, its selected far input, and the waist curvature trace. The true moving even mean, its residual and its second derivatives are tracked. The remaining body residual has a fixed principal part and just one extra radial reaction coefficient. On this family the actual supported parameter particular still has its original positive phase pivot and strictly negative cap-anchored physical height pivot, on the same trial and in one world placement. These trial states need not solve the Codazzi system.

Use [RP](R144-supplement-full-off-constraint-principal-return-Hessian.md), [NF](R133-supplement-divergence-nonlinear-core-source-and-complete-finite193-receivers.md), [SM](R144-supplement-mean-exact-compact-centres-on-the-selected-metric.md), [CW](R147-supplement-actual-cap-world-anchors-and-supported-nu-height.md), [AWH](R147-supplement-actual-complete-reference-world-height-and-anchor-budget.md), [APHI](R147-supplement-actual-nonzero-phase-border-of-the-strict-parameter-particular.md), and [HP](R147-supplement-actual-height-pivot-and-complete-phase-mean-transfer.md). Keep $\eta_0,\nu_{\delta_*}$, both tail choices, the original conjugacy lift and its phase constant, and the cap's original axial world.

## Preserve the full characteristic data at finite amplitude

Let $I=(.19,.20)$. It lies strictly after $b=9/50$ and before the certified strict-negative endpoint $.2333968743003$. Here the starting state $Q=(u,v)$ is exactly the old $Q_0+\delta_* Z$. The raw gap $|v_{\rm raw}|>.09$ from SM.23–24 and the selected-to-raw allowance $<2\,10^{-9}$ give $-v>.0899$. The complete state bound is $|Q|<7.000001$, and RP.5 gives $K<0$, $|K|<1.061$. Negative smooth controls below use compact radial support in $I$ and the original fourfold odd reflection in $\phi$; piecewise smooth controls agreeing at the original interfaces work as well. Put $\|w\|_\infty\le10^{-7}$. With $S=u^2+Kv^2$ set
$$
 Z=-2uw-Kw^2,\quad X=\sqrt{v^2+Z+\lambda},\qquad
 U=u+Kw,\quad V=-X .                                                       \tag{1}
$$
At each $r$ define $\lambda$ by $\langle V\rangle=\langle v\rangle=m$; all means here use the actual normalized moving circle. Its unique value is bracketed by
$$
 -\max_\phi Z\le\lambda\le-\min_\phi Z .
$$
Indeed at the two endpoints the square root is pointwise at most, respectively at least, $-v$. It is real throughout the bracket, since $\|Z\|_\infty<1.401\,10^{-6}$ and $X>.0898$. The mean is strictly monotone, including the singleton-bracket case. Continuity and smooth dependence on the actual smooth pieces follow by the implicit derivative $\langle 1/(2X)\rangle>0$. Outside the control support $\lambda=0$. Thus no jumps are inserted. In particular $X<7.001$, $|U|<7.001$, and the whole state $\widetilde Q=(U,V)$ has Euclidean sup norm $<7.001$ there. More explicitly,
$$
 |U-u|\le1.061\|w\|_\infty,\quad
 |V-v|\le {2(14.000002+1.061\,10^{-7})\over.0899+.0898}
            \|w\|_\infty<156\|w\|_\infty .                                 \tag{2}
$$
For a nonzero $w$ the odd state changes, since $K<0$ on its support. The bounds are continuous at $w=0$.

Algebra gives the exact full-field identities
$$
        U^2+KV^2=S+K\lambda(r),\qquad \langle V\rangle=m,\qquad
       F_\sigma(\widetilde Q)=F_\sigma(Q),\quad\sigma=\pm .                 \tag{3}
$$
Indeed RP.5 has $F_\sigma=\beta I(S)-\sigma c m$. The same identities hold outside $I$ on the full negative interval since the state there is unchanged. Thus both chronological flows, their material labels and their complete terminal lifts in RP.6–7 agree, including the reverse leg. The waist chart itself is unchanged. Consequently the genuine physical $P_\theta=\Theta_0P\Theta_0^{-1}$ and its original selected conjugacy equation agree exactly as functions, with the same rotation and constant. This uses the actual vector fields, not a scalar phase average or a bound on an approximate conjugacy. There is no use of a new metric parameter to restore that phase. Since the support is also disjoint from the positive collar, MC's full $B,C$ match and its original strong selected $\gamma_b$ and $f_b$ persist.

## Complete first and second derivatives of the scalar correction

At fixed $r$ let $d\omega=X^{-1}d\phi/\langle X^{-1}\rangle$, with $d\phi$ normalized, and
$$
 \mathcal L_X f=X^{-1}(f-\langle f\rangle_\omega).
$$
On real physical $L^2$ this is the positive operator $D-(D1\otimes D1)/\langle D1\rangle$, $D$ multiplication by $X^{-1}$. Weighted Cauchy–Schwarz gives $0\le \mathcal L_X\le D$, hence $\|\mathcal L_X\|_{2\to2}\le1/.0898$. Its $\infty\to\infty$ norm costs at most $2/.0898$. For first directions $e,k$ and mixed subscripts, implicit differentiation of (1) yields
$$
 \lambda_e=2\langle Ue\rangle_\omega,\qquad V_e=\mathcal L_X(Ue),\qquad U_e=Ke,
$$
$$
 \lambda_{ek}=2\langle Kek+V_eV_k\rangle_\omega,\qquad
 V_{ek}=\mathcal L_X(Kek+V_eV_k),\qquad U_{ek}=0 .                         \tag{4}
$$
Both derivatives of the complete even mean are zero because that very mean was fixed in (1); its unperturbed value and its independent PDE equation remain. Since $\|d\omega/d\phi\|_\infty<79$ and its mean is one, its $L^2$ norm is $<\sqrt{79}$. Thus
$$
 \begin{array}{ll}
 \|V_e\|_2<79\|e\|_2,&\|V_k\|_\infty<157\|k\|_\infty,\\
 |\lambda_e|<125\|e\|_2,&|\lambda_k|<15\|k\|_\infty,\\
 \|V_{ek}\|_2<139000\|e\|_2\|k\|_\infty,&
 |\lambda_{ek}|<221000\|e\|_2\|k\|_\infty .
 \end{array}                                                               \tag{5}
$$
For the last line $1.061+79(157)=12404.061$ is sufficient, multiplied by $1/.0898$ or $2\sqrt{79}$. Zero directions satisfy non-strict bounds. There is no angular derivative loss or division by a Fourier frequency. Strong smooth backgrounds justify the ordinary derivatives; (5) extends the displayed slots to their indicated classes without changing the nonlinear domain.

## A linear interior test at fixed principal data

Use the true negative-core field in NF.2. Define $C_\nu=\gamma_{\rm rad}J(K)$, $J_0=\operatorname{diag}(-1,1)$, $A=-\beta I(S)\mathrm{Id}+m C_\nu$, and $R=\beta J_0-\beta S\,\mathrm{Id}$. Write $z=\widetilde Q-Q$, $f=Q_r-F(Q)$ and $\widetilde f=\widetilde Q_r-F(\widetilde Q)$. The complete residual on the controlled interval is
$$
 \widetilde f=f+(\partial_r-A\partial_\phi-R)z
                         +\beta K\lambda(Q+z),\qquad
 \langle\widetilde f_2\rangle=\langle f_2\rangle+\beta K m\lambda .         \tag{6}
$$
This identity includes all amplitudes in (1). The mean identity follows by integrating the conservative form $\langle F_2(Q)\rangle=\beta(1-\langle S\rangle)m$. It includes $\partial_\phi I=P_\perp$ on the full circle.

More generally, to test for an exact solution on any such negative interval with the prescribed $m,I(S)$ and fixed trace, its increment must solve the *linear* equation
$$
 [\partial_r-A\partial_\phi-R-(\langle f_2\rangle/m)\mathrm{Id}]z
        =-f+(\langle f_2\rangle/m)Q .                                      \tag{7}
$$
An exact solution also satisfies the pointwise scalar identity
$$
           \beta[S_{Q+z}-S_Q]=-\langle f_2\rangle/m .                      \tag{8}
$$
Indeed the mean equation in (6) gives $\beta K\lambda=-\langle f_2\rangle/m$ directly, without dividing by $\beta K$, even when treating a vanishing coefficient by a one-sided limit. Conversely (7)–(8) together with the prescribed $m$ and $I(S)$ give $\widetilde f=0$ by the original field. In a forward Cauchy solve with zero initial mean increment, the even mean constraint propagates in (7): the RHS has even mean zero and the mean of its homogeneous angular operator is multiplication by $\beta(1-\langle S\rangle)+\langle f_2\rangle/m$. This is a signed compatibility test for an actual solution on this restricted leaf, not a claim that the solution of (7) automatically satisfies (8). No new division by a turning eigenvalue, by the drift coefficient, or by a fourth Fourier factor is used.

For later weak reception the true second source on the fixed leaf is explicitly
$$
 (\partial_r-A\partial_\phi-R)z_{ek}+
 \beta K[\lambda_{ek}\widetilde Q+\lambda_e z_k+
                       \lambda_k z_e+\lambda z_{ek}].                      \tag{9}
$$
In particular it costs $<1.4\,10^8\|e\|_{L^2_{r,\phi}}\|k\|_\infty$ in the joint distributional $H^{-1}_{r,\phi}$ pairing with unit $H^1$ tests, with zero extension across the compact radial support. To check this, TH.7's core constants $B=4.730,G=13.862$ and the old $\|Q\|<7.000001$ give $\|A\|<189,\|A_\phi\|<464,\|R\|<237$. Integrating the angular derivative by parts costs $\|A\|+\|A_\phi\|$ and the radial derivative costs one. Use (5), $|z_k|<158\|k\|_\infty$, $\|z_e\|_2<80\|e\|_2$, $|\lambda|<1.401\,10^{-6}$ and $|\beta K|<4.730$ in the remaining ordinary term. Explicitly the coefficient is at most
$$
 891(139000)+4.730[221000(7.001)+125(158)+15(80)
                                      +1.401\,10^{-6}(139000)]<1.4\,10^8 .
$$
The weak norm in this line uses one **joint** test derivative. It is distinct from the ordinary-in-$r$, angular-weak source window of a specific high inverse. No such inverse is claimed on this distribution space.

## The actual supported height and phase borders on this same family

Use the single actual axial cap placement of CW.6. Below $L$ propagate its frame and position in the original material angle using the current trial's passive radial equations. MC gives continuity of the entire curvature state at $L$; no rotation, translation or new angular phase is fitted there. The physical cap is a solution. The interior is a passive model with its explicitly retained residual. The original degree and quarter-turn equivariance of the reflected data are preserved by (1) and radial uniqueness.

The original $[0,b]$ state and intrinsic metric are untouched. On $[b,R]$ use the original NP particular with zero state variation, fixing the actual cap, its data, all other parameters, chosen placement and the single height translation. The metric $\nu$ bump and its derivatives vanish there. The new base coefficients may differ on $I$ and the small collar; the NP state variation and its direct $\nu$ forcing are both identically zero there. Thus CW.28 still solves the entire linearized body for the parameter particular, and uniqueness for the differentiated radial geometric equations gives $K_b=Y_b=0$ as in CW.29. The two characteristic fields themselves are *unchanged*, including between $b$ and the root. Hence their transported labels agree exactly; APHI.3 evaluates the same integrand on the same $[0,b]$. The original phase border is still
$$
                         .038736784<c_P<.038768096.                        \tag{10}
$$

For the actual height row CW.11 bounds the cap-to-raw component-sup error by $.000142$. The new inner error to raw is smaller: on the control use (2) and the old $2\,10^{-9}$ allowance, and on the disjoint positive collar use MC's $2.28\,10^{-7}$ and that allowance (CS's Poisson contraction gives the same sup bound). Thus the very same *whole-interval* hypothesis $e=.000142$ applies in CW.12–15. The metric differs from the original raw one only by $|\delta_*|<10^{-10}$. Using the single cap anchor through the whole original $[0,R]$, the vertical frame error at $b$ and the position error modulo the single fixed translation obey $a_0<.002235,\ p_0<.004288$. The short $[0,b]$ relative kernel $A^T(Jy+gx)$ and its waist density correction $g$ are unchanged; so are its true norm and the mean-zero identity for $g$. Therefore AWH.8 bounds the complete height-column change from the reference by $.031082487(.002235)+.006877446(.004288)<.000099$. With AWH.1 one obtains the same genuine strict interval
$$
                             -.02547<c_H<-.02513 .                         \tag{11}
$$
The original amplitude column, measured on the same unchanged short response, remains HP.1's $-.006275<c_A<-.006264$. In particular HP.2's signed ratios continue to apply to this one column at these cap-matched, phase-matched trials. Height, phase and amplitude are different observables. Equations (10)–(11) do not turn a single design variable into two independent parameters or give the corrected regular Schur entry.

Consequently this family keeps the selected phase and all cap curvature values simultaneously at the original intrinsic metric, with the complete supported particular and its actual height sign in the same world. An interior GC solution still requires the full ordinary residual, including (6), to vanish. The scalar invariant and linear test (7)–(8) are additional structure on this fixed-principal restriction; a general solution need not preserve each individual ray field. Neither the two characteristic matching means for a future general variation nor the fourth physical Robin and independent world/waist equations have been replaced by (3). No closed embedded family or reach certificate is asserted.
