# R2493. Sharp partial-payment cost for a physical wave in the flat principal direction at a parabolic point

Freeze an orthonormal principal frame with $II=\operatorname{diag}(k,0)$, $k\ne0$. Suppose the residual after a constant normal offset is $-d\,dy^2$, $d\ge0$, in the weak principal direction $y$. Consider one-variable periodic normal heights $w(y)$ and periodic tangential adjustments in the $y$ direction. For the leading Gram cell allow $-C_-\le w''\le C_+$, $C_\pm>0$. Here slopes and wavelengths are in the rescaled cell. A physical deficit $\epsilon d$ uses normal height $\epsilon w(y/\sqrt{\epsilon})$ and a tangential correction of size $\epsilon^{3/2}$. Define
$$
 \Lambda=\tfrac32|k|(C_+^{-1}+C_-^{-1}).
$$
The infimum of the uniform spectral norm of the leading residual within this ansatz is $d\Lambda/(1+\Lambda)$. The optimal mean squared slope is $d/(1+\Lambda)$. With symmetric allowance $C$ this gives $3|k|d/(C+3|k|)$. It allows the wave to correct only part of the deficit.

To prove sharpness, on any interval between successive stationary values of $w$ with height increment $l$, integrate the acceleration bounds forwards and backwards. On an increasing excursion the squared velocity at height $x$ above its starting value is at most $2\min(C_+x,C_-(l-x))$. Reversing an excursion interchanges the two constants. Thus the integral of velocity squared in time is at most the integral of this velocity envelope in height, while duration is at least the integral of its reciprocal. Their ratio is $2l/[3(C_+^{-1}+C_-^{-1})]$. Summing over the disjoint monotone intervals (stationary sets contribute zero kinetic integral) yields
$$
 \langle(w')^2\rangle \le \frac{2\,\operatorname{osc}w}{3(C_+^{-1}+C_-^{-1})}.
$$
Piecewise constant extremal accelerations on successive arcs between the two extreme heights give equality, with a continuous piecewise-linear slope. Periodic smoothing followed by arbitrarily small slack approaches this in smooth profiles.

The strong-direction residual is $-2kw$, whose smallest possible sup norm after recentering the normal height is $|k|\operatorname{osc}w$. Put $s=\langle(w')^2\rangle$. The weak-direction mean residual is $s-d$, and the strong-direction lower bound is $\Lambda s$. The infimum of $\max\{|d-s|,\Lambda s\}$ is the stated value. A periodic tangential primitive with derivative $(s-(w')^2)/2$ makes the weak-direction residual constant, and the mixed entry vanishes. Together with the centered extremal acceleration profiles this attains the infimum in the smooth limit. At a genuine rank-one frozen point the strong principal curvature stays $k$ to leading order and the weak curvature is $w''$. A physical finite patch must separately pay for nonzero weak curvature, slow variation and taper derivatives.
