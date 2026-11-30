# A thick helical sphere and a plane turn with the same labelled curvature and area form

Take $L=.78$, $R=.105$, $r=.212$, $\epsilon=.016$, $\sigma=2^{-30}$. On $[-L/2,L/2]$ use the centered smooth turn with two equal straight tails, turn length $\pi r+\epsilon$, and the same two end ramps as in the [rounded-strip material law](../scripts/r938_the_rounded_material_strip_and_its_whole_cartesian_reference.py). More explicitly, $H=(\pi r+\epsilon)/2$, $S(x)=10x^3-15x^4+6x^5$ clipped to zero and one outside $[0,1]$, and
$$
\alpha(-L/2)=0,\qquad
\alpha'(u)=\kappa(u)=\{S((u+H)/\epsilon)-S((u-H+\epsilon)/\epsilon)\}/r .
$$
Thus $0\le r\kappa\le1$, $\alpha(L/2)=\pi$, and $\alpha(-u)=\pi-\alpha(u)$. Take $p_\sigma(0)=p'_\sigma(0)=0$, $p''_\sigma(x)=2S(x/\sigma)$. The fixed material surface is
$$
y^2+h^2+p_\sigma(|u|-L/2)=R^2 .
$$
The level is a regular sphere, since the defining function is convex, a nonzero transverse gradient suffices off the axis, and $p_\sigma'$ is strictly positive at the two tips. It is invariant under arbitrary rotations of $(y,h)$. The two compact caps attach to open straight cylindrical collars.

**The actual space family.** Write $n=(12/5)(1-S(t))$, $\omega=\sqrt{1+n^2}$, $v=(n,1,0)/\omega$. At every fixed time let $(T,E,N)$ be the images of the standard basis under the rotation about $v$ by angle $\omega\alpha(u)$. Then
$$
T'=-\kappa N,\qquad E'=n\kappa N,\qquad N'=\kappa T-n\kappa E .
$$
Take $\gamma(-L/2)=0$, $\gamma'=T$, extended along the end tangent lines, and define $X=\gamma+yE+hN$. This single position function defines every spatial derivative, continuously also at the ramp and cap boundaries. The new target metric is the first form of $X$ at $n=12/5$. On the full circular cylinder write $y=R\cos\phi$, $h=R\sin\phi$, $A=1+\kappa h>0$. The form is
$$
g_n=A^2du^2+R^2(d\phi+n\kappa\,du)^2 .
$$
The area $AR\,du\,d\phi$, transverse speed $R$, and curvature $K=\kappa h/(R^2 A)$ are identical pointwise for all $n$. In the tangent directions $\partial_u-n\kappa\partial_\phi,\partial_\phi$ the first fundamental form is diagonal; their normal second forms are $-A\kappa h/R,0,-R$ with the outward radial normal. Each cap moves rigidly and its Gaussian curvature stays nonnegative. The integrated negative part is $2\int\kappa\,du=2\pi$ at every time. In particular the full curvature density already matches the initial one. The shear $R^2n\kappa$ still changes.

In fact a material change of coordinates alone cannot make these mother metrics isometric. On the cylinder the Dirichlet energy of the curvature has integrand
$$
AR\{(K_u-n\kappa K_\phi)^2/A^2+K_\phi^2/R^2\}.
$$
The term linear in $n$ integrates to zero under $\phi\mapsto\pi-\phi$. The coefficient of $n^2$ is strictly positive wherever $\kappa>0$ and $\cos\phi\ne0$. The equal cap contributions do not change. This scalar intrinsic integral of the actual smooth pieces (with their matching derivatives) distinguishes different nonnegative $n$. A new Cartesian shape is required for a fixed-metric deformation.

**All-time tubular clearance.** For an arclength subarc of the centerline of length $\ell$, put $q=\int\kappa\le\pi$. Projection onto a tangent at accumulated curvature $q/2$ gives
$$
 |d|\ \ge\ 2r\sin(q/2)+(\ell-rq)\cos(q/2)
$$
for its endpoint chord $d$: the angle from the chosen tangent at accumulated turn $b$ is at most $|b-q/2|$; integration splits $ds=r\,db+(ds-r\,db)$ with positive remainder. The right side decreases with $q$ on $0\le q\le\min(\pi,\ell/r)$. Consequently $|d|\ge2r$ for $\ell\ge\pi r$ and $|d|\ge 2r\sin(\ell/(2r))$ otherwise. In the latter case put $a=\ell/(2r)$, let $T_0$ be the initial tangent in the direction of travel and let $w$ be any unit normal to it. The angle between $w\cos a-T_0\sin a$ and the tangent at distance $s$ is at least $\pi/2+a-s/r\in[0,\pi]$. The integral of $\sin(s/r-a)$ from $0$ to $\ell$ is zero. Therefore the chord makes angle at most $a$ with $T_0$ (the case $a=\pi/2$ follows by the same inequality). This proves $2r\,w\cdot d\le |d|^2$. The outward endpoint normal cones also satisfy it, since for a short subarc the chord has nonnegative inward tangent projection. For a long subarc use $|d|\ge 2r$. There are no double points by the positive lower chord bound. Comparing squared distances from any point at distance $<r$ with these normal cones gives a unique nearest point of the compact centerline.

For the exact boundary at distance $R$ from the compact centerline, the two tangent balls of radius $R$ are empty. The inward center is its nearest centerline point. Outward one may continue the same nearest ray to distance $2R<r$ by the preceding squared-distance inequality (also at the hemispherical ends). Equivalently every point of the offset boundary satisfies the two ordered radius-$R$ inequalities. The smooth material cap replaces only the straight end neighborhoods. There the exact distance squared is $h^2+y^2+(|u|-L/2)_+^2$. Relative to the exact offset, nearest-ray normalization moves a smoothed point by at most $\sigma$ and changes its unit outer normal by at most $20\sigma$. Indeed $0\le x_+^2-p_\sigma(x)\le\sigma x_+$, $0\le 2x_+-p_\sigma'(x)\le\sigma$, and $p_\sigma(x)\ge(x-\sigma)_+^2$. Normalizing the vector $(p'_\sigma/2,y,h)$ instead of $(x_+,y,h)$ costs at most $\sigma/R$; the stated larger bound allows the common rigid end frame. The uniform reach of the centerline and the nonoverlapping end normal cones give a globally injective normal parametrization on this shell, including its rounded ends.

For an actual chord of length $d\le .001$, the chord segment stays at distance $<R+\sigma+.0005<.106$ from the centerline. In the interior normal tube the Hessian of the squared distance equals $2[I-TT^\top/(1+\kappa h)]$ and has norm at most $2$, since $.106\le r/2$. Near an end the smoothed defining function has diagonal Hessian $(p_\sigma'',2,2)$ in its fixed Cartesian frame. These formulas coincide on the straight cylindrical overlap. The gradient length on the smooth level is at least $2R-2\sigma$. Taylor's integral formula thus bounds the absolute normal component of this chord by $d^2/(2R-2\sigma)$. For $d\ge .001$ compare the two nearest-ray points on the exact parallel surface. The ordered quantity $2\tau |N_p\cdot(q-p)|$ at $\tau=.102$ is at most
$$
(\tau/R)(d+2\sigma)^2+2\tau(2\sigma+20\sigma d).
$$
Here $d<L+2(R+\sigma)<1$, so its excess over $(\tau/R)d^2$ is below $10\sigma<.028\cdot10^{-6}$. Both estimates prove all ordered tangent-ball inequalities on the entire embedded shell. Squared-distance comparison at a closest point gives reach at least $.102$ throughout the family.

**The actual initial diameter and the two amplitudes.** At $n=12/5$, $\omega=13/5$. The tangent has constant axial component $12/13$ along $v$, with perpendicular component of length $5/13$ rotating at rate $\omega\,d\alpha$. On any subarc the measure $ds-r\,d\alpha$ has mass at most $L-\pi r$. Integrating the perpendicular component against $r\,d\alpha$ gives norm at most $2r(5/13)^2$, whence total transverse displacement is at most $2r(5/13)^2+(L-\pi r)5/13<.108$. The axial displacement is at most $.720$. Thus the compact centerline has diameter below $.729$ and $D_0<.729+2(R+\sigma)<.940$. This also shows that $.102$ exceeds the required initial-diameter radius.

Let $p_\sigma(a)=R^2/2$ and take the two labels $u=\pm(L/2+a)$, $y=0$, $h=-R/\sqrt2$. Their initial chord projects onto $v$ with length $(L+2a)12/13\ge(L+\sqrt2R)12/13$, since $N\perp v$. At the terminal plane turn the equal straight extensions cancel in the horizontal direction. The vertical separation of the two tail basepoints is $J=\int\sin\alpha\,du\in[2r,2r+\epsilon]$. The true chord is $J-\sqrt2R<.440-\sqrt2R$ (strict because the positive remainder of the turn is not concentrated at $\alpha=\pi/2$). Every rigid registration, including a reflection, has maximum labelled displacement at least half the chord change. Since $\sqrt2>1.4142$, this gives $\delta_{\rm mat}>.2825>.3D_0$.

The two axial extreme tips give $D_0\ge(L+2R)12/13>.913$. For clarity a terminal bound can be obtained without using any helical estimate. The straight tail length $a_0=(L-\pi r-\epsilon)/2<.050$. Center an ideal semicircle of radius $r$ at $(a_0,0,-r)$. On the turn the displacement from the ideal semicircle has norm at most $\epsilon$, by $du-r\,d\alpha\ge0$; on either straight tail a further $a_0$ suffices. Thus the terminal centerline lies in a ball of radius $r+\epsilon+a_0<.278$, and the shell in a ball of radius $<.278+R+\sigma<.384$. Hence $D_1<.768$ and $\delta_E\ge (D_0-D_1)/2>.072$. This diameter bound is independent of material registration.

The exact mother family therefore supplies a nontrivial embedded sphere with both required amplitudes, uniform two-sided reach and exactly transported area and curvature density. Fixed individual metric coefficients throughout remain the open requirement. The finite program uses a single piecewise polynomial primitive for the spatial centerline and measures its own first form and all six Cartesian traces. Its trial corrections require new whole-shell curvature and ordered-ball tests. Neither a finite directional evaluation nor the analytic clearance of the undeformed tube supplies those tests for a corrected surface.
