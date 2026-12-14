# R3951. A common phase with nonzero initial amplitude

Use a single material chart at every clock. The initial shape may now change, once, before committing to its induced reference metric. This permits a signed energy correction even where there is no real characteristic. The removal of time-zero inactivity below is important here. This is a sufficient test for a *new* family, not a further decrease with the original B initial shape.

## Common phase

Write $K_t=\mathrm{II}_{Y_t}$. At a material point take a nonzero covector $p$ and a nonzero $v$ with $p(v)=0$. Suppose $K_t[v,v]\ne0$ throughout. Use one phase $\varphi$, $p=d\varphi$, and set
$$
 r_t=\frac{K_0[v,v]}{K_t[v,v]},\qquad
 h_t=\frac{a r_t}{n}\cos(n\varphi).
$$
The following computation is at fixed slow data, with the fast derivative acting on the phase only. In the Gram difference between normal graphs retain $-2h_tK_t+dh_t^2$ minus its initial counterpart. The discarded term in each Gram is exactly $h_t^2(dN_t)^t dN_t$ if slow derivatives are also included in $dh_t$. Write $D_t=r_tK_t-K_0$. Since $D_t[v,v]=0$, choosing $p(w)=1$ gives
$$
 b_t=D_t(w,\cdot)-\tfrac12D_t[w,w]p,\qquad
 D_t=p\otimes b_t+b_t\otimes p
$$
by evaluation on the basis $(v,w)$. Add the symmetrized fast derivative of the covector
$$
 L_t=\frac{2a}{n^2}b_t\sin(n\varphi)+
 \frac{a^2(r_t^2-1)}{8n}p\sin(2n\varphi).
$$
Here symmetrization means adding the transpose. The first summand cancels $-2aD_t\cos(n\varphi)/n$. The second cancels the oscillatory part of $a^2(r_t^2-1)\sin^2(n\varphi)\,p\otimes p$. Thus the remaining term is precisely
$$
 \tfrac12a^2(r_t^2-1)p\otimes p.
$$
Also $L_0=0$. This calculation includes positive definite forms with $|r_t|<1$, where the correction is negative along the phase. For instance a Cartesian displacement tangent to the carrier with covector $L_t$ gives this symmetrized term to first order with the carrier frozen. Only the frozen identity is asserted here. For a finite field the coefficients can be fitted by smooth functions, and the following test uses the **full** metric difference, including all derivatives and products. No smoothness of the ratios follows just from two derivatives of the carrier.

## Joint realization

On the chart take $F_t=Y_t+A_t+h_tN_t$ as in R3871. Retain the carrier, cutoff derivative and spatial support conditions there with a single time-independent cutoff, and with radius $r=.85\cdot10^{-9}$. Retain the same spatial $C^2$ continuity in time of $Y,A,h$, allowing all three to vary at all clocks. Use the bounds
$$
 |dA|\le 2\cdot10^{-6},\quad |D^2A|\le .01,\quad
 |h|\le3.6\cdot10^{-9},\quad |dh|\le5.5\cdot10^{-5},\quad
 |D^2A|+|D^2h|\le11 .
$$
The carrier may itself include a material reparametrization provided the carrier tests hold after composition. At all clocks including zero test
$$
 k g_{F_t}\pm(\mathrm{II}_{Y_t}+N_t\cdot D^2 A_t+D^2h_t)\ \ge\ .0174 I
 \qquad(0<k\le3.024).
$$
Suppose $(1-\epsilon)g_{F_0}\le g_{F_t}\le(1+\epsilon)g_{F_0}$ with $0\le\epsilon\le10^{-9}$. Then the common spatial averaging construction of R3871 gives $C^2$ immersions $P_t$ with absolute principal curvatures below $k$ and relative price less than $\epsilon+10^{-13}$ against $g_{P_0}$. In particular the extra charge is below $.0001$ ppb, without any Lipschitz assumption on the differential of a reference metric. Prescribed neighborhoods and global geometry must still be checked for the resulting family. The construction acts even at time zero.

### Proof

Put $P_t=F_t+\theta(\overline{F_t}-F_t)$ with disk radius $r$. As in R3871 the mean is $C^2$ by the boundary derivative formula, continuously so in time. The atom term is supported where $F_t=Y_t$. At every center let $E$ denote integration with the probability measure consisting of the weighted disk and atom, the same at all clocks. Set $U=dF-hdN$. Since $|DU|<20$, $dF$ is within $53\cdot10^{-9}$ of the central $U$ on the disk. Thus
$$
 0\le C_t=E g_{F_t}-(E\,dF_t)^t(E\,dF_t)\le (53\cdot10^{-9})^2 I .
$$
Where $d\theta=0$, $g_{P_t}=E g_{F_t}-C_t$. In the upper comparison only $(1+\epsilon)C_0$ is charged, and in the lower only $C_t$. Where $d\theta\ne0$ every sample is inactive. Then $C_t\le 64r^2 I$ and $dP_t-E\,dF_t$ has norm at most $400r^2$ by symmetry. Its contribution to the Gram is at most $6.1\cdot400r^2$. Therefore the upper and lower additive losses relative to $(1\pm\epsilon)g_{P_0}$ are bounded by
$$
 \max\big\{(1+\epsilon)(53\cdot10^{-9})^2,\,
 [64(1+\epsilon)+6.1\cdot400(2+\epsilon)]r^2\big\}<4\cdot10^{-15}.
$$
The final differential differs from every sampled $dY$ by less than $.0000571$ by the triangle inequality, using $16r$ for carrier variation. Hence $g_{P_0}\ge.04 I$ and the stated price follows.

The same differential bound gives normal deviation at most $\eta=.00028$ by the sine estimate with stretch $.21$. For the curvature estimate repeat R3871 in any unit chart direction. In projecting $DU$, the cost of changing the sampled normal to the final one is at most $\eta(8+.00055+.01)+11\eta^2/2$, using $1-N\cdot N_P=|N-N_P|^2/2$ on the $N D^2h$ term. Each vector $h\,dN$ in the boundary derivative is tangent at its sample, so the boundary term costs at most $40\eta\|h\|_\infty/(\pi r)$. The cutoff and Gram terms are at most $1600r+80000r^2+10^{-13}$ as in R3871. The sum is below $.0174$, proving the claim.

### Larger fixed radius

A second option uses $r=1.5\cdot10^{-9}$, curvature reserve $.0109I$
and extra price below $.0003$ ppb. Keep all other assumptions, including
joint averaging at time zero. The central differential bound becomes
$20r+36\cdot10^{-9}=66\cdot10^{-9}$. Hence the two possible comparison
losses are at most
$$
 (1+\epsilon)(66\cdot10^{-9})^2,\qquad
 [64(1+\epsilon)+2440(2+\epsilon)]r^2.
$$
Both are below $1.2\cdot10^{-14}$, giving the stated price after division
by $.04$. The differential and normal bounds remain unchanged. The
curvature cost is
$$
 .00028(8.01055+96/\pi)+11(.00028)^2/2
 +1600r+80000r^2+10^{-13}<.0109 .
$$
This preserves one common realized initial metric for all clocks. To
preserve an already fixed initial surface at a zero-amplitude clock use
R3887 instead.
