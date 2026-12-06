# R515. The signed first phase on the locked threefold physical return

On the scalar and clock of R497 put $v_c=v+c$, with $|c|\le2.39490\,10^{-8}$. Include the southern R511 metric control. Its support is disjoint from the closed negative band. For the self-adjoint scalar variation at zero augmented multiplier, the material first-phase coefficient of the complete negative band satisfies
$$
 .69717177050<b(c)<.70254181487.
$$
This holds, in particular, at the true rotation parameter $c_*$ of R513. In the forward-pullback convention described below, the positive-frequency two-reflection model has, for every positive integer $j$,
$$
 \left|1+\exp\{2\pi i(j\alpha+b(c_*)/j)\}\right|> .381592/j,
 \qquad \alpha=(-1114+3\sqrt3)/1693 .
$$
The coefficient is the finite part of the complete signed angular mean. Its identification in the reflected true problem is at the logarithmically averaged first order of the [two-boundary Airy calculation](../notes/2026-12-07-e68bc6c3-R508-two-airy-reflection-signs-and-the-first-phase.md). Bounds for the remaining material and reflected operators on each resonant frequency and their coupling to the middle and low frequencies remain necessary. The multiplier column in a physical low-frequency solve can be based at zero using a separately priced source. An operator based at a nonzero augmented multiplier has an additional first-order term.

## Material integrand and extraction of the finite part

Use the physical material angle $\theta$, conformal meridian time $\tau$, $w_\tau=uw$, and $k=w^2K$. Write $S=B_{ss}$, $M=B_{s\theta}$, $C=B_{\theta\theta}$ for the entries in the unit frame of $B=\operatorname{Hess}_g v-g$. Set $p=v_\tau$, $a=v_\theta$, $W=2v-(p^2+a^2)/w^2$, $F=SC-M^2-KW$, and
$$
 Q=-wC/\sqrt W,\quad g=-u+2p\det B/(WC),\quad
 \ell=\partial_\theta\log W=-2(pM+aC)/W,\quad
 V=2K/W^{3/2}+3F/W^{5/2}.
$$
In this section use the same formulas after replacing $v$ by $v_c$. The material average is denoted by angle brackets. Put $z=\sqrt{-k}$ and $L=k_\tau/(2k)$. The two-leg positive-exponent phase is $2\pi b(c)/j$ for physical frequency $n=3j$, with
$$
 I(c)=\operatorname{FP}\int_{\tau_S}^{\tau_N}
 \left[\frac{\langle Q(L+g)^2\rangle}{8z}
 -\frac{w^3\langle W V\rangle}{2z}
 -\frac{z}{8}\left\langle\frac{\ell^2}{Q}\right\rangle\right]d\tau,
 \qquad b(c)=I(c)/(3\pi).
$$
This expression includes the signed Gauss-residual term in $V$ and in $g$. At the southern root the slow/fast ratio of the regular Airy displacement is $-i$. At the northern root the orientation reverses and the fast/slow ratio is $-i$. The product is $-1$. The outgoing slow-leg and returning fast-leg signed means add. Complex conjugation of the forward pullback gives the displayed positive-exponent convention, including the plus sign of $b/j$. The angular total-derivative face term has zero finite-part constant. [Complete angular mean](../notes/2026-12-06-e68bc6c3-R508-physical-central-finite-part.md) · [Oriented reflection signs and face calculation](../notes/2026-12-07-e68bc6c3-R508-two-airy-reflection-signs-and-the-first-phase.md)

Let $t$ increase from either root toward the negative band and $\epsilon=d\tau/dt$. Set $h=-k/t$, $r=tL=\epsilon(1+t h_t/h)/2$. The following smooth expression represents $t^{5/2}$ times the integrand:
$$
 D(t)=\frac{\langle Q(r+t g)^2\rangle}{8\sqrt h}
 -\frac{t^2w^3\langle WV\rangle}{2\sqrt h}
 -\frac{t^3\sqrt h}{8}\left\langle\frac{\ell^2}{Q}\right\rangle .
$$
Write $D_0=D(0)$, $D_1=D'(0)$. On $[0,a]$ the integral of $(D-D_0-tD_1)t^{-5/2}$ is the integral of $D''(s)$ against
$$
 4/(3\sqrt{s})-2/\sqrt a+2s/(3a^{3/2}).
$$
The kernel is nonnegative and has mass $\sqrt a$. On each half ending at $B$, add the regularized integral on $[a,B]$ and the counterterms $-2D_0/(3B^{3/2})-2D_1/\sqrt B$. The split is at $\tau=5.45$. This identity avoids subtracting divergent numerical integrals on a root cell. [Directed counterterms, including the equatorial metric controls](../notes/2026-12-07-e68bc6c3-R508-material-transport-root-counterterms-receipt.json)

## Directed radial and angular calculation

The computation reads the already verified degree-96 scalar and 7232 times. The hashes of the exact acceleration jets and their endpoint metadata are checked before use. On every original clock interval the acceleration is its endpoint-jet quintic. Its two integrations and the exact two balancing bubbles give the mathematical trial. On the root neighborhoods there is one scalar element at each end. On $0\le t\le .00002$ the interval of normalized $j$th derivatives of $h$ is supplied by $-\epsilon^{j+1}k^{(j+1)}/(j+1)!$ over the full root neighborhood. This follows by integrating $k_\tau$ along the segment from the exact root. No division by $t$ occurs there. The true metric germ, all scalar jets needed in $D''$, and 8192 *closed* angular cells give
$$
 -3.463903<D''_S<-3.233560,\qquad
 -29.255345<D''_N<-28.420656
$$
at $c=0$. The actual outer starts are contained in these neighborhoods and each exceeds $1.9999\,10^{-5}$ from its root.

On the exterior the true R487 metric produces 3745 signed time-polynomial cells. Integrating the angular speed $u$ from the independently enclosed southern radius yields a northern radius in $[1.5927925183504386,1.5927925183504597]$, which contains its independent root enclosure. The metric Taylor degrees, derivative remainder of $k_\tau$, and the flat-switch allowance $10^{-7}$ are kept separate. The latter is the physical second-derivative estimate on the negative strip in R500. At no step is a bound on the omitted value substituted for an omitted high derivative. [Turning means](../notes/2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json) · [Physical negative-band bounds](R500-an-all-angle-cauchy-estimate-between-the-two-actual-turning-circles.md)

For each closed exterior time interval, a cubic Taylor polynomial plus an independent uniform remainder is propagated through the actual angular integrand. Multiplication collects all omitted powers. Reciprocal and square-root remainders are obtained by multiplying back or squaring and dividing by the previously enclosed nonzero denominator. The normalized local clock is formed from differences of physical endpoints, including at the nearly coincident metric and scalar knots. Odd Taylor powers integrate exactly to zero.

The circle quadrature uses the warped variable $y$ at 2048 equally spaced nodes. The factor $(A+B\cos y)^{-1}$ converts its normalized average to the physical angular average. Here $A=(1+d^2)/(1-d^2)$, $B=2d/(1-d^2)$ and $d$ is the frozen warp. On $|\Im y|\le .035$, the terminal R496 bounds give $\Re W>.568$ and $-\Re C>.243$. Every scalar element is checked for upper bounds on $v,p,a,v_{\theta\theta},p_\theta$ on that strip by its actual finite trigonometric coefficients. The standard periodic trapezoid tail is at most $2/(e^{.035\cdot2048}-1)<2\,10^{-31}$ times the resulting element-specific supremum, including the Jacobian. For the outer quadrature only, replacing $g$ by $-u+2pK/C$ and $WV$ by $2K/\sqrt W$ has the bounded additional cost of the true $F$ in both places. R497 supplies the all-time, all-angle residual. No such replacement is made in $D''$.

The four disjoint exterior sums were first evaluated with a coarse root subdivision. Two had already met the needed precision and were retained. The other two were recomputed with relative time step at most $.009t$ near a turn. The new calculation has 2282 accepted southern and 3032 accepted northern cells. It yields
$$
 1.1917739044<I_S(0)<1.1939211820,\quad
 5.3950008524<I_N(0)<5.4112938119,\quad
 .6988785077340<b(0)<.7008350776317 .
$$
The first broad interval alone did not separate the arithmetic phase. [Full refined receipt](../notes/2026-12-07-e68bc6c3-R508-refined-physical-material-integral-receipt.json) · [Continuous source](../notes/r508_physical_material_integral/integrate.py)

## Transfer to the actual locked scalar

Write $W_c=W+2c$, $F_c=F-2Kc$ with the unshifted quantities on the right. Then $\partial_c Q_c=-Q_c/W_c$, $\partial_c g_c=-2(g_c+u)/W_c$ and $\partial_c(W_cV_c)=-8K/W_c^{3/2}-9F_c/W_c^{5/2}$. The last term in $D$ differentiates using $\partial_c(\ell_c^2/Q_c)=-3\ell_c^2/(Q_c W_c)$. These identities give the full derivative on each exterior cell and, by two real time derivatives, on the regularized endpoint cell. The integrable kernel above bounds the latter. At a turning circle $F_c=F$. The derivative of the root expression $q_\tau+4\langle Qg\rangle=-uw\langle S/\sqrt W\rangle-4u q-9w\langle pF/W^{3/2}\rangle$ therefore costs only the explicitly differentiated factors of $W$. The same formula is used at each sign of the inward clock.

For the exterior change one may bound the average of $Q_c$ by $(1-2|c|/.6315)^{-1/2}(1.008+7t)$, since R500 and the angular density identity give $|q_\tau|<7$ at $c=0$. The bound on $\ell_c^2/(Q_cW_c)$ follows from $(pM+aC)^2\le(p^2+a^2)(M^2+C^2)$ at the same point. Combining these with the signed $k,k_\tau$ boxes on 4253 time intervals gives absolute changes below $.004024312$ and $.012061308$ in the two unnormalized half-integrals. Thus throughout $|c|\le2.39490\,10^{-8}$
$$
 |b(c)-b(0)|<.001706737231 .
$$
This is a bound on the actual parameter-dependent finite part before substituting the locked value. The positive-cap control leaves the entire domain and its metric unchanged. [Full locked-interval receipt](../notes/2026-12-07-e68bc6c3-R508-locked-physical-material-integral-receipt.json) · [Derivative enclosure](../notes/r508_physical_material_integral/sensitivity.py)

Finally the signed half-turn row of the discriminant-108 computation gives $|j(j\alpha-m-1/2)+b|>.09744$ for every integer $m$, $j\ge1$, and $.69885\le b\le .70050$. Every value in the interval proved here is within $.002041815$ of that closed interval. The triangle inequality gives the strict lower bound $.095398$. The chord bound follows from $2\sin(\pi x)\ge4x$ on $0\le x\le1/2$. These are the orientation and normalization of the displayed model; a full high-frequency inverse would additionally have to bound its operator remainder in the same one-loss norms. [Complete arithmetic table](../notes/2026-12-06-e68bc6c3-amplitude-discriminant108-both-halfturn-signs.md)

## The complete density at the two physical root circles

On the same parameter interval, with derivatives taken in physical $\theta$, the full two circles obey

| Quantity | South | North |
|---|---:|---:|
| $Q$ | $(.70530943,2.21892697)$ | $(.74163025,1.11468657)$ |
| $|\partial_\theta\log Q|$ | $<3.635429$ | $<.651300$ |
| $Q_{\theta\theta}/Q$ | $(-85.36567,23.68635)$ | $(-1.67044,1.73697)$ |
| $\Phi_\theta=Q/\langle Q\rangle$ | $(.70040361,2.20349325)$ | $(.80653413,1.21223860)$ |
| $|\Phi_{\theta\theta}|$ | $<6.747271$ | $<.650735$ |
| $\Phi_{\theta\theta\theta}$ | $(-188.10268,37.45678)$ | $(-2.02497,1.45241)$ |

The exact endpoints and genuine physical coefficients are those of the two preceding certificates. Each physical differentiation of a trigonometric series in $y$ is the coefficient operation $3(A+B\cos y)\partial_y$. Applying it up to four times to $v$ and twice to $p$ supplies $C$, $W$ and both of their physical derivatives. At every one of the 32768 angular nodes the interval is enlarged by the cell's half-width times the absolute sum bound for the next $y$ derivative. This covers the entire real period. The mean at $c=0$ uses the narrow R498 enclosure. For the reported interval its relative change is below $4\,10^{-8}$, by $Q_c/Q=(1+2c/W)^{-1/2}$ and $W>.6315$. These derivatives belong to the material Sturm coordinate. Optical conjugacy and its change of angle require the actual foot and its labels. [Two-circle derivative calculator](../notes/r508_physical_material_integral/root_density_derivatives.py) · [All angular enclosures](../notes/2026-12-07-e68bc6c3-R515-physical-turning-density-derivatives-receipt.json)

## The physically locked point and its sharp chord

R516 gives $|c_*|<8.959390\,10^{-11}$ at the same physical point. The preceding parameter price integrates a uniform bound for $|\partial_cb|$. Multiplying that price by the ratio to its original radius $2.39490\,10^{-8}$ gives a shift below $.000006384954$. Thus
$$
 .69887212277<b(c_*)<.70084146260 .
$$
R517 freezes the auxiliary output column at the physical point. The augmented residual keeps its two physical projections while its scalar Jacobi row is precisely the self-adjoint anchor used above.

Put $d=.09746558$, $h=j(j\alpha-t/2)$ for odd $t$, and
$N=1693t^2+4456jt+2932j^2=-24\sqrt3\,h+6772h^2/j^2$. If $j\ge200$ and $|h+b|\le d$, then $25<N<37$. The conditions $N\equiv1\bmod4$ and $N\bmod9=(t+5j)^2\bmod9$ exclude every such integer. For $1\le j<200$ exact rational enclosures give $|h+b|>.10708$ for all odd $t$. The closest candidate has $j=7,t=-9$. It suffices to check $|t|\le2j+3$, since $|\alpha|<1$. Hence the signed model chord exceeds $2\sin(\pi d/j)$. The function $j\sin(\pi d/j)$ increases with $j$. Its values at $1$ and $200$ give
$$
 \left|1+\exp\{2\pi i(j\alpha+b(c_*)/j)\}\right|
 >
 \begin{cases}
 .6028697/j,&j\ge1,\\
 .6123940/j,&j\ge200 .
 \end{cases}
$$
The arithmetic postprocessor uses integer square-root bracketing and the seventh-degree alternating sine lower polynomial. These are bounds for the complete signed diagonal model. [Exact postprocessor](../notes/2026-12-07-e68bc6c3-R515-locked-sharp-diagonal-chord.mjs) · [Two-turn reference and ordered repeated interactions](../notes/2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md) · [Changing the angular impedance](../notes/2026-12-07-e68bc6c3-R515-angular-conformal-impedance-change.md)
