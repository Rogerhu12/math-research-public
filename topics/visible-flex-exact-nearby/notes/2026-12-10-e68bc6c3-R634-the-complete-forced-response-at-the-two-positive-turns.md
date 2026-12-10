# Complete zero-turn forcing and eight physical observations at both turning circles

Fix the actual R607 field, its two original regular caps, and one full positive wing. Write $t$ for distance in conformal time from its true turning circle into the wing, $l=.005999$, $L=l/2$. The following receiver holds at **every** $0\le t\le L$, including the conormal and the limiting radial Hessian at the true turn. Use normalized physical angular measure and all threefold Fourier modes, including the mean. The datum consists of four independent sizes:

* $G$ bounds the prescribed turning height on the physical angular strip $\sigma$.
* $B$ is the dual norm, in the original R614 zero-turn energy, of a load supported in $t\ge l$. It may include arbitrary annular data or regular-cap body data there. For a scalar annular density of uniform size $b$ in that portion one can use $B=\sqrt{5.75}\,646.515\,b$.
* $H$ is the $H^{-1/2}$ size of an additional load at the actual small polar cut, including its mean.
* $F$ bounds the scalar physical density on $0\le t\le l,\ |\Im\theta|\le\sigma$. For a piecewise continuous time dependence the highest derivative holds one-sidedly wherever the density has that limit.

At $\sigma=.000021$ take the physical observation half-width $1.375\,10^{-9}$. Each component of $(h,h_\tau/w,h_\theta/w,H_{ss},H_{s\theta},H_{\theta\theta},h_\tau/w^2,h_\theta/w^2)$ is bounded by the corresponding row of the four-column exact-decimal output. For example the radial Hessian costs at most $2.322\,10^{34}G+8.819\,10^{27}B+6.151\,10^{30}H+4.588\,10^{28}F$. The large constants provide an all-source regularity bound, including dependence on an arbitrary far load, for the original anchored inverse. They do not give a small residual or a uniform inverse along a changing iterate. A cap perturbation applied to a different operator needs its own estimate.

## Whole variational inverse

Use the actual [two complete deformed forms](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md) and the original [energy and cut maps](2026-12-08-e68bc6c3-R607-positive-form-weights.md). In transported $x=Z/3,\ \theta=\Theta(t,x)$, with $j=\Theta_x$, the principal form on the collar is $A|Y_t|^2+kD|Y_x|^2$, $k=w^2K$. Neither Fourier sign is projected. For $s=\sigma/42\le5\,10^{-7}$, translate $x\mapsto x+\lambda s(t)$, $s(t)=s[1-(t/l)^{3/2}]$ in the collar and zero beyond it. The original proof uses the larger $s=.000161$. Restricting that same family to a shorter imaginary segment gives both complete zero-trace lower bounds, .22269789 south and .32604093 north, in the unshifted natural energy $E$. Write $c=.22269789$. The collar norm $X^2=\int_0^l(|v_t|^2+k|v_x|^2+|v|^2)$ satisfies $X^2\le K_0E$ for zero turn, $K_0=10.230$. If a test is supported on the collar, the shifted form has absolute bound $\beta X(u)X(v)$, $\beta=30.639$. The far source and its entire polar graph retain their original coordinates. The cut trace norm is below $\sqrt{486375.402}$.

Here and below analytic coefficient bounds on the collar are taken on the original optical strip .000161. With $j=q\psi'e^{E_b}\sqrt W/[w(-C)]$, $A=q\psi'e^{E_b}/(wW)$ and $D=1/(q\psi'e^{E_b}wW)$, the original input ranges give
$$
 |j|<21,\quad |j|>.024,\quad |A|,|D|<3,\quad |1/A|<21,\quad
 |j(2kW^{-3/2}+3w^2FW^{-5/2})|<100 .
$$
The absolute $F$ in this coefficient is the original Gauss error $<.14$, distinct from the forcing size. The scalar reduction uses $.919527<q<1.007006$ with the original weak endpoints, $.755599<|\psi'|<1.584011$, $e^{|\Re E_b|}<1.12$, $.995<w<1.61,\ \Re W>.612,\ |W|<7.278,\ .242<|C|<12.252$. These prices follow from the original physical .005 strip on which the continued drift stays. In particular a displacement $2s$ in $x$ costs at most $42s$ in $\theta$.

Put $g(x)=h(0,\Theta(0,x))$. At $\lambda=\pm i$ lift with $v=(1-t/l)_+g(x+\lambda s)$. Its trace is the specified one and Cauchy bounds $g'$ at height $s$ by $G/s$. A common lifted norm is
$$
 D_g=G[\sqrt{1/l+l/3}+\sqrt{60l^2/12}/s].
$$
Here $k\le 60t$. The weak inverse and triangle inequality give the following upper bound for $X$ of the entire solution at both contour lines:
$$
 N=D_g+{\sqrt{K_0}\over c}
 [B+\sqrt{486375.402}\,H+21\sqrt{lK_0}\,F+\beta\sqrt{K_0}D_g].
$$
Indeed the density is $j f(t,\Theta)$ before the translation. For real $\lambda$ the family represents a change of variables. Analytic continuation gives the original solution evaluated at $x+\lambda s(t)$ for the complex segment. Equivalently test against each exponential on an interior time interval: the translated Fourier coefficient equals the real solution coefficient times $\exp(3in\lambda s(t))$ by the identity theorem. This does not assume prior angular regularity of the forced solution.

## Flux and the true-turn limit

For $t\le L$, $s(t)\ge s/2$, and $|s'|/\sqrt{k}<.002$. Thus the time integral of the squared two-sided Fourier norm of $Y_t$ with weights $e^{2|3n|s/2}$ is bounded by $2(1.002N)^2$. Use the chain rule on the two actual shifted lines and separate positive and negative Fourier indices. The same integral for $P=AY_t$ is bounded by $2(3.006N)^2$. Integration from the turn gives height Hardy norm at most $\sqrt2 G+\sqrt{2L}\,1.002N$. With $r=s/16,\ b=\sqrt{1+1/(3r)}$, its angular supremum at $7s/16$ is at most
$$
 h_0=b(\sqrt2G+\sqrt{2L}\,1.002N).
$$
On $5s/16$, $X_1=h_0/r,\ X_2=2h_0/r^2$ bound the angular derivatives. In the unshifted drift coordinates the weak equation gives $P_t=-\partial_x(kD Y_x)+VY\pm j f$, with the signs chosen for the positive form. The preceding estimates give
$$
 P_1=.125856(3)(X_2+X_1/r)+100h_0+21F,\qquad
 P_0=b\sqrt{2/L}(3.006)N+LP_1.
$$
Use the time-averaged Hardy bound to pick one time where the pressure does not exceed the first term, then integrate $P_t$ along fixed $x$. This holds up to $t=0$, including the one-sided continuous flux, without division by $k$. On $4s/16$, $21P_0,42P_0/r$ bound $Y_t,Y_{tx}$.

At $|\Im x|\le s/8$, $|j_x|<263000$ by Cauchy at radius .000080. Schwarz reflection and the even Taylor coefficients give
$$
 |\Re j(x+iy)-j(x)|\le21(|y|/.000160)^2/[1-(|y|/.000160)^2]<.000004.
$$
The periodic lift has positive real derivative $>.022$ on this strip. Integration along straight lines proves univalence, and the top and bottom images have imaginary parts outside $\pm .022s/8$. The image therefore contains the entire intermediate horizontal strip, including its real circle. On it put
$$
 T_0=42X_1,\quad T_2=42^2X_2+42^3(263000)X_1,\quad
 R_0=21P_0+6.11T_0,\quad R_1=42^2P_0/r+(6.11)(500)T_0+6.11T_2 .
$$
These bound $h_\theta,h_{\theta\theta},h_\tau,h_{\tau\theta}$. The drift has $|M/C|<6.11$ and its physical angular derivative costs at most $6.11/.002$. The signs of the velocity and time coordinate may differ on the two wings; the estimates use both physical orientations. Form $S=(R_1+.391T_0)/.995^2,\ T=(T_2+.391R_0)/.995^2$ for the mixed and angular frame Hessians.

Recover the radial frame Hessian from the original strong scalar equation. The raw principal row is $C H_{ss}+XH_{\theta\theta}-2MH_{s\theta}-(K+3F_A/(2W))\delta W$, multiplied by $w^2W^{-3/2}$. The typed term adds the physical angular divergence of $\chi W^{-3/2}F_A h_\theta/C$ in the given orientation. On the collar $\chi=1,\ |K|<.128,\ |F_A|<.14$, so $2|K+3F_A/(2W)|<1$. Also $|W^{3/2}/w^2|<20.3,\ |W^{-3/2}F_A/C|<1.22$; use .002 angle margin for its derivative. Thus
$$
 |H_{ss}|\le[8.218T+2(1.477)S+h_0+1.54R_0+.77T_0+
       (20.3)(1.22)(T_2+500T_0)+20.3F]/.242.
$$
This step uses no radial derivative of the original narrow Hessian. A smooth approximation followed by the flux identity gives the assertion for bounded measurable time densities almost everywhere. An actual solution with continuous right side has the continuous one-sided limits at the turn. For smaller $\sigma$ the output strip scales linearly and all printed constants may be enlarged by $(.000021/\sigma)^5$: the lift costs at most one inverse power, Hardy evaluation one half, and at most three further Cauchy derivatives occur. This supplies unrestricted angular regularity on the receiving turning collars of the anchored positive graph. Recovery near the polar cut, the coupled two-turn boundary inverse and its moving-state stability are separate requirements.

The [directed reducer](r508_physical_material_integral/r634_positive_turn_forcing.mjs) forms each column on the four unit inputs. All operations on nonnegative numbers are outward decimal operations, with exact integer square-root tests.


Local replay with Node: [reader](r508_physical_material_integral/r634_positive_turn_forcing.mjs), no arguments. Standard output SHA-256 21b70cc8d717c7ebdf53dcdf5b93aa19be4b305c8644f8cf6268a4912d3cacc1.
