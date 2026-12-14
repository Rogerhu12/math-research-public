# R4192. Sharper pullback costs for the same material maps

Keep $T=I+V$ of R3948. For $m\le1$ replace the price errors in R3924 and R3948 by **.0000162 and .000311 ppb** respectively. The first bound uses the narrower R3924 field limits and $H=0$. In R4000 one may use $.00196$ in place of $.00212$.

**The initial surface.** On the support use R3860 at zero including the separate initial correction row. The bounds before pressure are $2.4,5.6,250$. For the initial pressure $W$ use GLOBAL_PRESSURE_JET of R3924 as in R3944, including the initial endpoint of 0. The first two derivative bounds are $1.3\cdot10^{-6},.0009$ in Frobenius norm, counting both mixed entries. These include the angle scale of R3964, whose change from unity is below $10^{-14}$.

The pressure mesh is checked against the stored arrays by knotsx and knotsq of [49252921037](https://github.com/Rogerhu12/math-research-public/actions/runs/49252921037). Radial widths are $.060/15,.075/7,(2.64-.135)/90$ to within $10^{-13}$, and physical angle widths $\pi/144$ to within $10^{-13}$ after multiplying by $\pi/(2q_{72})$. For the degree-six rectangles, apply Markov to the scalar product of $D^2W$ with any unit tensor, in either coordinate separately. Conversion from $[-1,1]$ costs twice the reciprocal width. Thus
$$
 \operatorname{Lip}D^2 W\le .0009\cdot72\sqrt{.00399^{-2}+.0218^{-2}}<17 .
$$
This controls arbitrary mixed directions by Cauchy and holds across the joins by continuity. It uses no inverse widths from the graph mesh. For the pressure initial $X$ we can therefore use $2.41,5.61,275$ for the differential, Hessian and its Lipschitz bound.

**Metric transport.** Take $G=g_X$, $G(e,e)=1$, $|e|\le1/.21$. On the segment $0\le s\le1$ put $B_s=dX(z+sV)(I+sDV)e$ and $d_s=|B_s|^2$. Then $|B_0|=1$, and with $a,b$ from the applicable test
$$
 |B'_s|\le\epsilon=\frac{2.41a+5.61b(1+a)}{.21},\qquad
 |B''_s|\le\gamma=\frac{275 b^2(1+a)+11.22ab}{.21}
$$
almost everywhere. Hence $|d_s-1|\le\eta=2\epsilon+\epsilon^2$ and $|d''_s|/2\le\rho=\epsilon^2+(1+\epsilon)\gamma$. The error in using $G+\mathcal L_VG$ is bounded by $\rho$. In R4000 the denominator interpolation error is bounded by $\rho L$. Here $\epsilon<1.231\cdot10^{-7}$, $\gamma<4.13\cdot10^{-16}$, $\rho<1.558\cdot10^{-14}$ for R3924. Also $|dN_Y(e)|<3.024$ by R3848 and curvature. Thus $|dU(e)|^2\le(2.92\cdot10^{-7}/.21)^2+(3.024\cdot3.62\cdot10^{-9})^2$ before smoothing. Allow $1.934\cdot10^{-12}$ after smoothing. The R4000 interpolation charge is below $.00196$ since $[10^9(1.934\cdot10^{-12}+\rho)+2\rho]/(1-\eta)<.00196$.

**Initial height.** Write $J=C+H^2g_{N_X}$ in the notation of R3948. Use $\|J\|\le4.5\cdot10^{-9}$ and $\operatorname{Lip}J\le1.97\cdot10^{-6}$ in chart norm. For the latter use
$$
 11.22|dH|+2|H|(275+5.61\cdot10)+2|dH|\,|D^2H|+10^{-11}.
$$
The last allowance covers the derivative of $H^2 g_{N_X}$, since $|D^2N_X|<50000$ by twice differentiating orthogonality and unit length with stretch $.21$ (tangential part at most $(275+2\cdot10\cdot5.61)/.21$, normal part at most 100). Put
$$
 \zeta=\frac{1.97\cdot10^{-6}b(1+a)^2+4.5\cdot10^{-9}(2a+a^2)}{.21^2},
 \qquad \eta'=\eta+\frac{4.5\cdot10^{-9}(1+a)^2}{.21^2}.
$$
These bound $T^*J-J$ and $T^*(G+J)-G$ in $G$ norm. For $H=0$ use $\zeta=0,\eta'=\eta$. The ppb price error before smoothing is bounded by
$$
 \frac{10^9(\rho+\zeta+3.024^2(\|h\|_\infty^2+\|H\|_\infty^2))+\eta'}{1-\eta'} .
$$
For R3948 use $\rho<2.466\cdot10^{-13},\zeta<6.18\cdot10^{-14},\eta'<1.087\cdot10^{-6}$. The stated strict bounds follow, choosing one sufficiently small averaging radius as in R3948 for both initial and moving graphs.

Alternatively use the exact unsmoothed graph Gram and compare to $g_{X+dX V}+T^*J$, normalizing by this latter metric. If the resulting price is at most one, its error is below $.00000042$ ppb for R3924 and $.0000045$ for R3948. Indeed the squared norm of $B_0+B'_0$ differs from $d_1$ by at most $(1+\epsilon)\gamma$ by Taylor's inequality. Divide by $1-\eta'$ and multiply by $10^9+1$ before the arbitrarily small averaging loss.
