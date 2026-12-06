# The regular shooting amplitude on both complete horizontal moment faces

On $t=0$ and $t=1$, throughout $-1\le s\le1$, the regular R422 amplitude obeys $|A_*(t,s)-A_t(s)|<5\,10^{-9}$ with the following single polynomials on each complete edge:
$$
\begin{aligned}
A_0(s)&=2.9944369910720-.0073291402461s+.0000394341575s^2-.0000001378014s^3,\\
A_1(s)&=3.5137696354885-.0081948516837s+.0000397489789s^2-.0000001853009s^3 .
\end{aligned}
$$
The central R445 and R458 narrower tubes can still be used on their original intervals. These complete-edge enclosures supply geometry for the rest of the two horizontal degree faces.

Use the shooting energy $E=v(.72)^2+.025a(.72)^2$. Evaluate it along each $A_t(s)\pm5\,10^{-9}$. As in the [frequency-side proof](t-side-shooting.md), the propagator bound of the radial system for $X=(a,v/2)$ is $e^{y-u}$. Here the stationary pulse and radial floor are constant in $s$. The delayed phase is affine in $s$ with derivative $-.005\omega$. The [checker](horizontal-shooting.mjs) encloses the normalized amplitude derivatives through order four by $(3.53,.0083,.000041,.00000019,0)$. If $F_i$ are the established absolute phase derivative bounds $(1,1,19.75,650,63733)$, the positive convolution of these amplitude bounds with $F_i(.005\omega)^i/i!$ bounds all normalized $s$-derivatives of curvature of orders one through four. The zeroth curvature itself is in $[0,4]$, including the independent stationary term and floor. Variation of constants gives the same positive exponential majorant for $X_j$ as in the frequency-side proof. The fourth coefficient of four times its square then bounds $|\partial_s^4E|/24$ by $.09394479$ and $.16452524$ on the low and high faces respectively.

Divide each material interval into 128 closed cells of length $1/64$. At the four equidistant interpolation points in each cell, bound both endpoint energies by the genuine R422 radial Taylor integrator with 3200 steps. The cubic interpolation remainder factor is $(1/64)^4/81$, and its absolute basis sum is at most $7/4$. The largest additional energy prices are $6.9131\,10^{-11}$ on $t=0$ and $1.2107\,10^{-10}$ on $t=1$. The lower and upper amplitude endpoints have energy below and above one throughout their full faces, with the following conservative clearances.

| Frequency face | $1-E(A_t-5\,10^{-9})$ | $E(A_t+5\,10^{-9})-1$ |
|---|---:|---:|
| $t=0$ | $>2.76320\,10^{-9}$ | $>2.60567\,10^{-9}$ |
| $t=1$ | $>1.35360\,10^{-9}$ | $>1.21485\,10^{-9}$ |

The true R422 branch lies inside the indicated tubes at $s=0$ by the narrower central shooting calculations. Its continuity and the strict energy signs prohibit a first exit anywhere on either connected face. The [receipt](horizontal-shooting-receipt.json) records the two signs on all eight ranges of [run 47593422350](https://github.com/Rogerhu12/math-research-public/actions/runs/47593422350). The moment signs beyond the R457 and R458 strips require their own physical comparison.
