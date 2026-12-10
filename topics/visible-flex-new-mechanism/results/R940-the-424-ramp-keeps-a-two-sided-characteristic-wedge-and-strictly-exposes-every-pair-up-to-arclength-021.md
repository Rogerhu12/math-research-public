# A two-sided characteristic bound gives uniform ordered exposure on all short arcs

Use the [new 4.24 input and full belt estimates](R940-the-424-seat-and-its-complete-negative-belt-cross-the-terminal-ramp-with-a-regular-Gauss-graph-and-strict-focal-and-flow-margins.md). For any two marks whose shortest **waist arclength** separation is $\ell\le .21$,
$$
 N_i\cdot(Y_i-Y_j)\ \ge\ .00012\,\ell^2,\qquad Y=X-.295 N
$$
on the true parabolic rim. This is in either order, with no mesh size or derivative bound on the angular variation of the terminal shape used in the pair test itself.

In the rapid ramp put $\mathcal D=\partial_z-(C/J)\partial_u$ and $D^2=d^2(1-\tau^4)$ as before. For $\sigma=\pm1$, differentiate a new combination:
$$
 \left(\mathcal D+\frac{\sigma D^2 h}{dJ}\partial_u\right)
 (h+\sigma C/d)
 =-\frac{\tau^4 h}{J}C_u+
 \frac{J'}{J}\left[h(1-C^2+D^2h^2)
 -\frac{\sigma C}{d}(1+C^2-D^2h^2)\right].
$$
The $h_u$ terms cancel and the factor $\tau^4$ costs just one fifth of the width. At the start the two quantities are $p,q\ge .322$. From the weighted derivative estimate $|(R-S)R_u|,|(R-S)S_u|\le D G$ and $R-S=2Dh$ we have $h|C_u|\le G/2$. Thus both combinations stay above
$$
 .322-[295/10+.154\cdot35(6+4/.7)]/8192>.3106 .
$$
In particular $h>.3106+|C|/.7$. Separately $|C|\le .35(5.708-.322)+.016<1.91$.

Write $r=.295$. At the rim $|T_u|<3.5$ and $|V_u|<.72$ by $J_b<1.024$, $J'_b<.154$, $k<3.34$, $|m|<.65$. For any two addresses $s,t$ on the short arc,
$$
 T_s\cdot T_t\ge1-3.5^2\ell^2/2,\qquad
 |T_s\cdot V_t|,\ |V_s\cdot T_t|\le H=.154\ell+3.5(.72)\ell^2/2\le.087906 .
$$
Indeed integrate $V_u=J'T-JmN$ and in the normal product subtract the tangent at the current integration address. Consequently
$$
 \frac{h_t}{J_b^2 k_s} N'_s\cdot Y'_t
 =(T_s+C_s V_s)\cdot[(h_t-r)T_t-r C_t V_t]
 \ \ge\ .561(h_t-r)-.295|C_t|(1.91+.088)>.0087
$$
by the combination bound. The notation $h_t,k_s$ here denotes evaluation, not derivatives. With $h<5.73$ this gives $N'_s\cdot Y'_t>.00026$ throughout the triangle. Since $N_t\cdot Y'_t=0$, integrating the mixed kernel over the ordered triangle proves the stated result, also after reversing the parametrization. A computation for long arcs need therefore exclude only separations bounded away from zero.
