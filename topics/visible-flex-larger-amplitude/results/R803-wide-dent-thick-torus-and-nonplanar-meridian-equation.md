# R803. A finite thick indented torus, its exact unit-meridian equation and two-period boundary data

We choose a different fixed torus metric from R801 and from the linked thin annuli of R798. This input has a genuine concave arc of angular half-width $.18$. One explicit motion of the same closed torus pays the grip, full signed reach, whole-image Hausdorff displacement and rigid-motion quotient constraints. It also pays two metric entries exactly; the remaining entry is nonzero. We derive an equivalent nonplanar-meridian equation for all three entries, including the two periods and the reflection boundary conditions. The existence of a nontrivial solution of that boundary problem with the required amplitude remains open.

## 1. Physical track and fixed material

Use $a=.09$, $\ell=.18$ and the functions $W,B$ of R801 Section 3. Explicitly on $[0,\pi]$, the symmetric $W$ is zero for angular distance at most $.25$ from an endpoint and one at distance at least $.27$. Interpolate on either $.02$ transition with $35x^4-84x^5+70x^6-20x^7$. Extend with period $\pi$. The symmetric $B$ is the unit-integral multiple of $(1-[(\theta-\pi/2)/.14]^2)_+^6$ on this period. Write $A=\int_0^\pi W=\pi-.52$ and
$$
 R_t=1+.75\sin^2t\,(AB-W),\qquad
 G_t(\theta)=(1,0)+\int_0^\theta R_t(u)(-\sin u,\cos u)\,du ,
 \quad 0\le t\le\pi/2.
$$
$\pi$-periodicity gives both position periods zero and perimeter $2\pi$. $R_t\ge.25$, and the usual normal-angle support derivative shows that every $G_t$ is embedded, strictly convex, and has reach at least $.25$. About the left head set $\eta=(\theta-\pi)/\ell$ in its local lift and add a single periodic horizontal graph
$$
 \gamma_t(\theta)=G_t(\theta)+\bigl(.4\ell^2(1-\eta^2)_+^6,0\bigr).
$$
The affected arc has unit radius and moves exactly by translation. Its arclength correction is constant in phase. The full material period $P$ is the true arclength of $\gamma_0$; $s$ is the true arclength of $\gamma_t$ from $\theta=0$, modulo that same $P$. With unit tangent $T_\gamma$, planar outward normal $n=(T_{\gamma,Y},-T_{\gamma,X})$ and signed curvature $\kappa_t$, our actual complete surface is
$$
 X_t(s,v)=\gamma_t(s)+a(\cos v\,n_t(s)+\sin v\,e_Z),\quad v\bmod2\pi .
$$
The frozen target is the pullback at $t=0$ of this particular field, without smoothing out its dent. The maps are continuous in the spatial $C^2$ topology. The companion source gives all six material jets on both periods.

## 2. Global planar normal chart for the wide dent

Let $D(\theta)=.4\ell^2(1-\eta^2)_+^6$. On the changed arc $|D|\le.01296$, $|D'|<.162$ (the maximum of $|z|(1-z^2)^5$ is at $|z|=1/\sqrt{11}$), and $-4.8\le D''<2.70$. Indeed the positive maximum of $D''= -4.8(1-\eta^2)^4(1-11\eta^2)$ is at $\eta^2=3/11$ and is $9.6(8/11)^4$. The signed curvature numerator there is $1-D'\sin\theta-D''\cos\theta$. Since $\cos\theta<0$, its absolute value is at most $3.8+.162\sin(.18)<3.83$; the speed is at least $\cos(.18)$. Thus $|\kappa_t|<4.1$ on the changed arc and $|\kappa_t|\le4$ outside it.

For every signed offset $|q|\le.22$ the planar curve $C_q=\gamma_t+q n_t$ is regular since $1+q\kappa_t>0$. We prove it is embedded, rather than deducing injectivity from this single Jacobian. Split it into its left and right arcs at $\theta=\pi/2,3\pi/2$. The $Y$ coordinate of $\gamma_t$ has derivative $R_t\cos\theta$, including on the dent; in $C_q$ that derivative is multiplied by $1+q\kappa_t$. Consequently each open half is strictly monotone in $Y$. The unmodified points on the two halves cannot coincide because they belong to the embedded convex parallel of $G_t$. A modified point has
$$
 X(C_q)\le -1+(1-\cos(.18))+.01296+.22<-.75 .
$$
The left head of $G_t$ is at $-1-f_t$ where $f_t\ge0$ and $f_t<.53$, as follows from symmetry and the bounds on $W,B$ in Section 3. Every right-half point of $G_t$ has $X\ge -f_t/2$: the quarter-turn station is the midpoint of the two opposite longitudinal supports by symmetry, and $X$ is monotone on each relevant quarter. Every right-half point after offset therefore has $X>-.485$. Joins at the two quarter-turns are unaffected. This accounts for all pairs on each fixed offset.

Each of these simple curves is positively oriented by continuity in $q$ and in the dent amplitude from zero to its displayed value; the same bounds verify that homotopy. The normal velocity when $q$ increases is the outward unit normal. Neighboring compact curves are strictly nested: the short positive normal graph over any one of them lies entirely on its exterior. This local statement follows from the ordinary tubular chart of that single regular embedded curve. On any compact interval of the present $q$ values it holds with a common positive step, by the inverse function theorem with $q$ retained and compactness. Iterating proves strict nesting for every two distinct levels. Together with the within-level result this proves complete signed normal injectivity for $|q|<.22$. The planar curve has reach at least $.22$, also as a curve in space since nearest points are found by projection to its plane. This uses the actual nonconvex curve.

The concavity has finite angular mass. On $|\eta|\le.15$ one has $D''< -3.28$ and $|\sin(\theta-\pi)|<.027$. The signed curvature numerator is less than $-2.26$, whereas the squared speed is below $1.16^2+.01$ (also directly $1-2D'\sin\theta+(D')^2<1.04$ there). Thus $\int_{\kappa<0}|\kappa|ds>.089$ using just the central interval of physical angle $.054$. The total positive Gaussian curvature of the initial torus is $2\int|\kappa_0|ds>4\pi+.356$ by integration in $v$. In particular a tight-torus positive-total-curvature hypothesis $4\pi$ is inapplicable. R801 Section 6 gives the precise reference.

## 3. Whole-torus stroke, quotient and metric bill

Since the radii of the radial normal fibers of the tube after a signed surface offset $u$ are $a+u$, every pair of surface normal coordinates is distinct for $|u|<\min(a,.22-a)=.09$. The centerline normal chart just proved controls points over distinct centerline stations. Positive radius and the usual polar angle control points over the same station. Thus $\operatorname{reach}(X_t)\ge.09$ everywhere. Equality follows also from the equal nearest points of a centerline station. One has $2.18\le D_0\le2(1+a+.01296)=2.20592$, so $.09>.03D_0$.

At the last phase the left support of $G_t$ displaces by
$$
 f_{\pi/2}=.75[A\int B\sin\theta-\int W\sin\theta]
 \ge.75[(\pi-.54)\cos(.14)-2\cos(.25)]>.478 .
$$
The exact constants on the right give $>.4785$. For the upper bound used above, $\int W\sin\theta\ge2\cos(.27)$ and $\int B\sin\theta\le1$. The initial torus has $X\ge-1-a$, since its centerline dent points to positive $X$. At the final phase its leftmost head contributes $X=-1-a-f_{\pi/2}+.01296$. Consequently $d_H>.465>.2D_0$. The opposite head contributes $X=1+a$, hence $D_1-D_0\ge f_{\pi/2}-3(.01296)>.439$, proving $d_{\rm E}>.219$ independently of marking or choice of reflection. The prescribed grip is only $|s|\le.248$, $|v-\pi|\le.10$. Its points are stationary by the true unit-circle arc at the right head. At $v=\pi$ the endpoint distance is $2(1-a)\sin(.248)>.446>.2D_0$. It has nonempty interior and lies entirely where the initial Gaussian curvature is strictly negative. There is no imposed rigid entire meridian or imposed stationary positive-curvature patch. This differs from the input excluded by R801 Sections 1–2.

Writing $\Lambda_t(s,v)=1+a\kappa_t(s)\cos v$, the metric is exactly $\Lambda_t^2 ds^2+a^2dv^2$. Thus the full meridian and mixed components are already exact for every phase. The longitudinal discrepancy is really present on the changed long plateaus. Trial fields must be allowed to change the spatial shapes of their meridians to correct it.

## 4. Exact binormal equation and the two holonomies

For a regular solution of the fixed tensor problem write $T=F_v/a$, assume the complete meridians have nonzero curvature throughout the part under consideration, and put $B=T\times T_v/|T_v|$. On the original section $T=-\sin v\,n+\cos v\,e_Z$ and $T\times T_v=-T_\gamma$, so $\sigma=-1$ on its connected nondegenerate branch. The first two exact entries give $F_s\cdot T=0$ and $F_{sv}\cdot T=(a/2)\partial_s|T|^2=0$. Differentiating the first identity gives $F_s\cdot T_v=0$. The third entry is then precisely
$$
 F_s=\sigma\Lambda_0(s,v) B,\qquad
 aT_s=\sigma\partial_v(\Lambda_0 B).
$$
Conversely a periodic unit field $T$ satisfying the second equation and $\int_0^{2\pi}T\,dv=0$ gives a single-valued meridian $F=A(s)+a\int_{\pi}^v T\,dv$. Its anchor must obey $A'=\sigma\Lambda_0(s,\pi)B(s,\pi)$. Full longitudinal closure requires periodic $T$ in $s$ and the independent vector condition $\int_0^P\Lambda_0(s,\pi)B(s,\pi)\,ds=0$. Then $F_s$ equals the stated binormal vector everywhere and all three entries follow. The equation preserves transverse closure by integration in $v$. No reduction sets the longitudinal position period to zero without imposing or proving it.

The initial track and its curvature are symmetric about $s=0,P/2$ under reflection in the physical $XZ$ plane. A half-domain solution closes in $s$ if both of its entire end meridians lie in that *same* plane, are regular with nonzero curvature and the derivatives match the reflection. For a solution of the binormal equation the latter follows automatically. Along a planar end meridian $B$ is its constant perpendicular, so $F_s$ and $F_{sv}$ are perpendicular to the plane; $F,F_v,F_{vv}$ are in the plane. The $B_s$ derivative is orthogonal to $B$, hence in the plane. Since $\kappa_0'=0$ at both ends, $F_{ss}=\sigma(\Lambda_{0,s}B+\Lambda_0B_s)$ is in the plane as well. Reflection and $s$ reversal therefore match all six jets at both ends; periodic continuation gives an actual closed $C^2$ immersion. For this second-derivative argument assume the relevant one-sided frame derivatives exist, as they do for smooth trial fields. The end plane constraint must be achieved by the solution and the resulting full field must still be tested for embedding, grip, displacement and normal separation.

## 5. Why central or planar section restrictions lose the needed freedom

Suppose every meridian of an exact embedding with nonzero meridian curvature is contained in a plane. Then $B=B(s)$ is independent of $v$ and $T_s=-\sigma\kappa_0\sin v\, B$. Since $T\cdot B=0$, $T\cdot B_s=\sigma\kappa_0\sin v$. Wherever $\kappa_0\ne0$, this gives $|B_s|\ge|\kappa_0|$. Strict inequality would give the unit tangent a component of fixed nonzero sign in the plane perpendicular to $B$ along the direction perpendicular to $B_s$, which contradicts $\int T\,dv=0$. Therefore equality holds. With $N=B_s/|B_s|$ and $M=B\times N$, the two components of $T$ are a signed $\sin v$ and a signed $\cos v$. Regularity and nonzero meridian curvature force one consistent choice of rotation along the full circle (a change at a zero would fail differentiability). Each such meridian is an ordinary radius-$a$ circle. At a station $\kappa_0=0$, the full tangent image of a closed regular planar meridian spans its plane; thus $B_s=0$. For the present input the curvature zeros are isolated, giving the same circular conclusion by continuity. The expression for $T_s$ then gives a constant transverse binormal of the longitudinal centerline on each nonzero-curvature interval (evaluate at $v=0$); equivalently the Frenet torsion of that curve vanishes there. On a continuous family from the original, the signs of the signed planar curvature cannot change at any nonzero station. To avoid any implicit assertion about rotations across curvature zeros, observe directly that the unit vectors determined at $v=0,\pi/2$ have a closed frame ODE with smooth coefficients. Specifically $T(s,0)_s=0$, $C_s=\sigma B$ for the center $C=(F(s,0)+F(s,\pi))/2$, and $T(s,\pi/2)_s=-\sigma\kappa_0B$. These same frame equations extend across the isolated zeros and reconstruct every field from a single initial orthonormal frame. Hence only the original rigid-motion orbit occurs in this class.

Even without an a priori plane restriction, requiring every meridian to be centrally symmetric with opposite *arclength labels*, $T(s,v+\pi)=-T(s,v)$, implies $B(s,v+\pi)=B(s,v)$. The midpoint $[F(s,v)+F(s,v+\pi)]/2$ is independent of $v$, and its $s$ derivative by the binormal equation is $\sigma B(s,v)$ since $\Lambda_0(s,v)+\Lambda_0(s,v+\pi)=2$. Hence $B$ is independent of $v$ and the previous result applies. A periodic closure parametrization based exclusively on opposite tangents rules out the very fields being sought. The conclusion is for exact regular solutions with the stated nonzero curvature; isolated vanishing curvature in a genuinely spatial section has not been silently eliminated.

The branch using general closed position curves can permit such zeros. The branch that fits the nonplanar binormal equation uses its normalizer and must charge any near-zero value. Hard meridian arclength is an independent kinematic constraint and does not resolve this longitudinal evolution by itself.
