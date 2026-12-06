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

## Locked physical estimates from the mixed derivative

For the partition argument take $a=(1-p)/2$, $q=1+p$, $d=|x-y|\le\pi$, and $T$ as above. There is an exact identity involving only the first derivatives of the diffeomorphism,
$$
 \partial_x\partial_y\log T=
 \frac{1-T^2}{4\sin^2(d/2)} .
$$
It follows by differentiating the two logarithms of the sines. In particular the derivative of the difference kernel costs only the three derivatives already bounded by R516. For $d\le\delta$, use $s_0=(1-\delta^2/24)^{-1}$, $d/(2\sin(d/2))\le s_0$, and write $L=L_0,H=L_1$. In the earlier value estimate the more precise sinc constant follows from $\sin u/u\ge1-u^2/6$ and $-\log(1-u^2/6)\le4u^2/23<u^2/3$ for $|u|\le1/2$. With $c=|c_p|s_0^q q e^{qL\delta^2}$ put
$$
 k_0=cL,\quad k_1=c(qL+H),\quad
 k_2=c\{(qs_0^2+q^2+2s_0^2e^{2L\delta^2})L+2qH+qH^2\delta^2\}.
$$
Direct differentiation of $c_p k_p(d)(T^q-1)$ gives bounds $k_0d^{1-p}$, $k_1d^{-p}$, $k_2d^{-1-p}$ for the kernel, each first derivative, and its mixed derivative, respectively. For the last one use $|\partial_d^2k_p|\le k_p(qs_0^2+q^2)/d^2$.

Let $\varphi=1$ on $[0,1]$, linear to zero on $[1,2]$ and zero afterwards. For $r=(\delta/2)2^{-i}$ use $K_r=\psi(d/r)K$ with $\psi(x)=\varphi(x)-\varphi(2x)$. These sum to $\varphi(2d/\delta)K$. In normalized circular measure, Schur estimates for $\|K_r\|$ and $\|D K_r D\|$ are $t_0 r^{2-p}$ and $t_2r^{-p}$, where
$$
 t_0=\frac{k_0}{\pi}\int_{1/2}^2\psi(y)y^{1-p}dy,\quad
 t_2=\frac1\pi\int_{1/2}^2
 [k_2\psi y^{-1-p}dy+2k_1|\psi'|y^{-p}dy+k_0y^{1-p}d|\psi''|].
$$
The three atoms in the total variation of $\psi''$ have masses $2,3,1$ at $1/2,1,2$. The derivative identity $D=\mathcal H\partial_x$ uses the norm-one circular Hilbert transform. Schur remains valid for these atoms: their operators are bounded angular multipliers composed with translations. Interpolation of $D^z K_r D^z$ at $0$ and $1$ bounds the two-sided $D^a$ norm by $t_0^{1-a}t_2^a r$. Keeping the two actual high projections instead gives $t_2 r^{-p}N^{-(1+p)}$. Summing the lesser of these estimates for all $r$ gives $O(N^{-1})$. The geometric tail of the smallest radii is included.

On the remaining region $d\ge\delta/2$, bound the mixed derivative of the transformed kernel by
$$
 |c_p|(\pi M/(2m))^q d^{-q}
 \left[q(\pi M/(2md))^2+q^2(B/(2m)+M/(md))^2\right].
$$
The identity kernel contributes $|c_p|(\pi/2)^q d^{-q-2}(q(\pi/2)^2+q^2)$. Derivatives of the complementary cutoff are supported on $[\delta/2,\delta]$ and retain the near bounds $k_0,k_1$. After integration the entire far price is multiplied by $N^{-(1+p)}$.

For the inverse maps in the actual normalized locked coordinate $3\theta$, the southern inputs $(m,M,B,C)$ are $(.81348742,1.52339064,7.414657,1906.74791)$, and the northern ones $(.90493466,1.13516476,.474707,273.10714)$. The following bounds refer to $\|\Pi_N D^a K D^a\Pi_N\|$, including every frequency on each projected side.

| Minimum label mode $N$ | South | North |
|---:|---:|---:|
| 8192 | $1.446$ | $.120$ |
| 16384 | $.649$ | $.057$ |
| 65536 | $.136$ | $.013$ |
| 262144 | $.0298$ | $.00302$ |

The integer postprocessor encloses each positive fractional power by fixed-point integer roots. Its bound $|c_{2/3}|<1.564$ uses the degree-41 exponential Taylor minorant on $3\int_0^2e^{-t^3}dt<\Gamma(1/3)$. Physical prefactors, full Cayley resolvents and the interaction with lower modes belong to the matching calculation in its own impedance normalization. [Exact pricing code](2026-12-07-e68bc6c3-R515-locked-impedance-price.py)
