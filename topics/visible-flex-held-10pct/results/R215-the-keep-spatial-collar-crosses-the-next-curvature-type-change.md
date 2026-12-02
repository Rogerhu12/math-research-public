# R215. The keep spatial collar crosses the next curvature type change

The exact periodic spatial annulus of R208/R210 for the fixed keep metric c9ab1417 extends, embedded and with its original normalized rim two-jet, to the closed interval
$$
 r_*\le r\le R,\qquad
 r_*=\frac{357214288471844569425703767}{1343251173036614797987151872}
       =.26593260861578827\ldots .
$$
Its width exceeds .02906739138. It crosses the actual macro endpoints .285 and .280, a negative-curvature subinterval, and the subsequent simple radius $r_c=.2659326605557509\ldots$ where curvature changes from negative to positive as $r$ decreases. The guaranteed positive-side width $r_c-r_*$ exceeds $5.1939962\,10^{-8}$. The whole collar is analytic in its raw angular coordinate. In radius it uses each original polynomial branch with its actual matched differentiability at support endpoints. The earlier Fourier–Galerkin convergence theorem applies on R210's interval. The further continuation here uses the original continuous equations and complex characteristics.

## Physical profile and certified coefficient bounds

Use $x=\log(r/R),\ t=-x,\ E=1+w^2,\ q=rww_r/E,\ c=d\psi/d\theta=\mu/|\Gamma'|$, with the complete keep arclength-normalized curve and frame of R208. All quantities below are for the fixed signed R205 field, its c434b384/3fc5c41a raw surface arrays and the degree-176 spatial trace certified in R208/R210. For the radial intervals of this result, the base is $w_0=(15W/8)(u-2u^3/3+u^5/5)$, $u=r/R$. Each actual window $(l,h)$ has $b=64z^3(1-z)^3,\ z=(r-l)/(h-l)$ in its support, zero outside. An absolute coefficient adds $ab$, a relative coefficient adds $-aw_0 b$. All derivatives use the unmodified $w_0$ for every relative window. In particular $w$ is $C^2$ across each endpoint. Its polynomial pieces are real analytic into the endpoint from either side.

The source evaluates $w,w_r,w_{rr}$ by outward integer intervals, including every signed coefficient of all thirteen windows. It computes
$$
 q_x=q+\frac{(rw_r)^2+r^2w w_{rr}}{E}-2q^2,\qquad
 \frac{s_x}{s}=\frac12\left(1+\frac{rw_r}w+\frac{rw_{rr}}{w_r}-2q\right),\quad s=\sqrt{-q}
$$
where the last quotient is needed away from zeros of $q$. The mesh from $R$ to .266 splits at every internal support endpoint and at .282 and has 2,900 cells of width at most $10^{-5}$. The time width of $[l,h]$ is bounded by $(h-l)/l$. All numerical constants below are relaxations of directed rational enclosures.

## Analytic entrance at $r_A=.282$

Use the exact R210 shape variables $f=\log(-16n),\ v=m/n,\ n=II_{\theta\theta}/r,\ m=II_{r\theta}$, and put $k=256q e^{-2f},\ \ell=(v^2+k)/E$. In $x$ their original equations are
$$
 f_x=c(v f_\psi+v_\psi)+\ell,\qquad
 v_x=c(v v_\psi-k f_\psi)+(q-1)v-v\ell.                         \tag{1}
$$
The angular Wiener norm and $D_s$ are those of R210. Denote the five signed R210 norms of $f_0,v_0,\partial_\psi f_0,\partial_\psi v_0,c$ by $F_0,V_0,F_1,V_1,C$. The bound for $C$ holds on its larger .075 strip by its binomial-series proof. In the raw variable $\langle c\rangle=\langle|\Gamma'|\rangle\langle1/|\Gamma'|\rangle\ge1$. On strips of width at most .035 it follows that $\|c_\psi\|\le C_1=(C-1)/(.075-.035)<.0001$.

Propagate (1) with the Fourier projections of R210 from $R$ to $r_A$ through the genuine .285 switch. Set $\alpha=1/4$ and bound the weighted norm of the increment from the projected initial functions by $G$, and the full weighted first derivative by $D$. On a real-time cell let $F=F_0+G/\alpha,\ V=V_0+G,\ Q=\sup|q|,\ K=256Q e^{2F},\ L=V^2+K,\ d=C(V+\max(\alpha,K/\alpha))$. The strip shrinks initially from .035 at a speed exceeding the cell upper bound for $d$ by .001. Derivative terms involving unknown highest derivatives are absorbed by this strip decrease. In the same norm as R210 the upper comparison equations are
$$
 \begin{split}
 G'&\le C[(\alpha V+K)F_1+(\alpha+V)V_1]+\alpha L+(1+Q)V+VL,\\
 D'&\le [C_1(V+\max(\alpha,K/\alpha))+(\alpha+V)(2V+2K/\alpha)+1+Q+L]D
       +C(1+2K/\alpha^2)D^2 .
 \end{split}
$$
Initially $G=0,\ D=\alpha F_1+V_1$. The first estimate follows by differentiating the exponential weights of the increment. For the second, commute $\partial_\psi$ with the finite Fourier projections and differentiate (1). The product terms $\alpha |v_\psi||f_\psi|+|v_\psi|^2$ are bounded by $D^2$, and $2K|f_\psi|^2$ by $2KD^2/\alpha^2$. The remaining lower-order terms give the displayed linear coefficient. All norm estimates are independent of the projection cutoff.

Each nonnegative right side $\Phi$ is componentwise increasing. Given a certified initial upper vector $y$, the verifier chooses a rational box $Y>y$ satisfying $y+\Delta t\,\Phi(Y)\le Y$; its endpoint bound is $y+\Delta t\,\Phi(Y)$, rounded upward. Such a box bounds the ODE supersolution by scalar/vector comparison, also by Picard iteration for its cooperative comparison ODE. The whole box is used to pay the derivative loss over the cell. The resulting strip is positive on every cell. The Galerkin solutions therefore extend to $r_A$. Their limit and uniqueness follow by the R210 shrinking-strip difference proof with any fixed sufficiently small strip gaps: the finite interval has a positive minimum remaining strip, the added .001 speed absorbs the highest difference derivatives on each cell, and the displayed bounds give finite coefficient Lipschitz constants on the smaller strips. Continuous piecewise radial coefficients suffice for the ODE/difference argument. The limiting solution is the continuation of the same R208/R210 shape field.

At $r_A$ the bounds are $G<.026803,\ D<.947789$, strip $s_A>.0133543$. There $q<0$. On that strip $h=s/n$ satisfies $|h|\le16s e^F$, and $|h_\psi|\le|h||f_\psi|$. Thus the true diagonal variables $u_\pm=v\pm h$ obey
$$
 \max|u_\pm|<.61910,\qquad
 \max|\partial_\psi u_\pm|<1.47421,
$$
using $\max(1,\sup|h|/\alpha)D$ for the second bound.

## Angular analyticity through the hyperbolic interval

For $q<0$, $\ell=(v^2-h^2)/E=u_+u_-/E$. From (1) and $h_\psi=-h f_\psi$ one obtains
$$
 (u_\pm)_x=c u_\mp (u_\pm)_\psi+(q-1)v\ \pm\ (s_x/s)h-u_\pm\ell.             \tag{2}
$$
In increasing $t$, the characteristic velocity on the left is $c u_\mp$. It is real on the real circle. Put $a=1-q,\ b=s_t/s=-s_x/s$. The linear source components in increasing $t$ are $(a+b)u_\pm/2+(a-b)u_\mp/2$. Their upper absolute **row logarithmic norm** is $A=(a+b)/2+|a-b|/2=\max(a,b)$. Indeed at a component attaining the complex maximum modulus, the real diagonal coefficient contributes with its sign, and only the other component needs its absolute value. The differentiated source has the same linear part. This estimate remains finite as $b\to-\infty$.

Let $U,Z$ bound both complex fields $u_\pm$ and both raw derivatives on a periodic strip. The comparison equations along complex characteristics are
$$
 U'\le(A+U^2)U,\qquad Z'\le(C_1U+CZ+A+3U^2)Z .                          \tag{3}
$$
The cubic term is $u_\pm^2u_\mp/E$ in modulus, and differentiating the characteristic speed costs $(C_1U+CZ)Z$. Radial coefficients are real here and $E\ge1$. Choose the strip
$$
 s(t)=s_A\exp\left(-\int_{t_A}^t(C_1U+CZ+.001)\,dv\right).
$$
This controls the moving domain because
$|\Im(cu_\mp)(z)|\le |\Im z|(C_1U+CZ)$, by integrating the angular derivative from the real axis. A backward characteristic from a face of the strip points strictly inside the earlier expanding strip. Therefore the maximum-modulus comparisons (3) hold on that moving domain, including a possible face maximum. One may equivalently apply the inequalities at a first contact of either component with strict supersolutions, take the left derivative along its backward characteristic, and remove the strict excess by a limit.

Here is a direct existence justification on the moving complex domains. On any compact time interval before the simple zero, all real time coefficients of (2) are bounded, including at the polynomial switch. Use strict comparison solutions just above the initial $U,Z$ and above the right sides in (3); the interval enclosure remains valid upon taking these strict excesses to zero. In Picard step $j+1$ freeze the velocities $c u_\mp^{j}$ and the cubics at iteration $j$, but keep the full real two-by-two linear source matrix acting on the **new** unknown. For fixed velocities these two linear transport equations have the characteristic integral equations on the moving strip. Their off-diagonal linear coupling is solved by Volterra iteration on short time steps. Each backward flow stays inside the earlier strip, as above. The flows and their integrals are holomorphic in the angular argument. The constant initial extension satisfies an increasing comparison envelope. If the previous iterate obeys the envelopes, first contact for the new state gives at most $A U+U^3$; for its derivative the full linear source still acts on the new derivatives, while the extra forcing is at most $(C_1U+CZ)Z+3U^2Z$. Thus the uniform state and derivative bounds propagate throughout the iteration. In particular no derivative of a frozen coefficient of order two is required.

Subtract two consecutive iterates using the newer of their two transport velocities. Their difference solves the same two-component linear transport problem with zero initial data and forcing bounded by a constant times the previous state sup difference: the velocity difference multiplies the already uniformly bounded angular derivative, and the cubic is Lipschitz on the bounded ball. The real linear-source maximum estimate gives, on a sufficiently short real interval, a contraction on the moving sup norms. Its limit is holomorphic in each open angular strip, with convergence of derivatives on each compact smaller strip by Cauchy's inequality, and solves (2). Chaining these intervals gives real periodic solutions on every compact time interval before the zero; uniqueness follows by the same difference estimate. Each finite endpoint inside that range is available for restarting. Constants for the plain linear Volterra solve may depend on the compact interval's distance from the zero. The certified state, derivative and strip estimates below instead use the logarithmic norm and are uniform up to the zero. Reflection and angular periodicity hold throughout. This proves the characteristic continuation without assuming hyperbolic truncations have converged.

Simultaneously solve
$$
 n_x=cv n_\psi+(c v_\psi+\ell)n .
$$
The mean speed $cv$ obeys the same imaginary-part estimate as both characteristic speeds. Along its characteristic, $|n|$ is bounded above and below by its initial upper/lower bounds multiplied respectively by $\exp(\pm\int(CZ+U^2)dt)$. Equation (2) also gives $h_x=cv h_\psi+(s_x/s-cv_\psi-\ell)h$. Hence $nh=s$ identically from the original entering data. This recovers $v=m/n$ and the single-valued $f=\log(-16n)$ directly along the same characteristics. Its modulus is bounded by the initial $\sup|f|$ plus $\int(CZ+U^2)dt$. Thus there is a genuine solution of the original undivided Gauss–Codazzi equations throughout the hyperbolic segment.

## The simple type change and the positive side

From .282 down to .266 every cell has $q<-1.49436\,10^{-5}$. On the additional interval $[.2659,.266]$ the exact interval arithmetic gives $q_x<-.0624947$, with $q(.2659)>0>q(.266)$. Thus there is exactly one zero $r_c$ there. Eighty exact bisection steps give the rational enclosure in the receipt. On the negative part immediately above $r_c$, $q_t>0$ and $b=q_t/(2q)<0$; use $A=1-q\le1+\sup|q|$ in (3). This last partial cell costs at most the time width from .266 to the certified lower bracket endpoint. In particular a divergent absolute logarithmic derivative is never integrated through the zero.

Through $r_c$, the backwards-characteristic bounds give $s>.01049752,\ |u_\pm|<1.64325,\ |(u_\pm)_\psi|<6.25991$. The total logarithmic strip contraction is below .240479; the total logarithmic $n$ growth is below .355014. Hence $|f|<.877050,\ |v|<1.64325$ there. To take the limit as $r\downarrow r_c$, use **(1)**: its right sides remain uniformly bounded on each smaller strip by Cauchy's inequalities, since $q$ is bounded and the positive strip and $f,v$ bounds persist. The radial integrals converge uniformly there, giving a periodic analytic limiting pair on the whole open limiting strip. Its limiting $|v_\psi|$ obeys the same bound. This argument establishes the limiting data through the coalescence of the two real characteristics.

At $r_c$ restart (1) directly in $\xi=\log(r/r_c)$, including $\xi<0$. Every actual active support polynomial is unchanged on the complex disc about the enclosed root used by the verifier. It encloses $r$ by a complex disc about the rational bracket midpoint with radius half the bracket width plus $r_{c,\mathrm{hi}}T/(1-T)$, $T=1/10000$. Products of discs $B(a,\delta),B(b,\epsilon)$ use centers $ab$ and radius $|a|\epsilon+|b|\delta+\delta\epsilon$. Direct evaluation of the exact polynomial profile and its derivative yields $|q|<.000012250,\ |1/E|<1.004197$ on that disc. Cauchy's inequality bounds $f_\psi$ by $.877050/(s-.004)$ on the initial .004 strip, and the limit already bounds $v_\psi$.

Take independently $|\Delta f|,|\Delta v|\le1/10,\ |\Delta f_\psi|,|\Delta v_\psi|\le(1/10)/.004$ about these initial functions. Both complex right sides of (1), multiplied by $T/(1/10)$, are bounded by .313224. R206's six-variable majorant thus gives the unique analytic germ at the turning circle for $|\xi|\le T/512,\ |\Im\psi|\le.004/16$. It coincides with the incoming solution on the negative-curvature side: use analytic angular uniqueness for (1) on a smaller strip by its finite Lipschitz and derivative-loss difference estimate, also valid backwards from the common circle. The positive branch therefore belongs to the original normalized-rim solution. The rational endpoint in the theorem is $r_{c,\mathrm{hi}}/(1+T/512)$, which exceeds the reached lower radius $r_c e^{-T/512}$ and is strictly below the lower root bracket endpoint.

The real solution on the full collar has $.023438<|n|<.166662$. The radial frame integrals from the actual R208 Cauchy frame and closed position give the exact periodic isometry. Across both polynomial switches the coefficient $q$ is $C^1$, so (1) and the frame equations join by their genuine original values; the spatial two-jet is continuous. The verifier integrates $|X_r|=\sqrt E,\ |T_x|=|m|,\ |\nu_x|\le|m|+|m^2+q|/(|n|\sqrt E)$. In the hyperbolic interval the last quotient is bounded by $|n|U^2$, from $m^2+q=n^2u_+u_-$. Together with the R208 initial estimates they yield over this entire material annulus
$$
 |X_h-R(\cos\psi,\sin\psi)|<.029385,\quad
 |T_h-(-\sin\psi,\cos\psi)|<.012354,\quad \nu_z>.780257 .
$$
Every angular slice is a simple star-shaped horizontal curve, and at fixed projected polar angle its radius increases strictly with $r$, since $r\sqrt E\,\nu_z>0$. This proves embedding. The two-jet at $R$ is untouched. The deeper positive-curvature cap and the global opposite-side closure still require continuation.

Run keep_characteristic_windows.py with --wiener keep-wiener-cauchy.json, --rim keep-wiener-rim.json, --spatial keep-codazzi-collar.json, --raw raw-rim.json, --geometry the signed 80c24803 geometry, and --out a fresh JSON path, alongside keep_turning_metric_ball.py and the R208/R210 helpers.

## Published sources and generated receipt

- [keep_characteristic_windows.py](../scripts/resume_980f70e5/keep_characteristic_windows.py): SHA256 `9b494c17ce35a47486cb3941450d2ec45a8d4b8b8943c4793e77b28fd5ffdd34`.
- [keep_turning_metric_ball.py](../scripts/resume_980f70e5/keep_turning_metric_ball.py): SHA256 `0a79db63a00edea232319f063ded208747727c825f38509adf51df55803299d0`.

Generated output `keep-characteristic-windows.json`: SHA256 `c115df8911aec7c02e58e93478bbfb6408c2b9708c98d4aa43ecfdea65c34210`. This receipt is regenerated from the listed R208/R210 inputs and is not a new repository input.
