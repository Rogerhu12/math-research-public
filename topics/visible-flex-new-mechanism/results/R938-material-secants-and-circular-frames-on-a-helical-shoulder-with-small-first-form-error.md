# Material secants and circular frames for a helical shoulder with a small first-form error

On the entire middle strip $|s|\le 1/20$ of the [helical material](R938-closed-geodesic-latitudes-evolving-on-the-actual-helical-metric.md), every realization within relative operator error $1/25000$ and with reach at least $.094$ has its given material latitudes uniformly within $.058$ of labelled radius-$.105$ circles. The choice of center and rigid circular frame is continuous in $s$ and in any continuous family with these hypotheses. The estimate requires only the metric comparison on the side cylinder. The caps may have any intrinsic geometry compatible with a closed embedded surface and with the global reach bound.

## How much an actual spatial chord must separate two material labels

Write $R=.105$, $\tau=.094$, $-b\le s\le b$ with $b=.39$, and let $p=R\theta$ have period $2\pi R$. The reference first form is
$$
g=H(s,p)^2\,ds^2+(dp+v(s)\,ds)^2,\quad
H(s,p)=1+Rk(s)\sin(p/R),\quad v(s)=(12/5)Rk(s).
$$
Here $0\le k\le1/.212$. The functions
$$
a(s)=\int_{-b}^s (1-R|k(\sigma)|)\,d\sigma,\quad
B=a(b),\quad w=p+\int_0^s v(\sigma)\,d\sigma\ \pmod {2\pi R}
$$
give a lower comparison with the flat circular cylinder $da^2+dw^2$. In particular $a'(s)>1/2$. For any two side labels $x,y$ set
$$
L(x,y)=\min\left\{
\sqrt{(a_x-a_y)^2+\operatorname{dist}_{2\pi R}(w_x,w_y)^2},
\ a_x+a_y,\ 2B-a_x-a_y\right\}.
$$

Suppose the induced metric $h$ satisfies $(1-e)g\le h\le(1+e)g$ on the side, with $0\le e<1$. Every route on the whole surface between these labels has $h$-length at least $\sqrt{1-e}\,L(x,y)$. A route confined to the side projects to the flat cylinder without increasing its comparison length. A route leaving the side must first reach an end and finally return from an end. When these ends agree the two terminal legs give the corresponding sum in $L$. For opposite ends the middle portion also pays at least $B$ in comparison length, since the two complement caps are disjoint and the route crosses the entire side between two successive opposite end circles. In the presence of infinitely many visits the same estimate follows from the last visit of the first end before the first visit of the opposite end. The combined lower bound exceeds one of the same-end sums. This argument permits arbitrary shortcuts inside either cap.

A closed subset of reach at least $\tau$ has intrinsic distance at most $2\tau\arcsin(d/(2\tau))$ for any pair of spatial points a Euclidean distance $d<2\tau$ apart. This is the metric distortion characterization of Boissonnat, Lieutier and Wintraecken. Apply it to the full embedded image. Inverting the increasing bound and including $d\ge2\tau$ gives
$$
 |Y(x)-Y(y)|\ \ge\ 2\tau\sin\left(\min\left\{\frac{\pi}{2},
                   \frac{\sqrt{1-e}\,L(x,y)}{2\tau}\right\}\right).
 \tag{1}
$$
[Primary source, Section 2.2](https://doi.org/10.1007/s41468-019-00029-8).

For two labels on the same circle with $|s|\le1/20$ the flat angular shorter arc has length at most $\pi R$. Each same-end sum is greater than $.34>\pi R$. Consequently $L$ equals the length of the shorter reference angular arc. In particular every pair of antipodes has spatial distance at least $2\tau$ if $e\le1/25000$, since $\sqrt{1-e}\,R>\tau$.

## A scalar Fourier bound without differentiating the error tensor

Write $X(\theta)=Y(s,R\theta)$ and use Fourier coefficients normalized by the full period. At $0<x<\pi/2$ with $\sqrt{1-e}\,Rx/\tau\le\pi/2$, (1) controls every closed two-label difference $X(\theta+x)-X(\theta-x)$. The upper metric comparison gives $|X'|\le\sqrt{1+e}\,R$. Applying Parseval to this derivative and to the two-label difference gives
$$
 \sum_{|n|\ge2}W_n(x)|\widehat X_n|^2\le
 (1+e)R^2-\tau^2\frac{\sin^2(\sqrt{1-e}\,Rx/\tau)}{\sin^2 x},
 \qquad W_n(x)=n^2-\frac{\sin^2(nx)}{\sin^2x}.
 \tag{2}
$$
The mode zero and the two first modes have weight zero. For $|n|>1$ the strict triangle inequality for the geometric sum defining $\sin(nx)/\sin x$ makes $W_n>0$. Thus (2) controls the tail from the measured first form and reach even when no information on derivatives of $h-g$ is available.

Take $x=1/10$, $e\le1/25000$, and put $C=(1-e)(R/\tau)^2<5/4$. By $\sin t\ge t(1-t^2/6)$ and $\sin x\le x(1-x^2/6+x^4/120)$,
$$
\frac{\sin(\sqrt C\,x)}{\sqrt C\,\sin x}
\ge 1-\frac{x^2/24+x^4/120}{1-x^2/6}.
$$
The right side of (2) is therefore strictly less than
$$
R^2 x^2\left[\frac{2e}{x^2}+
          2\,\frac{1/24+x^2/120}{1-x^2/6}\right]
<.092 R^2 x^2 .
$$

For $2\le n\le15$, $q_n=\sin(nx)/(n\sin x)\ge2/\pi$. The Taylor upper bound to fifth degree on $[0,\pi/2]$ gives $\sin t/t\le1-t^2/7$ there. Hence $1-q_n\ge(n^2/7-1/6)x^2\ge(n^2-1)x^2/8$, and $W_n=n^2(1-q_n^2)\ge n^2(n^2-1)x^2/5$. For $n\ge16$ the bound $\sin x\ge x(1-x^2/6)$ gives $W_n>.60n^2$. The same estimates apply to negative $n$. Summing the reciprocal weights yields
$$
x^2\sum_{|n|\ge2}W_n^{-1}<1.07,\qquad
x^2\sum_{|n|\ge3,\ n\ {\rm odd}}W_n^{-1}<.17.
$$
Indeed the low-mode sums are bounded by $5(7/2-\pi^2/3)$ and $5(5/2-\pi^2/4)$ respectively by partial fractions. Each remaining tail is at most $2x^2/(.60\cdot15)$. These constants follow already from $333/106<\pi<22/7$.

Set $c=\widehat X_0$, $A=2\langle X\cos\theta\rangle$, $B_1=2\langle X\sin\theta\rangle$, and $E=X-c-A\cos\theta-B_1\sin\theta$. By Cauchy–Schwarz and (2), $\|E\|_\infty<R\sqrt{.092\cdot1.07}<.033$. The odd tail satisfies $\sup_\theta|E(\theta+\pi)-E(\theta)|/2<R\sqrt{.092\cdot.17}<.0132$. The absolutely convergent Fourier estimates apply to each material label.

## A common frame for the entire labelled circle

Let $M=[A\ \ B_1]$. The antipodal lower bound and the odd-tail estimate give $\sigma_{\min}(M)>.094-.0132=.0808$. Parseval applied to the first modes of $X'$ gives $\|M\|_F^2\le2(1+e)R^2$, hence $\sigma_{\max}(M)<.125$. Its polar factor $Q=M(M^\top M)^{-1/2}$ is a continuous orthonormal two-frame. Therefore
$$
 \sup_\theta |X(\theta)-c-RQ(\cos\theta,\sin\theta)^\top|
 <.033+\max\{.105-.0808,\ .125-.105\}<.058 .
$$

In the displayed helical coordinates, component errors bounded by $10^{-6}\sqrt{g_{ii}g_{jj}}$ imply the assumed operator error. Indeed the correlation is $|v|/\sqrt{H^2+v^2}<.93$, since $H>1/2$ and $|v|<1.19$. Conjugating by the diagonal scale gives relative operator norm at most $2\cdot10^{-6}/(1-.93)<1/25000$. A bound given in any other chart needs its own tensor comparison. An implementation based on a finite centerline primitive can use (1) once its reference tensor is compared to this analytic tensor on the whole side. The inferred frame and chord bounds impose necessary conditions on an admissible motion. They neither establish the reach of an observed trial nor require that one latitude have a constant fitted frame along the shoulder.

## Transferring the secant bound to one coherent finite-degree material

At initial helix ratio $12/5$ the angular speed factor is exactly $13/5$, and one of the six reference angle sectors uses $E_j(x)=\exp(i(j+x)z)$ on $[0,1]$, with $z=13\pi/30$. Let $P_j$ be the degree-24 complex polynomial whose coefficients are the actual binary coefficients received from the helical source. If $\|P_j-E_j\|_\infty\le d_0$ and $\|P'_j-E'_j\|_\infty\le d_1$, there is a particular $C^1$ piecewise-polynomial speed with uniform error at most $2d_0+d_1/3$ in all sectors. Add the cubic Hermite correction whose endpoint values and derivatives are those of $E_j-P_j$. Its four complex Bernstein controls have modulus at most $d_0+d_1/3$. The corrected speeds and their angle derivatives agree at every join. Integrating in true axial position produces a $C^2$ centerline. The constant tails use the analytic endpoint values. Retain the analytic circular directors of the helical reference, including the axis $(12/13,5/13,0)$. Smoothness across the two ramp extremities follows from the original quintic clock.

Calling the resulting coherent position $F_*$ and the analytic reference $F$, the only first-order change in the side is in the $s$ column. Rotation about the axis splits the axial unit direction into its constant axial component and two perpendicular vectors of equal norm at most one in the rotating plane. Consequently $|(dF_*-dF)(v)|\le d\,|v_s|$, where $d=\max_j(2d_0+d_1/3)$. With $m=1-105/212$ this gives $(1-d/m)|dF(v)|\le|dF_*(v)|\le(1+d/m)|dF(v)|$. Thus a comparison $(1-e_*)g_*\le h\le(1+e_*)g_*$ on this companion implies the previous operator hypothesis provided
$$
 \min\{(1-e_*)(1-d/m)^2,\ 1\}\ge1-e,\qquad
 (1+e_*)(1+d/m)^2\le1+e,\qquad d<m .
$$
The secant bound by itself only uses the lower product. The all-angle Fourier bound also uses the upper one.

The accompanying rational coefficient comparison can establish $d$ without differentiating a finite quadrature error. Use two-sided Machin arctangent bounds for $z$, center $z_0$, and half-width $\epsilon$. Approximate $\exp(ijz_0)$ by its degree-100 Taylor polynomial with complex remainder at most $(jz_0)^{101}/101!$, by the integral remainder on the real argument. The additional phase error is at most $j\epsilon$. For $k\le24$ the error from replacing $z^k/k!$ by $z_0^k/k!$ is at most $\epsilon(7/5)^{k-1}/(k-1)!$ for $k>0$. Comparing all complex coefficients to the dyadics with these bounds and summing the moduli estimates $d_0$. Weighting by $k$ estimates $d_1$. The respective omitted exponential tails on $[0,1]$ are at most $2(7/5)^{25}/25!$ and $2(7/5)^{25}/24!$. These finite comparisons and their cost are reported when the public continuation runs. A native quadrature position together with a separately reported derivative still needs its own identification or transfer before it can be called the differential of that same position.
