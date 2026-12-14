# R4319. A finite standing packet with both longitudinal ends fixed

Use the first frozen pair $(K_1,E_1)$ of R4211, with reference triple $(-.361644,.071542,.675594)$. The positive root $w$ of $\det(10^9 E_1+wK_1)=0$ lies between $.218$ and $.220$ by substitution. Rotate so the first axis is parallel to
$$
 (1,-t),\qquad t=\frac{.025885+.092685w}{.155570+.270416w}\in(.214,.216).
$$
Then $10^9 E_1+wK_1=-m\,dx^2$ with $0<m<.226$ by the trace. This scalar adjustment refers to the frozen normal choice before the packet. In the rotated frame the R4315 parameters satisfy
$$
 .254<d<.255,\quad .894<c<.896,\quad |b|<.160,\quad .657<c_0<.661 .
$$
We treat the longitudinal input $l=-10^{-9}m\chi$ for any smooth $0\le\chi\le1$ supported inside the interval, equal to one near its center.

There is a finite packet with half-width less than $.149$, zero values and first derivatives at the two longitudinal ends, and leading price below $.0054$ ppb for the entire interval and **all** transverse phases. The leading second forms have absolute eigenvalues below $2.98$ almost everywhere. This is a frozen calculation with actual longitudinal derivatives. It makes no claim that this width, input tensor or scalar adjustment is available on the physical shoulder.

### The alternating layers

Use $\kappa=3300$, $r=.9025$, $k_0=\kappa\sqrt d$, $k_1=.95k_0$, $k_2=k_0/.95$. Choose $k_*>0$ by
$$
 k_*-k_0^2/k_*=(k_2-k_1)/2 .
$$
Use lengths $J=\pi/(2k_*)$, $L_i=\pi/(2k_i)$, $B=.003$, and put $\Delta=\pi(k_2-k_1)/(2\kappa^2)$. Work on the positive half. Use one initial layer of width $J$, 76 pairs of widths $L_1,L_2$, one more half-layer of width $L_1/2$, and an end cap of width $B$. Denote this total length by $T$.

In each layer of frequency $k$ set $f''=d-k^2/\kappa^2$ using the corresponding subscript, starting with $f'(0)=0$. At $J$ the derivative is $-\Delta/2$. It changes by $\Delta,-\Delta$ in each pair, so $f$ returns to the same value $v$ after each pair. After the last half-layer $f'=0$ and $f=y=v-\Delta L_1/8$. On the cap use $y(1-3s^2+2s^3)$ in local unit coordinate $s$. Extend evenly. To obtain zero integral use
$$
 v=-\frac{\Delta}{T-B/2}
 \left(\frac{J^2}{6}+\frac{76(L_2^2-L_1^2)}{12}
 -\frac{L_1^2}{24}-\frac{B L_1}{16}\right).
$$
This follows by integrating the parabolic arcs with their stated endpoint slopes. Also
$$
 \int_0^T(f')^2=\Delta^2(T-B)/12+6y^2/(5B).
$$

On the initial layer use $U=A\sin(k_*x)$ and continue by $U''=-k_i^2 U$ with value and first derivative matched throughout the 76 pairs. The map on each pair takes a state $(H,0)$ to $(-rH,0)$ because the intermediate state is $(0,-k_1H)$. On the last six pairs multiply the resulting profile by $1-10s^3+15s^4-6s^5$ in their combined unit coordinate, and continue by zero. Extend oddly. Use $0\le A\le56\cdot10^{-9}$. Outside this taper the residual $R$ of R4315 vanishes. On the taper, with $L=6(L_1+L_2)$, we have
$$
 |R|\le A r^{70}(6/L^2+3.75 k_1/L)
$$
by differentiating the multiplier.

### Price and shape checks

The following bounds use $3.14159<\pi<3.14160$:
$$
\begin{aligned}
 &1579<k_1<1584,\quad1750<k_2<1756,\quad1700<k_*<1720,\\
 &.000991<L_1<.000996,\quad .000894<L_2<.000898,\quad .000913<J<.000925,\\
 &.145<T<.149,\quad\Delta<.0000249,\quad r^{70}<.00078 .
\end{aligned}
$$
Hence $|v|<4\cdot10^{-10}, |y|<3.6\cdot10^{-9}$, $|f''|<.028$ including the cap and $10^9(c_0^{-2}-c^{-2})\langle(f')^2\rangle<.0561$. At the maximum allowed $A$, keeping only the untapered part gives
$$
 10^9\langle(U')^2\rangle\ \ge\
 \frac{10^9 A^2}{T}\left(\frac{\pi k_*}{4}+
 \frac{\pi k_1(1+r)}4\frac{1-r^{140}}{1-r^2}\right)>.294.
$$
This gain exceeds $.226+.0561$. It varies as $A^2$, so select $A$ making $\langle M\rangle=0$ in R4315. Use $2g'=-M$. The entire price now obeys
$$
 10^9\|H\|_\infty
 \le\frac{2\cdot10^9 A r^{70}}{c\kappa^2}(6/L^2+3.75 k_1/L)<.0054 .
$$
The corrected first diagonal is $R(U(z^2-1)+2z/(c\kappa^2))$ with $z=\cos(\kappa p)$, a Lipschitz function since the gate has matching second derivatives. Thus the total longitudinal tangent derivative is Lipschitz by the metric identity, even where $U''$ jumps. The other first derivatives are Lipschitz by R4283's mixed identities and the first-phase correction. The values and first derivatives vanish at the ends, so zero extension works.

For the moving curvature test, $|U'|\le1720A$ also on the taper and $|c|\kappa^2 A<.547$. The absolute mixed numerator $|b+cW_{xp}|$ is below $.445$. By R4315 the second absolute row sum is at most $(.896+.445)/.453$ and the first is below
$$
 .284(1.547)/.894+.445^2/(.894\cdot.453)+.445/.453+.000026 .
$$
Both are below $2.98$. The reference bound follows directly from $|f''|<.028$ and $c_0>.657$. Transverse localization, the variation of the slow carrier and the other terms of the realized Gram remain separate requirements.
