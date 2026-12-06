# Propagating the negative principal Airy equation without a midpoint frequency

For material harmonic $n=3j$ the homogeneous principal equation on a half of the transformed negative strip is $U_{xx}+n^2 x U=0$. Replacing $x$ by its midpoint in every radial cell changes the accumulated phase even when all angular interactions vanish. The accompanying [step](2026-12-06-e68bc6c3-R487-airy-principal-clock.mjs) evaluates the fundamental matrix at both endpoints. A caller may pass its exported function as the last argument of [the coupled finite block](2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs). The angle-dependent terms retain their own time quadrature.

For $t=2nx^{3/2}/3\le18$ two regular columns are obtained as
$$
 f_\delta(x)=x^\delta\sum_{k\ge0}c_{\delta,k}(-n^2x^3)^k,\qquad
 c_{\delta,0}=1,\quad
 c_{\delta,k}=\frac{c_{\delta,k-1}}{(3k+\delta)(3k+\delta-1)},\qquad \delta=0,1 .
$$
Their data at zero form the identity. The series and its derivative converge everywhere. If a rigorous finite evaluation is desired, sum in rational intervals and majorize the remaining positive terms by a geometric series once the displayed ratio, including $n^2x^3$, is below one.

For $t\ge18$ write $U=x^{-1/4}\psi(t)$. The wave equation becomes $\psi''+(1+g/t^2)\psi=0$, $g=5/36$. Put
$$
 \psi_N=e^{it}\sum_{d=0}^N b_d(-i/t)^d,\qquad
 b_0=1,\qquad b_{d+1}=\frac{d(d+1)+g}{2(d+1)}b_d .
$$
Its differential residual has modulus $(N(N+1)+g)b_Nt^{-N-2}$. Variation of constants from infinity for the complex wave with unit outgoing amplitude gives
$$
 \max\{|\psi-\psi_N|,|\psi'-\psi_N'|\}
 \le 2\exp(g/t)b_{N+1}t^{-N-1}.
$$
Indeed the sine and cosine kernels have absolute value at most one, the residual integrates to $2b_{N+1}t^{-N-1}$, and the remaining Volterra norm from $t$ to infinity is $g/t$. Iterating its ordered integrals gives the exponential factor. Real and imaginary parts span the two-dimensional space since their exact Wronskian tends to one and is constant. For $N=35$ the bound is below $3.11\,10^{-17}$ on $t\ge18$, before accounting for numerical rounding. These estimates cover intervals crossing $18$ by composition. The floating observer uses compensated series at the origin and stops the asymptotic sum early when the corresponding next-term estimate is already of machine size.

At the final scalar's design half-clock $x_{\rm edge}=(3T/4)^{2/3}$, $T=-\pi\alpha/3$, $\alpha=(-1114+3\sqrt3)/1693$, the regular decaying-turn Airy initial condition admits a direct phase comparison. Use 4096 cells uniform in $\sqrt{x}$ after the first $x_{\rm edge}\cdot .00015$ and two midpoint substeps per cell as in the earlier finite diagnostic. The midpoint phase minus the exact-principal phase in radians is $8.15\,10^{-6}$ at $j=1120$, $1.15\,10^{-5}$ at $j=1575$, and $-2.45\,10^{-7}$ at $j=978$. These are floating observations on the principal equation alone. The central potential, finite angular response, true polar response, and nonlinear zero require their own estimates.
