# R807. A global normal-tube comparison, finite longitudinal arclength transport and the two remaining scalar equations

**Proved.** We use the R803 torus, its fixed initial metric and grip, and all phases $0\le t\le\pi/2$. A named physical normal graph below has full reach at least $.071$, held displacement $>.464$, and rigid-motion-quotient displacement $>.218$. Its actual material longitudinal Gram component is exactly the prescribed one on both periods. Its two material heads are nonplanar at positive phases. The remaining two components are genuine obligations. We identify their exact scalar equations, prove why fixing the physical polar angle prevents a radius-only repair, and give a two-field replacement with a uniformly regular exact length root even at both original parabolic angles.

## 1. Normal projection of the complete signed offsets

Suppose $X$ is a compact, oriented, embedded $C^2$ surface of reach at least $r$. Write $d$ for its signed distance on $|d|<r$, with positive side in the chosen normal direction. Let $F:M\to\mathbb R^3$ be a $C^2$ **immersion** of a compact connected oriented surface, with oriented unit normal $n$. Suppose that on $M$
$$
 |d(F)|\le\eta,\qquad n\cdot\nabla d(F)\ge c>0,\qquad
 \max_i |k_i(F)|\le K.
$$
Suppose $\pi_X\circ F:M\to X$ has degree one with the chosen orientations. If
$$
 \rho K<1,\qquad \eta+\rho<r,\qquad \rho<(r-\eta)c,                 \tag{1}
$$
then $F$ is embedded and its image has reach at least $\rho$. The field is not assumed globally embedded when evaluating $n$ or its principal curvatures.

To see this, follow a fixed physical normal line and put $u(q)=d(F+qn)$, $|q|\le\rho$. It stays in the guide chart by the Lipschitz bound for distance. On the tangent plane to a distance level, $D^2d$ has eigenvalues $\lambda/(1+u\lambda)$ with $|\lambda|\le1/r$; these follow by differentiating $p+u\nabla d(p)$ in principal directions. The eigenvalue in $\nabla d$ is zero. Since $|n- u'\nabla d|^2=1-(u')^2$,
$$
 -\frac{1-(u')^2}{r-u}\le u''\le\frac{1-(u')^2}{r+u}.
$$
Thus $[(r-u)u']'\ge-1$ and $[(r+u)u']'\le1$. Integrate the first from zero for $q\ge0$ and the second toward zero for $q\le0$. Both yield $u'(q)>0$ by (1). Each offset $F_q=F+qn$ is an immersion because its two differential factors are $1-qk_i$. Its normal remains $n$ with the same orientation. Projection onto $X$ has kernel along $\nabla d(F_q)$, hence its restriction to each offset tangent plane is nonsingular. The proper local diffeomorphism $\pi_X\circ F_q$ covers the connected $X$; it has positive local signs and degree one by homotopy in $q$. Thus it is one-to-one and onto. This proves the injectivity of $F_q$ as well.

Every offset is now a single normal graph over $X$. At fixed footpoint $p$ its height $u_q(p)$ has derivative $1/(n\cdot\nabla d(F_q))>0$: differentiating the graph gives $\partial_q u_q(p)\nabla d(F_q)$ and its component along $n$ is one because the material relocation is tangent. No two different offsets intersect. Finally every nearest-point displacement to a $C^2$ compact embedded surface is normal. The complete signed normal injectivity just proved implies the stated reach.

In a family with $F_0=X_0$ and continuously varying guides $X_t$ parametrized on a common $M$, the degree is one if $\pi_{X_t}\circ F_t$ stays defined: composing with $X_t^{-1}$ gives a homotopy from the identity. For a graph over $X_t$ with a degree-one material reparametrization it also follows directly. For $r=.09$, the bounds $\eta=.005,c=.80$ permit $\rho=.067$ whenever $K<1/.067$. A more accessible sufficient comparison allows any material pairing with a guide point, Euclidean distance at most $.004$, and unit-normal inner product $>.85$ at that marked guide point. Along its chord to $F$, $\|D^2d\|\le1/(.09-.004)$, so the inner product with the actual closest-footpoint normal exceeds $.85-.004/.086>.803$. No bound on the derivative of the material pairing is used. In contrast R805 shows a change exceeding $.198$ in the marked longitudinal derivative of any exact late field relative to that guide.

## 2. The whole physical graph and its true scalar root

Use the actual R803 centerline $\gamma_t(x)$ in planar arclength modulo $P$, unit tangent $T$, outward planar normal $n$, and signed curvature $k=k_t(x)$, so $n'=kT$, $T'=-kn$. Let $q=\cos v$, $q_+=\max(q,0)$, $z=e_Z$, $e_r=q n+\sin v\,z$, $e_\phi=-\sin v\,n+qz$. Define
$$
 g(x)=(1-(x/.20)^2)_+^6
$$
on the signed right-head lift, extended periodically. In its support the true guide has $k=1,k'=0$ in every phase. Put $\epsilon=.0006\sin^2t$, $B=q_+^4$, and
$$
 H=\epsilon B g(x)+C(q),\quad u=qH,\quad R=a+u,\quad
 Y(x,v)=\gamma_t(x)+R e_r,\quad a=.09.
$$
With $Z=1+R k q$ and $\lambda=(Z^2+u_x^2)^{1/2}$, choose $C$ to solve
$$
 0=2\pi C+\epsilon B\int g(x)\,dx+
 \int\frac{(\epsilon B g'(x))^2}
 {\sqrt{(1+aq+q^2(\epsilon B g(x)+C))^2+q^2(\epsilon B g'(x))^2}
       +1+aq+q^2(\epsilon B g(x)+C)}\,dx .                              \tag{2}
$$
The last two integrals are over the full support. Indeed $|Y_x|=\lambda$ and rationalizing $\lambda-Z$ gives exactly
$$
 \int_0^P\lambda\,dx-(P+2\pi a q)=q^2\,\text{(left side of (2))},
$$
since $\int k=2\pi$ and $kg=g$. The formula is regular at $q=0$. We select $C=0$ for $q\le0$, which also solves (2) there. The integrated angular phase has not been varied to enforce a period.

Here are bounds that include both angular derivatives of the implicit root. They are proved for $0\le\epsilon\le.001$, then used at the smaller specified maximum. We have $|g'|<12$, $|g''|\le300$. Indeed with $y=x/.20$ these derivatives are $-60y(1-y^2)^5$ and $-300(1-y^2)^4(1-11y^2)$. The first maximizes in absolute value at $y^2=1/11$. The extra extremum of the second after $y^2=1/11$ has factor $2(8/11)^4<1$. For $q\ge0$, $-\epsilon\le C\le0$ gives $Z\ge.999$ on the support. The left side at zero is nonnegative and that at $-\epsilon$ is negative for $\epsilon>0$: the two positive terms are at most $.4\epsilon+.4(12\epsilon)^2/(2\times.999)<.43\epsilon$. At a root this also gives $|C|<.069\epsilon$.

For detail write $p=\epsilon q^4g'$, $y=qp$ and use
$$
 J=\frac1{\sqrt{Z^2+y^2}+Z}
   =\frac12\int_0^1(Z^2+\tau y^2)^{-1/2}\,d\tau
$$
on the support, with $Z=1+aq+q^2(\epsilon q^4g+C)$. For fixed $C$, $|Z_q|\le.098$, $|Z_{qq}|\le.032$, $|Z_C|\le1$, $|Z_{qC}|\le2$, $|y_q|\le.060$, $|y_{qq}|\le.24$. The norm of $(Z,\sqrt\tau y)$ is at least $.999$. The gradient and Hessian of inverse Euclidean norm have operator norms at most $|\cdot|^{-2}$ and $2|\cdot|^{-3}$. Substitution (even using 3 for the latter numerator) bounds $|J|,|J_q|,|J_C|,|J_{qq}|,|J_{qC}|,|J_{CC}|$ by $.502,.080,.502,.175,1.25,1.52$. For the left side $L(q,C)$ of (2), multiplication by $p^2$ and integration over length $.4$ gives
$$
 |L_C-2\pi|<30\epsilon^2,\quad |L_q|\le1.6\epsilon+237\epsilon^2,
 \quad |L_{qq}|\le4.8\epsilon+1715\epsilon^2,\quad
 |L_{qC}|\le305\epsilon^2,\quad |L_{CC}|\le88\epsilon^2.
$$
For example the three bounds on $p^2,(p^2)_q,(p^2)_{qq}$ are $144,1152,8064$ times $\epsilon^2$. These estimates give uniqueness in the bracket, and implicit differentiation once and twice gives $|C_q|<.293\epsilon$, $|C_{qq}|<1.04\epsilon$ when $\epsilon>0$. At $q=0$ the forcing terms have factors $q^4,q^8$; implicit differentiation gives matching derivatives through at least order three with the zero branch. At zero amplitude every term, including $C$, vanishes. The field and its indicated material derivatives vary continuously with phase.

## 3. Whole-phase thickness of the named graph

The preceding estimates yield
$$
 |u|\le1.069\epsilon,\ |u_v|\le5.362\epsilon,\ |u_{vv}|\le27.0\epsilon,
 \ |u_x|\le12\epsilon,\ |u_{xx}|\le300\epsilon,\ |u_{xv}|\le60\epsilon .
$$
For instance differentiate $q(\epsilon q^4g+C)$ twice in $q$ and then in $v$. With $\epsilon\le.0006$, $R>.08935$, $R<.09065$, $Z>.628$, $p=u_x/Z$ has absolute value $<.0115$ and $l=u_v/R$ has absolute value $<.0361$. This graph is in the true R803 signed surface chart with $d(Y)=u$; the guide point with the same $(x,v)$ is its unique footpoint. Its normal is $(e_r-pT-l e_\phi)/w$, $w=(1+p^2+l^2)^{1/2}$, so its guide-normal inner product is $1/w>.999$. The first form in the coordinate directions scaled by $1/Z,1/R$ is the identity plus the positive semidefinite matrix $(p,l)^T(p,l)$.

In those directions the second-form numerators before division by $w$ are
$$
 \begin{aligned}
 B_{11}&=[u_{xx}-kZ(q+l\sin v)-p(k'Rq+2kq u_x)]/Z^2,\\
 B_{12}&=[u_{xv}-l u_x-p k(u_vq-R\sin v)]/(ZR),\\
 B_{22}&=[u_{vv}-R-2l u_v]/R^2.
 \end{aligned}
$$
They follow by two differentiations of $Y$ using $e_{r,x}=kqT$. The potentially large term $pk'$ is **identically zero** because $u_x$ is supported on the original constant-curvature right head. With $|k|<4.1$ (or $|k|\le4.1$), the three entries have absolute values below $7.24,.74,13.26$, respectively. For the first entry use $|k|(1+|l|)/Z$ for the centerline term; for the last use $1/R+(|u_{vv}|+2|l||u_v|)/R^2$. Their maximum absolute row sum is below $14.01$. The first-form lower bound and $w\ge1$ thus give both actual principal curvatures below $14.01$ in absolute value. The degree-one hypothesis holds here because $\pi_X(Y(x,v))=X_t(x,v)$. Apply (1) with $r=.09,\eta=.000642,c=.999,\rho=.071$: the whole physical graph at every phase has reach at least $.071$. This includes all nonlocal competing nearest points. No claim here uses a radius bound alone to establish reach.

## 4. Actual material longitude, nonplanar end sections and finite motion

Write $\Theta_t(x)=\int_0^x k_t(\xi)\,d\xi$ on the real lift, $\ell(x,v)=\int_0^x\lambda(\xi,v)\,d\xi$, and $\ell_0(s,v)=s+aq\Theta_0(s)$. Use
$$
 \beta(v,t)=.05\sin^2t\sin v\,q_+^4,\qquad
 \ell(x(s,v),v)=\ell_0(s,v)+\beta(v,t),\qquad F_t(s,v)=Y(x(s,v),v).
$$
Positivity of $\lambda$ and the proven full length identity imply that $s\mapsto x$ is an increasing diffeomorphism of the complete lift, with $x(s+P,v)=x(s,v)+P$ and the $v$ period exact. At $t=0$, $x=s$ and the initial field is exactly the R803 torus. All spatial two-jets are continuous across the material seams, and phase is continuous in $C^2$. The guide and $g$ are invariant under simultaneous axial reflection $x\mapsto-x$ and angular reversal $v\mapsto-v$ with the physical half-turn $Q$ of R805. More explicitly $\lambda$ is even in both coordinates, $\beta$ is odd in $v$, and $x(-s,-v)=-x(s,v)$. Periodicity implies the other head relation. Thus $F_t(2s_j-s,-v)=QF_t(s,v)$ at $s_j=0,P/2$.

At both heads, $q\le0$ gives $u=\beta=0$ and $x=s_j$ (evenness gives each half the exact half total length). That whole semicircle is unchanged relative to its translated guide head and spans its $XZ$ plane. For any fixed $v\in(0,\pi/2)$ with $\beta>0$ at a positive phase, the physical station at either head is strictly beyond $s_j$, with $0<x-s_j<.05/.628<.080$. On the right this lies on the initial circular head. On the left, on that short arc the $Y$ component of the guide tangent is strictly negative: the changed guide arc has monotone $Y$ since $R_t\cos\theta<0$ there, and these stations are well before the quarter-turn (the original head arc alone extends beyond this distance). At the right, the physical $Y$ coordinate of $Y(x,v)$ has the sign of $x$ because it is $(1+R q)\sin x$. On the left $u_x=0$, so its $Y$ component has derivative $Z T_Y<0$ and is strictly negative. Hence neither complete material end curve is planar. Nor are opposite material tangents everywhere negatives: if they were, the midpoint of opposite positions would be constant; the circular semicircle would force its opposite semicircle into a parallel plane. Their shared limiting endpoints are in the original plane, whereas a point of the opposite semicircle is not.

On the R803 grip $|s|\le.248,|v-\pi|\le.10$, the angle has $q<0$, giving $u=\beta=0$. The frozen and moving centerline arcs there are identical and $x=s$. The right grip is fixed pointwise and its diameter is $>.446$. Since $|u|\le.000642$, the unmarked Hausdorff distance of each complete graph from its guide is at most $.000642$. The initial image is identical, $D_0\le2.20592$. R803's finite guide witness $>.465$ and its increase of whole diameter $>.439$ therefore give $\delta_{\rm hold}>.464$ and $\delta_E>(.439-2\times.000642)/2>.218$. Reflection is included. The actual longitudinal derivative is $F_s=(Y_x/\lambda)\partial_s\ell_0$, proving $g_{ss}=(1+a\kappa_0(s)\cos v)^2$ everywhere for all phases.

## 5. Two remaining scalar equations, an exclusion, and a nondegenerate replacement

For **any** parametrized $Y(x,v)$ with that exact full-length transport, set
$$
 d=\frac{Y_x\cdot Y_v}{\lambda}+\partial_v\ell_0(s,v)+\beta_v-\partial_v\ell(x,v),
 \qquad j=\frac{|Y_x\times Y_v|}{\lambda},                              \tag{3}
$$
where the last derivative of $\ell$ is at fixed physical $x$ and evaluation is at $x=x(s,v)$. Differentiation of the real-lift transport gives precisely $g_{sv}=\partial_s\ell_0\,d$, $g_{vv}=d^2+j^2$. Thus the entire fixed tensor is equivalent to $d=0,j=a$, with no untested component or frame closure. For the named seed, at $s=0,v=0$ the actual longitudinal derivative of the anchor generates $d=.05\sin^2t$, since $x=0,u_x=0,\ell_v(0,v)=0$. The positive endpoint fails the metric bound. When $u=0$ the complete determinant is already exact, since $j=a$ identically; the remaining signed shear is still physical.

There is a deeper obstruction to fixing the **physical** polar angle equal to $v$, even if one frees $\beta$ and the entire periodic radius field $R(x,v)$. For this class
$$
 j^2=R^2+\frac{Z^2 R_v^2}{Z^2+R_x^2}.
$$
At the maximum and minimum of $R(x,\cdot)$ at every physical $x$, the second term vanishes. Exact $j=a$ therefore forces both extreme radii to be $a$ and $R\equiv a$. For relative Gram error $\delta<1$ with the longitude locked, the Schur complement is $j^2/a^2=1/(M^{-1})_{22}$ for the normalized positive Gram matrix $M$. Its bounds are $1-\delta\le j^2/a^2\le1+\delta$. Every section radius lies between $a\sqrt{1-\delta}$ and $a\sqrt{1+\delta}$ by the same extrema argument. A radius-only optimization with frozen polar angle cannot encode the missing general exact fields.

Release **both** transverse Cartesian coordinates and the angular anchor. For arbitrary periodic $f,g_1$ let
$$
 X=a\cos v+f(x,v)+C(v),\qquad Z_1=a\sin v+g_1(x,v),\qquad
 Y=\gamma_t(x)+X n_t(x)+Z_1e_Z.
$$
Writing $J=1+kX$ and $V^2=f_x^2+g_{1,x}^2$, we have $\lambda=(J^2+V^2)^{1/2}$. Exactly fixing every longitude length reduces to one ordinary scalar root on the full physical circle at **every** $v$:
$$
 2\pi C+\int_0^P\left(kf+\frac{V^2}{\lambda+J}\right)dx=0.            \tag{4}
$$
No division by $\cos v$ or $\sin v$ occurs. In particular corrections do not vanish by design on the two original parabolic angles. A finite uniform existence range follows. The total absolute centerline curvature is below $9.75$: negative curvature occurs only in the dent, its arclength is bounded by $.36\times1.162$, and $\int |k|=2\pi+2\int_{k<0}|k|$. Also $P<6.4$, by the unchanged $2\pi$ perimeter of the convex reference plus that dent's maximal arclength correction $.36\times .162$. Assume $\|f\|_\infty\le.012$, $\|(f_x,g_{1,x})\|_\infty\le.10$. For $|C|\le.035$, $J\ge1-4.1(.09+.012+.035)>.438$. The nonscalar part of (4) has absolute value at most $9.75(.012)+6.4(.10)^2/(2\times.438)<.191<2\pi(.035)$. Its full left side has derivative $\int kJ/\lambda$ with respect to $C$, which is at least $2\pi-9.75(.10/.438)^2/2>6.02$. Here $0\le1-(1+y^2)^{-1/2}\le y^2/2$. Hence exactly one root lies in this common bracket; smoothness follows by the implicit function theorem to the regularity of the inputs. Outside this sufficient range the sign, monotonicity and inverse residuals require their own evaluation. The resulting actual closed position automatically pays $g_{ss}$ in the same transport. Its remaining targets are the two physical scalars (3), including the free $\beta_v$; imposing the named seed's conflicting $s=0,v=0$ data on the solve would be invalid. The original fixed grip can be retained by setting $f=g_1=\beta=0$ on its full angular interval, which gives $C=0$ there. More local masks require checking the actual global length and phase primitives and must not be presumed to keep the grip fixed.

The source [r807_longitude_locked_normal_graph.py](../scripts/resume_20261126/r807_longitude_locked_normal_graph.py) evaluates the named physical six-jet, the regular implicit scalar, the safeguarded inverse arclength and the stationary-footpoint residual for an arbitrary physical point near the guide. Its quadrature and Newton results are numerical evaluations of these exact formulas. A planar-footpoint orthogonality residual close to zero is a diagnostic. At an exact stationary foot with centerline distance $<.22$ the R803 normal chart proves uniqueness; division by the off-center radius is used only for a nonzero-radius normal. The geometry proved above belongs to the named field, not an optimized two-field replacement. The latter still owes both entire scalar equations, the geometry of its own image, full-phase metric control, fixed-problem refinement and terminal meshes.
