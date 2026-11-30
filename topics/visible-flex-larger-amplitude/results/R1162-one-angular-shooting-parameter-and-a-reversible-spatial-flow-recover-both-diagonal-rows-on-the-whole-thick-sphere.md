# R1162. One angular shooting parameter and a reversible spatial flow recover both diagonal metric entries on the entire thick R1152 sphere

On the same closed marked R1152 sphere, the following all-phase surface has $g_{aa}=H^2$ and $g_{\zeta\zeta}=1+P^2$ everywhere on the side, with the entire prescribed metric on both full caps. Both collars and the upper pose are outputs of a single evolution from the lower original collar. The physical tube reaches $.870$ at every phase, above $.1D_0$. The original open grip is fixed, the held distance exceeds $1.76$, and the original and terminal images are not congruent even allowing reflections. There is a finite remaining mixed coefficient at the original central mark. This is a two-row result on one globally assembled surface. It does not meet the full intrinsic metric threshold.

## 1. Data, phase shooting, and the actual spatial evolution

Take the original side height and angle of R1160. In original world axes write $e_x,e_y,e_z$, $n=(\cos a,\sin a,0)$, $T=(-\sin a,\cos a,0)$ and $c=hn+h'T$. Write $H_b=1.15+\rho_1+\rho_2$, where $\rho_i=h_i+h_i''$ for the two R1152 ellipses $(1,.001)$ and $(.0005,.020)$. The side has original position $c+(1.15+f)n+\zeta e_z$, original metric $H^2 da^2+S^2d\zeta^2$, $H=H_b+f$, $P=f_\zeta$, $S^2=1+P^2$. Here $f=e+.95[(1+p^2)^{-1/2}-1]$, $\zeta=z-.95p/\sqrt{1+p^2}$, $e=.016\sin^6(\pi(z+3.06)/2.04)$ on $[-3.06,3.06]$ and zero elsewhere, $p=e'$. In particular $P=p$, $|P|<.040$, $|P'|<.229$. The critical points of $f$ in true height correspond precisely to the critical points of $e$ since the original height clock is increasing. Their values are $0$ and $.016$. Thus $0\le f\le.016$. We use the convenient strict lower bound $d_0=1.149<1.15$ in estimates and set $h_m=d_0+\rho_1+\rho_2$, so $H\ge h_m$. The unchanged lips and faces, $8.17\le D_0<8.65$, lower open grip of diameter $>2$, and the support bounds $h+1.15+f>1.169$, $|h'|\le1.02$ are as in R1152/R1160.

Use exactly the smooth nonnegative even tilt $\theta(\zeta,t)$ of R1160: maximum $.37t^2$ on $|\zeta|\le1.86$, zero on $|\zeta|\ge3.08$, with the two $1.22$ ramps having a constant angular rate between two smooth $.04$ tapers. On the lower ramp, measured by $s\in[0,1.22]$, the derivative is $.37t^2/(1.22-.04)$ times the quintic smootherstep $10x^3-15x^4+6x^5$ at $x=s/.04$ on the first taper, one in the middle, and the reflected first taper on the last piece. Thus $|\theta'|<.314$, $\sin\theta<.362$, $\cos\theta>.932$, $1-\cos\theta<.068$. Put $U=\sin\theta\, e_y+\cos\theta\,e_z$ and $E=\cos\theta\,e_y-\sin\theta\,e_z$. For a direction $b$, write
$$
 n_R(b)=\cos b\,e_x+\sin b\,E,\qquad T_R(b)=-\sin b\,e_x+\cos b\,E .
$$

The unknown $V(a,\zeta)$ is a unit physical angular tangent. Start with $V=T$ below the moving zone. At each true height let the angle $\alpha(a)$ and one positive scalar $\lambda$ be the unique nearby solution on $I=[0,\pi/2]$ of
$$
 m=V\cdot T_R(\alpha),\qquad \alpha_a=1/(\lambda m),\qquad
 \alpha(0)=0,\quad\alpha(\pi/2)=\pi/2 .
 \tag{1}
$$
The two mirror extensions are $\alpha(-a)=-\alpha(a)$ and $\alpha(\pi-a)=\pi-\alpha(a)$. In particular $\alpha(a+2\pi)=\alpha(a)+2\pi$. The scalar $\lambda$ is the same on all four quadrants. Set
$$
 \mu=\sqrt{1+(1-\lambda^2)P^2},\qquad
 Q=T_R(\alpha)/m-V,\qquad
 V_\zeta=(P/H)Q,\qquad F_\zeta=W=\mu U+\lambda P n_R(\alpha).
 \tag{2}
$$
Integrate $F$ from its actual original lower straight collar. The existence, regularity and global continuation of these equations are proved below.

For any solution, $\partial_\zeta |V|^2=2(P/H)(1-|V|^2)$ gives $|V|=1$. Hence $m\le1$, $\lambda$ (the mean of $1/m$ on $I$) is at least one. Equation (1) gives
$$
 (HV)_\zeta=P T_R/m=\partial_a W .
$$
As $F_a=HV$ on the initial collar, $F_a=HV$ everywhere. This proves the angular metric identity at the original labels, without imposing a separate angular arclength reparameterization. Since $n_R\perp U$, $|W|^2=\mu^2+\lambda^2P^2=1+P^2$. In the original coframe $(H da,S d\zeta)$ there is therefore precisely one error function, the mixed coefficient $V\cdot W/S$.

## 2. Full-sector shooting with a true finite bound

The following estimates are uniform in the phase, including the endpoints. In the first quadrant put $k=\cos a,\ j=\sin a$ and temporarily assume $|V-T|\le .020 k$ and $|V|=1$. For fixed $V,\theta$ write $l=\pi/2$. The angular equation is the fixed point
$$
 {\cal P}(b)(a)=l\frac{\int_0^a [V\cdot T_R(b)]^{-1}\,dx}
                       {\int_0^l [V\cdot T_R(b)]^{-1}\,dx}.
$$
Here $V$ and $b$ in the integral are evaluated at $x$. On the closed ball $|b(a)-a|\le.10$, the identity $T(a)\cdot T_R(b)=\cos(a-b)-(1-\cos\theta)\cos a\cos b$ and
$(V-T)\cdot T=-|V-T|^2/2$ give $m>.916$: subtract $.020(.37+.10)+.020^2/2$ from $\cos(.10)-.068$. We may initially use $.915$. For $q$ between $1$ and $1/.915$, the normalized cumulative integral differs from $a$ by at most $(l/4)(1/.915-1)<.037$: subtract the two prefix/suffix averages, multiply by $a(l-a)/l$ and divide by the full mean (at least one). Thus the map takes the ball into its interior. Its derivative with respect to any perturbation $\delta q$ has supremum at most $(l/2+.037)\|\delta q\|_\infty$, since the numerator is $(1-{\cal P}/l)\int_0^a\delta q-({\cal P}/l)\int_a^l\delta q$ and the full mean is at least one. On the ball $|V\cdot n_R(b)|\le .10+.068+.020=.188$, so the contraction bound in $b$ is at most $(l/2+.037).188/.915^2<.19$. This proves the existence of the actual branch, positivity of its angular Jacobian, and locally Lipschitz dependence on $V,\theta$. Small open perturbations of the inputs have the same contraction property. Differentiation of the fixed point is legitimate by the convergent inverse $I+D{\cal P}+(D{\cal P})^2+\cdots$ on continuous functions.

At the solution $|\alpha-a|<.040$. The same dot-product estimate now gives $m>.922$. Since $1\le\lambda\le1/.922$, we have $.922\le\alpha_a\le1/.922$ and $|\alpha_a-1|<.085$. Integrating back from $\pi/2$ gives $|\alpha-a|\le .134k$, using $\pi/2-a\le(\pi/2)\cos a$. Consequently
$$
 1-m\le\big[.134^2/2+.068(1.134)+.020(.37+.134)+.020^2/2\big]k^2
 <.0965k^2 .
$$
Since the mean of $k^2$ on the quadrant is $1/2$, $1\le\lambda= \operatorname{mean}(1/m)<1.053$, and $\mu>.99990$ by $|P|<.040$. In addition,
$$
 |Q|=\sqrt{m^{-2}-1}\le\sqrt{2(.0965)}\,k/.922<.477k .
 \tag{3}
$$

The right-hand side in (2) is a locally Lipschitz vector field on continuous periodic curves in $a$ having the two symmetry conditions. The tangent vector symmetry at $0$ negates the $e_x$ component and preserves the $(y,z)$ components; at $\pi/2$ it preserves $e_x$ and negates $(y,z)$. They hold for both $T$ and $T_R(\alpha)$ and preserve the vector equation and dot products. One may solve the unrestricted local Banach ODE near $T$ and take the unit-norm invariance above. Equivalently the right-hand side is tangent to the product of unit spheres. To justify the weighted $k$ bound at its zero, start in $C^1$ where $V(\pi/2)=-e_x$ remains fixed, and the shooting solution has the extensions just specified by ordinary uniqueness for (1). In $C^1$ the fixed point depends locally Lipschitzly there: its derivative is the explicit $1/(\lambda m)$; the $C^0$ contraction supplies the undifferentiated part. The derivative estimate in §3 rules out loss of $C^1$ on the continued interval. Repeated differentiation of (1) and (2) with smooth angle-dependent data bounds each additional angular derivative on that finite interval, by a linear differential inequality in the highest derivative. No inverse spatial differentiation or change-of-type Cauchy theorem is being invoked.

The effective integration length for estimates of $V$ in the variable $f$ is smaller than $.0362$. On the nonconstant lower ramp the original $f$ starts at zero, climbs to $.016$ at the crest $\zeta=-2.04$, and then descends as far as its value $f_c$ at $\zeta=-1.86$. One has $f_c>.0118$: the corresponding $z$ belongs to $[-1.898,-1.86]$ by (1) of R1155 and the sign $p\le0$, so $e\ge .016\cos^6(.18\pi/2.04)>.0126$ and the parallel subtracts less than $.00076$. Thus the variation to that point is at most $.0202$. On the middle constant-$\theta$ interval the equation for $V$ is the **same autonomous evolution in $f$** at each repeated value, namely $dV/df=Q/(H_b+f)$ with the same angular shoot. Solve this ODE on the whole range $0\le f\le.016$ starting from $f_c$. Its additional integration length to any value of $f$ is at most $.016$, regardless of how many times the original material path subsequently reverses. Integrating with actual $\zeta$ near the critical points, or composing this solution with the smooth $f(\zeta)$, gives the same equation through every zero of $P$. Finally the upper varying ramp is the exact time reverse of the lower one because $\theta,H$ are even and $P$ odd. Its output is the original tangent $T$. Therefore at every material point
$$
 |V-T|\le .0362(.477)k/h_m<.016k .
 \tag{4}
$$
This strict bound closes the temporary $.020k$ hypothesis by continuation. The angle-derivative bound next also holds on every such prefix. The local branches thus cover the whole closed side one after the other in the same solution. All bounds extend by the two mirror symmetries with $j=|\sin a|$, $k=|\cos a|$ on the full material circle.

## 3. The physical derivative estimates

For precision we give the angular derivative cost that is important near the sharply varying ellipse radii. Put $L_1=|V_a-T_a|$ at a fixed angle. The quantities from (1) satisfy
$$
 |\alpha_a/m-1|<.177,\quad \alpha_a/m<1.177,\quad
 |m_a|\le .112+.520L_1 .
 \tag{5}
$$
For the first two use $\alpha_a/m=1/(\lambda m^2)$ and $\lambda<1.053,\ m>.922$. For the last differentiate $m$. The contribution
$T_a\cdot T_R-\alpha_a T\cdot n_R$ has magnitude bounded by $.085(.040)+.068(1.085)$: its terms are $(1-\alpha_a)\sin(\alpha-a)$ and $(1-\cos\theta)(\sin a\cos\alpha+\alpha_a\cos a\sin\alpha)$ in the first quadrant. There $\alpha\in[0,\pi/2]$. The term $\alpha_a(V-T)\cdot n_R$ costs at most $1.085(.016)$. Finally
$$
 |(V_a-T_a)\cdot T_R|
 \le (.37+.134)L_1+|V_a\cdot T|
 \le .520 L_1+.016 ,
$$
by $V_a\cdot V=T_a\cdot T=0$. These quantities sum to less than $.112+.520L_1$. Now
$$
 Q_a=-\alpha_a n_R/m-T_R m_a/m^2-V_a .
$$
Since $T_a=-n$, and $|n_R(\alpha)-n(a)|\le .37j+.040$, (5) implies
$$
 |Q_a|\le .357+.436j+1.614L_1 .
$$
Differentiate (2), use $H_a=\rho_1'+\rho_2'$ and $|Q|\le .477 k$ and integrate over the actual effective length of §2. The elementary Gronwall estimate gives
$$
 L_1 \le
   .0183\,\frac{k|H_a|}{h_m^2}+\frac{.0137+.0167j}{h_m} .
 \tag{6}
$$
Indeed $\exp(.0362(1.614)/1.149)<1.053$; multiplying this factor by $.0362$ times the three preceding forcing coefficients gives the rounded-up constants in (6).

For derivatives at fixed $a$ along actual $\zeta$, the normalized-cumulative derivative bound can be taken as $.83$. Also $|V\cdot n_R|\le .040+.068+.016=.124$, $|V\cdot U|\le .378k$. We have $V_\zeta\cdot V=0$, so $|V_\zeta\cdot T_R|\le .040(.477)(.520)/1.149<.009$. It follows that
$$
 |m_\zeta|\le .009+.378(.314)+.124\|\alpha_\zeta\|_\infty .
$$
Since $\|\alpha_\zeta\|_\infty\le .83\|m_\zeta\|_\infty/.922^2$, this proves $\|\alpha_\zeta\|_\infty<.15$ and $|\lambda'|\le \|m_\zeta\|_\infty/.922^2<.18$. Below, the slightly looser $.18,.20$ respectively suffice. All these estimates involve derivatives of the actual implicit solution and its actual spatial position.

## 4. The collar return, the residual and the whole signed tube

Write $A'=\mu U$, with $A=\zeta e_z$ on the lower straight branch. Then
$$
 F=c+(1.15+f)n+A+B_1,\qquad
 B_1=\int_{-\infty}^{\zeta}P[\lambda n_R(\alpha)-n]\,ds .
$$
The functions in the square bracket are even by the actual return construction and $P$ is odd. Thus $B_1=0$ on both straight ends, with the complete angular label returned. The integrated shift $A-\zeta e_z$ is constant in either exterior collar. Consequently the two moving rigid full caps glue in their genuine Cartesian charts with their whole two-jets; the lower one is fixed. All quantities in (1) and (2) depend continuously and smoothly in the required derivatives on $t$, including the zero phase where $\lambda=1,\alpha=a,V=T$ and $F=F_0$. There is no curve reseeding, independent upper initial condition, or parity restriction on the allowed material points. The same short integration bound (or just $\int_{-\infty}^0|P|=.048$ and symmetry) gives
$$
 |B_1|\le .048[.053+1.053(.37+.040)]<.024 .
 \tag{7}
$$

In the columns $(V,W)$ of actual space, $G_{11}=1,\ G_{22}=S^2$. We have $|V\cdot n_R|\le(.134+.068+.016)k$ and $|V\cdot U|\le .378k$. Hence $|G_{12}|<.388k$. At center $\zeta=0,\ a=0,\ t=1$, $P=0$, $\mu=1$, so $|G_{12}|/S\ge\sin(.37)-.016>.345$. This is a genuine remaining full-function error; in particular removing the circumferential strain has not established convergence of the three-row problem. All principal curvatures and the normal tube must use this nonorthogonal metric.

Let $N$ be the outward normal. By (4), $|T\cdot N|\le .016k$. Also $|U\cdot N|\le\lambda|P|/\mu<.043$. The ellipse identities $k|\rho_1'|\le3\rho_1$, $|\rho_2'|\le60\rho_2$ follow as in R1160 by differentiating the exact radii $A_i^2B_i^2/h_i^3$. In the indicated physical columns the second-form coefficients satisfy
$$
 |b_{11}|<.882+.013j,\qquad |b_{12}|<.020k,\qquad |b_{22}|<.266+.338j .
 \tag{8}
$$
Indeed $b_{11}=V_a\cdot N/H$, so its bound is $(1+L_1)/H$. From (6) the term containing the radii derivatives is bounded by $1.098(H-d)/(Hh_m^2)$ with $d=1.15+f$. It can be absorbed with $1/H$ into $1/d_0$: explicitly $h_m^2\ge d_0^2>1.098d_0$, so subtracting $1/H$ from $1/d_0$ pays the full term. The remainder contributes at most $(.0137+.0167j)/1.149^2$. For $b_{12}$, $(HV)_\zeta/H=P T_R/(Hm)$, with $|T_R\cdot N|\le |T_R-V|\le .520k$. For the last coefficient use
$$
 W_\zeta=(\mu'-\lambda P\sin\alpha\,\theta')U+
             \mu\theta' E+(\lambda P)'n_R+
             \lambda P\alpha_\zeta T_R .
$$
The estimates above yield $|\mu'|<.0015$ by differentiating its square root, and $|E\cdot N|\le (j+.016+.362(.043))/.932<1.074j+.034$. The terms other than the $j$ part are bounded by
$$
 (.0015+1.053(.040)(.314))(.043)
 +.314(.034)+1.053(.229)+.20(.040)+1.053(.040)(.18)(.520)<.266 .
$$
For $K_*=1.147$ the symmetric matrices $K_*G\pm b$ have both diagonals positive by (8), and off-diagonal magnitudes below $.466k$. Their determinants are bounded below by
$$
 (.265-.013j)(.881-.338j)-.466^2(1-j^2)
 >.016-.102j+.221j^2>0 .
$$
Thus both absolute principal curvatures are below $1.147$, uniformly. This is a calculation on the new position, including the nonlocal phase shooting.

We give the global signed-level argument explicitly. Extend the side by its two straight continuations. For $|\ell|\le.870$, $J=F+\ell N$ is an immersion since $1.147(.870)<1$. The actual axis $A$ has vertical speed $>.931$. Let $\bar\zeta$ solve $A_z(\bar\zeta)=J_z$. By $|N_z|\le(.043+.362)/.932<.435$, (7) gives $|\bar\zeta-\zeta|<(.024+.870(.435))/.931<.433$. Since $|T\cdot N|\le.016$, the positive horizontal outward component is $n\cdot N\ge\sqrt{1-.435^2-.016^2}>.899$. Positivity follows by continuity from the distant straight original end. The horizontal radius vector $J-A(\bar\zeta)$ has
$$
 (J-A(\bar\zeta))\cdot N
 \ge1.169(.899)-1.02(.016)-.024-.870-.043(.433)-.314(.433)^2/2>.09 .
$$
The short axis integral is bounded using $\mu\le1$ and $|U(\eta)-U(\zeta)|\le.314|\eta-\zeta|$. For each level, projection to world height and polar argument of this radius is thus a proper local diffeomorphism of cylinders. Properness follows from the uniform height shift, regularity from the principal curvature estimate, and local invertibility from the strictly positive radial normal component. Its covering degree is one on a distant straight section (a strictly convex curve $c+(1.15+\ell)n$ enclosing its polar origin). Each level is therefore a radial graph over that one global chart. At fixed height and angle its radius is strictly increasing with $\ell$, with derivative the reciprocal of the normal component of the unit radial ray. All signed levels are jointly injective. The straight cuts at $\pm3.127$ and their full normal offsets project to the two corresponding distinct world-height circles, so the intervening side products lie between those planes. The two complete rigidly translated original convex-end offsets, at positive core distances $.95+\ell\ge.080$, lie in their own exterior half-spaces and agree on the open collars. The full closed surface is embedded, and the nearest-point normal characterization gives reach at least $.870>.1D_0$ over every phase.

At terminal time the upper cap's horizontal translation is at least $.99990(2(3.08)-1.22)\sin(.37)>1.785$. The actual upper rim has original support $1.171$, while the entire original image has support at most $1.187$. Thus $\delta_{\rm hold}>1.769>.2D_0$ and the original open face grip remains pointwise fixed. The two planar faces are again the only maximal open planar patches. For the side, (6) and $k|H_a|\le60(h_m-d_0)$ give $L_1\le .0183(60)/(4d_0)+(.0137+.0167)/d_0<.27$. Therefore $V_a\cdot N\le-.899+.27<0$. The actual lips have nonzero normal curvature on their interior and are rigid. As in R1160 the two true face centroids have strictly decreasing separation from the initial to the terminal state: across the zone integrate $\mu U$ with $\mu\le1$ and a nonconstant direction of unit length, and add the two unchanged exterior straight advances. Their original separation was $8.17$. Consequently the terminal image is not congruent to the original even under a reflection. Compactness of rigid motions with bounded translations in a Hausdorff-convergent approximating sequence proves $\delta_{\rm E}>0$.

This closes both full diagonal rows, the entire spatial period, and the moving top return on one fixed original closed sphere. The remaining shear is of order $.35$ on an actual full-body material mark. A spatial construction that changes the function $V\cdot W$ substantially is still required.
