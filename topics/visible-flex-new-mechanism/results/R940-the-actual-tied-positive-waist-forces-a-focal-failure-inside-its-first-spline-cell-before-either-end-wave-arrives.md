# The 67-step positive target fails on the interior of its actual weak arc

This concerns [the positive-waist disk](../notes/2026-12-10-the-physical-positive-waist-with-two-cubic-ends-improves-the-entire-shoulder-but-the-actual-gauss-map-still-misses.md) with both metric cubics tied, not the initial 4.24 belt. Its literal target and boundary cannot give a thick **exact** shoulder. A sampled focal ratio below one for the approximate surface does not test this.

Put $s=L(1-y)$ and $j(s)=J(1-s/L)/C$; the waist angle is scaled to physical arclength. The first cell includes $0\le s\le.12$. With $C=.9878222084760462$, $L=2.254566873401123$, and the final three controls in **waist-first** order
$$
 .0003248468867684881,\quad .014797873571361857,\quad .062072439767051804,
$$
one obtains $j''(s)=p(s)=\alpha s+\beta s^2+\gamma s^3$, where
$$
 .953<\alpha<.955,\qquad 98.45<\beta<98.47,\qquad -362.22<\gamma<-362.19 .
$$
To reproduce these enclosing numbers, start with $v=(0,0,0,m_{15},m_{14},m_{13})$. At order $k=1,\ldots,5$ replace $v_i$ simultaneously by $(v_{i+1}-v_i)/(i+1)$, discarding the last. Add $17^k\binom5k v_0$ to the coefficient of $(1-y)^k$ in the elementary base from the [endpoint calculation](R940-the-signed-waist-forces-vanishing-smooth-radial-jets-and-the-actual-long-shoulder-has-incompatible-cubic-terms-at-both-ends.md). For $k=3,4,5$ multiply by $k(k-1)/(CL^k)$. The displayed margins allow $10^{-12}$ input rounding.

By concavity of $p'$ and the endpoint values, $p'>.95$ throughout and $.905<p(.12)<.908$. Thus $1\le j<1.007$, $0\le j'<.109$ and $p/j$ increases strictly, since $.95-.908\cdot.109>0$. On the circular region the curvature $k$ is in $(.22794,.22796)$, and its half length $C(\pi/2-.758)$ exceeds .802. For $d=\sqrt{p/j}$ the travel in the [continuous normal-form propagation theorem](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) is strictly below
$$
 .12\sqrt{.908}/\sqrt{.22794^2-.109^2}<.58.
$$
The central meridian is consequently forced at $.12$, where its absolute curvature must be
$$
 p(.12)/\sqrt{k^2-j'(.12)^2}>.905/.22796>3.97 .
$$
Even a tube based on the long intercept alone requires a radius above $.2713$ because the two material endpoints are more than $2.713$ apart. The forced focal radius is below $.252$. This exclusion applies to any exact extension of these radial and cylindrical data through the first cell. It does not give a finite metric distortion lower bound. For a new design a conservative whole-cell sufficient inequality on the rotational part is $r^2(j'')^2+(j')^2<k^2$. This is a target-curvature constraint separate from the sampled shape operator.
