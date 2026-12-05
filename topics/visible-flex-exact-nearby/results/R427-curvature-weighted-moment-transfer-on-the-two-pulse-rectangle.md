# R427. Curvature-weighted moment transfer on the two-pulse rectangle

On each member of the [R422 positive metric rectangle](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md), let $q_1,q_0$ be its genuine solutions with complete boundary primitives $Q_1,Q_0$ in the common R422 box. Write $\Delta=\operatorname{osc}(Q_1-Q_0)$ and $g=C[Q_1]-C[Q_0]$. Then, with normalized material-angle averages,
$$
 |\langle g\cos 2\theta\rangle|<92\Delta,\qquad
 |\langle g\cos 4\theta\rangle|<97\Delta                         \tag{1}
$$
for $\Delta>0$. At zero the outputs agree. The constants already include the physical root radius. Three exact boundary comparators of degrees $192,208,240$ in the variable $2\theta$ and narrow metric amplitude enclosures for the four face midpoints are given below.

## Curvature-weighted energy

Fix a metric. Put $T=.72$, $M=\int_0^T K\,dy$,
$$
 \eta(y)=\sin\left(\pi\int_0^y K\,du/M\right),\qquad h=2K\eta^2/M .
$$
Then $\int h=1$, $\int_0^T\eta'^2/K=\pi^2/(2M)$, and $\int_0^TK\eta^2=M/2$. Use [R414](R414-interior-energy-transfer-of-the-full-weak-circular-response.md)'s notation $b=a_y/a$, $Y=w_y$, $F=-a\,\delta C$ and $P$ for the positive quadratic form of the primitive difference. Center $w=q_1-q_0$ by its boundary extrema. The genuine primitive maximum principle gives $|w|\le\Delta/2$. R414(2) yields $|F|\le H\sqrt{P/K}$ with the R422 bound $H=7.27$.

Pair R414(3) against $\eta^2w$ using normalized angular measure and integrate its drift term $b\eta^2ww_y$ by parts. Cauchy--Schwarz gives
$$
 E:=\int\eta^2P\le\Delta A\sqrt E+\Delta^2 D/8,\qquad
 A=\frac{H\pi}{\sqrt{2M}},\quad
 D=\int_0^T|b'|+2\sup|b|\int_0^T\eta|\eta'| .
$$
One can first integrate on $[\epsilon,T]$. The boundary terms at $\epsilon$ are bounded multiples of $\eta(\epsilon)^2$ since the primitives, $a\,\delta C$ and $b$ are bounded there. The same quadratic inequality with this vanishing correction bounds the truncated energies and passes to their increasing limit. Thus $\sqrt E\le\Delta(A+D/(8A))$. Applying Cauchy--Schwarz to $hF\phi$ for an angular test gives
$$
 \left|\int_0^T h\langle a\,\delta C\,\phi\rangle\,dy\right|
 \le\Delta\left(H^2\pi/M+D/(4\pi)\right)\|\phi\|_2.              \tag{2}
$$

Write $v=a_y$. Concavity and the regular pole give $|v|\le1$ and $a(y)\ge1.14-y$ on $[0,T]$. Thus $|b(T)|<2.5$ and $0<b(0)<.5$. Since $b'=-(v^2+a^2K)/a^2=-W/a^2<0$, the bound $D<8$ follows from $\int\eta|\eta'|=1$. To bound $M$, use $a(0)<1.15$, $.567<v(0)<.568$ and $K>2.494$ throughout $[.18,.43]$. If $a$ is still increasing at $.18$, it is $>1.14$ until its top and $v'\le-1.14(2.494)$ there. Its top then occurs before $.43$. Including both possible positions of the top gives
$$
 \max a\le1.15+.568(.18)+\frac{.568^2}{2(1.14)(2.494)}<1.31.
$$
Now $v(T)=-\sqrt{1-.025a(T)^2}$, so
$$
 M\ge\frac{\int_0^T aK}{1.31}>
 \frac{.567+\sqrt{1-.025(1.31)^2}}{1.31}>1.1796.
$$

In the transport identity R414(5) both endpoint drift terms cost at most $(.5+2.5)\Delta\|\phi\|_1/2$. The term involving $W$ costs the same bound since $\int_0^T W/a^2=b(0)-b(T)<3$. Also $\int_0^T a^{-2}<1/.42-1/1.14=:I$. Average the identity over $h$, using its tail mass at most one. For $\phi=\cos n\theta$, (2) gives
$$
 \frac{|\langle g\cos n\theta\rangle|}{\Delta}
 <\frac1{1.14}\left[
 \frac{H^2\pi/1.1796+8/(4\pi)}{\sqrt2}+
 \frac{6+n^2I}{\pi}\right].                                      \tag{3}
$$
Using $3.14159<\pi<3.14160$ and $\sqrt2>1.41421$ gives $<91.061$ and $<96.099$ for $n=2,4$. The weak limit and the $C^{1,1}$ boundary approximation are as in R414. This proves (1) for the entire two-parameter family.

## Exact lower-degree comparators

Let $B_j$ be the integer numerators of the [published 384 physical mixed modes](../notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json). For each indicated $N$ use the signed integer vector $d_j$ from the [angular checker](../notes/2026-12-06-e68bc6c3-matching-pulse-boundary-proxy.mjs) to define
$$
 \widehat Q_N=a_*^2\sum_{j=1}^N
 \frac{B_j+d_j}{2j\,2^{52}}\cos(2j\theta).
$$
The componentwise upper bounds below are in units of $10^{-12}$.

| $N$ | $\operatorname{osc}(\widehat Q_N-Q_{384})$ | $\max|\widehat Q_N'|$ | $-\min\widehat Q_N''$ | $\max\widehat Q_N''$ |
|---:|---:|---:|---:|---:|
| 192 | 90968 | 235131135902 | 1089717067685 | 1009396284636 |
| 208 | 72053 | 235132551803 | 1092063996085 | 1009810993600 |
| 240 | 50134 | 235126835339 | 1095149193259 | 1010219890758 |

The checker divides $[0,\pi/2]$ into $G=8192$ equal material-angle intervals. Reflection covers the rest. In $2\theta$ the grid step is $\pi/G$. Write $E=2^{80}$. Truncating $\pi$ to forty decimal places and then truncating $E\pi/G$ costs at most $1.001/E$ in the angle. The forty digits follow, for example, by 32 alternating terms and their next terms in $\pi=16\arctan(1/5)-4\arctan(1/239)$. The integer sine polynomial through degree five and cosine through degree six give each component of the one-step rotation in error $<10/E$. Their intermediate powers and divisions cost $<5/E$ and each absolute Taylor remainder is $<1/E$. The resulting complex multiplier is within $15/E$ of the unit rotation. Each subsequent integer rotation adds $<2/E$ from its two divisions. After $k\le 2G$ steps the component error is bounded by $(17k/E)\exp(15k/E)<10^{-17}$.

Difference coefficients are truncated after 32 further bits of the $2^{-52}$ numerator scale. For each of the three polynomials the sum of absolute coefficients times squared physical frequency bounds its second derivative. Linear interpolation therefore costs at most $h_\theta^2\sup|u''|/8$. The checker uses $\pi<22/7$, includes coefficient and rotation errors, and applies $a_*^2<1.3225$. All signed input sums $B_j+d_j$ are exactly representable before integer conversion. Running the checker directly with Node reproduces the table. Its SHA-256 is **48a440ce2b0a35fd083ac2f1f4cda80548f92fbe2152bda70f6d4d41d697387a**.

[R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md) gives $\operatorname{osc}(Q_*-Q_{384})<1.823609\cdot10^{-8}$ and $\operatorname{osc}Q_*<.216149$. Thus the three exact comparators satisfy all R422 primitive bounds, including $\operatorname{osc}\widehat Q_N<.217$. Formula (1) gives the respective full-input transfer costs $1.060\cdot10^{-5}$, $8.759\cdot10^{-6}$ and $6.633\cdot10^{-6}$ as strict upper bounds for the normalized $\cos4\theta$ row. The $\cos2\theta$ fees use 92 times the same respective primitive distances.

## Refined metric jets

The [radial jet checker](../notes/2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs) encloses $K,K',K'',K'''$ on closed arclength and parameter intervals. It imports R395's pinned fixed-point arithmetic and exact root. The regular-pole energy $E_r=v(.72)^2+.025a(.72)^2$ is below one at $A_{\rm lo}$ and above one at $A_{\rm hi}$ for the following domains. Pass the seven numerical columns to the checker as positional arguments.

| Domain | $t_{\rm lo}$ | $t_{\rm hi}$ | $s_{\rm lo}$ | $s_{\rm hi}$ | $A_{\rm lo}$ | $A_{\rm hi}$ | Steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| Low frequency face midpoint | 0 | 0 | 0 | 0 | 2.9944369909 | 2.9944369913 | 12000 |
| High frequency face midpoint | 1 | 1 | 0 | 0 | 3.513769631 | 3.513769640 | 3000 |
| Late pulse face midpoint | .5 | .5 | 1 | 1 | 3.250220996 | 3.250221005 | 3000 |
| Early pulse face midpoint | .5 | .5 | -1 | -1 | 3.265767901 | 3.265767911 | 3000 |
| Low frequency face subinterval | 0 | 0 | -.000001 | .000001 | 2.99443681 | 2.99443717 | 3000 |

In the first row $E_r(A_{\rm lo})<.999999999865$ and $E_r(A_{\rm hi})>1.000000000181$. In the last row $E_r(A_{\rm lo})<.999999980$ and $E_r(A_{\rm hi})>1.000000019$. Every interval lies inside the R422 branch bracket. In the zero-based box coordinates $(i,j)$ of its [radial source](../notes/2026-12-06-e68bc6c3-matching-pulse-radial.cpp), the centers of $(0,15),(0,16),(191,16),(96,31),(96,0)$ lie respectively within $10^{-8}$ of $2.996057071,2.995598836,3.512195511,3.251807122,3.266872509$. These follow from the source's amplitude proposal at its specified arithmetic midpoint of $\omega,c$. Its bracket half-width is $.016$. These five boxes cover the indicated sets, so R422's positive energy derivative identifies the selected root.

For sine and cosine the checker divides the midpoint argument by eight and evaluates through degrees 27 and 26. The Taylor remainders at absolute argument $\le.625$ are $<10^{-30}$. Three double-angle identities in interval arithmetic recover the trigonometric values, and the two unit Lipschitz bounds cover the whole cell. Each smoothed derivative range uses the unsmoothed cell enlarged by the kernel radius $10^{-12}$. In the transition of the ramp the successive derivatives are $S(z)$, $S'(z)/.1$ and $S''(z)/.1^2$, where $z=(x+.05)/.1$ is clamped to $[0,1]$. Evenness gives the exactly linear branch beyond this transition. For the floor step include zero in the third derivative range when the cell meets a constant extension. Composition with sine uses the chain rule through order three. The compact support endpoints include zero when a cell crosses either endpoint.

With $v=a_y$ the radial derivatives used are
$$
 a''=-Ka,\qquad a'''=-K'a-Kv,\qquad
 a^{(4)}=(K^2-K'')a-2K'v,\qquad
 a^{(5)}=(4KK'-K''')a+(K^2-3K'')v .
$$
For $a$ and $v$ the checker retains the Taylor terms of degree three at the left endpoint and encloses the respective fourth derivative on the whole closed cell. It verifies the first-exit boxes $a\in a_i+[-2h,2h]$ and $v\in v_i+[-8h,8h]$. The radial source SHA-256 is **a8a43253754581f7a76f4e28aff1f0deab0101b9fc849c86fecf4d9f2e713959**.

The four face signs require rigorous control of the comparators' own angular outputs over their respective faces. Even simultaneous equality of these two moments would leave the mean and higher circular modes to match at the same metric.
