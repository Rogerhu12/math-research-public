# Crossing the northern shell with the original amplitude and the scalar step

Let $B_\xi(0)$ be the actual R517 linear area row of the phase control from R528. At the R516 anchor take any scalar increment $z$ whose absolute value, two unit gradients and three unit Hessian components are bounded by $e\le2\,10^{-5}$ on the complete support $h[a,a+4\ell+\epsilon]$ below the northern turn. The value and gradients in this definition are measured in the original locked metric. Take the actual $m=3$ or $7$ upper bound on the old amplitude increment and on $|\xi|$ from R528, and leave the previously chosen positive metric $\nu_*$ fixed. Denote the full R501 pulled-back and multiplied area row in the R517 normalization by $E$. The localized quantity estimated here is
$$
 E(z,\delta\eta,\xi)-E(z,\delta\eta,0)-\xi B_\xi(0).
$$
The frozen auxiliary profile cancels exactly. The true polar rows and the gauges are identical in the two nonlinear evaluations. In the normalized complete material $H^1$ dual the following are strict upper bounds.

| $e$ on the shell | $m=3$ | $m=7$ |
|---:|---:|---:|
| $5\,10^{-6}$ | $7.126\,10^{-12}$ | $8.219\,10^{-12}$ |
| $10^{-5}$ | $1.424\,10^{-11}$ | $1.643\,10^{-11}$ |
| $2\,10^{-5}$ | $2.847\,10^{-11}$ | $3.283\,10^{-11}$ |

These bounds require the indicated scalar jet hypothesis; they do not estimate the rest of the annulus or the actual size of $z$.

### Finite difference before the circle flow

Use the [finite determinant identity](2026-12-07-e68bc6c3-R487-broad-phase-gauss-remainder.md) with the starting field and metric already changed to $v+z$ and $g_1=e^{2\delta\eta g_\eta}g_*$. A subscript 1 indicates these values. The prefactor at the start of the shape increment is $A_1=(C_*/C_1)W_1^{-3/2}$. With $Y_1=w_1^2F_1$, the three linear coefficients on $\gamma'',\gamma',\gamma$ where $\gamma=\xi d$ are
$$
 A_1W_1,\quad A_1[D_{2,1}-Y_1P_1/C_1],\quad
 A_1[2(w_1^2-D_{1,1})+Y_1 J_1],\qquad
 P_1=(p+z_\tau)/w_1^2,\quad J_1=2(C_1+1)/C_1-3T_1/W_1 .
$$
These formulas include the variation of $(-C_1)^{-1}$. The metric increment changes neither scalar coordinates nor the north clock. To bound the change in these three coefficients relative to the original anchor use $|\delta\eta g_\eta|<1.234|\delta\eta|$, $|\delta\eta c_1|/w<13.261|\delta\eta|$ and $|\delta\eta c'_1|/w^2<1833.044332|\delta\eta|$. For instance, if $s_o=e^{-2\delta\eta g_\eta}$ and $P=p/w,A=v_\theta/w$, the transformed mixed component is
$$
 M_1=s_o\left[M+z_{s\theta}-(A+z_\theta/w)\delta\eta c_1/w\right] .
$$
The two diagonal elements have the corresponding opposite signs and the subtracted identity. The checker estimates $W_1$, $C_1$, the full determinant, $D_1,D_2$ and $J_1$ by telescoping each product once. All denominator differences keep the original and changed positive lower bounds. For example, if $c=|\delta C|/.3882$, $x=|\delta W|/.6315$, then $c,x<.001$ and the change of $A_1W_1$ costs at most $1.27(c+x/2)$. The true base whole-strip prices used here are $|X|+|C|<15.677$, $|M|<1.142$, $|C|<7.525$, $|p|/w<1.511$, $|v_\theta|/w<.512$, $|K|<2.477$. They imply $|D_1|<83$, $|D_2|<43$ on the real support. The unchanged R507 southern metric vanishes there. The finite pure-$\xi$ remainder at this changed starting field is bounded by the previous exponential formula with its own nonzero $Y_1$.

### Actual R501 output map

Throughout the support $\chi=1$. The time-one circle flow has displacement bounded by $e/(1.59065\cdot.3882)$ because its frozen generator is $-z_\theta/(w^2C_*)$. The multiplier differs from one by at most $1.0001e/(1.59065\cdot.3882)$ from its actual exponent $u z_\tau/(w^2 C_*)$ and $|u|<1$. Only the frozen linear row needs to be differentiated to bound the composition error. Its leading $\gamma''$ coefficient has exact angular derivative $(pM+v_\theta C)W^{-3/2}$. The $\gamma'$ and $\gamma$ coefficients, before angular differentiation, are bounded by $101$ and $590$ on the true Möbius strip $|\Im y|\le.045$ using the R496 complex field bounds and $|F_*|<2.85\,10^{-8}$. Cauchy's formula and $|dy/d\theta|<7.527$ on the real circle give derivative bounds $17000$ and $99000$ respectively. The corresponding real undifferentiated coefficients are bounded by $1.26,87,346$. This procedure uses the field values only on the same radial support, since the flow acts on angles.

The integrated weights for the three coefficients are at most $4h\ell|\xi|,\ 2h^2\ell^2|\xi|,\ 2h^3\ell^3|\xi|$. The pure quadratic term is supported on an interval of length $h(4\ell+\epsilon)$. The cutoff-to-volume test costs $1.000000001$ in the normalized material norm. These integrals and the flow-displacement inequality give the table.

[Rational checker](2026-12-07-e68bc6c3-R487-broad-phase-gauss-cross.py) · [Signed source and full-parameter remainder inputs](2026-12-07-e68bc6c3-R487-reversed-locked-source.md) · [Directed output](2026-12-07-e68bc6c3-R487-broad-phase-gauss-cross-receipt.json)
