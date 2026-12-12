# R1049. One closed field fixes the whole nonround inside and has both angle-containing Gram entries exactly everywhere

We use the same finite $C^2$ fourteen-chart reference torus, the same $g_0$, and the same full marked nose orbit as in R1034. The field below consists of strong-$C^2$-continuous embeddings, with fixed open grip of diameter at least 6.20 and whole-image held displacement above 6.09, while $D_0<29.66$. The end is genuinely different modulo the full Euclidean group. Both angle-containing metric entries are exact on the entire torus, including both sides of all fourteen chart seams. All three are exact outside two explicit inside regions. The remaining entry has a quantitative obstruction in the circular class. The construction gives positive uniform reach, without certifying the specified $.03D_0$. It retains the complete open statuses of the target precision and same-input refinement.

## Why the previous prescribed waist had to change

Write $R=1.55,r=.91,d=.265$, $z_0=3.10$, $z_e=8.20$. The reference inner waist is $C_1(s)\times[-z_0,z_0]$, where $s\bmod2\pi R$, with $C_1(s)=c+r e^{-is/r}$ on $|s|<.15$, in complex horizontal coordinates. Immediately above the waist it is $(C_b(s),z_0+x)$, $b=1-S(x/1.47)$, $S(v)=10v^3-15v^4+6v^5$. At $s=0$ the left plane normal is $e_x$, and the outward sign convention in the following calculation simply uses this fixed normal. With $V_*=\partial_b C_b(0)|_{1}$, R1040's direct first/second-form calculation gives
\[
 K(0,z_0+x)=-60(-1/r)(V_*\cdot e_x)x/1.47^3+O(x^2).
\]
The expansion uses only the $b$-polynomial at the given angular station. In particular zero is an actual finite angular knot, where both spatial derivatives used by Gauss agree across the two sides.

Here the coefficient $V_*\cdot e_x$ is strictly positive for the real finite source. We give a bound to fix its sign. Put $E<.88,A=R^{-1}+r^{-1}$, and let $\delta$ be the odd, compactly supported angular perturbation of R1034; on $0<s<E$ it is negative, on $[0,.15]$ it is $-As$. The original arc tangent is $T_0=-i e^{is/R}$. At the central knot the $x$ component of the $b$-differentiated velocity is odd, and the centered primitive there equals minus its integral over the positive half of the centered half-period. Thus one has
\[
 (V_*)_x=-\int_0^{\pi R/2}\delta(s)\cos(s/R+\delta(s))\,ds
\]
for the ideal analytic primitive. In the finite formula the same statement holds with the following errors; alternatively take the positive 14-point sums as the starting formula, eliminating any approximation of $\delta''$. For $C_b=(1-b^9)C_0+b^9 C_1+\sum_{j=1}^8(b^j-b^9)I_j$, its derivative at one is $9(C_1-C_0)+\sum(j-9)I_j$. At every shared quadrature node the horizontal velocity from this expression differs from $\Re(i\delta T_0e^{i\delta})$ by less than $10^{-7}$: expand the exponential, bounding the remainder by $\sum_{j\ge9} j(.32)^j/j!<10^{-8}$, and use the fact that the first omitted term with multiplier $j-9$ vanishes. Some $C_0,C_1$ increments use exact circular means instead of that quadrature. For a circle with unit speed and $|\kappa|\le1.1$ its velocity has second derivative of norm at most $1.21$. Subtracting the affine jet at the cell midpoint bounds the mean error by $1.21h^2/4$ on a cell of width $h\le.00952$, using positivity and symmetry of the rule. For the $C_1$ constant positive-curvature segments $1/R+.42<1.1$ as required; the $1/r$ segments also satisfy it. Both corrections combined on the total length $\pi R/2$ and multiplied by nine cost less than .0013. Contributions to the positive quadrature for $-\delta\cos(s/R+\delta)$ are nonnegative: on its support $|s/R+\delta|<.89$. Cells contained in $[.05,.15]$ cover length greater than .08 and on them $-\delta\ge.05A>.087,\ \cos(s/r)>.98$. They alone give more than .0068. Thus $(V_*)_x>0$ even for the finite target.

Consequently some true positive-$K$ open region meets the waist at this material address. For a path of exact $C^2$ isometries from $F_0$, orient its normals continuously in material and time. On any point in a connected small positive-$K$ rectangle just above this address the two eigenvalues of the second form cannot change sign. Taking the limit to the lip, the sign of its angular curvature can become zero, but cannot reverse from the original sign. This conclusion also follows along the fixed material ray $s=0,\ x>0$ only, by continuity. In the R1047 prescribed flat waist the new station is $\psi=\ell^{-1}(\ell(0)-.265)$, $\ell' = |C_1'|\in(.683,1.317)$, so $.201<-\psi<.389$. This entire interval is in the exact constant positive-curvature arc of $C_1$: it lies after the .15+.032 switch and before the end of its constant slope $+.42$ of length $[A(.15+.016)-.42(.032)]/.42>.65$. The vertical generator and the increasing angular label keep the orientation of the waist normal fixed, while its signed angular curvature changes from $-1/r$ to $1/R+.42$. This rules out an exact full inside continuation with the R1047 full waist prescribed, independently of either cap and of any meridian solver. A $C^0$ tolerance on the metric alone gives no such direct sign transfer. The freely represented waist of run 128 is not prescribed by this argument.

## New actual boundary data and geometry of the two round inside paths

Keep the complete original physical inner waist and **both** nonround $1.47$-high transitions fixed pointwise in world coordinates. Hereafter $z_*=3.10+1.47=4.57,\ W=3.63$. Above $z_*$ the original inner wall has round horizontal slices of radius
\[
 \rho=R+.455\cdot64v^3(1-v)^3,\qquad v=(z-z_*)/W.
\]
Then comes the actual finite inner quarter with center height $z_e+a(v)$, radius $R+d(v)$, rise/run of R1047. Its endpoint $\rho_e=R+V,\ Z=z_e+V$ has $.973<V<1.116$. Lower material pieces are reflected. Let $n(\theta)=(\cos\theta,\sin\theta)$ be the original horizontal label, $\theta=\pi+s/R$. Use the R1040 exterior motion
\[
 N_t(x)=R_{\gamma(t)}x+a_t,\qquad \gamma(t)=\arg q_t-\arg q,\qquad
 a_t=(|q_t|-|q|)\widehat q_t .
\]
Here $q=(p(\sin\beta,-\cos\beta),0)$ is the marked nose,
$q_t=R_{-\beta t}q+(c_x(1-\cos\alpha t),c_x\sin\alpha t)$,
$\beta=.265(1/R+1/r)\in(.462,.463)$, $\alpha=.265/r<.292$, $-2.81<c_x<0$. On three-space $N_t$ fixes the height coordinate. R1040 proved $|a_t|<.46,\ |q|>16$; the perturbation of $R_{-\beta t}q$ has size $<.821t$, so its angle differs by at most $\arcsin(.821t/16)<.052t$. Thus $-.516t<\gamma(t)<-.410t$ for $t>0$, with its continuous smooth lift starting from zero. The entire exterior, its two rounded shoulders and the two complete original planar cap annuli now move by this same true rigid transformation. The edges to be joined are the whole fixed circle $(R n,z_*)$ and the whole marked circle $N_t(\rho_e n,Z)$, together with their true tangents and jets. We do not prescribe the incompatible sliding inner waist.

There is genuine initial radial length between these two ends: the round bow alone has length at least $2\sqrt{(W/2)^2+.455^2}>3.742$, by passing through its actual middle. Adding the quarter gives $L>5.374$. Their chord has horizontal length at most
\[
 |a_t|+\sqrt{V^2+2R(R+V)(1-\cos\gamma)}<1.99 ,
\]
and height difference $\le3.63+1.116=4.746$, hence full length $<5.15$. The construction below imposes the two angular metric equations with the complete end frames instead of using this necessary length inequality to infer an extension.

## The translated bow and the actual complete-frame holonomy

For any family of oriented unit plane normals $B(u)$, parallel-transport $E_1,E_2$ in $B^\perp$ by $E_j'=-(B'\cdot E_j)B$, starting at the two world horizontal coordinate vectors. Put $e=E_1\cos\theta+E_2\sin\theta,\ e_\perp=-E_1\sin\theta+E_2\cos\theta$. For $c'=\sigma B$ use the one physical formula
\[
 F(\theta,u)=c(u)+\rho_0(u)e(\theta,u),\qquad
 F_\theta=\rho_0 e_\perp,\quad
 F_u=\rho_0'e+[\sigma-\rho_0 B'\cdot e]B.                     \tag{1}
\]
In particular the exact original two entries are $\rho_0^2,0$, regardless of the bend, for any of the actual radial coordinates used below.

On the upper bow take $u=z$, $p(z)=140v^3(1-v)^3/W$ and $C(z)=a_t\int_{z_*}^z p(w)\,dw$. Let $c=(C(z),z),\ B=(a_t p(z),1)/\sqrt{1+|a_t p(z)|^2}$. The integral of $p$ over the whole bow is one. Its value and its first two derivatives vanish at both ends. The entire normal path lies on a single great meridian of the sphere, returns along it, and parallel transport thus has exactly zero net rotation. When $a_t=0$ take the constant normal; smooth dependence follows either from the displayed formula and the linear ODE or by rotation in the fixed meridian plane with its continuous zero limit. At the top of the bow the marked circles and full two-jets are the original circles translated by $a_t$, with no yaw. At the bottom they are the fixed original ones. Here $\rho_0$ is exactly the original $R+.455\cdot64v^3(1-v)^3$. All its transverse derivatives match the actual original up to order two at both borders.

On the upper inner quarter use $u=v$, $c_z=z_e+a(v)$, $\rho_0=R+d(v)$. Use $B=e_z$ until $v_0=.80$, and again after $v_1=.92$. In the intervening open segment $a$ increases strictly: $\alpha(v)\le\pi v/2+.042$ and $|a'-Q\cos\alpha|<.008$ give a positive lower bound up to $v=.92$. Parametrize this segment by the normalized height $h=(a(v)-a(v_0))/(a(v_1)-a(v_0))$. On its first half make a spherical loop from north to latitude of colatitude
\[
 \lambda(t)=\arccos\!\left(1-\frac{|\gamma(t)|}{4\pi}\right).
\]
Travel down a fixed meridian, traverse that latitude once with decreasing azimuth, then return up the original meridian. Allocate equal parameter thirds to these three legs and run each increment using the quintic $S$, so $B,B',B''$ all match at the ends and corners, with both derivatives zero there. On the second half repeat the **entire normal path**, rotated through $\pi$ about the north axis and with the same parametrization. In world coordinates $B_z\ge1-.516/(4\pi)>.9589,\ |B_h|<.285$; all normals are taken from this one path, including on both actual straight-to-curved seams. For the center use
\[
 c_h(v)=a_t+\int_{v_0}^v a'(w)\,B_h(w)/B_z(w)\,dw
\]
on the active interval, and $c_h=a_t$ elsewhere. The horizontal contribution of the second loop is exactly minus that of the first, because the normal path was matched in the actual **height** parameter and not in a nominal angle clock. Thus the center closes its marked lateral transfer, $c'=(a'/B_z)B$ everywhere on the quarter. Both endpoint horizontal positions are the actual $a_t$.

On the sphere the two transported axes at the endpoint rotate by $-4\pi(1-\cos\lambda)=\gamma$. To check the sign, in the usual colatitude/azimuth frame the parallel angle has derivative $-\cos(\lambda)\phi'$ on a latitude and does not change on a meridian of constant azimuth. At north the coordinate frame itself has accumulated the azimuth increment. Each decreasing full turn therefore gives $-2\pi(1-\cos\lambda)$ modulo $2\pi$, with the continuous branch selected at $t=0$. Rotating the second loop about north conjugates its end rotation by a planar rotation, with the same net angle. The complete final $E_1,E_2$ and all marked angles consequently agree with $N_t$ on the flat cap; its derivative and second derivative agree as well, since $B=e_z$ and the frame is constant on a genuine terminal subinterval. At the initial end the translated original quarter similarly agrees with the true moved bow. Reflection in height constructs the lower field, including all of its lower signed material derivatives. At $t=0$ all loops collapse, the centers return to the original verticals and the whole map is the exact original. The actual normal coordinates, their first two material derivatives and the parallel frame and its first two derivatives converge uniformly as $\lambda\downarrow0$: in the latitude leg every angular derivative of the horizontal coordinates carries a $\sin\lambda$, and in the meridian legs the first two derivatives carry $\lambda$ or $\lambda^2$. This proves strong $C^2$ continuity at zero despite the square root in the phase; positive phases and both matching seams are immediate from the explicit formulas.

## Whole embedding, including the two full mixed regions and remote pairs

The bow consists of regular, mutually disjoint circles. For a possible common physical horizontal coordinate $X$, its point in the full plane perpendicular to $B(z)$ must have physical vertical coordinate
\[
 Z_X(z)=z-a_t p(z)\cdot (X-C(z)).
\]
Here $a_tp(z)$ denotes a horizontal vector. At a circle $|X-C(z)|\le2.005$. Between two proposed labels of intersection the centers lie on the same segment of length $<.46$, so throughout their interval $|X-C(z)|<2.465$. For the actual polynomial, $|a_t p'|<.27$: the maximum of $|v^2(1-v)^2(1-2v)|$ is $1/(25\sqrt5)$, and $420(.46)/(25\sqrt5\,W^2)<.27$. Hence
\[
 Z_X'=1+|a_t p|^2-(a_t p')\cdot(X-C(z))>1-.27(2.465)>0 .
\]
Both labels cannot yield the same point. Locally the same derivative implies transversality and regularity of the swept circles; each individual circle is regular. Since $a_tp=0$ at either end and its derivative is bounded by .27, the physical vertical drift $|Z_X-z|$ on a circle is $<2.005(.27)\min(z-z_*,z_e-z)$. Thus all interior bow points lie **strictly within** the upper slab $z_*<Z_X<z_e$, separate from the nonround fixed inner transition and its reflection.

In the active quarter, the full Euclidean spheres with centers $c(v)$ and radii $\rho_0(v)$ are strictly nested. Indeed the actual finite run satisfies $d'>|a'|/B_z$ on $[.80,.92]$, by $|\alpha-\pi v/2|<.042$, $Q=1.64$, and the error $<.008$ in each velocity. This strict inequality continues on $[.92,1]$ where $B_z=1$, even allowing a small negative finite $a'$ very near one. The triangle inequality integrated between two distinct parameters gives $|c(v_2)-c(v_1)|<\rho_0(v_2)-\rho_0(v_1)$. Each marked circle lies on its own sphere boundary; also $\rho_0'>0$ gives regularity in (1) regardless of angular normal speed. Every active point has physical height $>z_e$: the vertical circle excursion is at most $(R+V)(.285)<.761$, while
\[
 a(.80)\ \ge\ (2Q/\pi)[\sin(.80\pi/2+.042)-\sin(.042)]-.008(.80)>.94 .
\]
At earlier $v$ the ordinary translated reference quarter also lies strictly above $z_e$ except at its initial seam, by R1034. Thus none of the full bow intersects even the lowest point of the tilted circles. The lower part has the reflected separation.

For clarity the complete unchanged part $v<v_0$ of the quarter fits **inside** the first sphere at $v_0$, apart from its common boundary. They have the same horizontal center $a_t$; the required inequality is
\[
 (R+d(v))^2+(a(.80)-a(v))^2<(R+d(.80))^2 .
\]
On $[.55,.80)$, $d'>|a'|>0$ since $\alpha\ge\pi(.55)/2-.042$ and the strict sine–cosine difference exceeds the two finite errors. The integrated center inequality proves the claim there. Between .55 and .80 the run increases by more than .298, and between .30 and .55 it increases by more than .168 (use the lower bound $Q\sin(\pi v/2-.042)-.008$ at each left endpoint). At $v\le.30$, an extremely small initial reversal of $d$ is harmless: on $[.04,.30]$ the intended $\alpha$ at .04 is $(\pi/1.90)(.05)(.8^3-.8^4/2)>.025$, hence $d'>0$. On $[0,.04]$ the upper bound from the intended increasing sine and .008 gives $d(v)<.004$; on $[.15,.30]$ the run increases by $>.045$, and on $[0,.15]$ the negative derivative can cost at most $.008(.15)$, so $d(.30)>.04$. Thus $d(.80)-d(v)>.466$ at these early stations. Multiplying by $2R+d(.80)+d(v)>3.10$ (using $d(v)>-.05,\ d(.80)>.466-.05$) gives more than 1.44, larger than $(V+.05)^2<1.36$. Here $0\le a(v)\le V+.05$. For $.30\le v\le.55$ the increase to .80 is $>.298$, and $a(v)>.42$ by integrating the finite lower rise on $[0,.30]$ and positivity thereafter to .55. Accordingly $(a(.80)-a(v))^2<(1.166-.42)^2<.56$, while $.298(2R+d(.80)+d(v))>.92$. This gives the asserted inclusion over the whole early quarter. Together with strict nesting afterwards it excludes every early/active/late cross-pair, even when the circles cease to be horizontal.

The translated bow has horizontal distance to $a_t$ at most $2.005+.46$, the fixed waist and nonround parts have distance $<1.90+.46$, and the complete quarter is inside the terminal sphere of radius $\rho_e$ except at its own cap seam. In particular the inside lies strictly inside the horizontal cylinder of radius $\rho_e>2.523$ about $a_t$ except at its two terminal circles. The two moved cap annuli are outside that same cylinder apart from their inner lips. All other outer parts have larger horizontal support around $a_t$, with minimum radius at least $B-V>3.18$ by the convex parallel-curve description (or by support of the original disk of radius $B-d$). These rigid exterior pieces remain mutually embedded. This accounts for all material pairs and all true seams. On the cap and on the fixed pieces the old immersion and the open joining collars provide regular coordinates. Thus every complete closed material map is an embedding. Compactness in the strong $C^2$ topology gives one positive all-phase reach: uniform finite regular graph charts control the normal projection of near chords by $C|\mathrm{chord}|^2$, and away from their diagonals the chord minimum is positive by compactness and injectivity. The argument assigns no sharp or fine-grid radius to the rotating active part.

## Full-image displacement, quotient shape, and the actual scalar still owed

The original open grip stays fixed pointwise and has diameter at least $2z_0=6.20>.2D_0$. Our whole exterior sends the original nose exactly to $q_t$. Its final support excess above **all** original Cartesian points in the $-e_y$ direction is $>6.09>.2D_0$ by R1034. Only these true original quantities enter the comparison.

The end cannot be congruent even by an orientation-reversing motion. In the initial surface only its two cap planes contain an open material patch. To see this, a nonhorizontal plane cutting a chart of varying height in a planar open patch would cut its regular horizontal sections in straight segments over an open height interval. The round and the strictly convex outer sections rule this out. In the nonround transition a fixed nonzero horizontal linear functional would annihilate $C_b'(s)$ for an interval of both $s$ and $b$; polynomial dependence on $b$ would then give the same at $b=0$, on the true nondegenerate circle. On the $C_1$ waist none of its circular cells has zero curvature. A polynomial transition cell containing any straight segment would lie entirely on one line, forcing the exact endpoint accelerations normal to the tangent to vanish at both ends; the prescribed monotone angular-slope switch has at most one zero of its curvature. The finite joins have empty chart interior. Finally none of the variable-height profiles is constant on an open radial interval except at the actual cap. Thus the assertion about initial planar patches holds.

The final surface has both true planar cap annuli in the horizontal planes $z=\pm Z$. An inverse congruence would therefore identify their distinct planes with the two initial ones, preserve the horizontal directions and take the middle plane to itself. In that plane the bounded inner oval and enclosing outer oval are individually recognized by their nesting. The inner oval is the unchanged $C_1$; its one center of central symmetry is the origin. Its only maximal negative circular arcs of curvature $-1/r$ are the original two concave arcs with midpoint radii on the horizontal $x$ axis (as in R1034; a nonconstant polynomial cell cannot lie on a positive-radius circle on an interval). Hence any preserving planar orthogonal map carries the unoriented $x$ axis to itself. The outer oval initially has its unique major-axis direction along that line; indeed its width function is $2B+l\sqrt{n_x^2+\epsilon^2 n_y^2}$. Its final major-axis direction is rotated through $\gamma(1)\in(-.516,-.410)$. This contradicts such a congruence. Boundedness of translations for isometries with vanishing compact-image distance, and compactness of $O(3)$, give positive quotient separation.

Finally (1) identifies the whole outstanding metric exactly in either radial coordinate:
\[
 g_{uu}-g^0_{uu}=[\sigma-\rho_0 B'\cdot e]^2-(z_{\rm orig}')^2 .
\]
In the bow $z_{\rm orig}'=1$ and $c'=(a_tp,1)$; in the quarter it is the actual $a'$. The formula applies in world coordinates on the lower material piece by reflection. It also proves a strict tolerance obstacle if one retains the two exact angular entries together with circular transverse sections and the two complete differential end frames. In fact exact $g_{\theta\theta}=\rho_0^2$ forces a circle of radius $\rho_0$ with angle $\theta$ plus a common phase (the degree is one, by starting at the reference). Exact $g_{\theta u}=0$ then forces $c'\parallel B$ and zero axial spin of the angular frame: take the mean and the first sine/cosine coefficients of that entry divided by $\rho_0$. Thus (1) covers the entire such class, without a restricted ODE ansatz.

If $|g_{uu}-g^0_{uu}|\le\varepsilon g^0_{uu}$, at every $u$ the oscillation in the squared bracket is at most $2\varepsilon g^0_{uu}$. A direction with $B'\cdot e=0$ realizes $\sigma^2$; the choice with opposite sign to $\sigma$ realizes $(|\sigma|+\rho_0 |B'|)^2$. Therefore
\[
 \rho_0|B'|\le\sqrt{2\varepsilon}\sqrt{g^0_{uu}},\qquad
 2\sin(|\gamma(1)|/2)\le \int |E_1'|\,du\le\int|B'|\,du
 \le \sqrt{2\varepsilon}\,L/\min\rho_0 .
\]
The original material length satisfies $L\le W+2(.455)+1.648<6.19$, by the total horizontal variation of the bow, and $\min\rho_0>1.50$. Since $|\gamma(1)|>.410$, this requires $\varepsilon>.0048$. It already exceeds the allowable $10^{-6}$ by several orders. This lower bound uses the two exact angular equations and the circular marked-plane architecture; it does not apply to three freely varying Cartesian components, or assume derivative bounds for a small $C^0$ metric perturbation. An exactly metric future completion of these end conditions must release circular cross-sections somewhere. The original closed torus, its true full initial metric, all-phase embeddedness of this comparison, and its full-image held displacement are independent of that unresolved completion. No run or numerical convergence is inferred.
