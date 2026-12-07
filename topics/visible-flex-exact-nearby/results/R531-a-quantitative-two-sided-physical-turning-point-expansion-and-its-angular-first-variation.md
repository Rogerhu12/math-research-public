# R531. A quantitative two-sided physical turning-point expansion and its complete angular first variation

At both true turning circles of the locked R516 field, write the common R523 equation as
$$
 Y_{xx}-xY_{zz}+V(x,z)Y=0 .
$$
Here $x$ increases toward the negative-curvature band and $z$ is the genuine optical label in physical radians. Use the actual degree-96 scalar of SHA-256 $27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203$, together with the same $c_*,\nu_*,\kappa_*$ and physical metric used in R516. The two compact metric controls are unchanged near the turns. For every angle and on **both sides** let $V_0(z)=V(0,z)$ and $V_1(z)=\partial_x V(0,z)$. Then
$$
 |V(x,z)-V_0(z)-xV_1(z)|\le K_e x^2 .
$$

| Turning circle | Full two-sided interval $|x|\le d_e$ | $K_e$ |
|---|---:|---:|
| South | $.00000755310$ | $11783.48$ |
| North | $.00000918954$ | $128175.65$ |

On these two intervals the first Airy variation contributed by the quadratic remainder, including subtraction of its co-propagating principal term, has complete half-weighted angular operator norm **less than $2.32\,10^{-8}$**. The price covers all nonconstant angular orders and all differences between incident and test orders. The constant and linear terms have their own finite-window kernels; the rest of the physical band, the far cap, and repeated scattering require separate estimates. [Signed reference waves and normalization](R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md)

The southern window can be enlarged to $|x|\le.0000302124$ with $K_e=170403$. On the negative-curvature side of the northern turn one also has $0\le x\le .0000183790$ with $K_e=128347$. The northern scalar element ends closer to the turn on its cap side. We use the actual element only up to its corresponding boundary.

## True radial analytic germs and both families of feet

Write $t=\epsilon(\tau-\tau_e)$ with $\epsilon=1$ south and $-1$ north, and $p=3\theta$. Initially use the root curvature coordinate $\phi=3z_0$, whose derivative in $p$ is $\Phi'=Q_e/q_0$. Use $B=C_{\theta\theta}$ for the orthonormal angular component of $\operatorname{Hess}_g v-g$, $M$ for its mixed component and $B_s$ for its radial component. In particular
$$
 B=(v_{\theta\theta}+u v_\tau)/w^2-1,\quad
 M=(v_{\tau\theta}-u v_\theta)/w^2,\quad
 Q=-wB/\sqrt W,\quad W=2(v+c_*)-(v_\tau^2+v_\theta^2)/w^2 .
$$
Set $k=-t\mu(t)$ and $K=k/w^2$. The actual physical residual is $F=B_sB-M^2-KW$.

At each true root extend its one actual scalar element as a polynomial to the complex disc $|t|\le .0004$. Angularly the polynomial is analytic in the Möbius angle. The root center uses the directed Q160 interval and exact accumulated polar balance. In the southern metric, all three Hermite cubics are on their first unblended intervals in the disc of radius $.002$; the only nonpolynomial contribution to $u$ is the real amplitude secant times its smooth logistic cutoff. For $s=(T-1/64)/(1/16-1/64)$ with $T=\tau-T_S$, its formula is $1/(1+\exp(1/s-1/(1-s)))$. The exponent has modulus below one throughout that disc. Hence its denominator has real part at least one, and Cauchy's inequality bounds the third derivative of the secant correction on the smaller disc. In the north all three weak-left seams use their left cubics; the amplitude cutoff there equals one. Thus $k$ there is exactly quadratic in the physical source element. The other compact controls vanish in both discs. For $R=.0004$, $\mu_0=-\epsilon k'(\tau_e)$, the resulting bound is $|\mu-\mu_0|\le R\sup|u'''|/2$. The resulting $\mu_0$ values are approximately $20.53739404$ south and $2.27351126$ north; their directed endpoints are recorded in the receipt. [Directed analytic coefficient bounds](../notes/r508_physical_material_integral/turn_germ_input.py)

Use the two inverse material flow maps to propagate $\Phi$ to $Z_\pm$. Their physical speeds are the common drift $-M/B$ plus the two terms $\pm\sqrt{t\mu}/Q$, with signs adjusted for $\epsilon$. In normalized angles multiply speeds by three. In $\sqrt t$ the characteristic ODE is analytic on discs about zero. The averages
$$
 \bar Z=(Z_++Z_-)/2,\qquad
 L=(Z_+-Z_-)/(4t^{3/2})
$$
are holomorphic in $t$ with removable limits; choose the labels of the branches to give $L(0)=\sqrt{\mu_0}/q_0>0$. The new curvature-chart normal variable is $X=tL^{2/3}$. Define $\xi_\pm$ as the normalized physical foot on the root for either speed. On the disc, the absolute displacement of either foot is at most $.002494$ south and $.000802$ north, obtained by integrating the uniform speed along a straight complex-time segment. Its inverse Jacobian differs from one by at most $\exp(R\sup|\partial_p c_\pm|)-1$. The coefficient observer works on $|\Im p|\le.008$. The disc $|p-p_0|\le.0029$ at a real material center has room for two such displacements, covering both the common-drift path and the second characteristic used on that path.

There is a sharper estimate for $L$. If $J$ is a forward foot derivative, direct differentiation gives
$$
 \frac{d}{d\tau}\log(QJ)=u B_s/B-\frac{wFv_\tau}{Q W^{3/2}} .
$$
Indeed $Q c_\pm=-P\mp\sqrt{-k}$, where $P=-wM/\sqrt W$. Thus the derivative of $QJ$ involves $Q_\tau-P_\theta$ alone, including the true residual. By analytic continuation the identity holds along the complex characteristics in this germ. It gives $(Z_\pm)_p=(Q/q_0)e^{-I_\pm}$, where $I_\pm$ integrates the displayed logarithmic derivative with the appropriate orientation. Along the common-drift characteristic the exact average for $L$ is
$$
 L=\frac32\int_0^1 \sqrt r\,\frac{\sqrt{\mu(tr)}}{q_0}
                   \frac{e^{-I_+}+e^{-I_-}}2\,dr .
$$
This avoids differentiating a shrinking foot difference. The uniform bound for the absolute logarithmic integrand is $58.756$ south and $45.916$ north. Combining it with the directed root and time bounds proves $|L-L(0)|<.117164$ south and $.037441$ north. The same identity gives $|\bar Z-\Phi(p)|<.001630$ south and $.000649$ north. Fields and their angular and temporal variations are enclosed by summing the actual 96-mode polynomial and its physical-angle derivatives, with the Möbius displacement bounded on the whole strip. The source uses directed ball products and $e^x\le(1-x/1024)^{-1024}$ where applied. The bounds allow every $|c_*|<8.95940\,10^{-11}$.

## Inverting the normal coordinates and bounding the analytic tail

Let $p_0$ be any real material argument. On $|p-p_0|=.0029$ one has
$$
 |\Phi(p)-\Phi(p_0)|\ge .0029\big(\inf_{\mathbb R}\Phi'-.0029\sup|\Phi''|/2\big).
$$
The two pairs of bounds are $(.7004036,13.685071)$ and $(.8065341,1.965172)$. The right side exceeds $|\bar Z-\Phi|+.00028$ at both ends. Rouché's theorem therefore solves $\bar Z(t,p)=\phi$ holomorphically and uniquely in this disc for $|\phi-\Phi(p_0)|<.00028$. The displacement estimates above give $|(\bar Z)_p-\Phi'(p)|<.129371$ south and $.003934$ north. They follow from the spatial root bound on $\Phi''$, the material displacement and Jacobian of each foot. Thus its derivative is bounded away from zero.

At fixed $\phi$ write $L^{2/3}=\ell+E$ with $\ell=L(0)^{2/3}$. Complex integration on the segment to $L(0)$ gives
$$
 |E|\le \frac{2\,|L-L(0)|}{3(L(0)-|L-L(0)|)^{1/3}} .
$$
On $|t|\le.9R$, $|(\partial_tX)_\phi-\ell|\le10\|E\|$ by Cauchy's formula. Another application of Rouché on $|t|=.9R$ gives a holomorphic inverse containing $|X|<r_X$ with $r_X=.00095$ south and $.00049$ north. These inequalities give the material Jacobian $|D|=|(\partial_tX)_\phi(\bar Z)_p|>.9$ there. Along the real chart $|X/t|>2.67$ south and $>1.36$ north.

In the physical angle, the invariant half-density has the simple expression
$$
 f=\mu^{1/4} w^{-1/2}W^{-1/2}L^{-1/6}.
$$
Indeed its square is the square root of the negative determinant of the material principal matrix divided by $\sqrt X$, with the common phase canceled on the positive cap. All its square roots are continued from the physical root. Throughout the polydisc $|f|<3$, $|1/f|<3.5$. The material potential density $p_f=w^2(2KW+3F)/W^{5/2}$ has modulus below $118$. The complete signed curvature-chart potential is consequently
$$
 V^c=\frac{p_f}{Df^2}-\frac{f_{XX}}f+9X\frac{f_{\phi\phi}}f.
$$
For every real $\phi$ and $|X|\le r=.85r_X$ its modulus is less than
$$
 M_r=2000+\frac{21}{(r_X-r)^2}+\frac{189r}{.00028^2}.
$$
This bound is used only for the Taylor tail. For $|X|\le d<r$ the contribution of all orders after degree twelve, divided by $|X|^2$, is at most $M_r(d/r)^{13}/[d^2(1-d/r)]$.

## Twelve coefficients at fixed curvature angle

The checker computes real interval jets in $t,\theta$ with total degree fifteen. It uses the 1024 complete angular cells on the Möbius circle and the exact local material polynomial. A coefficient trace multiplied by a sine or cosine is enclosed on each entire cell by its center value with an extra bound $(\pi/1024)\sum_j j|f_j|$. Physical $\theta$ derivatives are taken before evaluating these intervals. All angular differences and the two true cap balances are included. For transparency, use the physical angle $z_0=\bar Z/3$ and $a=\epsilon M/B$, $b=\sqrt\mu/Q$. The recursions are
$$
 (z_0)_t=a(z_0)_\theta+\tfrac23t^2 b L_\theta,\qquad
 (t\partial_t+\tfrac32)L=t a L_\theta+\tfrac32 b (z_0)_\theta .
$$
They start at $(z_0)_\theta=Q_e/q_0$ and constant $L(0)$. Each new degree of $z_0$ uses previous degrees; the same new degree of $L$ then follows. With $X=tL^{2/3}$ and $D=X_t(z_0)_\theta-X_\theta(z_0)_t$, the fixed-angle derivative is $D_X=((z_0)_\theta\partial_t-(z_0)_t\partial_\theta)/D$. The fixed-normal angular derivative is $D_z=(X_t\partial_\theta-X_\theta\partial_t)/D$. Apply them in the displayed formula for $V^c$ and take $D_X^jV^c/j!$ on the root. In using $D_z$ replace $9\partial_\phi^2$ by $D_z^2$. The angular initial value of $z_0$ can be shifted by a constant on each cell since the recursions use only its derivatives. The three-degree reserve covers the angular differentiation of $z_0$ in $L$ and both derivatives of $f$. The previous sharper strictly valid $V_1^c$ intervals may also be used. [Full real jet observer](../notes/r508_physical_material_integral/turn_germ_series.py)

The quadratic coefficient lies in $[-618.40,544.45]$ south and $[77313.97,91371.81]$ north. Also $|\partial_\phi V_1^c|<542$ south and $<486$ north. For $d=.00001$, summing the coefficients of degrees two through twelve and the entire analytic tail gives
$$
 |V^c(X,\phi)-V_0^c(\phi)-X V_1^c(\phi)|
 < 618.492\,X^2\quad\hbox{south},\qquad
 <91398.957\,X^2\quad\hbox{north}.
$$
Only the side of the real inverse lying in the original material scalar element is used. The minimum real time distances from the southern root to its two element boundaries exceed $.000192$; from the northern root they exceed $.00000798$ on the cap and $.00005199$ on the negative-curvature side. Together with the lower bounds for $|X/t|$ these give the actual windows reported above.

## Returning to the physical locked label

Use the [finite signed formula](../notes/2026-12-07-e68bc6c3-amplitude-finite-curvature-warp.md) with the true label $h(\phi)$, $g=h'$, $\delta=2X^{3/2}$, and the normalized angle. Write $B_0$ for the segment mean of $g$, $P=g(\phi+\delta)g(\phi-\delta)$, $G_0=(g(\phi+\delta)+g(\phi-\delta))/2$. The true normal variable is $x=XB_0^{2/3}$; its normalized label is the mean of $h(\phi\pm\delta)$. The complete exact potential divided by $x$ is
$$
 \frac{V}{x}=\frac{V^c}{X P}+
       \frac54\,\frac{B_0^2-P}{\delta^2 P B_0^2}.
$$
All quantities are real for real $X$ because the two endpoints are conjugate when $X<0$. Let $C_j$ bound $|h^{(j)}|$ on this segment and $g\le M$ on its real center. Taylor expansion with integral remainder gives
$$
 \left|\frac{B_0^2-P}{\delta^2}-
     \left(g'^2-\tfrac23gg''\right)\right|
 \le |\delta|^2
 \left[\frac{MC_5}{10}+\frac{5C_3^2}{18}
                  +\frac{C_4(|g'|+C_2)}6\right].
$$
Indeed expand $B_0=g+g''\delta^2/6+O(C_5|\delta|^4/120)$ and $G_0=g+g''\delta^2/2+O(C_5|\delta|^4/24)$. The squared odd half-difference contributes $g'^2\delta^2$ with the stated last error. The two squared even remainders cost at most $5C_3^2|\delta|^4/18$. The linear normal coefficient at the transformed root is $V_1^c/g^2+(5/4)(g'^2-2gg''/3)/g^4$. Its derivative uses the actual $|\partial_\phi V_1^c|$ above.

For explicit segment derivatives let $\rho$ be the genuine curvature-label analytic half-width and $G$ the bound for $|h'|$ in the linked finite warp proof. Apply Cauchy's formula to $h'$ on width $7\rho/8$, then the three-lines theorem to $h'''$ between that line and its R516 real bound. On width $\rho/12$ this gives $C$ for $|h'''|$. The segment has $C_4\le C/(\rho/12-|\delta|)$ and $C_5\le2C/(\rho/12-|\delta|)^2$. Homogeneous powers in the finite price are bounded by integer comparisons. Combining the preceding Taylor estimate with the displacement of the transformed angular argument gives the constants in the table. [Rational quadratic price and complete parameter choices](../notes/r508_physical_material_integral/turn_germ_quadratic_price.py) · [Combined numerical receipt](../notes/2026-12-07-e68bc6c3-amplitude-signed-turn-quadratic-receipt.json)

## Half-weighted integral on the actual two-sided intervals

Let $n=3|j|$, $m=3|k|$. R523 gives the product factor $(2/3)\pi(mn)^{1/6}$ on the half-weighted row. For $x>0$ the incident Airy solution is $\operatorname{Ai}(-n^{2/3}x)$. The test is the unit combination of $\operatorname{Ai}$ and $\operatorname{Bi}$ with coefficients $\sin(mS),\cos(mS)$. The squared envelope for the pair is at most $1/(\pi\sqrt{m^{2/3}x})$ by the positive integral for $\operatorname{Ai}(-u)^2+\operatorname{Bi}(-u)^2$. For $x<0$ the decaying solution has the bound $\operatorname{Ai}(u)\le(2\sqrt\pi)^{-1}u^{-1/4}$, from $K_{1/3}(r)\le K_{1/2}(r)$ and the real Airy formula. The test there has the additional factor $|\sin(mS)+\sqrt3\cos(mS)|\le2$. Thus for an angular multiplication error of size $K_e x^2$ the operator integrand has norm at most $(2/3)K_e x^{3/2}$ on the oscillatory side and $(1/3)K_e|x|^{3/2}$ on the cap. The co-propagating principal term on the oscillatory side costs at most another $(2/3)K_e x^{3/2}$: the two real unit waves decompose as two complex translations of coefficient modulus $1/2$, and retaining their co-propagating products costs at most the unit bound. The product estimates are operator norms of diagonal wave propagators composed with angular multiplication, including all signed harmonics. Integrating yields at most $(2/3)\sum_e K_e d_e^{5/2}<2.32\,10^{-8}$. [Root wave and envelope normalization](../notes/2026-12-07-e68bc6c3-amplitude-matched-airy-variation.md)