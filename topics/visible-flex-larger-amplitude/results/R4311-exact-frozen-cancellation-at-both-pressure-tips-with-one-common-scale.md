# R4311. Exact frozen cancellation at both pressure tips with one common scale

Use the two decimal pairs $K_1,10^9E_1$ of R4211. Take a reference form $K_0$ with its upper triple in the corresponding row below.
$$
\begin{array}{c|ccc}
 &a_0&b_0&c_0\\ \hline
 1&[-.37,-.35]&[.070,.073]&[.67,.68]\\
 2&[-.056,-.055]&[.030,.033]&[.56,.57]
\end{array}
$$
For each pair consider the frozen path $K=(1-z)K_0+zK_1,\ E=zE_1$, $0\le z\le1$. Use the printed axes without diagonalizing. For both paths take
$$
 e=.032,\quad\beta=.125,\quad N=1/\ell=2300 .
$$
The R4291 corrected leading tensor including a scalar normal shift can be made **identically zero**, continuously from the reference, with leading absolute curvatures below $2.91$, normal height below $54\cdot10^{-9}$ including the shift, and normal slope below $.00021$. These are frozen fast-variable statements. In particular the common scale refers to the first angle. The transverse frequency $\kappa c N$ for the other waves need not equal $N$.

### Energy fit

Use ppb and $q=10^9/N^2\in(189,189.04)$. The first-wave mean on the first diagonal is
$$
 m=q(c^{-2}-c_0^{-2})\langle(f')^2\rangle.
$$
Here $r>.99948$, $|\tau|<.01601$ in R4283. Hence $|f|,|f'|<.00814$ by $4\beta|\tau|/(1-|\tau|)$, $|f''|<.0085$ by the two extrema of $w$, and $\langle(f')^2\rangle<.0000321$ by $8\beta^2\tau^2/(1-\tau^2)$. Thus $-.0195<m\le0$.

Use R4291 with
$$
 u=-10^9 E_{22}/c,\qquad j=-(10^9 E_{12}+bu)/c,\qquad
 p=-10^9 E_{11}-m-au-2bj .
$$
The constant height shift is $-u\cdot10^{-9}/2$. The other parameters need $qJ=j$ and $2qP=p$. Put $R=(1-r)/4+r\mu^2$ with positive $\mu$. The following coarse bounds suffice.

| Row | $d$ | $\kappa$ | $\mu$ | $R$ | $u$ | $\lvert j\rvert$ | $p$ |
|---|---|---|---|---|---|---|---|
| 1 | $(.239,.347)$ | $(.72,.83)$ | $(.40,.43)$ | $>.163$ | $<.231$ | $\le .074z$ | $<.275$ |
| 2 | $(.0316,.081)$ | $(1.10,1.265)$ | $(.22,.315)$ | $>.050$ | $<.128$ | $\le .032$ | $<.211$ |

Indeed $d=b^2-ac$ is concave in $z$, since $(b_1-b_0)^2<(a_1-a_0)(c_1-c_0)$ in each row. Use its two endpoint lower bounds and the separate entry bounds for the upper estimates. Use $\mu^2=(d+(1-r)\beta)/(4(d+\beta))$ directly for $R$. In the second row the lower determinant bound can also be taken as $.0317$. For $u,j$ use $z/c\le1/c_1$ and $b/c\le.109,.060$ respectively by the endpoint ratios. In both rows $|j|\le .08z$, using $1/c\le1/c_0$ for that estimate.

Since $a<0$, $b>0$, $u\ge0$ and $j\le0$, we have $p\ge .155z$. Also
$$
 \frac R{\kappa r\mu}
 =\sqrt{d+(1-r)\beta}+\frac{1-r}{4\kappa r\mu}<.60 .
$$
Consequently $s=p/(qR)$, $t=2j/(q\kappa r\mu)$ satisfy $s>|t|$ for $z>0$. Use $B_\pm=\sqrt{(s\pm t)/2}$, both zero at $z=0$. Then $S=B_++B_-\le\sqrt{2s}<.134,.212$ respectively. All parameters are continuous with no approach to $2\mu=0$ or $1$. The exact primitive of R4291 gives the cancellation for every physical phase, without a truncation of its Fourier series.

### Size of the resulting profiles

We have $|c|S\kappa^2\sqrt{1+e}<.47$ and
$$
 |W|<.216,\qquad |W_p|<.273,\qquad
 |W_x|\le S D,\qquad |W_{xp}|\le S\kappa D,\qquad
 D=\sqrt{\frac{e^2/4+r^2\mu^2}{1-e}}<.441,.322
$$
respectively. These follow from the amplitude and phase derivatives of each complex mode. Thus R4275's second diagonal $C$ is between $.38$ and $2.55$, and the mixed entry satisfies $|T|<.35$ by using the bounds separately on each row. The remaining diagonal is bounded by $(.347+.0085+.35^2)/.38$. Both absolute row sums are below $2.91$.

Finally the normal height in ppb is at most
$$
 189.04(.00814/.56+.216+1.348\cdot.273^2/2)+.231/2<54 .
$$
The slope is bounded by $(.00814/.56+.212\cdot.441+1.352\cdot.273)/2300<.00021$ by the two physical derivatives of R4275. Here $1.352$ bounds $\sqrt{b^2+c^2}$, since $|b|\le .093$ and $c\le1.348$. All size estimates here concern frozen fast variables only and exclude physical slow-field derivatives. This calculation treats the indicated affine path in frozen data. The actual movement of the shoulder need not follow this path. Neither slow derivatives, finite-size errors and taper costs nor the physical price of a complete motion are inferred.
