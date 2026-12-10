# R1586. A short closed mirror sphere with a global fourth isometric jet and a macroscopic finite cylinder bend

**Status: proved** for the complete initial embeddings, a macroscopic finite isometry on their cylinder and two shoulders, and a global second isometric jet. On a second explicitly specified matched family the last section also proves a global fourth isometric jet on one and the same thick initial sphere. The $>.614$ material displacement belongs to the prescribed finite waist path. The global polynomial jet allows the waist acceleration to be chosen by the complete end problem and is certified only near its initial state. A single finite closed extension joining these data remains open.

## A matched circular reference and its two angular equations

Use a world height coordinate $z$, unit angular material variable $q$ of period $2\pi$, and $F=(r(z)e_r,z)$. On the upper hemisphere insert the cylinder of radius one and height $d=3/40$ above $z=0$ and reflect to make the lower half. The pole is regular and the radius is positive away from the two poles. With
$$
 V=(a e_r\cos jq+b e_\theta\sin jq,\ f\cos jq)
$$
the three zero strains give $b=-a/j$, $j^2 f=-ra'-(j^2-1)r'a$ and $r'a'+f'=0$. Thus
$$
 a''+(j^2-1)(r''/r)a=0.
$$
Primes in these equations denote derivatives in physical $z$. At the middle $a'=0$, and $f=0$ throughout a circular cylindrical segment on which $a$ is constant. At a positive-curvature ellipsoidal end $x=(z-c)/H$, $r=R\sqrt{1-x^2}$, the regular angular solution is proportional to $r\exp(-j\operatorname{atanh}x)$. The other independent solution uses $+j$. The regular branch gives horizontal components of order $r^{j+1}$ and the vertical component of order $r^j$, smooth in Cartesian coordinates at the pole. This follows also from $\exp(-\operatorname{atanh}x)=r/[R(1+x)]$ and the displayed formula for $f$.

First allow a piecewise $C^1$ model between the cylinder and the ellipsoid. Set $k=7/5$, $u=1/2$, $y=k(z-d)$, and on $0\le y\le u$ take $r=\cosh y$. The even $j=2$ solution is $a=\cos(\sqrt3 y)$. Put $x_j=-h$,
$$
 h=\frac{2}{1+\sqrt3\tan(\sqrt3 u)/\tanh u},\qquad
 H=\frac{h}{k\tanh u(1-h^2)},\quad R=\frac{\cosh u}{\sqrt{1-h^2}},\quad
 c=d+u/k+Hh .
$$
The ellipsoid starts at $x=-h$. These formulas match $r,r'$ and both data of $a$ up to a common normalization. In fact the ratio of the logarithmic derivatives of the outer regular $a$ and $r$ there is $1+2/x_j$, and the inner ratio is $-\sqrt3\tan(\sqrt3u)/\tanh u$.

Here is a fixed positive-width smoothing that can be chosen arbitrarily close to this model. Use dimensionless height $y$ and $Q=r_{yy}/r$. On $[0,\eta]$ raise $Q$ from zero to one by $3v^2-2v^3$, $v=y/\eta$. Keep $Q=1$ up to $y=u$, then on $[u,u+\eta]$ interpolate from one to $-J$ by the same polynomial, with a scalar $J>0$. Integrate $r_{yy}=Qr$ and $a_{yy}=-3Qa$ from $r=a=1$, $r_y=a_y=0$. At the exit write $g=r_y/r$ and $b=a_y/a$. The equation
$$
 b-g+2\sqrt J=0
$$
selects an actual ellipsoid. Indeed its initial coordinate is $x_e=-g/\sqrt J$, $H=[k\sqrt J(1-x_e^2)]^{-1}$, $R=r_e/\sqrt{1-x_e^2}$ and $c=d+(u+\eta)/k-Hx_e$. These match $r,r',r''$ and the regular $j=2$ solution. For $\eta=0$ the first two terms are independent of $J$ and the derivative of the last term is $1/\sqrt J$. The transfer through each rescaled fixed unit interval depends smoothly on $(\eta,J)$ up to $\eta=0$ by its integral equation. The implicit function theorem supplies $J(\eta)>0$ for every sufficiently small positive $\eta$. Then $-1<x_e<0$ and $a_e>0$. Fix any such $\eta$ in the strict geometric ranges below. This gives an actual closed $C^2$ embedded surface with a global $C^2$ first field. At the joins $f'=-r'a'$ gives the required continuous second derivative. The curve is analytic on the cap side of its cylinder boundary. The reflected world field is horizontal-even and vertical-odd across the middle.

The regular $j=4$ homogeneous pole line does not satisfy the middle symmetry condition. In the zero-width model the middle-Neumann line is $a_4=\cos(\sqrt{15}y)$; at $y=1/2$ its value and derivative are both negative. Its logarithmic derivative is positive. The regular outer pole line has logarithmic derivative $-k(4+x_e)\sqrt J<0$ at the join. The strict mismatch persists for all sufficiently small $\eta$.

## Diameter and exact initial reach

For elementary outward bounds one can use $.462<\tanh(1/2)<.463$, $\cosh(1/2)<1.128$, $1.17<\tan(\sqrt3/2)<1.19$ and $1.732<\sqrt3<1.733$. For example expand sine and cosine through degrees 7 and 8 with the alternating next terms, and use the exponential series for $e^{1/2}$ through degree 8 with tail less than twice its first omitted term. They give $.365<h<.373$, $.65<H<.672$, $1.20<R<1.22$ and $0<c<.69$ in the zero-width model (the lower bound $H>.65$ follows already from $h> .3658$ from the stated inputs). The positive radius sphere lies in the ball whose squared radius on the elliptical part is at most
$$
 R^2\left(1+\frac{c^2}{R^2-H^2}\right)
 < 1.22^2\left(1+\frac{.69^2}{1.20^2-.672^2}\right).
$$
The cylinder and inner shoulder have $r\le\cosh(1/2)$ and $z\le d+u/k$. Central symmetry therefore gives initial diameter $D_0<2.98$, also for sufficiently small positive $\eta$. The maximal absolute normal curvature on the ellipsoid is at most $\max(R/H^2,H/R^2,1/R)<2.89$. On the inner cosh piece it is at most $\max(k^2\cosh(1/2),1)<2.22$. The ramp curvatures stay within these bounds plus $o(1)$: on a shrinking transition the position and first derivative converge uniformly to their junction data, and $r''=k^2 Qr$ sweeps the interval between the two one-sided values, up to $o(1)$. Thus on the fixed smoothed sphere $C=\max|k_i|<3$.

For any $C^2$ embedded sphere of revolution of this type, $\operatorname{reach}=1/C$. Parametrize the right meridian by arclength $s$ from the lower to the upper pole, $(r_s,z_s)=(p,v)$ with $v>0$ at every internal point. For $|\tau|<1/C$ its signed parallel curve is $(r+\tau v,z-\tau p)$. Its derivative in $s$ is a positive scalar multiple of $(p,v)$. The first coordinate stays positive except at the poles because the azimuthal curvature has absolute value $v/r$. Each parallel therefore remains an embedded sphere with monotone height. At each common nonpolar height the derivative of its radius with respect to $\tau$ is $v+p^2/v=1/v>0$. The lower and upper pole heights move strictly outwards with increasing $\tau$, consistently with this nesting. Hence two distinct parallel spheres are disjoint. Every closest point on a closed surface is normal to the surface, so this proves the lower reach bound. The upper bound follows by the usual focal bound for $C^2$ submanifolds, or by the local chord-to-tangent-plane quotient tending to $1/|k_i|$. In particular the fixed initial sphere has reach $>1/3>.1D_0$.

## The finite hard motion and the whole second variation

Write $n(\theta)=(\cos\theta,\sin\theta)$, $T=n'$, $\delta=1/20$, and let $h_*(\theta)=1/3+\lambda\sqrt{\delta^2+\cos^2\theta}$ with its mean normalized to one. The resulting $\lambda$ is positive and strictly below $\pi/3$, since the mean of $|\cos\theta|$ is $2/\pi$. Let
$$
 h_t=(1-t^2)+t^2h_*+\tfrac3{10}t(1-t)^3\cos(2\theta),\qquad 0\le t\le1 .
$$
The curve $h_t n+h_t'T$ has perimeter $2\pi$. Its curvature radius $h_t+h_t''$ exceeds or equals $1/3$ throughout: the nonconstant square-root term has radius $\delta^2(1+\delta^2)/(\delta^2+\cos^2\theta)^{3/2}>0$, and $(2/3)(1-t^2)\ge .9t(1-t)^3$. Parametrize the curve by arclength $q$ measured from $\theta=0$. Its derivative at $t=0$ is $.30(e_r\cos2q-\tfrac12e_\theta\sin2q)$, by differentiating $dq=(h_t+h_t'')d\theta$. Thus its velocity is exactly $.30$ times the true global first field on the waist. Its product with $-d\le z\le d$ has the same material metric $dq^2+dz^2$ at every time. The minor-axis opposite marks remain the quarter and three-quarter arclength marks by the two reflections. Their distance changes from $2$ to $2(1/3+\lambda\delta)$. The triangle inequality for any ambient Euclidean registration gives material displacement at least $2/3-\pi/60>.614>.2D_0$. The convex waist curve has inward and outward normal tubes of every radius smaller than $1/3$: its signed parallels are again convex support curves of positive curvature radius, nested by their ordered support functions.

The original regular cap-side meridional metric is $ds^2+r(s)^2dq^2$, $s$ arclength starting at its waist. For the inward normal write $L=b_{ss}$, $M=b_{sq}$, $N=b_{qq}$. The analytic Cauchy data on this waist are the curvature $N>0$ of the finite planar unit-speed curve and $M=0$, with the initial meridional tangent vertical. Gauss and Codazzi give
$$
 L=(-rr''+M^2)/N,\qquad M_s=L_q-(r'/r)M,\qquad
 N_s=M_q+(r'/r)N+rr'L .
$$
Analytic Cauchy existence and uniqueness, compactness in $(q,t)$, and periodicity supply a common positive-width analytic solution for every $t$. Developing from the prescribed periodic position and frame gives a single-valued embedding on a sufficiently short shoulder: the flat frame connection preserves the prescribed return under transport to any other circle. At the waist $r'=r''=0$, $M=L=0$, so the full two-jet joins the finite cylinder. At $t=0$ uniqueness recovers the reference. Reflect the upper shoulder to get the lower one. These are exact common-metric finite physical bands. For any fixed $\tau<1/3$, shrinking their width gives an injective signed normal bundle through $|\mathrm{offset}|\le\tau$, uniformly in $t$. Indeed extend both shoulders to the full infinite reference cylinder over the same convex curve by cutting off the difference on a second interval of comparable width. The matching two-jets give $o(w^{2-j})$ bounds for derivatives of order $j\le2$ as the width $w$ shrinks, uniformly in the compact time interval. The extensions converge in $C^2$ to the finite-time family of infinite convex cylinders. Their normal maps are uniformly locally invertible on this signed subinterval, and far pairs in a fixed compact axial strip have a strictly positive separation. Outside the strip the maps are the original cylinders, and widely separated heights cannot collide. This proves the asserted ordered hard normal tube, in particular for $\tau=.30>.1D_0$.

The following second-order statement concerns the complete sphere, with the waist acceleration free. Write $F+tV+t^2W$ and use the full three linear metric equations for $W$ with known source $-dV^\top dV$. The forcing has only angular orders $0$ and $4$ by reflection and multiplication of the true $j=2$ field. With $Q,P,B$ the coefficients in $\langle F_q,W_q\rangle$, $\langle F_z,W_z\rangle$, $\langle F_q,W_z\rangle+\langle F_z,W_q\rangle$, respectively, their right sides are $-|V_q|^2/2,-|V_z|^2/2,-V_z\cdot V_q$. Use cosine for $P,Q$, sine for $B$. For $j=4$ the unknown $W=(a e_r\cos jq+b e_\theta\sin jq,f\cos jq)$ obeys
$$
 jb=Q/r-a,\qquad
 j^2f=E-ra'-(j^2-1)r'a,\qquad
 ra''+(j^2-1)r''a=E'-j^2 P,\qquad
 E=r(Q/r)'-r'Q/r-jB .
$$
A smooth particular solution exists on a disk around the elliptic pole. In Cartesian graph coordinates $(x,y,Z)$ put $U=W_{\rm horizontal}+f\nabla Z$. Then $\operatorname{sym}\nabla U=S+f\,\nabla^2Z$, where $S$ is the specified linear strain. The planar compatibility operator $\partial_{yy}S_{11}-2\partial_{xy}S_{12}+\partial_{xx}S_{22}$ annihilates symmetric gradients. The equation for $f$ is the elliptic linear equation $\operatorname{cof}(\nabla^2Z):\nabla^2f=-\operatorname{inc} S$. Solve a smooth Dirichlet problem on a smaller disk and integrate the compatible symmetric gradient there. Averaging the solution against the corresponding angular projection gives the required mode. Extend it through the remaining nonsingular meridian by the displayed ordinary equation. Its sole mirror condition is $f=0$ at the middle, equivalent there to $a'=0$ since $E=r'=0$. The nonresonance proved for $j=4$ makes the regular homogeneous pole solution a free correction with nonzero $f$ there. This solves that condition exactly. At order zero use the same local pole construction; the angular equation fixes $a=Q/r$, the axial equation gives $f'=P-r'a'$, and its additive constant enforces $f=0$ at the middle. The opposite hemisphere is the material mirror. All coefficients needed for the second derivatives are continuous across the two $C^2$ interfaces; in particular $E'$ differentiates the angular and mixed first-field products at most twice in $z$. This gives a global $C^2$ second isometric jet with all Gram errors $O(t^3)$ on the entire compact sphere. It leaves the physical curve's second acceleration free and need not equal that of the displayed finite support-function path.

A same-metric full closure extending the finite hard motion would also have noncongruent images: the only open zero-Gauss part of the smoothed reference is the circular cylinder of constant nonzero principal curvature, whereas the terminal open cylinder has varying nonzero principal curvature. The unconstrained second jet does not supply such a closure. The complete finite polar caps, their interactions with the hard parts at the required whole reach, and same-input refinement remain open.

## A complete fourth isometric jet on a short thick member

For this part set the intrinsic design in dimensionless height $y=kz$, use a central cylindrical half-width $.105/k$, an inner cosh segment of dimensionless length $u=21/50$, the same two ramps of positive dimensionless width $\eta$, and a scale $33/20\le k\le9/5$. Thus the cylinder, smoothed profile and elliptical polar cap belong to this family throughout the following argument. The earlier $u=1/2$ body is separate.

For any order write the three linear equations in the preceding section with prescribed $(P,B,Q)$. If $A$ is a homogeneous solution regular at the pole in a potentially resonant mode $j$, then
$$
 \left[A(a'-E/r)-A'a\right]'=-(A/r)'E-j^2AP/r .
$$
All derivatives here are in physical height. At the mirror middle the bracket vanishes for homogeneous symmetric boundary data $a'=E=A'=0$. At a regular pole it vanishes for every smooth particular solution and any homogeneous regular correction. In fact $A=O(r^{j+1})$, $A'=O(r^{j-1})$, $a=O(r^{j-1})$, $a'=O(r^{j-3})$, $E=O(r^{j-2})$. In Cartesian pole coordinates these latter bounds follow by contracting the smooth tensor source with $\partial_q=O(r)$ and $\partial_z=O(r^{-1})$ and extracting its $j$th angular harmonic. For $j\ge2$ this proves the endpoint assertion. The integral of the right side vanishes if and only if the regular-pole particular solution extends to the mirror condition. Indeed integrate its actual bracket from the pole to the middle, where $A(0)\ne0$. This is a single real solvability condition in the cosine sector. The angular reflection removes the independent sine sector on this constructed branch.

Choose $V_1=V$ as above, and choose the unique symmetric forced $V_2$ of orders 0 and 4 up to the irrelevant additive axial translation at order zero. At third order the only possible forcing harmonics are 2 and 6. In mode 2 the actual obstruction $I_3$ is
$$
 I_3=\int\left[(A/r)'E_3+4A P_3/r\right]\,dz,\qquad
 E_3=Q_3'-2r'Q_3/r-2B_3 .
$$
Here $P_3=-[V_{1,z}\cdot V_{2,z}]_2$, $Q_3=-[V_{1,q}\cdot V_{2,q}]_2$ use cosine coefficients and $B_3=-[V_{1,z}\cdot V_{2,q}+V_{2,z}\cdot V_{1,q}]_2$ uses the sine coefficient. The limit as $\eta\downarrow0$ can be evaluated on the entire piecewise analytic meridian. The limiting $r,r',A,A'$ are continuous, and $V_{1,z}$ is continuous by its first-order equations. For $V_2$ use the variables $(a,b_*)$, $b_*=a'-E/r$. Their equations are
$$
 a'= b_*+E/r,\qquad b_*'=-(j^2-1)(r''/r)a-j^2P/r+Er'/r^2 .
$$
Here $E$ differentiates only the angular source once. The transferred $V_2$ and its first derivatives therefore converge away from the pole and stay uniformly bounded under the shrinking ramps, by their integral equations and the nonzero mode-four matching coefficient. The source and its extracted $Q_3'$ in $I_3$ use only those first derivatives. On the elliptical polar piece the formulas below exhibit convergence of the whole integral through the actual pole as its parameters change. Thus $I_3$ is continuous in $(k,\eta)$ at both endpoint scales and continuous in $k$ for small positive $\eta$.

For transparency, use $w=(1-x)/(1+x)$ on the actual elliptical cap and let $A=\alpha r w$. Then $r=2R\sqrt w/(1+w)$. Write $a_4$ for the coefficient of $V_2$. Its complete regular family is
$$
 \frac{a_4}{r}=w^2\left[D+\frac{\alpha^2 R^2(w^2-15)}{80H^2w}\right].
$$
The complementary line is the free constant $D$. One derivation is to set $\xi=\operatorname{atanh}x$, $e=H E_4/R^2$, $Y=a_4/r$ and $T=Y_\xi-e+4Y$. Substitution in the true three equations gives
$$
 T_\xi=4T+4e-16H^2(1-x^2)P_4/R^2,\qquad Y_\xi=-4Y+e+T.
$$
Discard the singular pole line and integrate. The exact symbolic [pole driver](../scripts/r1586/elliptic_pole.py) checks both identities and prints the explicit remaining rational integrand in $w$. Its denominator is $320H^5(1+w)^2$, multiplied by a polynomial with an overall factor $w$. Hence its integral from $0$ to the join $w_e$ includes the pole. One may integrate the monomials exactly by
$$
 \int_0^{w_e}\frac{w^j}{(1+w)^2}\,dw
 =j\int_0^{w_e}\frac{w^{j-1}}{1+w}\,dw-\frac{w_e^j}{1+w_e},\qquad j\ge1 .
$$
The logarithmic primitive at degree zero gives the starting value.

The inner cylinder contributes zero to $I_3$. In the cosh piece let $v$ denote its dimensionless running coordinate, $\omega=\sqrt{15}$ and $S=b_*/k$. The forced mode-four oscillator has
$$
 a_{4,v}=S+g_1,\quad S_v=-15a_4+g_2,\quad
 g_1=\frac{E_4}{kr},\quad g_2=\frac{-16P_4/r+E_4r'/r^2}{k^2}.
$$
Start with $S(0)=0$. Its rotating-frame primitives are the integrals of $g_1\cos(\omega v)-g_2\sin(\omega v)/\omega$ and $g_1\sin(\omega v)+g_2\cos(\omega v)/\omega$. Matching the regular outer $T$ fixes $a_4(0)$ through a nonzero denominator, then fixes the actual $D$. The [directed interval driver](../scripts/r1586/interval.py) bounds these two primitives, every partial-cell primitive, and the full cubic integrand in boxes covering $0\le v\le21/50$. It checks finite ball values and performs strict sign comparisons on the actual Arb balls. The pole contribution uses the exact rational and logarithmic integrals above.

The two independent native endpoint jobs in run [48530520523](https://github.com/Rogerhu12/math-research-public/actions/runs/48530520523) gave
$$
 I_3(33/20,0)<0,\qquad I_3(9/5,0)>0 .
$$
In both cases 4096 boxes were inconclusive, and 16384 boxes gave the strict signs. Some short ball-display strings only print a symmetric outer container; the recorded signs use the underlying interval comparisons. The complete drivers, inputs, actual jobs and original output identities are in the associated ledger. It follows that for every sufficiently small *positive* ramp width there exists $k$ strictly between those endpoints with $I_3(k,\eta)=0$. This statement does not identify the numerical roots of the three separate positive-width exploratory runs as certified scalars.

For $u=.42$ the mode-six cosine and its derivative at the end of the limiting cosh piece are both negative because $\pi/2<\sqrt{35}\,u<\pi$. The logarithmic derivative there is positive, and the regular outer one is negative. The same sign separation applies to mode four. For eight, the directed scale endpoints give the internal logarithmic derivative between $-2.79$ and $-2.54$ and the outer one between $-13.25$ and $-12.14$. Both are exactly proportional to $k$ on the limiting family. The mismatches for 4, 6 and 8 therefore persist uniformly at every sufficiently small positive width. The cubic equation now yields a genuinely global third field of harmonics 2 and 6. At fourth order the forcing contains only 0, 4 and 8, since the lower chosen harmonics were $2$, then $0,4$, then $2,6$. Mode zero is solved by an axial primitive, and both other harmonics are nonresonant. The same local elliptic particular solution at the pole and the global transfer give a fourth global $C^2$ field. Across a join, $P$ and $B$ contain first vertical derivatives of the lower fields, and $Q$ uses angular derivatives alone. Hence $E=Q'-2r'Q/r-jB$ uses at most one vertical derivative of those fields. With each lower field $C^2$, both $P$ and $E$ are $C^1$ in $z$. The first-order system gives a continuously differentiable $b_*$ and $a'=b_*+E/r$ is continuously differentiable. The formula $f'=P-r'a'$ gives a continuous $f''$, and the angular coefficient $(Q/r-a)/j$ has the same regularity. Only finitely many angular derivatives occur in each harmonic. This establishes $C^2$ at every step of the fourth-order induction. The polynomial $F+\sum_{j=1}^4 t^jV_j$ consequently has all three Gram errors $O(t^5)$ uniformly on this closed sphere. It stays an embedding for sufficiently small $|t|$ by compact $C^1$ stability. The fifth-order resonance is a new condition.

The physical allocations hold on this same family. In the limiting case the directed meridian gives $1.1941<R<1.1942$, $.6883<H<.7511$, and $D_0<2.880$ throughout the scale interval. The last bound follows from the computed maximum $2.879942$ at the lower scale and the fact that every axial height decreases with $k$ at fixed transverse coordinate. The interior cosh curvature is at most $k^2$ because $\cosh v\le(1+k^2\sinh^2v)^{3/2}$ for $k\ge1$. The ellipse contributes at most $\max(R/H^2,H/R^2,1/R)<2.53$. The cylinder has curvature one. The same convex interpolation of the transition curvatures yields $D_0<2.90$, $C<3.26$ for all small positive widths, uniformly in $k$. Thus the actual initial normal tube exceeds $1/3.26>.1D_0$. The unit waist and the support-function movie above give the same $>.614$ diametrical displacement and a hard signed tube of radius $.30>.1D_0$. The finite shoulders and the global fourth jet are properties of the same initial metric, while their waist accelerations are independently specified. A common macroscopic closed movie with a quantitative whole moving tube still has to be constructed.

### One fixed positive transition

The transition width itself can be fixed explicitly at $\eta=3/500$. The [positive-width directed driver](../scripts/r1586/fixed_width_arb.py) uses $u=21/50$, the two original cubic ramps and the complete elliptical pole. On a rescaled ramp of width $\eta$, integration of $h_{vv}=\eta^2\lambda Q(v)h$ is a Volterra map of sup norm at most $\beta=4|\lambda|\eta^2/2<1$. For initial affine norm $C_*=|h(0)|+\eta|h_y(0)|$, the sum through the ninth Volterra iterate has remainder at most $C_*\beta^{10}/(1-\beta)$ and its $y$ derivative has remainder at most $4\eta|\lambda|C_*\beta^9/(1-\beta)$. All iterates are polynomials. This applies to the actual radius and primary and complementary lines. The signed endpoint bisection of $a_y/a-r_y/r+2\sqrt J$ encloses at least one matching $J$ in
$$
 .9355635038850075128 < J < .9355635038850075130 .
$$
This root is unique in the initial search bracket $[1/4,3]$. The two functions $a,r$ stay positive until the exit by Sturm comparison with $\cos(\sqrt3\,y)$, since respectively $3Q\le3$ and $-Q\le3$ over the length $.426$. On the last ramp write $L=h_y/h$ for either solution $h_{yy}=\lambda Qh$. Its derivative with respect to $J$ solves $(L_J)_y=\lambda Q_J-2L L_J$ from zero, and $Q_J=-(3v^2-2v^3)$. Thus $L_J>0$ for $a$ and $L_J<0$ for $r$ at the exit. The matching expression is strictly increasing. Fix this unique matching root. Variation of parameters now uses the two entire normalized complementary solutions $h,g$ with initial data $(1,0)$ and $(0,1)$. Their Wronskian is one. Replace the rotating primitives by the integrals of $g'g_1-gg_2$ and $-h'g_1+hg_2$. Bound every partial-cell primitive as before. The exact pole formula is valid without change. The complete native jobs [149105053766](https://github.com/Rogerhu12/math-research-public/actions/runs/48533024123/job/149105053766) and [149105054225](https://github.com/Rogerhu12/math-research-public/actions/runs/48533024123/job/149105054225) give on this actual width
$$
 -.012813 < I_3(1.65,.006)<-.005975,\qquad
 .005481<I_3(1.80,.006)<.013578.
$$
These are directed enclosures, using 32768 cosh intervals and 1024 intervals on each positive-width transition. Therefore the *fixed positive-width* family already contains a genuine scale in $(1.65,1.80)$ with the cubic solvability condition. The scale is unique within this bracket as well. In fixed dimensionless height the horizontal first field is independent of $k$ and the vertical one is $k$ times a fixed function. Therefore $P_2/k^2$, $Q_2$, $B_2/k$ and $E_2/k$ are affine in $k^2$. Their nonresonant transfer has a fixed dimensionless operator and boundary line, so $V_{2,h}$ and $V_{2,z}/k$ (vertical component divided by $k$) are likewise affine in $k^2$. Then $P_3/k^2$ and $E_3/k$ have degree at most two in $k^2$. The displayed integral gives $I_3=k(c_0+c_2k^2+c_4k^4)$ with constant real coefficients at fixed $J,\eta,u$. Opposite strict endpoint signs force exactly one simple zero in the bracket. This specifies a unique fixed physical reference.

For the nonresonance check put $\omega=\sqrt{j^2-1}$ and continuously lift $\theta=-\arg(a+i a_y/\omega)$ from zero for the homogeneous middle line. Direct differentiation gives
$$
 \theta_y=\omega\,\frac{Q a^2+(a_y/\omega)^2}{a^2+(a_y/\omega)^2}.
$$
The first ramp has $0\le Q\le1$, the central segment has $Q=1$ and the final ramp has $-1<Q\le1$. Thus $\omega(u-2\eta)\le\theta_{\rm exit}\le\omega(u+\eta)$. For $j=4,6$ the whole interval lies strictly between $\pi/2$ and $\pi$. For $j=8$ it lies between $3.23$ and $3.39$, so $-\omega\tan\theta_{\rm exit}>-2.1$ while the regular pole line has logarithmic derivative $-(8+x_e)\sqrt J<-6.7$ in $y$. This verifies all nonresonances required for the full fourth jet on the fixed width.

The physical diameter is less than $2.883$ at every scale in the new bracket. The maximum upper bound from the outer ellipse at the lowest scale is $2.882567$. On the two ramps and cosh portion $|r|\le\cosh(.426)$ and $|r_y|\le\sinh(.426)<.44$ by comparison in the integral equations, since $|Q|\le1$. The height there is at most $.531/1.65$. At the higher scale the complete directed interior curvature bound is less than $3.279$, and at the lower scale it is less than $2.755$. The meridional curvature factor $k^2(1+k^2r_y^2)^{-3/2}$ is increasing in this scale interval because $k^2 r_y^2<2$, and the absolute azimuthal curvature is decreasing. The two explicit elliptic principal-curvature bounds are less than $2.53$ over the same interval. Hence $C<3.28$, the actual initial reach exceeds $1/3.28>.1D_0$, and the two hard bands still admit $\tau=.30>.1D_0$ for their finite waist motion. The nominal fifth-order and later finite calculations make separate compatibility checks.
