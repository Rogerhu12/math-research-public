# Eulerian bounds for the complete rotation and the 589 trial

Let $a_\pm(y,\theta)$ denote the two characteristic speeds in a common forward time coordinate on the negative band. Denote their endpoint maps by $F_\pm$ and the return by $G=F_-^{-1}F_+$. For a chosen degree-one lift $h_0$ of sector period $L$, take two smooth or piecewise $C^1$ trial functions $H_\pm=\theta+g_\pm$ with the same initial value $h_0$. Let
$$
 E_\pm=\int\|\partial_y H_\pm+a_\pm\partial_\theta H_\pm\|_\infty\,dy .
$$
If $m\le H_-(y_{\rm end},\cdot)-H_+(y_{\rm end},\cdot)\le M$, then
$$
 \frac{m-E_--E_+}{L}\le\rho(G)\le\frac{M+E_-+E_+}{L}.
$$
In fact each characteristic changes its corresponding trial label by at most $E_\pm$. Evaluate the two endpoint labels at the common angle $F_+(\theta)=F_-(G\theta)$. This bounds the single increment $h_0(G\theta)-h_0(\theta)$. Sum over iterates; $h_0-\mathrm{id}$ is bounded. Neither an established conjugacy nor monotonicity of the trial label is required. The bound has no Gronwall factor.

For the [34-mode radial control](2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-metric-control.md) use $y\in[0,\pi]$ and $\tau=\tau_a+(\tau_b-\tau_a)(1-\cos y)/2$. The factor $\tau_y$ makes the physical square-root velocity smooth in this time at a simple radial root. On each of 920 subdivisions the trial label is a quintic Hermite interpolant of its endpoint and middle values and slopes. The label carries 160 nonconstant sector harmonics. The source calculates the full angular residual on 512 points at the one-quarter and three-quarter times and sums the absolute discrete Fourier coefficients. The receipt therefore gives an observation of $E_\pm$, without enclosures between these samples.

| $\lambda$ | Sampled terminal difference divided by $L$ | Sampled $(E_++E_-)/L$ |
|---:|---|---:|
|−.0000875|[−.6546697763,−.6546585817]|.00000228940|
|−.0000700|[−.6547286557,−.6547174320]|.00000230698|

With those sampled costs the two intervals lie on opposite sides of $-(769+\sqrt5)/1178$, with clearances about $2.75\,10^{-5}$ and $1.56\,10^{-5}$. To obtain a mathematical rotation bracket one must enclose every material angle and complete time interval, including the actual continuous metric and both moving angular velocities. The numbers here do not provide that enclosure. The [two initial sine polynomials and receipts](2026-12-06-e68bc6c3-threefold-589-eulerian-label-seed.json) retain their full precision for [independent replay](2026-12-06-e68bc6c3-threefold-589-eulerian-label-observer.mjs).

The two charts used here terminate at the boundaries of the principal negative interval. The southern transition of the original metric contains another small negative island. These measurements do not count all its turning circles.
