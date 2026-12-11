# R1683. Four far marks without any assumptions on the intervening rays

**Computer-assisted inequality.** This strengthens [R1679](R1679-a-horizontal-crossing-that-no-deep-inward-collar-can-make.md). The entrance measurements here concern only the four far marks, the metric radius and the distance from the planar collar. Nothing is prescribed about the short rays, the intervening shape operator or the bottom. The computation bounds a scalar control problem on the whole meridian. It uses no sampled surface as a hypothesis.

Use the hypotheses and length units of R1679 up to the definition of $C$, including reach at least one, diameter at most ten, and a planar start at radius $d$. Suppose
$$
 3.5\le d\le3.80,\qquad 1.56\le V\le1.70,\qquad R(V)\le3.18 .
$$
At four equally spaced angles, alternate signs $\epsilon=\pm1$ and assume at each angle
$$
 P=A e+\epsilon Z h,\quad E=-c e+\epsilon w h,\quad
 N=\epsilon w e+c h,\quad w=\sqrt{1-c^2},
$$
where $h$ is vertical, $e$ the initial horizontal radial direction and $N$ chosen continuously, pointing up at the start. Allow the three numbers to vary among the four points, subject to
$$
 2.55\le A\le3.10,\qquad .98\le Z\le1.10,\qquad .11\le c\le.16 .
$$

There is **no radial disk** completing the band. Even a radial continuation by $\pi+.64$ is impossible, including on a nonseparating annulus. Nor can a shorter radial continuation end at a round circle in any plane, at any centre or with any angular offset. For an arbitrary separated filling with $C^2$ metric, the same alternatives of early focal point or short orthogonal geodesic as in R1679 hold with $B=\pi+.64$.

## Finding a tangency

Argue as in R1679, assuming a separating minimizing inward collar or a possibly nonseparating radial continuation of width $\pi+.64$. Since $w>.987$ and $\arcsin(.16)+.16<.34$, its first sign test (1) holds. Before that width the heights at the four angles still have alternating signs. A round embedded latitude would have constant angular speed and hence height in the span of $1,\cos u,\sin u$, impossible since the two opposite sums would have to agree. Thus some endpoint $X=x e(\psi)$ lies in the starting plane, with $0\le x\le3.80-\sqrt8<.972$. For $x=0$ choose any $\psi$. Take the quadrant between consecutive marks that contains $\psi$. At the two ends $(P-X)\cdot N$ has opposite signs, so there is an intermediate angle $u$ with
$$
 (P-X)\cdot N=0,\qquad D=|P-X|\ge 2.75 .
 \tag{1}
$$
For the bound on $D$ use the tangent step of R1679 with $b=0$ and $s=1.14$. Since the intrinsic distance is at least $\pi+.64$,
$$
 (D-\sin s)^2+(1-\cos s)^2\ge4\cos^2(.25).
$$
Here $D\ge2$ and substitution of $2.75$ gives a strict violation.

We have $\cos(u-\psi)\ge.28$. Otherwise $u$ would be within $\arcsin(.28)<.284$ of a bounding mark at angle $u_i$ with $0\le\cos(u_i-\psi)<.28$. The connecting arc on $C$ would have length $s<.91$. The normal component of $P_i-X$ there has absolute value
$$
 p\ge(2.55-.972\cdot.28)\sqrt{1-.16^2}+.11\cdot.98>2.35.
$$
The tangential component has absolute value at most
$$
 \sqrt{.972^2+(1.10-.11(2.55-.972\cdot.28))^2}<1.30
$$
by resolving along $E_i$ and the horizontal transverse direction. The normal turns by at most $s$. Also $|(P-P_i)\cdot N|\le1-\cos s$ by integrating the angular tangent against the terminal normal along this arc. Hence $|(P-X)\cdot N|\ge(1+p)\cos s-1-1.30\sin s>0$, a contradiction.

## Control by a scalar excursion

Fix $Y=(P-X)/D$ and follow the entire incoming meridian at $u$, with $T$ the angular unit tangent and $l,m$ the first column of its shape operator. Write
$$
 z=N\cdot Y,\qquad a=-E\cdot Y,\qquad b=T\cdot Y.
$$
Then $a^2+b^2+z^2=1$ and, with derivatives in meridian arclength,
$$
 (a',b')=z(-l,m),\quad z'=la-mb,\qquad l^2+m^2\le1 .
$$
Let $p_0=d-x\cos(u-\psi)$ and $q_0=-X\cdot T(0)$. Exactly
$$
 D=p_0 a(0)+q_0 b(0)-\int_0^V a(t)\,dt .
 \tag{2}
$$
We have $p_0-V>0$ and $|q_0|\le1.18\cdot.96$. By $|a'|\le1$, if $a(0)\le0$ then $D\le1.1328+V^2/2<2.75$. Also
$$
 \sqrt{(p_0-V)^2+q_0^2}\le4-V
$$
by $x\le1.18<2(4-V)\cdot.28$. Consequently $\chi=\arcsin |z|$ satisfies $\chi(0)<1$, since $(4-V)\cos 1+V^2/2<2.75$. The normal speed gives $|\chi'|\le1$ almost everywhere, and $\chi(V)=0$ by (1). Thus $\chi\le(1+V)/2\le1.35$.

Use the continuous angle $\phi=\arg(a+i b)$, with initial absolute value $\alpha\in[0,\pi/2]$. The frame equations give
$$
 |\phi'|\le \omega=\tan\chi\sqrt{1-\chi'^2}.
$$
Indeed the parallel and perpendicular components of $(a',b')$ in polar coordinates have squared sum at most $\sin^2\chi$. At $\chi=0$ the angular velocity is zero. Put $S=\sin\alpha$, $C=\cos\alpha$, and take $q\ge(1-S)/C$ (zero on the right at $\pi/2$). The function
$$
 G(y)=S y+\tfrac12 C(y^2-(y-q)_+^2)
$$
is convex and nondecreasing for $y\ge0$. If the argument changes by at most $y$, the loss of cosine is at most $G(y)$. The maximum loss is $C-\cos(\min(\pi,\alpha+y))$, whose derivative is bounded by $S+C y$ up to $q$ by concavity of sine, and by $1\le S+Cq$ afterwards. Thus (2) gives
$$
 \begin{split}
 D\le &\max(4C,3.6696C+1.1328S)\cos\chi(0)-VC\\
 &+\int_0^V\left[C(1-\cos\chi(t))+\cos\chi(t)G\left(\int_0^t\omega(s)\,ds\right)\right]dt .
 \end{split}
 \tag{3}
$$

## An upper sum for every admissible path

Extend $\chi$ by zero to the next multiple $B$ of $.01$, allowing $B=V$ on the grid. This can only increase the integral in (3). Replace $-VC$ by $-\max(1.56,B-.01)C$. Jensen's inequality bounds the angular term $G(\int_0^t\omega)$ above by $\int_0^t G(t\omega(s))/t\,ds$. For fixed $s$, let $H,J$ be the zeroth and first moments of $\cos\chi(t)$ on $[s,B]$. The function $t\mapsto G(tW)/t$ is concave for each $W\ge0$, linear up to $tW=q$ and then a constant minus a positive multiple of $1/t$. Integrate in the other order and apply Jensen again. The resulting angular cost per $ds$ at $W=\omega(s)$ is at most
$$
 U(H,J,W)=H S W+\tfrac12 C\left(JW^2-\frac{(JW-qH)_+^2}{J}\right).
$$
This is nondecreasing in each argument, as follows by differentiating the two pieces.

Process time backwards from the zero end. On a step where $B-s$ ranges up to $R$ and $\chi(s)\ge x$, use the moment bounds
$$
 H\le R-x+\sin x,\qquad
 J\le R(1.70-R/2)-(1.70-R)(x-\sin x)-(x^2/2-1+\cos x) .
$$
Indeed $\cos\chi(t)\le\cos((x-t+s)_+)$ on $[s,B]$, with $x\le B-s$. Integrating this upper function gives the displayed bounds with $B-s$ for $R$ and $B$ for $1.70$. They increase with both variables in that range.

Use cells $[ih,(i+1)h]$ of width $h=.00025$ for $\chi$, with step length $\delta=.01=40h$. From terminal cell $k$ to earlier cell $i$ one needs $|i-k|\le41$. Take
$$
 x=\max(0,ih-\delta),\qquad y=((i+k+2)h+\delta)/2,\qquad
 L=(|i-k|-1)_+/40 .
$$
Then $\chi\le y$ on this step by the two endpoint bounds and $|\chi'|\le1$. The average derivative has absolute value at least $L$. In $U$ replace $W$ first by $\tan y\sqrt{1-\chi'^2}$. This expression for $U$ is concave in $\chi'$ because the pieces are nonnegative combinations of $1-\chi'^2$ or $\sqrt{1-\chi'^2}$ plus constants, meeting with matching slopes. Thus the average step cost is bounded above by
$$
 C(1-\cos y)+U(H,J,\tan y\sqrt{1-L^2})
$$
with the stated upper moments. Retain the maximum accumulated upper sum per cell, starting at cell zero. The truncation of the indices uses the two endpoint bounds $\chi(B)=0,\ \chi(0)<1$ and the Lipschitz bound. All possible total durations are read from this one backward recurrence.

For $\alpha$ take successive intervals of length $.1$ ending with the shorter interval up to $\pi/2$. Within each interval choose $q$ at the lower end, sufficient by monotonicity. With this fixed $q$ the expression for each cell path and each starting branch is linear in $(C,S)$. A unit vector on the interval is a nonnegative combination of the endpoints with sum of coefficients at most $\sec(.05)<1.00126$. Thus two endpoint checks with this multiplier suffice.

## Reproduction and rounding

Use [the C++ check](../scripts/r1683-terminal-support.cpp).

```bash
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math scripts/r1683-terminal-support.cpp -o test-support
./test-support
```

The check uses ordinary IEEE binary64 arithmetic. All trigonometric evaluations are Taylor sums through degrees 24 and 25 on $[0,1.6]$, with errors below $10^{-12}$ including rounding. Indeed the absolute-term sum is less than $5$, each summand path uses fewer than $80$ operations, and the omitted terms are below $10^{-20}$. The square roots for $L$ are tabulated once, enlarged and checked by squaring. The additions of $10^{-8}$ to the upper values of $q$, angular speed, $1-\cos y$ and both moments dominate errors in these operands. Here $\cos y>.17$, $\cos(1.5)>.07$, the remaining inputs to the moment formulas are at most $2$, and the perturbation in the polynomial arguments is below $10^{-14}$.

An additional $10^{-8}$ per step and on reading each terminal bound covers arithmetic after these enlargements. In particular $H<2,\ .015<J<2$, $W<6$, $0\le (JW-qH)_+\le JW$, and the terms $JW^2$ and $(JW-qH)_+^2/J$ are bounded by $72$. Even allowing $10^{-12}$ errors in the trigonometric coefficients and the last subtraction, the square divided by $J$ has error below $10^{-10}$ since its derivative in the positive part is at most $2W$. Accumulation and maxima introduce less than $10^{-10}$ per step, including the discarded-state sentinel of magnitude $1000$. The endpoint multiplier has slack over the required secant.

The parameter-free run 48673543351 gave standard output SHA-256 `51b696b371a558e49a9e9f00e57be4daf31355522d242fefe63fb7595f0e7d32`. Its sixteen support rows give an overall upper bound $2.92128$ for the right side of (3), attained as a bound on the sixth interval. This check alone would be inconclusive at the largest aperture $d=4$.

For the stated aperture, the linear coefficient of $\cos\chi(0)$ in (3) can be reduced by at least
$$
 .20 C+.20(.96 S-.28 C)_+\ \ge\ .192 .
$$
Indeed it was bounded with $d=4,\ x\le1.18$, whereas $d\le3.80,\ x<.972$. The inequality follows by minimizing $\max(C,.72 C+.96 S)$ on the quarter circle. Moreover $|\sin\chi(0)|=|Y_z|=|P_z|/D$. On the whole measured latitude the vertical gain cannot exceed $1+1.70-\pi/2$ in absolute value, by integrating $\sin(\min(t,\pi/2))$ from the planar start. Thus $\cos\chi(0)>.91$ whenever $D\ge2.75$. Substituting this correction gives
$$
 D\le2.92128-.192(.91)<2.75 ,
$$
contrary to (1). This completes the proof. The largest-aperture case still admits the direct sample test in R1679, which applies only with its extra entrance data.
