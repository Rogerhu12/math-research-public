# A uniform four-site angular Jacobian gap on actual extra-winding hemispheres

On each of the two genuine R192 references $d=6,8$, $\alpha=1+5/(2d)$, choose the R176 upper cap with incoming datum $\varepsilon a_0\cos(d\theta)$, $a_0=\sqrt{-q(0)}$, in the $(r+a_0 y)^\perp$ convention and with the normalized kernel value $y_d(0)=1$. Among the five disjoint optical quarter-period intervals, two suffice for the following finite statement. After one explicit longitude change close to the identity, for every base optical sector coordinate, the largest of the logarithms of the four artificial-return inverse angular Jacobians exceeds the second largest by at least $.05\varepsilon$ at $d=6$ and $.02\varepsilon$ at $d=8$, for every sufficiently small positive $\varepsilon$. The angular Jacobians are evaluated on the four nominal waist sites at the same selected radial position (or at positions shifted by uniformly $O(\varepsilon)$ within the selected interior cells). The lower bound results from a strict certified first variation; its small-amplitude radius is qualitative.

An artificial return here means going from the waist to an interior latitude $x$ on one genuine ray and coming directly back from that latitude on the other ray. It is the graph occurring when a radial variation converts one characteristic branch into the other. It is not a reflection of an unforced wave at that latitude. The result verifies a nondegeneracy of actual ray maps, not a lower bound for a full nonlinear multiple-graph control operator or a static closed shape.

## Linearization on the actual cap

Use the R176 variables $H=h a^2$, $\ell=h'/h$, physical normalized fields $b=y/H,z=r/H$, and $A=(a^2)'/a^2$. For the R192 references the finite Sobolev incoming-cap proof applies verbatim: $q(0)<0$, $q'>0$ for $x>0$, the simple turn and the positive far end are present, and R192 gives the same asymptotic $H,\ell,C$ and $A,D\to-2$ as required in the weighted polar argument. The half-cylinder radius can be made small at any fixed finite angular Sobolev order. No high-frequency Neumann-to-Neumann return inverse is used.

The first variation of this actual cap at zero has complex Fourier representatives
$$ b_1=\frac{Y}{H}e^{id\theta},\qquad
 z_1=\frac{Y'-\ell Y}{idH}e^{id\theta},\qquad
 Y(x)=\operatorname{sech}^d x\,[1-(2d+3)\tanh^2x] . $$
Take real parts for the prescribed cosine. The Legendre degree is $n=d+2$, giving the stated normalized Gegenbauer polynomial of degree two, or verify its ODE and decaying pole condition by differentiation. Since $Y'(0)=\ell(0)=0$, its incoming trace is the specified one. In particular these formulas describe the Taylor coefficient of a finite cap, not merely an unrelated trial vector. For a direct remainder estimate, the nonlinear R176 a priori bound gives $O(\varepsilon)$ in its order-$s$ norm for any fixed sufficiently large $s$. Subtract $\varepsilon$ times the displayed linear solution. The new sources in the two first-order equations are precisely $C H n$ and $\partial_\theta(H n)$, quadratic in the small state, and the incoming is zero. At a fixed lower order, e.g. commuting three or four angular derivatives with the baseline scalar multiplier (1) of R176, these sources and the one radial derivative of their angular primitive cost $O(\varepsilon^2)$ by (2) there. The independent mean has its same backward quadratic formula. The first-order equations then give the radial trace bounds on the compact belt. Taking $s\ge9$, the fields therefore have $O(\varepsilon^2)$ remainder in $C^0_x C_\theta^2$ there. This is sufficient for differentiating the angular ray Jacobians and obtaining the uniform remainders below.

Write $c=\sqrt{-q}$ on the belt, $S(x)=\int_0^x c(u)\,du$, $t=dS(x)$ and $x_*=\operatorname{arcosh}\alpha$. The two true projected ray velocities are $-z/(1+b)\pm c/(1+b)$. Let $G_x=(A^x_-)^{-1}A^x_+$ be the artificial return from the waist to latitude $x$ and back, using the waist-to-$x$ maps of those velocities. Its real lift has expansion
$$ G_x(\theta)=\theta+2S(x)+\varepsilon\operatorname{Re}\big(B(x)e^{id\theta}\big)+O_{C^1_\theta}(\varepsilon^2), $$
uniformly on the compact belt; the ray ODE and its angular variation equation give the expansion without differentiating the square root in $x$. On the outward leg the integrated first variation is
$$ -\frac1{idH}\left[\partial_x(Y e^{id S})-\ell Y e^{id S}\right]. $$
The integrand on the opposite leg is the same expression with $S(u)$ replaced by $2S(x)-S(u)$ and the opposite traversal sign. Integrating by parts at the waist, with the two terms at latitude $x$ canceling, yields
$$ id B(x)=1-E-\mathcal A(x)+E\overline{\mathcal A(x)},\qquad
 E=e^{2it},\qquad \mathcal A(x)=\int_0^x (A Y/H)(u)e^{idS(u)}du . \tag{1}$$
Here $H(0)=Y(0)=1$ and $(1/H)'+\ell/H=-A/H$.

At the true turn $E_*=i$. Change the waist longitude by
$\chi(\theta)=\theta+\varepsilon\operatorname{Re}(\lambda e^{id\theta})$, where $\lambda=-B(x_*)/(i-1)$. It is a smooth increasing circle diffeomorphism for small $\varepsilon$. This straightens the *first variation* of the true complete upper return; no exact conjugacy is asserted. For $\widetilde G_x=\chi G_x\chi^{-1}$, let $J_j(x)=1/\widetilde G_x'(\theta_j)$ at $\theta_j=jT/4$, $j=0,1,2,3$, $T=2\pi/d$. Since the perturbation of $B$ under this chart is $\lambda(E-1)$, (1) gives
$$ \log J_j(x)=\varepsilon\operatorname{Re}\big(i^j D(x)\big)+O(\varepsilon^2), $$
$$ D=\mathcal A-E\overline{\mathcal A}-(1-E)(A_*-B_* )
       =2i e^{it}\rho,\qquad
 \rho=B(x)_{\rm im}\cos t-A(x)_{\rm re}\sin t+(A_*-B_*)\sin t . \tag{2}$$
Here $A(x)_{\rm re}=\operatorname{Re}\mathcal A(x)$, $B(x)_{\rm im}=\operatorname{Im}\mathcal A(x)$, and $A_*,B_*$ denote the corresponding values of those two real primitives at the turn (not the ray coefficient $B$ of (1)). The identity $(\mathcal A_*-i\overline{\mathcal A_*})/(1-i)=A_*-B_*$ proves the real formula. The gap between the largest and next largest of the four first-order coefficients is
$$ 2|\rho|\,\big||\sin t|-|\cos t|\big|. \tag{3} $$

## A certified interval covering of the entire sector

Parameterize a quarter sector by $\beta\in[0,\pi/4]$, half the base optical advance multiplied by $d$. The five cells correspond to $t=\beta+c\pi/4$, $c=0,\ldots,4$. For $\beta\le\pi/8$ use $c=2$, for $\beta\ge\pi/8$ use $c=1$. Then $t\in[3\pi/8,5\pi/8]$ throughout. Both selected radial pieces stay a positive distance from the waist and the turn, so their inverse optical coordinates have uniform ordinary smooth bounds. In particular the formula for the first-order coefficients changes by $O(\varepsilon)$ if each radial preimage moves $O(\varepsilon)$; hence the logarithms change only $O(\varepsilon^2)$, since their zero-state values are identically zero. The same applies to $O(\varepsilon)$ perturbations of the nominal sites.

The standalone integer certificate is [arithmetic_multiwind_jacobian_gap.js](../scripts/arithmetic_multiwind_jacobian_gap.js), source SHA-256 04f6bb1a428dc19612538f1f1d6ca5027bf7693386d088642ce372df4c9e31ec. Its one successful JSON line including final LF has SHA-256 450d5325bc38b571eec1db68141ddbdb236f97983ff03a2cff66d480c7405228. It checks
$$
\begin{array}{c|c|c}
 d & \max(|\operatorname{Re}\mathcal A|,|\operatorname{Im}\mathcal A|),\quad 1.17\le t\le1.97
 & A_*-B_*\\\hline
 6 & <.029 & <-.160\\
 8 & <.013 & <-.070 .
\end{array}$$
For reproducibility, $s_g=hy'_g-h'y_g$ has derivative $hy_g q$, $a^2=(1+s_g^2)^{-1}$, so $A/H=-2s_g q y_g$. The interval code uses this nonsingular exact integrand. It advances the geometry to $x=1$ in 2048 equal cells by order-seven outward interval Taylor arithmetic, validating a componentwise Picard box on every cell as in R192. The turn lies before one (checked by $q(1)>0$); it is unnecessary to round or guess its location. For the phase integrate $d\sqrt{\max(0,-q)}$ by outward interval rectangles. Replace $q$ by $\min(q,0)$ in the primitive integrand, so it vanishes identically after the true turn. The polynomial $Y=(1-\tanh^2x)^{d/2}[1-(2d+3)\tanh^2x]$ uses integer powers. Trigonometric rectangles use a dyadic midpoint Taylor series through degree $32$ or $33$, enlarge by $2^{-58}$ for the alternating first omitted term on $|t|\le4$, and enlarge by the full angular interval radius using the Lipschitz constant one. Every dyadic division and product is rounded out at $2^{80}$, the nonnegative square root by exact integer floor and ceiling. Endpoint and full-cell accumulation are separate, so the central row bounds hold at every longitude in the specified sector.

Throughout the selected cells $\sin t>.92$, $|\cos t|<.39$, and $\sin t-|\cos t|>.53$ by the exact half-angle bounds at $\pi/8$. Formula (2) gives $-\rho>.16(.92)-.029(1+.39)>.106$ for $d=6$, and $-\rho>.07(.92)-.013(1+.39)>.046$ for $d=8$. The complete first-order gaps (3) consequently exceed $.11$ and $.048$ respectively. Uniform second-order remainders give the claimed positive finite gaps for all sufficiently small positive $\varepsilon$; the switch between the two support choices can be thickened slightly using the strict margins.

In particular high powers $J_j^{p+1}$ favor one of the four visits exponentially in $p\varepsilon$ on each selected sector. To convert this fact into a control inverse one must still identify all coefficients and charts of the actual projected two-bank equation, all source and test singularities and their relative leading strengths, bound lower-order and low-frequency terms in the chosen spaces, construct a finite closed shape with a common static window, and pay its geometric size. Neither this estimate nor R190 identifies a preassigned off-shell operator with that complete nonlinear system.
