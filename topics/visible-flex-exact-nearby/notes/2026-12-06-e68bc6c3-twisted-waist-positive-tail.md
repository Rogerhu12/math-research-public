# A nonplanar waist evolved backwards to the actual curvature zero

This is a floating full-angle trial for the final positive part of the amplitude $.86$ bridge. It uses the physical terminal waist of [R448](../results/R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md) with a new amplitude and the radial metric of the existing mixed trial. The preceding negative region still has to match the full Cauchy trace.

Write $d\tau=ds/w$, $u=w_s$, $k=w^2K=-u_\tau$ and use $Q,P,S$ as in R448. For a positive $Q$ introduce $E=Q^{-2}$ and $V=P/Q$. The material-angle equations, valid through $k=0$, are
$$
 E_\tau=V E_\theta-2E V_\theta-2u E(V^2+kE),\qquad
 V_\tau=V V_\theta+\tfrac{k}{2}E_\theta-uV(1+V^2+kE).
$$
They follow directly by differentiating $Q,P$ with the two Codazzi equations and substituting $S=(P^2+k)/Q$. There is no derivative or reciprocal of $k$ in either field equation.

At the waist use $\mu=.04$ and the orientation for which the $\sin(4\theta)$ coefficient of $P$ is positive. Let $a=\sqrt{1-\mu^2}$ and $X=\cos^2(4\theta)$. The unique root $\gamma$ of the R448 projected turn condition gives
$$
 E=\frac{\mu^2-2a\gamma-\gamma^2 X}{16\mu^2},\qquad V=-\frac{2\gamma}{\mu}\sin(4\theta).
$$
For this amplitude the existence and uniqueness argument of R448 applies on $(-a,0)$. The mean turning rate at $\gamma=0$ is $4$, by averaging $4a/[1-\mu^2\sin^2(4\theta)]$. At $\gamma=-a$ it is at most $2\mu/a<1$, by using $D\ge1$ and $1-\mu^2\sin^2(4\theta)\ge a^2$ in the R448 formula. The derivative of the turning rate is positive by [R459](../results/R459-a-full-circle-curvature-budget-for-an-ordinary-reflecting-waist.md). Thus the seam is an actual embedded nonplanar material circle at the exact root. Its initial $E,V$ have only the constant and eighth cosine and the fourth sine, respectively. This permits Fourier convolution in the time evolution without introducing sample roundoff into every high initial coefficient.

The prescribed $W=w^2$ is the actual polynomial from the amplitude $.86$ mixed-bridge trial with $T=.7094667116027731$, opening $w=1.7011657130000002,u=.5852378799098978,k=-.7177129862773177$ and Hermite goal $2.25$. In the $64t^3(1-t)^3$ times shifted Legendre basis at $t=\tau/T$ the six additional coefficients are $.8391706481449148,.45586708709581447,.08391912141247573,.011933304211893888,.014822641804302532,.007723602656491738$. The two extra endpoint Hermite coefficients are $2.158740365999464,-113.03380855547117$. This yields $k(T)\simeq15.54900195$. The mean terminal $QS-P^2$ of the older residual trial is approximately $15.60533$ and is not used to set the curvature here.

The [generator](2026-12-06-e68bc6c3-twisted-waist-positive-tail.mjs) integrates the Fourier products and both radial axis frames. It then independently recovers the full material frame by angular integration from the first axis. With the default $32$ modes, a native run reached the last $k=0$ root at $\tau=.55800603165794$, where $w=2.4645947092$ and $u=.7793524744$. The [compact receipt](2026-12-06-e68bc6c3-twisted-waist-positive-tail-receipt.json) records the maps in the original material angle. If $E_j,V_j$ are its two half-spectra then $E=E_0+2\sum_{j\ge1}E_j\cos(4j\theta)$ and $V=2\sum_{j\ge1}V_j\sin(4j\theta)$. The entire port can be regenerated with

~~~sh
node 2026-12-06-e68bc6c3-twisted-waist-positive-tail.mjs /tmp/twisted-positive-tail.json 32 .0002
~~~

At the curvature zero the computed $Q$ range is $[.16902798,2.35043183]$, the two principal curvatures have absolute maximum $3.32340$, and the R459 quantity equals approximately $.85925806$. The original $22$- and $32$-mode calculations differ by at most $.00004411$ in $Q$ and $.00002761$ in $P$ over the 1024 output angles. At the independently integrated second axis the position discrepancies are below $6\cdot10^{-11}$ and the meridian unit vector discrepancy is below $1.3\cdot10^{-9}$. The projected terminal waist has $\langle Q\rangle^2\simeq1.01201434$ and sampled absolute curvature below $5.901$ at the given scale. These observations do not enclose the errors of the infinite-mode evolution.

For comparison the previous residual trial at the same zero has $\langle Q\rangle\simeq.5992$, with $(Q_4,Q_8)\simeq(-.3600,.1904)$ and $(P_4,P_8)\simeq(.7099,-.2988)$. The new return gives $\langle Q\rangle\simeq.50186$, $(Q_4,Q_8)\simeq(-.6030,.4753)$ and $(P_4,P_8)\simeq(1.1025,-.9442)$. In a new run with the weaker terminal amplitude $.02245$ the corresponding values were $.59347$, $(-.3740,.1554)$ and $(.7390,-.3191)$. This comparison uses the complete existing residual trial on the inner side; its negative band and its joint with the positive band are still open.
