# R903. Four exact material patches on the protected annulus and their two-sided clearance

## 1. A characteristic initial-value problem on the prescribed material

Use the R889 material and the complete deeper R901 stationary closure. These are the same material law and stationary world as in the R901 input. Fix the actual Enneper disk in its registered position at every phase. There exist four $C^3$ isometric patches of the prescribed first form, each extending from an open subset of the hard disk through true conformal radius $.82$ on its marked axis. On the union of the disk, the four patches, and the stationary closure, every pair of distinct points passes the two ordered radius-$.068$ normal-ball inequalities. The four patches use only the intrinsic interval common to every R889 design parameter. The rest of the active material is an open extension problem.

In the conformal material coordinate $\zeta=x+iy$ of R899, take the closed triangle
\[
 \mathcal T=\{.74\le y\le .82,\quad |x|\le1.2(.82-y)\}.
\]
Its greatest radius is $.82$ by convexity of $y^2+1.2^2(.82-y)^2$. Its base has radius at most $\sqrt{.74^2+.096^2}<.75$. Work first in this triangle and then use its three rotations through multiples of $\pi/2$. The actual metric is $e^{2u}(dx^2+dy^2)$ and $k>0$ is the intrinsic factor in $\det II=-k^2$. R899 §1 proves $1.27<k\le2$, $k_\rho\le0$, $0\le u_\rho<1.12$, $e^u<1.685$ and $s(.82)<.12$. The lower bound inside the disk is $e^u\ge1+.74^2$ and that outside it is $e^u\ge25/16$. On the disk $u=\log(1+\rho^2)$ and $k=2$. On the whole triangle $u$ is at least $C^{4,1}$ and $k$ at least $C^{2,1}$. Indeed the clipped quintic $S$ belongs to $C^{2,1}$, the protected radius $D=D_E-(2/5)J$ with $J''=S$ belongs to $C^{4,1}$ in the outer arclength $s$, and it agrees with $D_E$ on an open collar of the hard edge. The conformal radius is recovered by the positive ordinary equation $\rho_s=\rho/D$. These regularity claims concern the known metric.

Seek $P,Q$ by the following system, with $P=Q=1$ on the entire base. Write $H=P+Q$.
\[
 \begin{split}
  (\partial_y+Q\partial_x)P&=f=-(u_x+u_yP)(1-PQ)+\frac{H}{2k}(k_y-k_xP),\\
  (\partial_y-P\partial_x)Q&=g=(u_x-u_yQ)(1-PQ)+\frac{H}{2k}(k_y+k_xQ).
 \end{split} \tag{1}
\]
In the box $0<P,Q<1.2$ its two characteristic directions are distinct, with speeds $Q,-P$. For a strong solution with $H>0$ define
\[
 L=\frac{2k}{H},\qquad M=\frac{k(P-Q)}{H},\qquad N=-\frac{2kPQ}{H}.
 \tag{2}
\]
These solve both Cartesian Codazzi equations and $LN-M^2=-k^2$. For clarity about sufficiency, substitute $P=(M+k)/L$ and $Q=(k-M)/L$ in (1). This is a nonsingular linear recombination of
$L_y-M_x=u_y(L+N)$ and $N_x-M_y=u_x(L+N)$ after the Gauss relation is used to express $N$. Equivalently, the transformation in R886 and R899 has positive Jacobian $L$ and all its differential steps reverse for a strong solution. At the base (2) equals $(2,0,-2)$ in the signed normal of the fixed disk.

## 2. Construction and continuation through the full triangle

Local classical existence for (1) follows from the characteristic initial-value theorem for first-order quasilinear systems on a noncharacteristic line. Here the time coefficient is the identity, the two initial speeds are $1,-1$, the initial data are constant, and the two sources are $C^{1,1}$ locally in $(x,y,P,Q)$. One may extend the data and coefficients slightly past both base endpoints and solve there by characteristic iteration. With $|P|,|Q|<1.2$ the two backward families stay inside the widening backward triangle. Local solutions with different extensions therefore agree throughout their common triangle.

On a provisional strip with $P,Q>1/4$ and $P,Q<1.2$, the upper boundary $P,Q\le1$ is invariant. When $P=1$, $0<Q\le1$, the first source is nonpositive since $u_x+u_y\ge0$ and $k_y-k_x\le0$. When $Q=1$, $0<P\le1$, the second is nonpositive since $u_x-u_y\le0$ and $k_y+k_x\le0$. The expressions have these signs for $|x|\le.096<y$, by radiality. Compare each source at $P,Q$ with its value at $(\min(P,1),\min(Q,1))$ at the edge in question. Local Lipschitz continuity and integration on both backward curves bound the supremum of the sum of the positive excesses by its time integral times a constant. Its initial value is zero.

In that upper box the first terms in $f,g$ can each lower its unknown by at most $.08(1.2)(1+.096/.74)<.109$. In both families $\rho$ increases along forward characteristics, at rate at least $(y-|x|)/\rho$. The second terms both have nonpositive sign. Since $H/2\le1$, their integrated magnitudes are at most
\[
 \frac{.74+.096}{.74-.096}\int_{\rho_{\rm base}}^{\rho_{\rm end}}\frac{-k_\rho}{k}\,d\rho
 \le \frac{.836}{.644}\log(2/1.27)<.591 .
\]
The last inequality follows, for example, from $\log(200/127)<.455$. Thus $.30<P,Q\le1$ on every such strip, a strict improvement of the lower continuation hypothesis.

Finite values of $P,Q$ alone do not exclude gradient blowup in a general nonlinear transport system. Here the mixed quadratic terms cancel. Set $A=HP_x$, $B=HQ_x$, $D_+=\partial_y+Q\partial_x$, $D_-=\partial_y-P\partial_x$. Then
\[
 \begin{split}
 D_+A &= H f_x+\big(f_P+(f+g)/H\big)A+f_Q B,\\
 D_-B &= H g_x+g_P A+\big(g_Q+(f+g)/H\big)B .
 \end{split} \tag{3}
\]
The derivatives $f_x,g_x$ on the right hold $P,Q$ fixed. For example $D_+H=f+g+HQ_x$ and $D_-H=f+g-HP_x$, which cancel the products from differentiating the transport speeds in (1).

All coefficients in (3) are bounded on the entire compact box. Here are explicit coarse bounds independent of any unknown solution. In the outer part $1.16<D<1.4$, $1<D_s<2$, $.28<D_{ss}<1$, $|D_{sss}|<153$, $|D_{ssss}|<10^7$. The quintic ramp has first derivative at most $(15/8)/.005$ in $s$ and second derivative bounded by $360/(.005)^2$. The derivatives of $D_E$ follow directly by applying $(1+r^2)^{-1}\partial_r$ to $r(1+r^2)$ on $[.75,.827]$. For $h=\log k$,
\[
 h_s=(3D_s/2-2)/D+D_{sss}/(2D_{ss}),\qquad
 h_{ss}=3D_{ss}/(2D)-(3D_s/2-2)D_s/D^2+
 \tfrac12\{D_{ssss}/D_{ss}-(D_{sss}/D_{ss})^2\}.
\]
Hence $|h_s|<300$, $|h_{ss}|<2\cdot10^7$. From $s_\rho=e^u$ and $s_{\rho\rho}=e^u u_\rho$ one gets $|\nabla k|<1100$, $\|\nabla^2k\|<1.3\cdot10^8$ and $\|\nabla^2u\|<5$ in Cartesian coordinates. The Cartesian Hessian eigenvalues of a radial function are its radial second derivative and its first derivative divided by $\rho$. On the hard disk the same estimates hold directly. Thus on $.30\le P,Q\le1$ one can use $|f|,|g|<2000$, $|f_P|,|f_Q|,|g_P|,|g_Q|<3000$, and $|f_x|,|g_x|<3\cdot10^8$. In particular (3) gives a finite common Grönwall bound starting at $A=B=0$, since $H>.60$. The bounds need not be small.

For the regularity at a putative last time, the characteristics have uniformly bounded spatial Lipschitz constants once (3) bounds $P_x,Q_x$. The coefficients and the forcing in (3), composed with the solution, are uniformly Lipschitz in space. This uses $k\in C^{2,1}$ and $u\in C^{4,1}$ for the explicitly fixed material. Subtract the equations along two characteristics in the same family: their separation at any earlier time is at most the terminal separation times $\exp(.08\max(|P_x|,|Q_x|))$. The Duhamel integrals for the two differences bound the largest spatial Lipschitz seminorm of $(A,B)$ by a constant plus a constant times its time integral. The initial seminorm is zero. This argument may first be made on each smooth coefficient strip, or by difference quotients on the whole triangle. The resulting bound is uniform up to the last time. Equations (1),(3) also bound time differences. As $H>.60$, $(P,Q)$ stays $C^{1,1}$ on time slices with uniformly controlled first derivatives. The noncharacteristic local existence theorem restarts from every such compact slice with a common positive continuation time (extend the slice data linearly past its two endpoints using their bounded first derivatives). Domain of dependence removes that extension. This proves existence and uniqueness through the vertex, with first derivatives taking their continuous one-sided limits there.

The part of this solution inside the hard disk is exactly $P=Q=1$. The sources vanish on these constant values there. On both incoming families the radius decreases backward, so the entire backward domain for each such point stays in the hard disk. Uniqueness gives the asserted overlap. In fact the same argument includes the neighboring open band where $D=D_E$.

## 3. The physical patches and the rolling balls within a patch

In the simply connected triangle, (2) supplies a $C^1$ second form, the prescribed positive $C^2$ first form and their exact Gauss and Codazzi equations. Integrate the orthonormal Gauss–Weingarten frame with its value at a point inside the hard disk. The two frame connections are $C^1$. Their compatibility is the zero-curvature equation furnished by Gauss and Codazzi, so integration is path independent. The first structure equations similarly make $e^u E_1\,dx+e^u E_2\,dy$ closed. Its integral, starting at the prescribed hard position, gives a $C^3$ immersion with exactly the two forms. It coincides with the actual hard disk on the overlap by uniqueness of these two integrations. The three rotated charts use the radial metric's same transformed coordinates. The ambient orthogonal change $(U,z)\mapsto(iU,-z)$ carries the original Enneper chart to the one with material $\zeta$ replaced by $i\zeta$. Transporting the patch by this change agrees with the registered disk on every overlap. All four patches are therefore defined in one fixed world.

In (2) one has $|L|<20/3$, $|M|\le2$, $|N|\le2$. Consequently the absolute normal curvature is at most $(20/3+2)/(1+.74^2)^2<3.63$. A Euclidean straight line of the conformal *material* triangle has intrinsic geodesic curvature at most $|\nabla u|e^{-u}<.725$. Its physical image has total spatial curvature less than $3.8$. Its arclength is at most $1.685(.192)<.324$. For a unit-speed spatial curve of curvature at most $k_*$ and length $L_*\le\pi/k_*$, write $d$ for its chord and $n$ for any unit vector perpendicular to its starting tangent. The tangent-angle argument of R902 §3, valid in three dimensions, gives
\[
 |d|\ge 2\sin(k_*L_*/2)/k_*,\qquad
 2|n\cdot d|\le k_*|d|^2 .
\]
Indeed the squared chord is the integral of all tangent inner products, each at least $\cos(k_*|s-t|)$. For $A=k_*L_*/2$, the vector $n\cos A-T(0)\sin A$ makes angle $\pi/2+A$ to $T(0)$ and has inner product with $T(s)$ at most $\sin(k_*s-A)$, whose integral is zero. Apply this at both signs of $n$ and at both endpoints. The actual material segment lies in the same closed convex triangle. The first inequality gives injectivity there, and the second proves both ordered ball signs at $\tau=.068$ for every pair in that patch. No unknown geodesic outside the triangle is used.

## 4. All mixed pairs with the original disk and stationary material

Let $p$ be outside the disk on one of the four patches. Its hard foot $p_0$ at the same conformal argument and radius $T=.75$ lies in the same triangle. Indeed its ordinate is at least $.75\sqrt{1-(.096/.74)^2}>.74$, and radial contraction preserves the sloping side inequalities. The entire radial material segment is in the patch. Let $a=|\zeta_p-\zeta_0|\le.07$ and let $b=|\zeta_q-\zeta_0|$ for any point $q$ in the hard disk.

For any two points of the hard disk their physical chord equals the derivative at their conformal midpoint applied to their coordinate difference, plus a horizontal cubic remainder of norm exactly $b^3/12$. This follows from $U=\zeta-\bar\zeta^3/3,\ z=\Re\zeta^2$. The midpoint derivative is a similarity of scale $1+|\zeta_{\rm mid}|^2$. Hence every such chord has length at least $(1-1.5^2/12)b=.8125 b$. If $b\ge.32$, the physical distance from $p$ to $q$ is at least $.8125(.32)-s(.82)>.14>2\tau$.

For $b<.32$ put $t=(a^2+b^2)^{1/2}<.328$. The outward coordinate displacement $\zeta_p-\zeta_0$ has nonpositive dot product with $\zeta_q-\zeta_0$. In the patch its unit radial direction $d$ has $|d_x|<.13$ in the chosen local chart. Thus $|II(d,d)|<(20/3)(.13)^2+4(.13)+2<2.64$. The radial world acceleration in conformal radius is $u_\rho F_\rho+II(d,d)\nu$ with orthogonal terms, so its norm is less than $3.4$. The radial Gauss-map speed is at most
\[
 (16/25)\sqrt{((20/3)(.13)+2)^2+(2(.13)+2)^2}<2.4.
\]
On a unit straight coordinate line of the hard disk the physical acceleration has norm at most $2\sqrt{1+.75^2}=2.5$ by the same polynomial position formula. The hard Gauss map has coordinate speed at most $2$ from its exact second form. Taylor's formula along the two separate segments starting at $p_0$ now gives, for the physical chord $d_*=p-q$ and the common hard unit normal $\nu_0$ at $p_0$,
\[
 |d_*|\ge(25/16)t-1.7t^2>t,\qquad |\nu_0\cdot d_*|\le1.7t^2 .
\]
Here the linear part is the single common hard tangent map, which has scale $25/16$. The endpoint normals, oriented to agree at $p_0$, differ from $\nu_0$ by at most $2.4a$ and $2b$ respectively. For either endpoint $v$ it follows that $2|\nu_v\cdot d_*|/|d_*|^2<3.4+4.8=8.2<1/\tau$. The inequalities use the two actual material segments, even if the straight segment from $p$ to $q$ would cross a missing part of the intended annulus.

For two different patches outside the disk, the hard feet differ in conformal argument by at least $\pi/2-2\arctan(.096/.74)>\pi/2-.26$. Their conformal chord exceeds $.90$, so their physical separation exceeds $.8125(.90)-2(.12)>.49$. Core pairs satisfy the R853 two-sided bound. R901 already supplies both ordered signs between all stationary points, and between any point here and the full stationary material: every new point has actual radial arclength smaller than $.12$ from its own hard foot. The whole set is embedded on each component and satisfies the stated rolling-ball inequalities at every phase, with the R901 diameter bound $D<2.246$ on this union.

This is a construction for the same fixed protected metric as R901 on four named sectors. It supplies physical world values and two-jets for whole patches. Qualifying the missing angles, the remainder of the active annulus, its two complete marked end traces, and its full relative image motion still requires a closed extension with all the remaining constraints. The normal-ball inequalities on a surface with unfilled boundaries concern its actual surface normals; they do not assert reach for the set including boundary normals in every ambient direction.
