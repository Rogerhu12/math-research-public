# A material $H^1$ covector for the true physical rotation at the analytic lock

Use the R516 lock on the degree-96 physical scalar with SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Its scalar is $v+c_*$, $|c_*|<d=8.959390\,10^{-11}$. The R511 choice of $\nu_*$ affects only the southern positive ring, disjoint from the closed negative band. The R517 parameter $\kappa_*$ enters the auxiliary equation. The full threefold material return $R$ on the base $\tau_b=5.44979216741113$ is therefore the same physical return as in R516. Write $\Phi$ for its rotation lift measured in physical radians, with period $2\pi/3$. For every smooth scalar direction $z$ the derivative extends continuously for the norm $\|z\|_1^2=\int\langle |z|^2+|z_\tau|^2+|z_\theta|^2\rangle\,d\tau$, where brackets denote normalized physical-angle mean. At this point,
$$
 |\Phi_v z|<150.926687\|z\|_1\quad(z\ne0),\qquad
 |\Phi_\eta|<8990.575430,\qquad|\Phi_{\lambda_{\rm metric}}|<1038.443385,\qquad
 \Phi_\nu=\Phi_\kappa=0.
$$
These are the partial derivatives with the other inputs fixed. The physical constant has $0.56413927<|\Phi_v1|<1.47423009$. Both $\eta$ and $\lambda_{\rm metric}$ are the original physical R487 controls.

## Transferring the full two-leg volume integral

Put $C=B_{\theta\theta}$, $M=B_{s\theta}$, $X=B_{ss}$, $P=v_\tau/w$, $A=v_\theta/w$, $m=\pm\sqrt{-k}$. Under the constant change $v\mapsto v+c$ these quantities and $\Omega=-w^2 C$ remain fixed. The two branch speeds and the signed logarithmic derivatives of their transported flux are
$$
 s_c=(-M-m\sqrt{W_c}/w)/C,\qquad E_c=u(1+X/C)+m(A-s_cP)/\sqrt{W_c},\qquad W_c=W+2c .
$$
In particular $\partial_c E_c=-m(A+PM/C)W_c^{-3/2}$. The scalar jet multiplier in the R496 volume formula is the vector
$$
 B_c=(wm/\sqrt{W_c},\ us_c-mP/\sqrt{W_c},\ uX/C-ms_cP/\sqrt{W_c}).
$$
Its third entry has derivative $-mPM/(C W_c^{3/2})$ after combining the two speed terms. Only its absolute value enters. Use the closed band bounds $|C|>.38823$, $|M|<1.141$, $W_c>.63157$, $w\in(.9987,1.722)$, $|m|<\sqrt{9.543}$, $|P|<1.511$, $|A|<.512$, $|u|<1.001$ and $|v+c|<2.213$. They imply
$$
 |\partial_c s_c|<10.026,\qquad |\partial_c E_c|<30.484,\qquad |\partial_c B_c|_2<35.118.
$$
For every old oriented prefix or suffix, the change of its integrated angular supremum or infimum costs at most $L_Rd\sup|\partial_c E_c|$, where $L_R=2(t_+-t_-)<3.12$. This uses envelopes in physical material angle and so allows the foot itself to move. R496's actual 2952 complete time intervals have $\Omega_b>.63234425$, $\Omega<2.966(7.525)$, and exponents below $1.056490$ for the scalar and $.829237$ for the metric algebra. In the scalar square-root bound the total multiplier grows by at most $\exp(1.5 L_R d\sup|\partial_c E_c|)$. Before this multiplier add
$$
 d\,\sup|\partial_cB_c|_2\,e^{1.056490}
       \sqrt{2L_R\,\sup\Omega/\Omega_b^3}
$$
to the old $24.582827$ volume norm. This is the triangle inequality in the weighted radial square integral.

The regular part of the physical metric integrand is
$$
 \dot u\,w(s_cP-A)+2g(wm(v+c)/\sqrt{W_c}-s_cw^2).
$$
Its change divided by $d$ is bounded by $|\dot u|w|P|\sup|\partial_c s_c|+2|g|(w|m|(W_c^{-1/2}+|v+c|W_c^{-3/2})+w^2\sup|\partial_c s_c|)$. The old integrator separately took the absolute bound of the coefficient of $1/m$, namely $-w\sqrt{W}\dot k/2$. That absolute integral grows by at most $1+d/.63157$, by the square-root ratio; it already includes the endpoint factors for the two moving simple zeros. Multiply the final metric bound by $\exp(L_Rd\sup|\partial_cE_c|)$. Use $|g|<1.234,|\dot u|\le13.261w$ for $\eta$ and $|g|\le1,|\dot u|<4.2$ for the compact R487 profile. For the latter, differentiating its defining $\exp(1-1/(1-x^2))$ and bounding $y^2e^{1-y}\le4/e$ on its halfwidth $.71737444$ suffices. The resulting scalar volume $H^1\to L^2$ norm is below $24.582828$; metric $L^\infty$ norms are below $2681.419024$ and $309.713418$.

## Integrating against the actual invariant measure

Let $h$ be the actual R516 conjugacy at the chosen base. In physical radians $h(x+2\pi/3)=h(x)+2\pi/3$. Its derivative equals its normalized-angle derivative. R516 gives $0.32682071<h'<3.352917=:H$. For smooth variations conjugate by this fixed $h$. Every weak limit of invariant probabilities of the varied circle maps equals the uniform probability of the limiting irrational rotation, so the angular derivative is the physical mean $\langle h'(R)h'\,\dot R\rangle$. The return variation contains the coordinate term $G\circ R-R'G$, $G=z_\theta/\Omega$ on the base. Invariance of $h'\,dx$ and $h'(R)R'=h'$ make its integral precisely zero. The remaining volume expression has the preceding $H^1$ bound and gives the extension by density. No function-valued $L^2$ trace of $z_\theta$ is required. For physical metric variations the interior turn-velocity terms cancel by equality of the two speeds there.

The weight $h'(R)h'$ has $L^1$ norm at most $H$ and $L^2$ norm at most $H^{3/2}<6.139517$, since $\langle h'\rangle=1$. Multiplying the three volume prices gives the displayed partials. For $z=1$, R516's all-angle derivative in normalized single-foot coordinates has absolute value between $.84620892$ and $2.21134513$ with fixed sign. The physical return in radians has twice its mean divided by three. The analogous derivative in cycles has absolute value between $.2693566650$ and $.7038930167$. In a splitting $z+C_0$ with, for instance, $z$ of zero southern mean, a prescribed phase-row value $r$ can thus be enforced at linear order using
$$
 |C_0|\le |r|/.56413927+267.535\|z\|_1+15936.801|\dot\eta|+1840.758|\dot\lambda_{\rm metric}|.
$$
Both original gauges annihilate a constant. Its contribution to the material equation and the raw cap fluxes still enters their rows.

## Exact low elimination within the phase equation

Equivalently keep the scalar constant inside the known R517 full-radial head $A_7$ with parameter coordinates $(16\dot\eta,\dot\kappa)$. The restriction $\Phi_P$ of the true rotation covector to this product has norm less than $581.828$. In the phase equation after eliminating the whole head, the high covector becomes $\Phi_Q-\Phi_P A_7^{-1}D$. Here $D$ is the true high-to-head map, including the genuine raw cap contributions. Using $3091.614$ for the inverse and the R514 same-point translated-form prices gives complete weak shell bounds for the **second term** alone:

| First physical mode index $J$ (harmonic $3J$) | $\|\Phi_P A_7^{-1}D Q_{\ge J}\|$ |
|---:|---:|
| 1120 | $<.664560$ |
| 1575 | $<.000318264$ |
| 2049 | $<1.108\,10^{-7}$ |
| 4097 | $<1.265\,10^{-22}$ |

The direct covector on the shell remains in the reduced equation. If the free variable is the independent metric control, the effective phase column involves $\Phi_{\lambda_{\rm metric}}-\Phi_P A_7^{-1}B_{\lambda_{\rm metric}}$. Proving transversality after the material and cap equations and controlling all intermediate angular modes remain open.

[R496 full volume formula and signed interval envelopes](2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md) · [R516 actual labels](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) · [Same-point R517 and physical shell prices](2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md) · [Directed arithmetic](2026-12-07-e68bc6c3-R487-true-physical-rotation-weak-covector.mjs) · [Receipt](2026-12-07-e68bc6c3-R487-true-physical-rotation-weak-covector-receipt.json)
