# A piecewise smooth exact annulus through the actual curvature cutoff retaining both genuine high circular sectors

**Status: proved.** The annulus is smooth on each side of the cutoff and is $C^2$ across the seam. The prescribed finite-order shutdown is not claimed to be a globally $C^\infty$ meridian at that seam.

Use the wide waist with high curvature $k=100/31$, low curvature $b=.21$, mollifier support $\epsilon=.15$, circumference $2\pi$ and cylinder height $.01$ at the upper seam. Use the original meridian to $A=.91T$, $T=.33111583628845487$ to displayed precision, followed by its fixed $d=1/128$ shutdown and then the flat cone. The preserved binary controls specify the exact original meridian. Write $B=A+d$, $p_0=p(B)$, $v=p'$, $v_B=v(B)$. The directed material return of [run 47054985434](https://github.com/Rogerhu12/math-research-public/actions/runs/47054985434) gives $1<p_0<1.027$, $0<v_B<.17$ and $B<.31$.

There are two results for this actual metric. First, the globally real analytic normalized tangent from the saved fine Fourier inlet cannot itself equal the entire natural incoming wide-waist tangent at $B$. Second, an explicitly specified smooth marked space curve has exact agreement on both surviving open high circular sectors, including their positions and complete two-jets. It supplies a full periodic embedded local solution through $B$ on the negative and flat sides. On smaller open high sectors that solution continues to the true original waist. The rest of the incoming circumference and a full polar completion have yet to be matched.

## The natural circular sectors

Take the regular natural Cauchy branch issuing from the wide waist, or any smooth positive-$L$ solution that agrees locally with its regular inlet branch, for all times in question. Claims about its arrival at $B$ require its regular continuation there, at least on the stated open sectors. On each high circular arc use waist arclength $u$ from the high tip. Its initial half-length is
$$
 h=\frac{(1-b)\pi}{2(k-b)}-.15>.261 .
$$
Here $e_0=(-\sin(ku),\cos(ku),0)$ for the positive tip and the opposite sector is determined by the half turn.

The material has $p\ge1$ and $p''\ge0$ through $B$. To check the only non-obvious sign in the pre-shutdown profile, the gate on $[.045T,.09T]$ interpolates $A_0$ and $\sin A_0$ in $v=b[(1-g)A_0+g\sin A_0]$. Its original positive angular rate is $A_0'=(\mathrm{peak}/(\mathrm{unit}\,T))\,\mathrm{law}$, where $.82\le\mathrm{unit}\le1$, $.97<\mathrm{peak}<.98$, and the gate-piece law is at least $1/4$. On this interval $0\le A_0<.11$, $0\le g'\le(140/64)/(.045T)$. The negative contribution $g'(\sin A_0-A_0)$ has modulus $<.011/T$, whereas $(1-g+g\cos A_0)A_0'>.24/T$. The other two pre-$A$ subpieces have nonnegative acceleration directly. The shutdown acceleration is the positive entrance acceleration times the square of the complementary quintic smoothstep.

Put $L=p\ell$, $q=\sqrt{p''/p}$. On a high sector the explicit solution is
$$
 m=0,\quad L=\sqrt{k^2-v^2},\quad n=-p''/\sqrt{k^2-v^2},\quad e(t,u)=e_0(u).
$$
Indeed $L_t=v n$, $(pn)_u=0$ and $\ell n-m^2=-p''/p$. The true spatial development, with $n_o(u)=(\cos ku,\sin ku,0)$ and the correct signed center $O$ of that initial waist circle, is
$$
 X=O+\frac{p(t)}{k}n_o(u)
 +\left[.01+\int_0^t\sqrt{1-(v(s)/k)^2}\,ds\right]e_z .
$$
This formula gives the genuine waist points at time zero and the initial vertical meridians.

Here is the dependence domain. In the regular interior use $r=(1+m/q)/L,\ s=(1-m/q)/L$. Their physical angular transport speeds are $qs,-qr$. On the circular solution both states equal $R_k=(k^2-v^2)^{-1/2}$. On any compact interval with $q>0$ one may place the *known* speeds $\pm qR_k$ on the left of the difference equations. The remaining speed changes multiply $(r-R_k)_u=r_u$ or $(s-R_k)_u=s_u$ by a difference of state values, and therefore are bounded zero-order coefficients on a regular compact slab. The reaction differences also have bounded zero-order coefficients. Linear characteristic estimates now preserve equality in the shrinking sector with edges of speeds $\mp qR_k$. At the initial degenerate waist the physical law is exactly $1+ct^4$ for some $c>0$ on its first piece. The regular inlet construction has finite propagation on that true circular sector. Equivalently start at a positive inlet time, use that construction's domain at the initial end, and let the starting time tend to zero. The loss at that initial end vanishes. For the remaining part pass through each compact positive-time interval and finally take the continuous limit at $B$.

The erosion on each side is at most
$$
 \int_0^B q R_k\,dt
 \le\frac{\sqrt{B\int_0^B p''/p\,dt}}{\sqrt{k^2-v_B^2}}
 \le\frac{\sqrt{.31\cdot.17}}{\sqrt{(100/31)^2-.17^2}}<.072 .
$$
In particular each open sector $|u|<.18$ survives, with margin. If a real analytic periodic tangent, after any fixed rigid registration, agreed with the natural tangent at $B$, the identity theorem applied to its three components and this one open arc would force the circle formula on the entire material circle. Its frequency $100/31$ is not an integer, contradicting $2\pi$ periodicity. This applies to the particular finite-Fourier normalization but places no such restriction on smooth limits of a sequence of distinct analytic tangents.

## An explicit full smooth entrance preserving both marked arcs

Use the outward planar normal angle $\vartheta$ of the original centrally symmetric convex waist. Write $h_0$ for its support function, $\rho_0=h_0+h_0''$, and $R=1/k=.31$. Then $R\le\rho_0\le1/b$, and $h_0$ is even and $\pi$-periodic. Define
$$
 d_0=(p_0-1)R,\qquad \eta=(p_0-1)(1-R),\qquad W=\pi-1.24,\qquad K=\pi/W<1.66 .
$$
On $[.62,\pi-.62]$ set $f_0=2K\sin^2(K(\vartheta-.62))$. Extend by zero in the remainder of a period and then $\pi$-periodically. Smooth by convolution with an even nonnegative $C^\infty$ probability kernel supported in $[-.01,.01]$ to obtain $f$. Fix, for example, the normalized rescaling of $\exp[-1/(1-x^2)]$ on $(-1,1)$. This gives a single prescribed input.

The function $f$ has period mean one, is symmetric about both axes, and vanishes for $\operatorname{dist}(\vartheta,\pi\mathbb Z)<.61$. Since $f_0$ and $f_0'$ vanish at both ends, its second distributional derivative has no atomic contribution. The formula for $f_0+f_0''$ on its support is $2K[1/2+(2K^2-1/2)\cos(2K(\vartheta-.62))]$. Convolution preserves the bounds
$$
 2K(1-2K^2)\le f+f''\le4K^3.
$$
The new support function is $h_B=h_0+d_0+\eta f$. Its radius $\rho_B=\rho_0+d_0+\eta(f+f'')$ satisfies $.029<\rho_B<5.14$ using $p_0<1.027$, $K<1.66$ and $0<d_0<.00837$. The lower bound follows directly from $.31-.027(.69)\,2(1.66)\{2(1.66)^2-1\}>.030$. Its perimeter is $2\pi p_0$. Thus it defines one strictly convex embedded $C^\infty$ planar curve. Register the material coordinate by
$$
 u=\frac1{p_0}\int_0^\vartheta\rho_B(\psi)\,d\psi .
$$
Place the entire curve at the height of the high circular solution at $B$. On $|\vartheta|<.61$ and its antipodal sector, $h_B=h_0+d_0$ and $\rho_B=p_0R$: this normal-angle range is inside the original high arc since $kh>.84$. Hence $\vartheta=ku$ there. Its point is the genuine waist point displaced by $d_0 n_o$, exactly the circular solution at $B$. Both absolute centers are preserved, including their separation. In particular both full material sectors $|u|<.18$ agree with that solution.

Let $C$ denote this plane curve and $e=C_u/p_0$. Its true material angular curvature $a=|e_u|=p_0/\rho_B>1/5.14>v_B$. Put $g=e_u/a$, $b_D=e\times g$, $L=\sqrt{a^2-v_B^2}$ and set
$$
 T=-v_B g/a+L b_D/a,\qquad N=T\times e,\qquad m=T_u\cdot N/p_0 .
$$
The sign of $b_D$ is upward. These formulas enforce the complete angular frame equations, and the flat-side radial curvature is $n=p_0m^2/L$. The exact straight-generator development of these data uses only smooth derivatives, square roots and the positive material inverse Jacobian. At the initial latitude this Jacobian is one, $L>0$ around the compact circle, and $T\cdot e_z=L/a>0$. The straight development is therefore regular on a positive full angular strip. It is embedded for small width: at the initial curve $(u,t)\mapsto(\text{nearby horizontal foot on }C,\text{height})$ has invertible derivative, angular degree one and increasing height at fixed foot. Compactness preserves all three properties on a sufficiently small strip. This also applies to the matching inner side below. On the constant high sectors the formulas give $m=0$, and $T,N$ and all two-jets coincide with the explicit physical circle formula.

## Smooth backward evolution from the flat latitude

Analyticity of the circle is unnecessary for the present finite-order cutoff. The following local argument applies to any smooth periodic Darboux entrance with $L>0$ that meets the flat cone's angular frame equations. Write $s=B-t$ in the negative side. The cutoff above has
$$
 q(B-s)=s^3 a_*(s),\qquad a_*\in C^\infty,\quad a_*(0)>0.
$$
Indeed $1-S(1-y)=10y^3-15y^4+6y^5$ for the quintic smoothstep and $y=s/d$. The square root divided by the smooth positive $\sqrt p$ has the asserted one-sided form.

We use the genuine Lagrange variables $y(x,0)=x$, $V=-m/L$, $P=1/L$, $G=L y_x$, and $Q=qP$. Put $k_0=v/p,\ c=pv$. In this reversed clock the three equations for $P,V,G$ are
$$
 P_s=-G^{-1}V_x+c(V^2-q^2P^2)P,\quad
 V_s=-q^2G^{-1}P_x+(2k_0+c(V^2-q^2P^2))V,\quad
 G_s=-c(V^2-q^2P^2)G .
$$
Their initial values are smooth and $G_0>0,P_0>0,\ G_0P_0=1$. Although this displayed system is nonsingular, its principal matrix is not symmetrically coercive at $s=0$. For existence write $U=(Q,V,G)$ instead. Its only nonzero spatial principal entries are the equal off-diagonals $-q/G$ in the first two rows. Its only singular source is $(q_s/q)Q=(3/s+a_*'/a_*)Q$ in the first row.

Fix $m_0=4$. Recursively use the nonsingular equations to construct the time Taylor polynomials $(\widehat P,\widehat V,\widehat G)$ through degree four at zero, starting with the actual initial functions. Each next coefficient is determined by known coefficients and their spatial derivatives. Their equation residual is $O(s^4)$ in every finite spatial Sobolev norm. Set $\widehat U=(q\widehat P,\widehat V,\widehat G)$. Its first-row residual is $q\,O(s^4)$ and its other residuals are $O(s^4)$. Work on a short interval where $\widehat G$ and $\widehat P$ stay strictly positive.

For $\delta>0$ solve the ordinary periodic symmetric hyperbolic system from $U(\delta)=\widehat U(\delta)$. Set $Z=(U-\widehat U)/s^4$. Its singular multiplication matrix is exactly
$$
 s^{-1}\operatorname{diag}(-1,-4,-4).
$$
It is spatially constant and dissipative at every derivative order. Terms from changing the principal coefficient are bounded zero-order functions of $Z$ times the prescribed $\widehat U_x$, because $[G^{-1}-\widehat G^{-1}]/s^4=-Z_G/(G\widehat G)$. The residual divided by $s^4$ and the remaining source differences are bounded and smooth on any fixed norm ball with $G$ bounded below. The principal coefficient for $Z$ stays symmetric.

Differentiate through order three in $x$, pair with the same derivative of $Z$ and integrate on the circle. Integrating the leading symmetric term by parts costs at most its spatial Lipschitz norm times the squared energy; the commutators and regular source terms give the ordinary product estimates on the fixed ball. Dropping the nonpositive singular term yields $\partial_s\|Z\|_{H^3}\le C(1+\|Z\|_{H^3})$ there with $C$ independent of $\delta$. Starting from zero, $Z=O(s)$ and the ball and positivity are maintained for a common positive interval. At every higher finite order the same calculation, using the bounded $H^3$ norm for coefficients and their first derivatives and the higher smooth norms of the prescribed polynomial, bounds the high energy by a linear Gronwall inequality on the same interval. Thus $\|Z\|_{H^j}\le C_j s$ for every $j$. The standard local symmetric hyperbolic continuation theorem is used only at strictly positive $s$.

These estimates also bound $Z_s$ on one lower spatial norm since $Z/s$ is bounded. Extend $Z$ by zero before $\delta$ and extract a common limit in every lower norm by compactness. On $s>0$ it solves the equations. Recover $P=Q/q=\widehat P+O(s^2)$ in every fixed spatial norm. The nonsingular equations now extend $P,V,G$ continuously with continuous first derivatives to zero. Repeated differentiation in those same equations gives one-sided smoothness. A second smooth solution has the same Taylor coefficients from the nonsingular recursion. The difference divided by $s^4$ tends to zero and its symmetric energy inequality with the same nonpositive singular part proves uniqueness by taking the initial time to zero.

Integrate $y_s=-V$. Both $y_x$ and $GP$ have derivative $-V_x$ and initial value one; after shortening the interval they are positive. Thus the inverse material map exists on the whole circle. Recover $\ell=1/(pP),m=-V/P,n=p(V^2/P-q^2P)$. These fields satisfy Gauss and both Codazzi equations, with exactly the prescribed entrance values. The flat Gauss–Weingarten connection develops the same marked position and frame. Its identity monodromy persists from the closed initial frame and curve. The radial derivatives at $B$ on both sides are $X_t=T,\ X_{tt}=nN$, and $X_{tu}=v e+p mN$; the remaining derivatives follow from $C_u$ and its derivative. This gives a single $C^2$ immersion through the seam.

Finally, on the two high sectors the circular solution has the same terminal data as this development. The same uniqueness argument localizes: use a compact subarc and move its boundary inwards faster than the bounded symmetric characteristic speed $q/G$ of the reversed Lagrange system. The top-order boundary energy is outgoing, and both sectors retain an open interior for small $s$. The coordinates $y$ then agree by their scalar ODE. This is actual agreement with the physical incoming circular surface on an open overlap. Away from the two sectors the smooth new inlet has its own data. Its continuation back to the complete original waist, extension to a polar cap, and a thick global closed family require further construction.
