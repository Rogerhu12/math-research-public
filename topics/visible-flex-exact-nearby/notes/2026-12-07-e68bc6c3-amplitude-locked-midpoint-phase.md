# A midpoint density and its two turning-circle terms in the locked physical labels

Use the same field, metric, rotation number and constant $c_*$ as [R516](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md). The calculation takes two finite sections of its real material clock, with uniform error on a strip, and an explicitly prescribed trigonometric polynomial for the middle density. It charges the maps, both end faces and their derivatives separately from the unknown error of that middle density.

Set $x=3\theta$, $\omega=2\pi\alpha$ and $s_0=-\pi\alpha$. The slow branch goes from southern label $u$ to northern label $u-s_0$. Both angular variables have period $2\pi$. Take the middle to be exactly the arithmetic mean of the two physical turning times, or $s=1/2$ in the symmetric cubic parameter. Let $f_m$ be the physical northern foot of its slow ray. The southern label of the point is
$$\Xi(x)=H_N(f_m(x))+s_0,\qquad J=\partial_x\Xi.$$
The conservative density $D$ is expressed in material coordinates at this middle circle. With the two integrated finite parts in $D$ and the signed endpoint factors $C_e$ as in [the optical primitive](2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md), the slow phase is
$$q(u)=D(x)/J(x)+[C_N(u-s_0)-C_S(u)]/2,\qquad u=\Xi(x).$$
The density coefficient is unchanged by multiplying both angles by three. The phases $C_e$ retain the original physical derivative in $\theta$.

The source [physical midpoint lookup](2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.py) specifies the comparison density $D_0$ by 65 signed integers divided by $10^9$, with the usual conjugate pairing of real Fourier coefficients. For the comparison $q_3$ its mean is the actual $3\pi b$, priced with R515's whole allowed interval for $b$. Put $t_j=\pi j\alpha$, and take $d_1,d_2,d_3$ from the [three-mode operator gauge](2026-12-07-e68bc6c3-amplitude-locked-subprincipal-gauge.md). Its three positive Fourier coefficients are precisely
$$z_j=e^{it_j}\{3 d_j\sin t_j+i\Im(e^{-it_j} z^0_j)\},$$
where the three $z^0_j$ are the specified binary64 numbers in the source. This leaves $[q_3(u)+q_3(-u-\omega)]/3=2\pi b+g_3(u)-g_3(u+\omega)$ identically.

## End circles and the unknown analytic correction

Write $H_e=A_e\circ T_e$ for the true label at an end. At the north $T_N=H_0$ and at the south $T_S=\operatorname{odd}(H_0\circ f_S)$. A lift of $f_S$ contributes its complete value before the odd projection. Using derivatives in normalized $x$, define
$$C^0=3[-(\log W)_x/2-5(\log(T'_e/Q))_x/36]/T'_e.$$
A prime on $C^0$ now differentiates with respect to $T_e$. The transformations into the true coordinate $H_e$ are exact:
$$C_e=C^0/A_e'-5A_e''/(12(A_e')^2),$$
$$C_{e,H_e}= (C^0)'/(A_e')^2-C^0 A_e''/(A_e')^3
-\tfrac5{12}[A_e'''/(A_e')^3-2(A_e'')^2/(A_e')^4].$$
R516 bounds $|A_e'-1|<.000027132$, $|A_e''|<.054035$, $|A_e'''|<79.790$. Its oddness gives two fixed points per period, so $|A_e-\mathrm{id}|<.000042622$. The two roots and their full field jets use the finite scalar source, including the actual north bubble, with the true range of $c_*$. The checker applies the physical angular derivative as a tridiagonal coefficient operator in the material Möbius angle before evaluating the whole angular boxes. Only $W$ changes by $2c_*$ in this part.

## Transfer and remaining body obligation

Put $e_i=\|\partial_x^i(D-D_0)\|_\infty$, $i=0,1$. If $J\ge m$, $|J_x|\le B$, the body errors in $q,q'$ are at most $e_0/m$ and $e_1/m^2+B e_0/m^3$. These inequalities use $\partial_u(D/J)=(D'-D J'/J)/J^2$. The source also computes the paired phase directly. At $p=-u-\omega$ one has $p-s_0=-(u-s_0)$ and $C_N$ is odd. Hence the exact northern face cancels from $a=(q(u)+q(p))/3$. The southern face in that formula is $-[C_S(u)+C_S(p)]/6$. Its derivative is $-[C_S'(u)-C_S'(p)]/6$. Consequently, if the two paired reference entries are $a_0,a_1$, the complete estimates are
$$\|a-a_3\|_\infty\le a_0+2e_0/(3m),\qquad
\|a'-a_3'\|_\infty\le a_1+\tfrac23(e_1/m^2+B e_0/m^3).$$
This paired calculation uses each evaluation of the finite material labels only once. All material inputs at each end and at the middle are covered by closed arcs. For an interval of prescribed optical angles, every material arc whose image could meet it is included. Periodic lifts and monotone bounds for the image endpoints give the interval lookup without rounding an inverse. The script retains a pointwise bound for the individual slow phase as well.

The input clock receipt must have two sections for the same field and include the angular errors of the finite clocks through order three. The lookup checks both file hashes and the physical state and clock identities. Its angle table uses dyadic enclosures on 16384 roots of unity and a second-order remainder for the displacement to the nearest table point. The material-to-physical warp is summed with a full geometric Fourier tail. The optional diagnostic flag accepts a separately marked pair of finite comparison maps, and cannot accept that pair as a certificate. A bound for the error of the actual accumulated conservative density is still necessary to turn the last two inequalities into a true whole-operator estimate.

## Complete physical clock prices

The [two-section receipt](2026-12-07-e68bc6c3-amplitude-midpoint-clock-receipt.json) uses all $4239$ directed material time panels and the entire locked range $|c_*|<8.959390\,10^{-11}$. The uniform finite-clock errors are below $7.343271\,10^{-10}$ at the exact central section and $2.409056\,10^{-9}$ at the south. The [complete comparison](2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase-receipt.json) hashes both finite polynomials and covers $65536$ closed cells per circle. It gives
$$.5672941791<J<2.6553188629,\qquad |J_x|<3.1117473860.$$
The full face bounds are $|C_S|<.796623$, $|C_N|<.302652$, $|C_S'|<34.39833$ and $|C_N'|<33.55182$. The reference errors for the individual and paired phases are $<.060653411$ and $<.030518996$. Thus for the actual complete signed return
$$
 \|q-q_3\|_\infty<.060653411+1.762753853\,e_0,\qquad
 \|a-a_3\|_\infty<.030518996+1.175169236\,e_0 .
$$
When a derivative price is needed, its reference terms are $<33.976851$ and $<11.554275$. Add $3.107301147\,e_1+17.044307125\,e_0$ to the first and two thirds of that quantity to the second. In the [actual two-halfweight Wronskian row](2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.md) no derivative price is needed: the single strict sufficient body condition is $e_0\le .0590$. The two clock and angle receipts establish all terms in this implication except $e_0$. They do not establish the true remaining wave and cap matching errors.
