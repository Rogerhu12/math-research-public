# Changing the complete angular impedance between two turning labels

Put $p=2/3$, use one circle of period $2\pi$ with measure $dx/(2\pi)$, and write $D=|D_x|$. This comparison concerns the principal angular part at a **single** turn. It uses the two Frobenius exponents $a=(1-p)/2$, $b=(1+p)/2$. Inward optical coordinates for another compatible turning label satisfy $s_{\rm new}=H'(x_{\rm old})s_{\rm old}+O(s_{\rm old}^3)$ and $x_{\rm new}=H(x_{\rm old})+O(s_{\rm old}^2)$. These formulas follow by applying $H$ separately to $x_{\rm old}\pm s_{\rm old}$ and taking the half sum and difference. They are exact statements about the two null coordinates near this endpoint. Consequently the two Frobenius coefficients transform with weights $a,b$ without mixing.

Let $\Phi=H^{-1}$, $f=\Phi'>0$, and $T_\gamma u(x)=f(x)^\gamma u(\Phi(x))$. A diagonal conformal comparison at the old face has multiplier
$$
 P_p(n)=\frac{\Gamma(|n|+(1+p)/2)}{\Gamma(|n|+(1-p)/2)} .
$$
The change of angular basis for the complete comparison operator is $T_b P_p T_a^{-1}$. This section estimates the difference $K=T_b P_p T_a^{-1}-P_p$ with all of its output frequencies. The physical factor in front of a particular impedance has to be restored for that application. For large $|n|$, replacing $P_{2/3}(n)$ by $|n|^{2/3}$ has relative error at most $\exp(5/(324|n|^2))-1$ by the gamma estimate in the complete two-turn reference.

## Distribution on the diagonal

For $-1<p<0$, the Fourier coefficients of the integrable kernel $k_p(d)=(2|\sin(d/2)|)^{-1-p}$ are
$$
 \widehat k_p(n)=\frac{\Gamma(-p)\cos(\pi p/2)}{\pi}\,P_p(n).
$$
For example the beta integral gives the zeroth coefficient, and integrating one trigonometric derivative gives the successive ratio $(n+(1+p)/2)/(n+(1-p)/2)$ for $n\ge0$. Change variables $y=\Phi(z)$ in the conjugated operator. With $c_p=\pi/[\Gamma(-p)\cos(\pi p/2)]$ this yields
$$
 K(x,y)=c_p\left[
 \left(\frac{\sqrt{f(x)f(y)}}{2|\sin((\Phi(x)-\Phi(y))/2)|}\right)^{1+p}
 - \big(2|\sin((x-y)/2)|\big)^{-1-p}\right].
$$
To continue this equality, first pair the operators with arbitrary smooth trigonometric test functions in both variables. The Fourier-symbol expression on the left is holomorphic for $-1<\Re p<1$: gamma ratios and all their locally uniform derivatives have at most polynomial growth. Smooth real powers of the positive $f$ have sufficient derivatives for the same argument, or one can first prove the identity for smooth $\Phi$ and pass by smooth approximation in $C^3$. On the right the quotient of the two positive bases equals $1+O(|x-y|^2)$, locally uniformly in the endpoints. The bracket is thus integrable and holomorphic on $-1<\Re p<1$, also across $p=0$. The analytic factor $c_p$ vanishes there. Analytic continuation proves this formula for the required positive $p$. In particular there is no extra distribution supported on $x=y$. Continuation of the two singular terms separately without their cancellation would not justify that conclusion.

## A bound using three derivatives of the label

Write $m=\inf f$, $M=\sup f$, $B=\sup|f'|$, $C=\sup|f''|$. Choose $0<\delta\le\min(1,1/M)$. On a shortest lift with $d=|x-y|\le\delta$ put $v=(\Phi(x)-\Phi(y))/(x-y)$ and let $T$ be the ratio of the two bases in the bracket. For
$$
 L_0=\frac C{12m}+\frac{B^2}{8m^2}+\frac{1+M^2}{12},\qquad
 L_1=\frac C{6m}+\frac{B^2}{4m^2}+\frac{1+M^2}{4}
$$
one has $|\log T|\le L_0d^2$ and $|\partial_y\log T|\le L_1d$; the same first-derivative inequality holds in $x$. For the first estimate, compare $v$ with $(f(x)+f(y))/2$ by the trapezoid remainder $Cd^2/12$, and compare its logarithm with the arithmetic mean of the two logarithms by Taylor's formula for $\log$ on $[m,M]$. For the second estimate, use
$$
 \left|\frac{f(x)+f(y)}2-v\right|\le Cd^2/12,\qquad
 \left|\partial_yv-f'(y)/2\right|\le Cd/6,\qquad |v-f(y)|\le Bd/2 .
$$
The remaining sinc terms follow from $\log T=\frac12(\log f(x)+\log f(y))-\log v+
\log\operatorname{sinc}(d/2)-\log\operatorname{sinc}(vd/2)$ and $|1/u-\cot u|\le |u|$ for $|u|\le1/2$.

Set $q=1+p$. For the kernel derivative on the near interval the bound without $|c_p|$ is
$$
 C_{\rm near}\,d^{-p},\quad
 C_{\rm near}=(\pi/2)^q q e^{q L_0\delta^2}(qL_0+L_1).
$$
This uses $|\partial_y\log k_p|\le q/d$. On the complement $d\in[\delta,\pi]$, the circular distance of the image angles is at least $md$: both arcs between $x$ and $y$ expand by at least $m$. Therefore a common derivative bound, again without $|c_p|$, is
$$
 q d^{-q}\left[
  (\pi M/(2m))^q\left(\frac B{2m}+\frac{M}{md}\right)
       +\frac{(\pi/2)^q}{d}\right].
$$
For the second factor in the derivative use $|\cot(e/2)|\le 2/e$ with $e$ the shorter image distance. Both bounds are uniform in the other variable. Define $C_K$ by multiplying the sum of their respective integrals over $(0,\delta)$ and $(\delta,\pi)$ by $|c_p|/\pi$. Schur's inequality gives $\|K D\|,\|D K\|\le C_K$, since the Hilbert transform on the mean-free circle has norm one. On mean-free inputs and outputs, interpolation of $D^z K D^{1-z}$ at $\Re z=0,1$ yields $\|D^{1/2}K D^{1/2}\|\le C_K$. Projection in this interpolation only removes the constants.

After normalizing the two boundary impedances by $D^{-p/2}$ and pricing a loss of one derivative for the return equation, the complete two-sided high compression obeys
$$
 \|\Pi_N D^{(1-p)/2} K D^{(1-p)/2}\Pi_N\|\le C_K N^{-p}.
$$
This price is for the angular conformal comparison and its exact change of basis. The physical lower order end correction, positive-collar remainder, and return through intermediate frequencies have the separate bounds and domain requirements of R508 and R515. An effective $C_K$ for the actual two maps also uses their quantitative derivative estimates.
