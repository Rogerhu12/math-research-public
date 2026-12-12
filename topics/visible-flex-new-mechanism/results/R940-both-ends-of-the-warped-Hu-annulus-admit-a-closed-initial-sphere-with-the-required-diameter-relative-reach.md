# A closed initial Hu sphere including the two end disks

The actual order-seven clipped Hu annulus extends to a closed embedded $C^2$ sphere of reach at least $R=.270259$ and diameter less than **2.60848984**. Its reach is greater than $.10360745$ times its own diameter. On the original material annulus its metric and position agree exactly with the clipped initial world. This construction specifies the reference caps for the motion. The radius estimate here applies to the initial time.

## The straight cap

Let $\beta$ be the real convex plane meridian bounding $\Omega$, let $n$ be its outer unit normal and let $\kappa$ be its nonnegative curvature. The directed meridian calculation including the clipped transitions gives $\kappa\le3.688325121$. On its locally straight pieces put $\kappa=0$. Every curvature radius is at least $.27112577$.

Start with the straight tube over $\Omega$. At each end, going outwards, use arclength $q$ on the section that turns from the cylinder to the planar end face. Set $r_*=.2704$, $h=.0002$ and $L=\pi r_*/2+h$. Prescribe $\theta(0)=0$. Its derivative is $r_*^{-1}$ on $[h,L-h]$, increases linearly from zero to that value on $[0,h]$ and decreases linearly to zero on $[L-h,L]$. Thus $\theta(L)=\pi/2$. With $A(0)=B(0)=0$, let $A'=\sin\theta$ and $B'=\cos\theta$. At station $q$ use the plane curve $\beta-A(q)n$ at outward axial distance $B(q)$. Fill its last curve by the whole planar convex set $\Omega_{-A(L)}$. Since $\int_0^L(1-r_*\theta')\,dq=h$,
\[
 A(q)\le r_*(1-\cos\theta(q))+h,\qquad B(q)\le r_*\sin\theta(q)+h.
\]
Both $A(q)$ and $A(q)+R\cos\theta(q)$ are below $.270601$. All parallel curves used are therefore regular convex curves. Their two principal curvatures on the cap are $\theta'$ and $\kappa\cos\theta/(1-A\kappa)$, with compatible choices of outer-normal sign. Both lie in $[0,1/R]$. The vanishing of $\theta'$ at each join matches the second fundamental forms to the cylinder and the flat end face. These pieces form a convex closed body: its sections are the inner parallels of $\Omega$ at distance $A$, and $dA/dB=\tan\theta$ is nondecreasing. The tangent-ball theorem for a closed convex $C^2$ boundary with principal curvatures at most $1/R$ gives an interior rolling $R$-ball at every point. The exterior supporting half-spaces give the opposite balls as well.

The offset formula also defines a $C^2$ surface when the original meridian has only continuous curvature. In its arclength $w$ let $\alpha(w)$ be a lift of the tangent angle, with a fixed value at $w=0$. The parallel arclength is $u=w-A(\alpha(w)-\alpha(0))$. Its $w$ derivative is $1-A\kappa>0$. In $(u,A)$ coordinates the derivative of $\beta-A n$ in $u$ is the old unit tangent $T(w)$. Its derivative in $A$ at fixed $u$ is $-n(w)+(\alpha(w)-\alpha(0))T(w)$. These derivatives are $C^1$. Taking $u$ as a fraction of the current perimeter $P_\beta-2\pi A$ gives a periodic material circle agreeing with the old arclength fraction at the cylinder. At the planar end a regular face chart supplies the interior coordinates.

## Bending the straight closed body

Use the original unit-speed horizontal center curve $C$ on $|s|\le.4$, with positive curvature $k=3.216129\ldots$. On the next $.008$ at each end, measured with increasing $|s|$, reduce its curvature to zero by multiplying by $1-3u^2+2u^3$, where $u=(|s|-.4)/.008$. Extend each end along the resulting exact tangent line. The planar $C^2$ center has nonnegative curvature at most $k$ and its total turn is less than $\pi$. In the following formula $n_C$ is the horizontal normal towards the local center of curvature:
\[
 {\cal B}(s,x,z)=C(s)+x n_C(s)+z e_z.
\]
This map is one-to-one on the entire half-strip $x\le R$. Indeed each constant-$x$ curve, extended along its two tangent rays, is a graph over the middle tangent line since $(1-\kappa_C x)\cos\theta_C>0$. At fixed horizontal graph coordinate the derivative of the other graph coordinate with respect to $x$ is $1/\cos\theta_C>0$. All horizontal graph lines cover the full real axis, including on both straight extensions. The minimum bound on $1-\kappa_C x$ is greater than $.13081218$.

Put the constructed end caps past $|s|=.408$. On the cylinder the surface normal lies in the section plane. Consequently a normal displacement by $\lambda$ in the bent image equals applying $\mathcal B$ to the corresponding normal displacement in the straight model. On an end cap the map is rigid. Its displaced point stays inside this same straight region for $|\lambda|<R$, since $B(q)\ge R\sin\theta(q)$ follows by integrating $B'=\cos\theta$ and $R\theta'\le1$. This includes the final plane disk. The undisplaced section has $x\le0$ throughout and a normal displacement of size less than $R$ thus stays in $x\le R$. The entire two-sided normal tube of the bent surface is the image of the straight normal tube under the single injective map $\mathcal B$. The surface is a closed embedded sphere. Every nearest point at distance less than $R$ occurs on this normal parametrization, which gives its stated reach.

## Diameter of the same initial sphere

The outward enclosure of the actual meridian bounds the horizontal half-width of the bent surface by $.96442115$. It uses $1/k$ for the initial center excursion, $.008$ for the additional bend, the full meridian radial extent, and an end contribution at most $(r_*+h)\cos(.4k)$. The other horizontal width is less than $1.15745600$. The vertical width is at most $1.32063707$. Every original meridian parameter is within a quarter period of one of its two zero-height points, the original speed bounds the vertical derivative, and all cap sections lie inside that original convex section. The box diagonal gives the stated upper bound for this same sphere. In particular the reference radius pays the problem's initial diameter-relative threshold with strict slack.

The two protected moving annular patches retain their exact metrics on this initial sphere. How the complete moving end caps and the two complementary shoulders change the spectrum and reach must be priced on each actual motion.

[Initial annulus and the moving patches](R940-one-nonexpanding-initial-Hu-surface-admits-exact-common-metrics-on-both-moving-patches-with-a-noncylindrical-far-developable.md) · [Directed cap and diameter calculation](../scripts/r940_close_the_initial_Hu_annulus_by_rounding_its_true_convex_meridian_beyond_both_bends.js)

## Two lengthened legs give both macroscopic endpoint witnesses

Insert a straight length $a=.94$ after each short centerline bend and before each rounding cap. The previous normal-tube proof applies on this complete longer initial sphere. The numerical diameter bound must be recomputed on the longer surface. About the fixed center $(0,.690,0)$, the initial circular-bend part is maximized at $s=0$ for a fixed meridian point, since $.690>1/k$. Adding $.008(1-kx)$ bounds the extra short bend. On each final straight extension the squared radius at fixed section point is convex in axial position. It suffices to use its ends, including the whole extended plane at distance $a+.2706$. Every inset section belongs to the original convex section. The initial alteration before radial clipping takes pointwise convex combinations of three old meridian positions. The subsequent radial alteration has size less than $.000062$. The directed calculation integrates both coordinates of the original upper meridian on 4000 cells; reflection covers the lower one. It checks every longitudinal part as well as both rounded and plane end disks, giving
\[
 D_0<2.641370409,\qquad \operatorname{reach}(F_0)/D_0>.10231772.
\]

Move the distal part of each leg and its whole cap by a horizontal rigid motion. At its proximal near mark $v=.032$ this motion takes the old near-rim center at $s=\pm .4$ to its true current near mark. Its angle takes the initial end-leg tangent to the current near tangent with the original additional bend angle multiplied by $1-u$, where $u=\min(t/.8,1)$. Thus the initial motion is the identity and the two terminal outward leg axes are the two horizontal directions $\pm e_x$. The endpoint of the preliminary $.008$ bend has final directed coordinate at least $.4$, since the little arc projects positively onto its own end tangent after the stated rotation.

Write $\phi=k(.4+.004)$ for the original right-leg tangent angle and $c_x$ for the positive end coordinate of the preliminary bend. Choose the original near straight part of each meridian, where $x=0$ and the outward transverse normal points towards increasing $x$. On each final rounding take the material mark at $\theta=\phi/2$ belonging to that straight normal. The initial half chord is $c_x+(a+B)\cos\phi+A\sin\phi$. The terminal half chord is at least $.4+a+B$. The change is bounded below by
\[
 .4-c_x+a(1-\cos\phi)+r_*(2\sin(\phi/2)-\sin\phi)-h\sin\phi
 >.85368831.
\]
Here $B\ge r_*\sin\theta$ and $A\le r_*(1-\cos\theta)+h$ on the actual cap. The separation of the two terminal marks itself exceeds **3.00713757**. Half the change of the marked chord bounds the maximum material displacement under every rigid motion of either sign. Half the excess of the terminal chord over the *whole initial diameter* bounds the unmarked Hausdorff distance under every rigid motion. Consequently
\[
 \delta_{\rm mat}>.32319901D_0,\qquad
 \delta_E>.18288358>.06923814D_0 .
\]

The two protected patches inside the annulus retain their full-time metric and reach certificates. To specify one actual closed material movie, use the saved three physical shoulder corrections. In each added proximal leg collar let $I$ be the initial closed cap parametrization, $M_t$ its prescribed rigid motion and $D_t=X_t-M_t X_0$ on the annulus. From its end $s_0=\pm.4$ put
\[
 Y_t=M_t I+\chi(q)\{6D_t(s_0-\sigma w,v)-8D_t(s_0-2\sigma w,v)+3D_t(s_0-3\sigma w,v)\},
\quad w=.039\tanh(q/.039),\quad \sigma=\operatorname{sign}(s_0).
\]
Here $\chi=1-(10y^3-15y^4+6y^5)$ up to $y=q/.42=1$ and vanishes afterwards. All three evaluations lie in the original annulus. The three weights reproduce the value and outward derivatives of order one and two because their moments at $-1,-2,-3$ are $1,1,1$. Together with $w'(0)=1,w''(0)=0$, this gives a spatial $C^2$ map across both seams using only point evaluations of the source surface. The remaining straight length and the entire cap move rigidly, including the marked points. On the initial time the correction vanishes identically. Local regularity and two-sided reach of the moving proximal collars still need repair. The global signed and unmarked inequalities persist for any completion keeping the initial image and these two terminal marks.

Use `--long-legs` for the directed diameter and endpoint calculations and `--long-world` for the actual sampled joins and global two-foot tests. The shorter capsule above uses its own initial diameter. Neither numerical endpoint witness supplies the missing all-time metric and reach on the moving joins.


## A complete moving sphere with all-time reach and both endpoint inequalities

There is a full-time embedded alternative to the independent moving back. Bend the entire longer straight capsule by the same family of normal-strip maps used in the initial proof. Throughout $|s|\le.4$ use the opening curvature
\[
 \kappa_u(s)=\frac{k(1-u)}{1-u+u e^{6s}},\qquad 0\le u\le1.
\]
Extend this same formula slightly past the rim and multiply it on $.4<|s|<.408$ by the same cubic taper as in the initial construction. This matches both curvature and its first derivative across both joins; the one-sided continuation of the *value alone* would fail to match the longitudinal second derivative for nonzero section offset. Integrate the curvature into the unit-speed centerline with its tangent at $s=0$ fixed. On the outer straight legs and the end caps use the rigid transformation given by the actual integrated end center and tangent. The initial and terminal poses agree with the macroscopic bounds above, with terminal end center coordinate exactly $.408$ in the outward direction.

For every $u$, $0\le\kappa_u(s)\le k$, and the turning angle on either side of the middle tangent has absolute value at most $k(.4+.008)<\pi/2$. The preceding normal-strip proof now applies at **every time** to the complete closed sphere. In particular the construction is continuous in the spatial $C^2$ topology, consists of embedded spheres, and has reach at least $.270259>D_0/10$ throughout. Both marked signs and the unmarked endpoint inequality hold. On the two complete end caps, straight legs, and the flat part $x=0$ of the meridian the material metric is exactly constant. On the bent part the metric is $(1-\kappa_u x)^2ds^2+H(v)^2dv^2$. This complete motion and the separately prescribed exact far developable are different physical worlds.

A second clock gives an explicit common-tensor bound over the entire material sphere. Use $\kappa_u=c\kappa_0$, $c=1-u$, on the bent part including its smooth joins. Set $M=2.827$; the outward computation of the actual maximum untrimmed material factor gives $J_0<2.826515$, and convex mixing and clipping preserve this upper bound. Scale the complete world at each time by $\sigma=\sqrt{M/(1+c(M-1))}$. This scale is at least one and is exactly one initially. Thus the full-time reach estimate still holds. If $z=-\kappa_0x$, then $0\le z\le M-1$. Set
\[
 h=(1+z)ds^2+H(v)^2dv^2
\]
on the tube and let $h$ be the actual initial first form on the caps, which agree on a straight collar. The two elementary inequalities
\[
 (1+c(M-1))(1+z)\le M(1+cz),\qquad
 (1+cz)^2\le(1+c(M-1))(1+z)
\]
give $h\preceq G_u\preceq M h$ everywhere, including the bent shoulders and both poles. The left inequality follows by subtracting the two sides, obtaining $(1-c)(M-1-z)\ge0$ on the larger side. For the upper one, $1+cz$ is bounded both by $1+c(M-1)$ and by $1+z$. Consequently $g=(1+M)h/2$ is one fixed metric with uniform relative spectral error below **.47739744**. If a smooth reference is desired the uniformly positive $C^1$ tensor can be smoothed with an arbitrarily small loss in this strict upper bound.

In this scaled motion the actual terminal marked chord exceeds **5.05610636**, $\delta_{\rm mat}>.71105994D_0$ for both signs, and $\delta_E>.45709907D_0$. The scale and the chosen curvature law specify one complete continuous family, so each inequality refers to the same material map, fixed metric and initial diameter. Achieving one part per million remains open.

The source exposes `--complete-proof` for the all-domain calculation and `--complete-world` for the explicit two-jets of both caps, the whole annulus, and the ordered cross-pair audit.

## A full motion with spectral error below .155300 and marked displacement above .301488 of its initial diameter

Use the same long, rounded capsule, the same initial material coordinates, and curvature \(c\kappa_0(s)\). Let \(c=1-.416t\) on the full time interval. Set \(d=.584\), \(M=2.827\), \(B=M/[1+d(M-1)]\), and use the actual world scale \(\sigma(c)^2=M/[1+c(M-1)]\). This is a nonconstant continuous physical motion of the entire embedded sphere. Since \(\sigma\ge1\), it inherits the all-time two-sided rolling radius \(R=.270259\). Its unscaled initial diameter is below 2.641370409.

For \(z=-\kappa_0x\) on the bent part choose a fixed tensor \(h\) with longitudinal entry \((1+z)(1+dz)\), the original transverse entry and zero cross entry. On the straight and rounded caps take the initial metric. These agree across their common seams. Put \(g=(1+B)h/2\). Setting \(y=(1-d)z/(1+dz)\) and \(\tau=(c-d)/(1-d)\) gives \(0\le y\le B-1\), \(1+cz=(1+dz)(1+\tau y)\), and \(\sigma^2=B/[1+\tau(B-1)]\). The preceding pointwise inequalities with \(M\) replaced by \(B\) now give \(h\preceq G_t\preceq B h\) everywhere. The error against this one fixed \(g\) is at most \((B-1)/(B+1)<.155299749\). Smoothing the static tensor costs arbitrarily little inside the stated .155300 bound.

Use the same two marked material points for the entire movie. At both cap signs choose the rounded station whose true turn is \(\theta=1.3\) and the registered meridian point corresponding to the flat side \(x=0\) with outward section normal in the positive \(x\) direction. The correspondence is independent of \(c\), since the section and the registered rounding functions \(A,B_{\rm ax}\) are fixed. By reflection the exact unscaled half-chord equals
\[
 C_x(c)+(.94+B_{\rm ax})\cos(c\phi)+A\sin(c\phi), \qquad \phi=k(.4+.004).
\]
Here \(C_x(c)\) is the centerline's first coordinate at the end of the taper. The circular part gives \(\sin(.4kc)/(kc)\). The remaining taper contributes between \(.008\cos(c\phi)\) and \(.008\cos(.4kc)\). Integrating the positive excess \(1-r_*\theta'\) through the rounding gives \(r_*(1-\cos\theta)\le A\le r_*(1-\cos\theta)+.0002\) and \(r_*\sin\theta\le B_{\rm ax}\le r_*\sin\theta+.0002\).

The outward interval evaluation at the two actual endpoints gives an initial half-chord below .813687818 and a scaled terminal half-chord above 1.610030232. Every Euclidean rigid motion has maximum discrepancy on these two marks at least the increase of their half-chord. Every rigid placement of the initial surface has diameter below 2.641370409, giving the corresponding unmarked Hausdorff bound from the final chord. Hence \(\delta_{\rm mat}>.30148835D_0\) for both signs and \(\delta_E>.10954352D_0\). The verifier option `--truncated-proof` computes the directed bounds. Geometry and both displacements hold for the same embeddings and the same globally priced static tensor.

### The same two endpoint images require more than .0768 relative error under arbitrary registration

The uniform similarity changes this movie's true area. Let \(P\) be the meridian perimeter, \(\bar x\in[-.568,0]\) its arclength-mean horizontal coordinate, \(L=.4+.008+.94\), and \(\phi=k(.4+.004)\). The upper bound on \(|\bar x|\) follows from the full meridian width enclosure and the outward radial clipping, which only decreases that width. Before the global similarity the difference between the initial and terminal areas is \((1-d)\,2\phi(-\bar x)P\). Indeed the bent and straight portions have area density \((1-c\kappa_0x)\,ds\,dl\); both rounded ends are rigid. The initial total area is at least \(2P[L+\phi(-\bar x)]\). Therefore the ratio of the final true scaled area to the initial area is at least
\[
 B\left[1-(1-d)\frac{.568\phi}{L+.568\phi}\right]>1.16640933.
\]
Any two metrics within relative error \(\epsilon\) of one positive static tensor have area ratio at most \((1+\epsilon)/(1-\epsilon)\), including arbitrary independent material relabeling of the two images. This particular pair thus requires \(\epsilon>.07681343\). The [neutral-line alternative](R940-one-closed-rolling-Hu-motion-with-both-endpoint-displacements-preserves-area-and-integrated-mean-curvature-on-every-longitudinal-slice.md) changes the actual image family and exactly removes this area difference.
