# R938. A closed sphere with two nonconvex caps on the equal-perimeter oval: whole-time reach, both amplitudes, and the actual angular Gram deficit

**Proved.** The [equal-perimeter annulus](R938-an-exact-isometric-rounded-ellipse-annulus-with-both-amplitudes-and-uniform-reach.md) extends at both boundary circles to a smooth-in-time family of closed $C^2$ embedded material spheres. Relative to the diameter of the **whole closed initial sphere**, the material amplitude exceeds $0.3D$, the rigid-aligned image amplitude is positive and the reach exceeds $0.1D$ at all times. Both caps have an open set of negative Gaussian curvature already at time zero. The annulus keeps its full metric and both turning fillets keep two of their three metric entries. The third entry has a large, explicitly located deficit, so these closed positions do not solve the fixed-metric requirement.

## One fixed closed material and its spatial map

Use the preceding notation $B,E,L,c,r$, keep $h=1/4$ as half-height, and denote time by $s$. The horizontal support and curvature radius of the oval are
$$
 H_s=1-s+sr+sc\,e,\quad
 \rho_s=1-s+sr+sc\,b^2/e^3,\quad
 e(\phi)=\sqrt{\cos^2\phi+b^2\sin^2\phi},\quad b=1/20.
$$
Its material angle $u$ is true arclength; write $\phi=\phi_s(u)$ for the lifted increasing normal angle with $\phi_s(0)=0$, and $\gamma_s=H_sn+H'_sn'$. All appearances of the outer normal below use this actual angle. The belt is $(\gamma_s(u),y)$ with $-h\le y\le h$.

Set $R=23/100$, $\epsilon=1/500$, $\ell=\pi R/2+\epsilon$. Write $S(z)=10z^3-15z^4+6z^5$ on $[0,1]$, continued by $0$ and $1$ on the respective sides. On $0\le v\le\ell$ let
$$
 \beta(0)=0,\qquad R\beta'(v)=S(v/\epsilon)\,S((\ell-v)/\epsilon),\qquad
 d(v)=\int_0^v\sin\beta(l)\,dl,\quad z(v)=\int_0^v\cos\beta(l)\,dl.
$$
Since the ramps are disjoint and $\int_0^1 S=1/2$, $\beta(\ell)=\pi/2$. Reflection about $\ell/2$ interchanges sine and cosine, so $d(\ell)=z(\ell)=d_*$. Also
$$
 0\le d_*-R=\int_0^\ell \sin\beta(l)(1-R\beta'(l))\,dl\le\epsilon .
$$
In fact $d(v)+R\cos\beta(v)$ is increasing and at most $d_*$. The top and bottom fillets are
$$
 (\gamma_s(u)-d(v)n(\phi_s(u)),\ \pm(h+z(v))).
$$
Their normal-angle rings remain regular because $\rho_s-d(v)\ge r-d_*>0$.

Write $w_0=r-d_*\ge9/500$. The two remaining cap charts use fixed material disks $0\le w\le w_0$. Let $\chi(w)=S(2w/w_0-1/2)$ and define
$$
 \psi=u+\chi(w)(\phi_s(u)-u),\qquad
 J=w+\chi(w)[(1-s)(1-r)+sc\,e(\psi)].
$$
In $J_\psi$ take the angular partial with $w$ fixed. The planar cap position at height $\pm(h+d_*)$ is $Jn(\psi)+J_\psi n'(\psi)$. At each $w>0$ its curvature radius is $J+J_{\psi\psi}>0$. The support derivative at fixed $\psi$ is at least one, and $\psi_u=(1-\chi)+\chi\,\partial_u\phi_s>0$. Its rings therefore bound strictly nested convex domains and give a regular disk, covered once. More explicitly the normal component of its radial derivative is $J_w|_\psi$, which proves transversality. At the pole it agrees with the identity planar polar chart. Near $w=w_0$ the positions are the parallel rings $\gamma_s(u)-(d_*+w_0-w)n(\phi_s(u))$. At the fillet-to-plane join $\beta=\pi/2$, $\beta'=0$; these rings have the same value, first derivatives and second derivatives when $w$ decreases beyond $v=\ell$. At the belt join $\beta=\beta'=0$, yielding the full cylindrical two-jet. This constructs a fixed smooth material sphere with a $C^2$ path before the small modification below.

## Global radius for all the caps, fillets and their cross contacts

The preliminary surface bounds a convex body. Its horizontal slices are the nested disks of support $H_s(\phi)-d(v)$ at height $h+z(v)$ and their reflections, with the constant belt slices in between. For fixed $\phi$, the upper profile $-d$ as a function of height has slope $-\tan\beta$ decreasing from zero to $-\infty$. The slice support is therefore concave in height; intersection of these support half-spaces gives the convex solid, including both flat faces.

We verify a radius-$R$ inner tangent ball using a smaller offset and then a limit. For any $0<a<R$ subtract $a$ times the outward unit normal throughout the boundary. The belt now has support $H_s-a$. The upper fillet has support $H_s-d(v)-a\cos\beta$ at height $h+z(v)-a\sin\beta$; its normal angle is unchanged. Its meridian speed is $1-a\beta'>0$, its height increases for $v<\ell$, and its horizontal radius of curvature is at least $\rho_s-d(v)-R\cos\beta\ge r-d_*>0$. Since $d_* \ge R>a$, both flat inner faces are outside the central slab. The same nonincreasing slope $-\tan\beta$ proves convexity of the resulting smaller solid. Its cap faces have precisely the footprint of the outer planar cap at $v=\ell$. This inner solid plus the radius-$a$ three-dimensional ball is the original solid: in every supporting direction, the outer and matching inner points have the same normal and supports separated by exactly $a$. At each supporting point this gives an inner tangent open ball; convexity supplies the outer one. Taking $a\uparrow R$ yields both signed normal inequalities
$$
 2R\operatorname{dist}(q-p,T_pM)\le |q-p|^2
$$
for every pair of surface points. A point with two nearest points at distance $d<R$ would violate this inequality by projecting its contact chord onto its first unit normal. Thus the preliminary reach is at least $R$.

## A true nonconvex initial metric, with explicit transfer of the tube

On all of space use the same vertical shear at every time,
$$
 \Phi(x,y,z)=(x,y,z+\eta f(x,y)),\qquad
 f=(1-(x^2+y^2)/q^2)_+^4,\quad q=1/256,\quad \eta=q^2/10^4 .
$$
It has an explicit inverse obtained by subtracting the height function. The planar disks of radius $q<w_0/4$ belong to the identity polar cores of both caps, at all phases. The rest of the preliminary surface has horizontal radius greater than $q$, except in these cap cores, by the strict nesting just proved. The shear leaves the belt and both fillets exactly as displayed. In the cap disk $0<\xi=(x^2+y^2)/q^2<1$, the two Hessian eigenvalues of $f$ are $-8(1-\xi)^3/q^2$ and $-8(1-\xi)^2(1-7\xi)/q^2$. For $1/7<\xi<1$ the graph on each cap has negative Gaussian curvature, including at $s=0$.

Globally $|\nabla f|\le8/q$ and $\|D^2f\|\le56/q^2$. Put $a_0=8\eta/q$, $B_0=56\eta/q^2$. Then $\Phi$ has upper and lower Lipschitz factors $1+a_0$ and $1-a_0$, and its derivative is $B_0$-Lipschitz. At any $p,q'$ of the preliminary surface, expand $\Phi(q')-\Phi(p)$ at $p$. The linear tangential part belongs to the transformed tangent plane; the remaining distance to that plane is at most
$$
 \left((1+a_0)/(2R)+B_0/2\right)|q'-p|^2 .
$$
The preceding nearest-point argument gives the transformed whole-surface bound
$$
 \operatorname{reach}(\Phi F_s)\ge (1-a_0)^2/[(1+a_0)/R+B_0]>9/40 .
$$
The last inequality follows already from $a_0<1/10000$ and $B_0<6/1000$.

## Both amplitudes on the completed sphere, and the unsolved scalar on the turning band

The true initial closed body lies in horizontal radius one and in heights $|z|\le h+d_*+\eta<49/100$. Consequently $D\le2\sqrt{1+(49/100)^2}<9/4$. The whole-surface reach is strictly greater than $D/10$. On the unchanged belt the two opposite vertical-normal material points give $\delta_{\rm mat}\ge1-r-c/20> (3/10)(9/4)$ from their chord change. The terminal horizontal chord gives $\delta_{\rm E}\ge r+c-D/2>0$. These bounds allow every translation and every orthogonal alignment, including reflection.

Freeze the full material metric to the initial completed immersion. On the belt all its rows are exactly unchanged. On each fillet the metric in the fixed coordinates $(u,v)$ is
$$
 (1-d(v)/\rho_s(\phi_s(u)))^2\,du^2+dv^2 .
$$
At $s=1,u=0,v=\ell$, the radius $\rho_1(0)=r+c/400<0.253$, since $c\le3\pi/8<1.18$. With $0.23\le d_*\le0.232$ the angular square ratio to its initial value is less than $(0.023/(0.253\cdot0.768))^2<0.02$. Continuity gives an open region of severe angular strain. The varying planar cap annuli also require their own full metric corrections. The negative-curvature cap cores themselves keep their first form. These estimates identify the physical rows still requiring change in a whole closed family that already meets the two amplitude and all-time thickness tests. The earlier [marked mirrored cylinder](R885-a-complete-marked-mirror-cylinder-seed-with-a-global-normal-tube.md) uses a fixed oval as its cylindrical image up to rigid rotation. Here the circumscribed support, enclosed shape and width of each end ring change.

## A second marking on the entire same closed shape fixes the angular row everywhere

All horizontal rings, including every ring inside a planar cap, have support of the form $A(l,s)+C(l,s)e(\phi)$, where $l$ is its meridian label. Write $J_E(\phi)=\int_0^\phi b^2/e(\alpha)^3\,d\alpha$ with its increasing lifted continuation and $P=A+CL/(2\pi)$. On the belt $P=1$, on either fillet $P=1-d(v)$, and on each cap $P=w+\chi(w)(1-r)$. Thus $P$ is independent of time. Give each ring the label $\theta$ defined by
$$
 A\phi+C J_E(\phi)=P\theta.
$$
The positive angular density is $A+Cb^2/e^3$. At the poles $\phi=\theta$ in an entire neighborhood. The implicit formula agrees to second order at each join because the coefficients $A,C$ do so in the joined coordinates. This gives a second well-defined motion of the same fixed material sphere, with the same initial immersion. It coincides with the preceding marking on the belt (so both material witnesses persist) and with the identity on the cap cores. Its geometric images, global diameter and reach are identical at every time.

With $T=n'$ the spatial angular derivative is $PT$. Off the central cap cores the meridian has horizontal components $V n+U T$, where
$$
 V=A_l+C_l e,\qquad U=C_l e'+P_l\theta-A_l\phi-C_lJ_E(\phi).
$$
The shear inside the disk cores depends only on the radial label there. Hence the angular metric entry is exactly $P^2$ on the entire sphere, including the cores by continuity. The other two entries away from the cores are $PU$ and $V^2+U^2+z_l^2$. On the fillets $V=-\sin\beta$ and $U=\sin\beta(\phi-\theta)$. At $s=1$, $v=\ell$, $\phi=\pi/4$, we have $0<A=r-d_*\le0.02$, $C=c<1.18$, $P\ge0.768$, and
$$
 J_E(\pi/4)\le (\pi/4)\,2\sqrt{2}/400 .
$$
It follows that $\theta<0.031$ and $U=\pi/4-\theta>3/4$. The whitened off-diagonal entry alone then exceeds $3/4$ in absolute value. A general orientation-preserving relabeling of each fixed fillet ring that keeps its angular metric is allowed one additive phase: its arclength is $P\theta+k(v)$ on a lifted arc. At any fixed $v$ with $\sin\beta>0$ the tangential speed becomes $P_v\theta+k'(v)-A_v\phi=\sin\beta(\phi-\theta)+k'(v)$. Vanishing at all $\theta$ forces $\phi-\theta$ constant, which would make the ring's angular curvature radius constant. This is impossible on the noncircular ovals for $s>0$. The orientation of a smooth relabeling from the identity cannot change sign. This obstruction allows arbitrary per-ring phase and still concerns only reparametrizations that preserve the given meridian levels. It calls for a physical change of the transitioning surface or a map that also moves levels.

A reconstruction is [the closed oval and its two material markings](../scripts/r938_closed_equal_perimeter_oval_with_two_nonconvex_caps_and_two_material_markings.py).
