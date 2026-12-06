# The entire raised core is vertically ordered, and its floor and curtain have global exterior-ball certificates

The actual [raised core and true neck](R940-the-raised-core-has-a-complete-directed-curvature-cover-and-its-true-rotational-neck-adds-no-new-finite-ball-defect.md) now has a full interior height-order proof. Its raised radial floor has a global exterior ball of core radius \(S=R+r=.9996\) against both the upper core and the complete lower core. The vertical curtain has such exterior balls against the entire upper and lower core, using an exact divided-secant identity and the original convex corridor.

These are continuous geometric statements for the same actual initial input. The upper hard face and both normal-fan directions still require the remaining nonlocal checks. The existing \(C^1\) seams and the moving common metric are separate issues.

## Full interior height order

Keep the exact input
\[
q=.865766,\ R=.4999,\ r=.4997,\ H=2.15,\quad
a=1.04,\ r_s=.5002,\ \tau=.0005.
\]
For a true hard material point write \(p\in[0,q]\), \(v=\cos2u\), and
\[
h=\frac{2Rp}{1+p^2},\qquad x=p-p^3/3,\qquad A=p+p^3/3.
\]
The horizontal radius and height of its actual inward core point are
\[
\rho^2=(h+xv)^2+A^2(1-v^2),\qquad
Z=H+p^2v-R\frac{1-p^2}{1+p^2}.
\]
These refer to the same hard material point. No comparison of two unrelated parameter names or finite inverse map enters the proof.

The previously proved upper bound for the raised floor is
\[
U(\rho)=r_s+2\tau+
\sqrt{(r_s+R)^2-(a-\rho-\tau)_+^2}
+\tfrac52(.16)(.6)J((\rho-.55)/.6).
\]
On the actual floor domain \(\rho\ge p_0=a-g-R\), \(f(\rho)\le U(\rho)\). For the covering calculation alone the square root is extended by \(\sqrt{\max(0,\cdot)}\) at radii below that domain; no fictitious inner floor is thereby asserted.

The complete rectangle \(p/q\in[0,1]\), \(v\in[-1,1]\) was covered by directed intervals. **744** boxes were evaluated, **628** leaves passed, **zero** remained unresolved or pending, and the exact normalized area is **one**. The returned uniform bound is
\[
Z-U(\rho)\ge .05016009247327302.
\]
Consequently the whole actual upper core graph lies strictly above the raised floor wherever both are defined. The top-core projection is the already established single-valued domain \(D\) with boundary \(P_q\); it is not assumed star shaped. Its central part over \(\rho<p_0\) lies above the actual neck height \(g\), since
\[
Z\ge H-q^2-R> .9005>g.
\]
Thus there is no hidden interior crossing between the top and bottom core graphs. This advances the earlier full-rim result.

## Every outward curtain circle, with the diagonal removed exactly

Put
\[
A_q=\frac{2Rq}{1+q^2},\quad B=q^3/3,\quad
a_1=q+A_q,\quad b_1=q-A_q,
\]
so
\[
P(u)=(a_1\cos u-B\cos3u,\ b_1\sin u+B\sin3u).
\]
Its outward planar normal is \(n(u)=(P_y'(u),-P_x'(u))/|P'(u)|\).

Take any ordered pair \(u,u+2h\), with \(h\in[0,\pi]\), and set
\[
z=3-4\sin^2h,\qquad
D_h=(-a_1\sin(u+h)+Bz\sin(3u+3h),\
b_1\cos(u+h)+Bz\cos(3u+3h)).
\]
The exact difference is \(P(u+2h)-P(u)=2\sin h\,D_h\), including the continuous endpoint interpretation. Define
\[
\begin{aligned}
L&=a_1\sin u\cos3u+b_1\cos u\sin3u,\\
M&=a_1\cos u\cos3u-b_1\sin u\sin3u,\\
V&=b_1\cos u\cos3u-a_1\sin u\sin3u,\\
T&=-16BL\sin h\cos^3h-a_1b_1-3BM+Bz^2(V+3B).
\end{aligned}
\]
Direct trigonometric expansion gives the polynomial identity
\[
T=\frac{P_y'(u)D_{h,x}-P_x'(u)D_{h,y}}{\sin h}
\]
away from the endpoints, and supplies its continuous values there. Therefore the complete outward-ball inequality factors as
\[
\begin{aligned}
&|P(u+2h)-P(u)|^2
-2S\,n(u)\cdot[P(u+2h)-P(u)]\\
&\hspace{12mm}=4\sin^2h
\left(|D_h|^2-\frac{S T}{|P'(u)|}\right).
\end{aligned}
\]
The factor in parentheses has no singularity on the diagonal. It is the actual quantity enclosed by the interval program.

Central symmetry gives period \(\pi\) in \(u\). Reflection maps \((u,h)\) to \((\pi-u,\pi-h)\). Hence the complete ordered-pair domain reduces exactly to \(u\in[0,\pi/2]\), \(h\in[0,\pi]\). The directed cover evaluated **1,984** rectangles, retained **1,504** passing leaves, had **zero** unresolved/pending rectangles, and covered exact normalized area **one**. It proves
\[
|D_h|^2-\frac{S T}{|P'(u)|}
\ge .08020758114470615>0
\]
on that entire domain. The auxiliary 323-point algebra identity check had roundoff \(6.22\,10^{-15}\); that diagnostic does not replace the exact identity or interval proof.

For every distinct pair, the original outward-ball inequality is strictly positive. Thus the open disk of radius \(S\), centered at \(P(u)+S n(u)\), misses the whole boundary \(P\). It lies on the exterior side near its tangency point. Since the open disk is connected and does not cross the Jordan boundary, it misses the entire closed planar domain \(D\).

Each curtain core point has horizontal coordinate \(P(u)\) and horizontal normal \(n(u)\), independent of its vertical position. The corresponding open three-dimensional radius-\(S\) ball therefore misses \(D\times\mathbb R\), and in particular the complete upper core. This is a global statement over every pair, not a deduction from the local planar curvature bound. The lower core can extend outside \(D\); the additional argument below handles that cross condition.

## Global exterior balls for the raised radial floor

Here the proof is analytic and uses the exact integral definition, not the physical grid. Let
\[
T_0=r_s+R=1.0001>S,\qquad
y_0=f_0'/\sqrt{1+(f_0')^2},\qquad
y=y_0+.16S_7((\rho-.55)/.6).
\]
The symbol \(S_7\) denotes the clipped degree-seven step, to distinguish it from the ball radius. For \(\rho>p_0\),
\[
0\le y<1,\qquad y'\ge-1/T_0>-1/S.
\]
Indeed \(y_0'=-\kappa_{\rm roll}/(1+R\kappa_{\rm roll})\ge-1/T_0\), and the added step has nonnegative derivative. At the true vertical neck endpoint, \(y(p_0)=1\) and the graph slope is infinite. Every ball conclusion below extends there by the continuous closed-ball limit as \(t\downarrow p_0\); no finite graph slope is assumed at that endpoint.

### The ball lies below the entire new floor

At radius \(t\), the proposed exterior sphere has meridian center
\[
b=t+S y(t),\qquad z_b=f(t)-S\sqrt{1-y(t)^2}.
\]
Its upper circular cap is
\[
c(x)=z_b+\sqrt{S^2-(x-b)^2},\qquad
\frac{c'}{\sqrt{1+(c')^2}}=\frac{b-x}{S}.
\]
The difference between the two sine slopes has derivative at least
\(1/S-1/T_0>0\), and vanishes at \(x=t\). Since
\(z\mapsto z/\sqrt{1-z^2}\) is increasing, \(f'-c'\) is nonpositive to the left of \(t\), and nonnegative to the right. Integrating from their common tangent point proves
\[
f(x)\ge c(x)
\]
wherever the cap projects to the radial domain.

There is no missing part over the central axis. On the unchanged original collar,
\[
t+S y_0(t)=a-w(l)+r\sin\gamma(l)\ge a-g+r=p_0+S,
\]
because its derivative with respect to \(l\) is
\(-(1-r\kappa_{\rm roll})\cos\gamma\le0\). The flat continuation also satisfies this bound. The raise only increases \(y\). Hence \(b-S\ge p_0>0\) on the whole floor. The sphere never projects to \(\rho<p_0\). At any other azimuth, radial distance from its center is at least the aligned meridian distance. The entire open sphere consequently lies below the raised floor and misses the complete upper core.

### The same ball also misses the complete lower core

First consider the unchanged lower and upper reflected core meridians,
\[
C_l=(a-w-R\sin\gamma,\ d-R\cos\gamma),\qquad
C_u=(a-w-R\sin\gamma,\ 2g-d+R\cos\gamma).
\]
Together with their horizontal continuations, they bound the convex meridian corridor
\[
\Omega=\{(\rho,z):\rho\ge p_0,\ f_l(\rho)\le z\le f_0(\rho)\},
\qquad f_l=2g-f_0.
\]
Here \(f_l\) is convex and nonincreasing, while \(f_0\) is concave and nondecreasing. On the curved boundary, the nonnegative turning curvature is
\(\kappa_{\rm roll}/(1+R\kappa_{\rm roll})\le1/T_0<1/S\).

For completeness, its global rolling property follows directly by shifting this boundary inward by \(S\). The shifted tangent speed is the old speed times \(1-S\kappa>0\), with the same monotone turning angle. Its two horizontal rays have heights \(r\) and \(2g-r\), strictly ordered because \(g>r\). It is therefore another simple convex corridor. Its support values in every finite support direction are those of \(\Omega\) minus \(S\); adding a radius-\(S\) disk recovers \(\Omega\). Thus every such tangent disk is contained in the original corridor. This gives the global rolling property, including nonadjacent meridian points.

The original upper-floor exterior-ball center \(B_0\) lies on this shifted boundary, and its whole radius-\(S\) meridian disk is in \(\Omega\). Its leftmost radial coordinate is at least \(p_0\). On rotating to three dimensions, a point's true radius is at least its coordinate along the center's radial ray. Since the corridor is closed under increasing radius, the complete three-dimensional ball also stays above the original lower core.

The raised-floor center \(B\) differs from \(B_0\) by
\[
\Delta b=S(y-y_0)\ge0,\qquad
\Delta z=(f-f_0)+S\left(\sqrt{1-y_0^2}-\sqrt{1-y^2}\right)\ge0.
\]
Every point of the old ball has positive coordinate along that radial ray. Translating the ball by \((\Delta b,\Delta z)\) can only increase each point's actual radius and height. Since \(f_l\) is nonincreasing, every translated point remains above \(f_l\). The outer stationary core lies at or below the flat continuation \(z=-R=f_l(\rho)\) for \(\rho\ge a\); its rounded exterior does not invalidate this containment. The central lower core is protected by the already established \(\rho\ge p_0\).

Thus each raised-floor exterior core ball of radius \(S\) misses both full core pieces. The argument keeps the actual curvature ramp and the actual raised height integral.

## The curtain balls also clear the full lower core

The same divided-secant certificate supplies this consequence without a new computation. The elementary estimate
\[
|P(u)|\ge q-A_q-B=:m>.1547
\]
follows by subtracting the third-harmonic vector from the ellipse. The Jordan domain \(D\) contains the origin. It therefore contains the entire closed disk of radius \(m\), irrespective of the failure of star shapedness farther out.

Each already certified exterior planar disk of radius \(S\) misses \(D\), so its center has radius
\[
\rho_c\ge S+m>1.154>a.
\]
At a curtain point whose boundary radius is \(t=|P(u)|\), its height \(z_c\) is at least the raised floor \(f(t)\). Put \(t'=\min(t,a)\) and take the original, unraised upper-floor exterior ball \(B_0\) there. Its radial center is
\[
b_0=t'+S y_0(t')=a-w+r\sin\gamma\le a
\]
on the curved part, using \(w\ge r_s\sin\gamma\); on the flat endpoint it is exactly \(a\). Its height satisfies
\[
z_0=f_0(t')-S\sqrt{1-y_0(t')^2}\le f_0(t')\le f(t)\le z_c.
\]
The corridor proof above puts that whole old ball above the complete lower core, with positive coordinate at least \(p_0\) along its radial ray. Rotate this ball to the actual curtain-center ray, then translate it outward by \(\rho_c-b_0\ge0\) and upward by \(z_c-z_0\ge0\). Every point's radius and height increase, and the lower core graph is nonincreasing in radius. The resulting ball is exactly the curtain's proposed radius-\(S\) exterior ball, and still misses the full lower core.

Together with the upper-core proof, this closes every curtain exterior core ball against the entire assembled core. It does not prove the other normal directions at either fan.

## Actual receipt, complete covers and remaining work

The two new interval covers ran once in **47634455597**, job **146034229475**, trigger **72cfca4fdfc9d5fb4d034f1d6d6a1f806a6ea2b5**. Scientific times were **.020781522 s** for the full height order and **.035220288 s** for the divided planar secants, at 120-bit precision. No original four-piece fields, previous fan cover, or old optimization was repeated.

- Source scripts/r940_prove_the_whole_raised_core_height_order_and_every_outward_curtain_circle_after_removing_the_secant_diagonal.py: **fa804865489c6aa63fbea3f076fa9dd451dc7338**.
- Interval dependency: **d6a57a6e652c00071fedf03590d657b82de9b85a**.
- Configuration computations/20261206-the-whole-raised-core-domain-and-every-outward-circular-cylinder.json: **e922616a0007ebec7c0333fc315cb830cec8d9de**.
- Workflow blob **49e33312859fba89b45cfc6fa11ce8e83835a2e7**.
- Artifact **15980779467**, **30,461 bytes**, SHA256 **a1f7b6d5b0ef418fe403ff99b6d4939915d6e825b537111264e9bad963f37443**.
- Complete height cover: **cd6af42161f8a6d9c42fb6f15a319e77c3177932e3844a50afb0842348a9ff37**.
- Complete planar cover: **9f91df60ed3e31af45c274168d25a163ae24117c8435f6e11618b4c8876fdd83**.
- Complete returned JSON: **56fc02e09755a5df19695e216af1115247f6e0d716667616c643bf1deea1f5c0**.

A core exterior ball gives the desired physical exterior ball once the whole offset construction is shown to be the boundary of the complete radius-\(R\) parallel body: its distance from every offset point is at least \(S-R=r\). Establishing that global parallel-body assertion requires the remaining core boundary directions. No such conclusion, full reach, or fixed common metric is silently inferred from the two pieces proved here.
