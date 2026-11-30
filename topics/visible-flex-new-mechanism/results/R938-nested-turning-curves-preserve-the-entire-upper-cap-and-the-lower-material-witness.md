# Nested turning curves keep the upper cap and the lower material witness on one embedded sphere

Use the marked unbent template $(u,y,-1+h)$ and the fixed initial metric $g_\epsilon$ in [the weak initial bend](R938-a-weak-initial-bend-with-one-direction-of-strain-on-the-complete-turned-back-sphere.md). Keep its $A=-.4$, $r=.28$, $e=1/256$, $B=A+\pi r+e$, $\epsilon=1/4096$, and the same increasing turn $\alpha(u)$ on $[A,B]$. The terminal values of $\alpha$ are $0$ and $\pi$. Choose the quintic smoothstep $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$, extended by $0$ and $1$. Use the actual original height $h$ and put
$$
a(h,t)=\epsilon+(1-\epsilon)S(t)\{1-S((h-.05)/.80)\},\qquad 0\le t\le1.
$$
Write $T_s=(\cos s,-\sin s)$, $n_s=(\sin s,\cos s)$ in the generating plane. The position at each material point is the unchanged $y$ together with
$$
X(u,h)=C(u,a)+h n_{a\alpha(u)},\qquad
C(u,a)=(A,-1)+\int_A^u T_{a\alpha(v)}\,dv .
$$
At $t=0$ this is exactly $F_\epsilon$ on the whole original sphere. At every time it is exactly $F_\epsilon$ on $h\ge .85$, including the entire upper Enneper disk and its shoulder up to the upper quarter. Indeed on that patch the height in the original coordinate system is at least $-.375/4$ by the upper height control hull, so $h\ge1-.375/4>.85$. On the complete lower disk, the three marks and both lower $5/32$ quarter witness points one has $h<.05$. Hence their motion and material lower bound $\delta_{\rm mat}\ge .824>.3D_\epsilon$ are those of the weak initial bend. Only the transition in between has changed. The following inequalities control all pairs of parameters of the new planar map.

## Separation of the curves at different heights

For each fixed height, $X_u=(1+ha\alpha')T_{a\alpha(u)}$, and $1+ha\alpha'\ge1-.02/.28>0$ on the whole height range. Every point of the resulting curve has its exterior supporting normal $n_{a\alpha(u)}$. To see this, integrate the scalar product of the tangent with this normal to either side of $u$. The angles increase and their entire range has width at most $\pi$, so the scalar product gives nonpositive displacement on both sides. Each fixed-height curve is also simple. For two different parameters its chord has positive projection on the mid-angle of their tangent interval; if the interval has width $\pi$, a positive-length portion has a strictly interior angle.

Fix a normal angle $\theta$ at height $h$ with $0<\theta<a(h,t)\pi$. There is a unique $u\in(A,B)$ with $a\alpha(u)=\theta$. At its support point the $h$ derivative of the support value $n_\theta\cdot X$ is
$$
1-a_h I,\qquad I=\int_A^u\alpha(v)\cos(a[\alpha(u)-\alpha(v)])\,dv.
$$
The variation in the support parameter $u$ contributes zero, as does the derivative of the transverse unit vector dotted with itself.

Here $I\ge0$ on the entire real line. For $u\le A$ it is zero. For $A<u\le B$ set $q=\alpha(u)$. When $aq\le\pi/2$ the integrand is nonnegative. Otherwise use $z=\alpha(v)$ on the open turning region. Its inverse length density is at least $r$, since $\alpha'\le1/r$. Its constant $r$ part contributes
$$
r\int_0^q z\cos(a[q-z])\,dz=r(1-\cos(aq))/a^2\ge r.
$$
Excess density is supported only on the two ramps. On the last ramp the angle difference from the present endpoint is at most $e/(2r)<\pi/2$ when both are in that ramp. Its contribution is nonnegative. The first ramp has length $e$ and $z\le e/(2r)$, so its possibly adverse excess contributes at worst $-e^2/(2r)>-r$. Endpoint inverse densities are interpreted by monotone substitution on the open intervals and passage to their integrable endpoints. Beyond $B$, add $\pi(u-B)$ to $I(B)$. Consequently $1-a_h I\ge1$.

If $h_1<h_2$, the support angles at $h_2$ belong to the range at every intermediate height, since $a_h\le0$. At every common interior angle the support values increase by at least $h_2-h_1$. Continuity gives the endpoint directions as well, using the supporting lines of the affine tails. For an arbitrary point on the higher curve take its own exterior normal. The lower curve lies in the corresponding supporting half-plane at $h_1$. It follows that the distance between **every** such pair is at least $h_2-h_1$. The full map of $(u,y,h)$ is injective, since $y$ is retained. In addition its planar Jacobian in the oriented moving frame is $(1+ha\alpha')(1-a_h I)>0$. Restriction to the compact original sphere therefore gives a $C^2$ embedding at every time.

## Metric and amplitude on this same family

Put $J=\int_A^u\alpha(v)n_{a\alpha(v)}\cdot T_{a\alpha(u)}\,dv$. In the moving generating-plane frame the full material metric is the pullback of
$$
\{(1+ha\alpha')du+a_h(h\alpha-J)dh\}^2+dy^2+(1-a_h I)^2dh^2 .
$$
This identifies the mixed and height-direction errors which the transition can introduce. The complete upper cap has all three initial metric components exactly; the complete lower disk does likewise because its unmarked part has $h=dh=0$ and its marks lie where the turn vanishes. The adhered quarter witness positions need no assumption of an exact metric on the quarter.

The three distinguished marked centers retain their separate local Hölder exponents, positions and horizontal tangent planes. The transition is piecewise smooth with locally Lipschitz second derivatives away from the original marks. The argument in [the labelled turned-back sphere](R938-a-complete-turned-back-bending-sphere-with-a-large-labelled-amplitude.md) therefore applies. A congruence must fix those three points and preserve their horizontal tangent planes. Their affine plane is neither horizontal nor vertical, which excludes its reflection. The identity also fails at the terminal lower tip, whose height is at most $-1-.56$ while the original weak sphere lies above $-1.01$. Compactness of the rigid alignments with bounded displacement then gives $\delta_E>0$. No complete reaching-radius or full metric bound for the transition follows from this embedding. The numerical calculation uses one differentiated finite position for all these regions; its upper, lower and transition measurements refer to that actual representation.

## Restoring the metric along every horizontal material layer

This is a second family. The stationary marked centers and exact marked-patch metric asserted for the preceding family do not carry over to this reparametrized one. Its changed marked-center chord is used below instead.

Use the same family $a(h,t)$, but reassign the generating parameter at each original label to the unique solution $v$ of
$$
v+h a\alpha(v)=u+h\epsilon\alpha(u)+L,\qquad L=\tfrac{\pi}{2}h(a-\epsilon).
$$
The derivative in $v$ is at least $13/14$ throughout, and both tails are affine with unit slope. For each $h$ this gives an increasing diffeomorphism of the entire parameter line. Its joint dependence on $(u,h,t)$ is $C^2$. Use as position $X(v,h)$ and the unchanged coordinate $y$. This precomposition preserves the preceding proof of global injectivity and immersion and leaves $F_\epsilon$ pointwise unchanged at time zero. At $h\ge.85$, $v=u$ and the same entire top cap stays fixed.

Put $r_0=1+h\epsilon\alpha'(u)$. Implicit differentiation gives $X_u=r_0T_{a\alpha(v)}$. The full metric is now
$$
(r_0du+b\,dh)^2+dy^2+c^2dh^2,\qquad
b=\epsilon\alpha(u)+L_h-a\alpha(v)-a_hJ(v),\qquad c=1-a_hI(v).
$$
In particular the bilinear form on **two vectors both satisfying $dh=0$** equals the original one everywhere. On each full lower quarter latitude, $h$ is constant with respect to its angle, so its entire angular metric is restored. The mixed product against a general direction still contains $r_0 b$. The upper cap has its entire metric. At $h=0$ on the unmarked lower disk, $v=u$ and its two tangent directions have $dh=0$.

At the lower quarter witnesses $j=h<.042$, $u=\pm(R+c_{\rm quarter})$ with $R+c_{\rm quarter}>1.152$. At all times $|h(a-\epsilon)\pi/2|<.067$. The left witness therefore lies on the left affine tail and the right witness on the right tail; at the left one $v=u+L$, at the right one $v=u-L$. At $t=1$ the right tangent is $-e_x$. The two corrected horizontal shifts are therefore equal in physical space, and neither vertical coordinate changes. The pair retains the same initial and terminal chord as in the weak-bend proof. In particular $\delta_{\rm mat}\ge .824$.

The three tiny marks lie on the left affine tail even after the new change of parameter. Near each mark the terminal transformation in $(u,y,h)$ is exactly the shear $(u+\ell h,y,h)$ with $\ell=(1-\epsilon)\pi/2>0$. The first and second distinguished centers have horizontal coordinates $-.54$ and $-.43$ and heights $h_1=-2^{-41}$ and $h_2=-2^{-42}$ measured from the flat disk. Their squared distance changes by
$$
2\ell\, (.11)(h_2-h_1)+\ell^2(h_2-h_1)^2>0 .
$$
The affine shear preserves the separate noninteger regularity exponents at their centers. Its inverse is smooth, so neither exponent can disappear; elsewhere the template and transformation have locally Lipschitz second derivatives away from the three marks. Consequently a Euclidean congruence must match these two distinguished centers individually, which their different chord lengths rule out. This gives $\delta_E>0$ also for the reparametrized family, even though the marked centers are no longer stationary. The current amplitude definition permits this change. This construction provides a complete embedded seed with exact horizontal-layer metric and exact upper cap. Its remaining metric entries and global rolling radius need to be satisfied by the same deformation.
