# A uniform polynomial enclosure for all polar metric jets of the physical cap

**Status: proved over the full closed northern polar disk, including its limiting center.** Consider the first polynomial mother of R1736 and the R1808 pair at $b=.004$, with its exact finite aligned boost. Put $R=r(16/5)$ and $\rho=r/R$. On each of the $24$ equal closed subintervals of $0\le\rho\le1$ there are explicit degree-$18$ Chebyshev polynomials for fourteen scalar amplitudes. They enclose all first and second material jets of both unboosted ends in the normalized flat polar frame. Every individual scalar error is below $6.581\,10^{-10}$. The certified polynomials permit direct interval operations under the fixed boost and for every material direction. Their proof uses the actual continuous meridian and its entire polar tail.

## The functions in the enclosure

Write $u=G'/G$, $r=1/G$, $k=h/r^2$, $P=B\phi(\tanh x)$, $V=P^2-P'/2$ and $w=u+P/2$, with $L$ and the coefficients of $\phi$ fixed as in R1736. Primes in this paragraph are spatial $x$ derivatives. One has
$$
 u'=V-u^2,\quad r'=-ur,\quad k'=2(u-P)k,\quad z'=Lr^2 .
$$
Set
$$
 a=1+2P/u,\quad a_2=2Pa/u-2(P'u-Pu')/u^3,\qquad
 j=(2Pw-w')/(Lu),\quad j_2=(2P/u-1)j-j'/u .
$$
In order, the fourteen amplitudes are
$$
 h a,\quad -rL/u,\quad r k j,\quad h,\quad r k w/L,\quad
 r k a_2,\quad -L/u-Lu'/u^3,\quad k j_2,\quad r k(a-1),\quad
 k(j-w/L),\quad r k(a-3),\quad r k(a+3),\quad -L/u,\quad k(j-4w/L).
$$
Call these $A_0,\ldots,A_{13}$. In the ambient cylindrical frame $(e_r(q),e_q(q),e_z)$, with $C=\cos 2q$, $S=\sin 2q$, and $\varepsilon$ equal to either sign of $.332$, the two first jets are
$$
 U=(1+\varepsilon A_0 C,-\varepsilon A_0 S/2,A_1+\varepsilon A_2 C),
 \qquad V_q=(-3\varepsilon A_3 S/2,1,-2\varepsilon A_4 S).
$$
Here $U=F_r$ and $V_q=F_q/r$. The regular second jets $F_{rr}$, $(F_{rq}-F_q/r)/r$, and $(F_{qq}+r F_r)/r^2$ are respectively
$$
 (\varepsilon A_5 C,-\varepsilon A_5 S/2,A_6+\varepsilon A_7 C),\qquad
 (-3\varepsilon A_8 S/2,0,-2\varepsilon A_9 S),\qquad
 (\varepsilon A_{10} C,-\varepsilon A_{11}S/2,A_{12}+\varepsilon A_{13} C).
$$
These identities follow by differentiating the true material position, using $r'=-ur$ and $h'=-2Ph$. The angular change of cylindrical frame is included. They extend continuously to each directional polar frame at $\rho=0$ and describe one regular material two-jet there. The subsequent alignment and boost are constant linear maps of the two world-frame jet lists. In particular the scalar enclosures are independent of the choice of $d$ inside the certified R1808 interval.

## Directed construction

For each amplitude and radius cell the program evaluates the approximate meridian at $19$ interior Chebyshev nodes. The stored binary64 polynomial coefficients are then interpreted as exact real numbers. They define the trial polynomials even if the fitting ODE has numerical error. The interval verification compares each polynomial directly with the true meridian. The physical radius $R$ in $\rho=r/R$ is independently enclosed at $x=16/5$ by the original marked initial conditions.

For every compact step $[x_i,x_i+h]$ we propagated $G,G'$ with 192-bit Arb intervals. With $V_j=V^{(j)}(x)/j!$, computed as exact polynomials in $\tanh x$, the local Taylor coefficients obey
$$
 G_{j+2}=\frac{\sum_{l=0}^{j} V_lG_{j-l}}{(j+1)(j+2)}.
$$
The step for each of $G,G'$ keeps powers $0$ through $9$ and uses its order-$10$ remainder over the full step. Whole-step zeroth and first bounds follow from the integral equation and $M=(|G_i|+h|G'_i|)/(1-h^2\sup|V|/2)$. The positive denominators used by the amplitude formulas were checked at interval level.

For each trial polynomial $p_m$ compare $f=A_m-p_m(\rho(x))$ and $f'$ at both ends of the step. The Hermite cubic supplies
$$
 \sup|f|\le \max(|f_L|,|f_R|)+\tfrac{4h}{27}(|f'_L|+|f'_R|)
             +\tfrac{h^4}{16}\sup|f^{(4)}/4!|.
$$
The code propagated Taylor coefficients of $r,k,u,\tanh x$ through fourth order to bound the last term on a containing block. It differentiates the exact binary coefficients of the trial polynomial. If a spatial cell crosses a radial polynomial boundary, the error of each neighboring polynomial is checked separately. The fourth derivative bound also covers the extension through the whole spatial step, using $|T_n(y)|\le\cosh(n\operatorname{arcosh}(1.06))$ on the validated enlarged Chebyshev interval.

At $T=40$ the Riccati invariant interval $.56<u<.58$ persists. The meridian polynomial gives $|P-B|,|V-B^2|\le Q e^{-2x}$ for the explicit coefficient bound $Q=100000$. If $c=B+.56$ and $D=|u(T)-B|+Qe^{-2T}/(2-c)$, variation of constants for $(B-u)'=-(B+u)(B-u)+B^2-V$ gives
$$
 |B-u(x)|\le D e^{-c(x-T)},\qquad
 |\log k(x)-\log k(T)|\le2(D/c+Qe^{-2T}/2).
$$
The tail enclosure takes all $0\le r\le r(T)$ and $T\le x\le\infty$ with these bounds, including $r=0$.

| True spatial range | Maximum of the fourteen certified uniform errors |
| --- | ---: |
| $[3.2,4]$ | $1.6860\,10^{-10}$ |
| $[4,6.4]$ | $7.890\,10^{-14}$ |
| $[6.4,12.8]$ | $1.626\,10^{-14}$ |
| $[12.8,\infty]$ | $6.581\,10^{-10}$ |

The four covering ranges overlap at their endpoints. The scalar polynomials and their errors are reproducible from the associated frozen source. In a polynomial identity with angular or temporal differentiation one may temporarily regard each amplitude error as an independent constant in its full directed interval. An identity checked for every such constant and every radius then holds for the original radius-dependent errors. Any radial differentiation of those errors would require derivative enclosures in its own right.
