# A single conjugate pair of time poles on a closed surface is rigid

**Proved.** On a connected closed surface consider the real rational time dependence
$$
             F_t=\frac{P_0+tP_1+t^2P_2}{(t-a)^2+b^2},\qquad b>0
$$
with $C^2$ scalar fields $a,b$ and $C^2$ vector coefficients $P_i$. If the pullback metric is fixed and positive definite on a nonempty open time interval, the entire family is a rigid motion respecting the material labels. Unless it is stationary, both $a$ and $b$ are constant. In particular a successful rational construction of this kind with no real poles must use more time dependence than a single simple conjugate pair.

Write the family as $C+\sin\alpha\,A-\cos\alpha\,B$ with $\tan(\alpha/2)=(t-a)/b$, possible by the half-angle identities. At moving points $da\wedge db=0$ by the [local curvature argument](./R940-the-poles-of-an-isometric-quadratic-rational-motion-cannot-vary-in-two-independent-directions.md). Suppose some $h\in\{a,b\}$ has nonzero derivative at a moving point. By Sard's theorem applied to $h$, take a globally regular value meeting a moving neighborhood there. Work along a connected moving part of the corresponding level circle. Locally $a,b$ are functions of $h$ alone by the rank condition. Their values and first derivatives with respect to $h$ agree along this entire arc by overlap. All subsequent statements of constancy along the arc are likewise local statements propagated by overlap.

Write $U=-da/b=U_0 dh$, $V=-db/b=V_0 dh$, $L=\sqrt{U_0^2+V_0^2}\,dh$. Pick a local angle $\phi(h)$ with $\sin\phi=U_0/\sqrt{U_0^2+V_0^2}$, $\cos\phi=V_0/\sqrt{U_0^2+V_0^2}$. Then
$$
          \theta=\alpha+\phi,\qquad d\theta=U+d\phi+\sin\theta\, L.
$$
In this angular coordinate the vector pair becomes
$A_*=\cos\phi\, A-\sin\phi\, B$, $B_*=\sin\phi\, A+\cos\phi\, B$. In particular it is single valued on the arc. By the fourth harmonic the pair is orthogonal with equal positive length $l$. Use $E_1=A_*/l,E_2=B_*/l,n=E_1\times E_2$. Notice that $n$ itself is independent of the phase change.

Equations (3) through (5) of the [straight-line calculation](./R940-exact-variable-speed-rational-motions-are-ruled-at-every-moving-regular-level.md) now apply with $L$ as just defined and the connection $\omega$ there replaced by $\omega+U+d\phi$. Indeed the differential has exactly the same angular form with this substitution. On the level the added terms vanish. Explicitly, $dn=-(u E_1+v E_2)L$ and the derivative of $n$ in the scalar coordinate with differential $L$ is constant along the arc. In particular $r=\sqrt{u^2+v^2}$ is constant there.

* If $r=0$, $l$ and the frame are constant along the arc, and $dC$ is normal to the motion plane on level tangents. There can be no stationary endpoints by $l>0$, and the image would immerse a circle in a line.
* If $r>0$, put $e=(uE_1+vE_2)/r$ and $f=n\times e$. Both are constant along the arc. On level tangents the angular identities give $dA_*=f\,d\beta$ with $\beta=f\cdot A_*$, $dB_*=-e\,d\beta$, $dC=(r^2-1)n\,d\beta/(2r)$. Thus $\beta$ is strictly monotone by immersivity. It cannot live on a circle, or on an arc with stationary endpoints where $|\beta|\le l$ tends to zero at both ends.

This proves $da=db=0$ on the moving set. At stationary points the coefficient of $d\alpha$ in $dF_t$ vanishes. Consequently $dC,dA,dB$ satisfy all the pointwise harmonic identities of the [constant-clock argument](./R940-a-single-real-quadratic-clock-on-a-closed-immersed-surface-gives-a-rigid-motion.md), and $X=C-B$ is an immersion of the same metric by taking $\alpha=0$ pointwise in the differential identities. That argument shows that $A,B$ are both constant or the moving set is dense. In either nonstationary case $a,b$ must be constant everywhere. The rotation and translation formula there, with the fixed change of time variable $(t-a)/b$, now applies.
