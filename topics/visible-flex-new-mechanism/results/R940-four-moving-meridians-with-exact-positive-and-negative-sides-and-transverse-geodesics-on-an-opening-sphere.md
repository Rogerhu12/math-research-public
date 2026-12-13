# Four moving meridians with exact positive and negative sides and transverse geodesics on an opening sphere

**Proved.** In the [four-strip sphere](R940-two-complete-polar-disks-and-four-meridian-strips-of-fixed-metric-open-by-six-on-a-closed-thick-sphere.md) the sliding cylindrical arcs can be replaced by new meridians bearing **open saddle and elliptic patches on both sides**, on the same exact metric as the polar disks and central strips. All eight side extensions are present simultaneously. In particular every quarter of the sphere has two facing negative-curvature collars. At the middle of the sphere these give segments of unit-speed transverse geodesics, nonasymptotic all the way through each open saddle segment, with explicit space frames and endpoints. The shape varies on the saddles.

The full auxiliary closed family has
$$
 D<9.75,\qquad \operatorname{reach}>.98,\qquad
 \delta_{\rm mat}>3.17>.32D,\qquad \delta_{\rm E}>.1 .
$$
Here $D$ is initial diameter. The four unmarked complementary disks still require a new common-metric filling. The formulas below specify the germs on the sides that such a filling would have to meet.

## A scaled vertical motion with a fixed length at each turn

Use the convex horizontal section $C$ of the preceding proof, with radial factor now fixed at $.30$. In that proof rescale both inserted cap graphs, their marked disks, and the beginnings of the flat ports by the common factor $.60$ in all three coordinates. Thus the graphs vanish outside radius $.264$ and are exactly planar near the four ports from radial coordinate $.2604$ and transverse width $|v|\le .003$. The small polar parameter $p$ can again be chosen as small as needed and then kept fixed.

Let
$$
 \lambda=(1-t)\,.9995+t\,.12,\qquad
 \beta=\arccos\lambda,\qquad T=1.5,\qquad d=1.90,\qquad L=1.58 .
$$
Construct a vertical plane meridian starting horizontally at the edge of the flat bottom. On $[0,T]$ take its angle to the horizontal to be $\psi=\beta h(s)$, where $h(0)=0$, $h(T)=1$. For $h'$ normalize a smooth positive interior cutoff bounded by one before normalization, with unit plateau on $[.003,T-.003]$ and flat to all orders at the endpoints. Then
$$
                0\le\psi'\le\beta/(T-.006)<1 .
$$
Write $(x_1,z_1)$ for this first displacement, and measure all horizontal displacements from the edge.

Next take a middle part with longitudinal arclength $u$ of total length $2d+2L$. First keep $\theta=0$ for length $d$, then turn $\theta$ to $\pi$ over $2L$, and finally keep $\theta=\pi$ for length $d$. Use $\theta'$ equal on the turn to a symmetric smooth cutoff with total integral $\pi$, positive throughout its open interval and flat at the ends, with $\theta'\le1$. This is possible by taking a plateau of length $2L-.006$ before normalization. The actual unit tangent is
$$
          (\lambda\cos\theta,q),\qquad q=\sqrt{1-\lambda^2\cos^2\theta}.
$$
Its angle increases from $\beta$ to $\pi-\beta$ at rate $\lambda\sin\theta\,\theta'/q\le1$. The maximum horizontal displacement is
$$
              x_1+\lambda(d+b),\qquad 1\le b\le1+L-\pi/2<1.01 ,
$$
where $b$ is the integral of $\cos\theta$ on the first half of the turn, equal by symmetry of the two halves of the turn to the maximum additional unscaled horizontal displacement. The bound on $b$ uses $\int\cos\theta\,\theta'=1$ on that half. We also have
$$
             1\le\int_{\rm first\ half}\sin\theta\,du\le 1+L-\pi/2 .
$$
After the middle part use the reflected reverse of the initial turn of length $T$. The endpoint is vertically over the start, at height $2Z$ with
$$
                   Z=z_1+d\sqrt{1-\lambda^2}+\int_{\rm first\ half}q\,du .
$$
This is a smooth convex meridian, with tangent angles from zero to $\pi$. By the parallel-curve construction in the preceding proof, putting it at every normal of $.30\partial C$ and closing by two plane caps gives a closed embedded sphere with a single-valued normal map for all offsets strictly below one in magnitude. The proof there needs only the monotone angle, the curvature bound one, and the reflected symmetry with $Z\ge 1$. In the present case the angle is strictly between zero and $\pi$ on the open meridian.

## Transverse profiles on the actual moving middle part

In the four straight ports take Cartesian coordinates $(x_{\rm rad},v,z)$ with $x_{\rm rad}$ measured from the central axis. On the whole middle part write $A_\lambda(u)$ for the meridian at $v=0$ so that
$$
              A_\lambda'=(\lambda c,0,q),\qquad c=\cos\theta .
$$
For $|v|<.007$ take a smooth odd function $\mu(v)$ which vanishes for $|v|\le .0015$. Its size in $C^2$ will be chosen small, in particular $|\mu|<.06$. On $.0015<v<.0055$ take a negative bump, strictly decreasing on the first half and strictly increasing on the second, vanishing elsewhere for $v>0$. Set
$$
 \begin{aligned}
 r_\lambda(v)&=\sqrt{1-\mu(v)^2/\lambda^2},\\
 B_\lambda(v)&=\int_0^v (\mu(w)/\lambda,r_\lambda(w),0)\,dw,\\
 X_\lambda(u,v)&=A_\lambda(u)+B_\lambda(v).
 \end{aligned}
$$
Use this on the middle part at least for $.01\le u\le 2d+2L-.01$ and $|v|\le .006$. The full three metric entries are
$$
             1,\qquad c\mu,\qquad 1 .
$$
In the orientation of $X_u\times X_v$ the unit normal is
$$
 N=\frac{(-q r_\lambda,\ q\mu/\lambda,\ \lambda c r_\lambda)}
             {\sqrt{1-c^2\mu^2}} .
$$
The mixed second entry is zero and the two pure entries, each multiplied by $\sqrt{1-c^2\mu^2}$, are
$$
         \lambda\sin\theta\,\theta' r_\lambda/q,\qquad
                           -q\mu'/(\lambda r_\lambda).
$$
In particular
$$
                 K=\frac{-\sin\theta\,\theta'\mu'}{(1-c^2\mu^2)^2}.
$$
Across the actual turn the increasing and decreasing parts give both signs, independent of $\lambda$. The parity of $\mu$ gives the same ordered pair of signs going out on the other side. On either open saddle the pure entries vary at the middle of the turn because $\lambda r_\lambda=\sqrt{\lambda^2-\mu^2}$ varies strictly. All these computations apply on open pieces adjoining the original moving strip.

For an auxiliary filling use the unperturbed normal-parallel sides and add the displacement $B_\lambda(v)-(0,v,0)$ multiplied by a fixed smooth cutoff in $(u,v)$. Make it one on the rectangle just specified, supported inside $0<u<2d+2L,\ |v|<.007$. The available physical straight width on each side is at least $.30\cdot.05=.015$. The two initial and final turns of length $T$ are unchanged.

Mark the two fixed polar disks as before, and mark the four complete strips $|v|<.0015$ by longitudinal arclength and transverse position. Also mark the rectangles on which the cutoff is one by $(u,v)$. The overlap agrees pointwise with the previous markings. For this motion all three longitudinal lengths $T,2d+2L,T$ are fixed. The entire auxiliary family outside the two graph insertions can already be registered by the fixed section parameter of $.30\partial C$ and the same meridian arclength starting at its edge, including in the formulas using cutoffs. At the caps this agrees smoothly with the horizontal marking using signed distance to the edge as local longitudinal coordinate. The graph insertion then gives $C^2$-continuous markings. Truncate the marked rectangles for instance at $|v|=.0045$, inside the regions of strictly positive $\mu'$ adjoining the unmarked sides. Shrinking also at the longitudinal ends of the rectangles, one obtains a compact connected neighborhood with the exact fixed metric. Adding the two side rectangles of each strip along their long edges keeps the same topology and still leaves four complementary disks.

## Cut data on the transverse geodesics

On $u=d+L$ one has $c=0$. Use local horizontal coordinates for one port and put
$$
 R=.30+x_1+\lambda(d+b),\quad
 I(v)=\int_0^v\mu(w)\,dw,\quad J_\lambda(v)=\int_0^v r_\lambda(w)\,dw .
$$
The arc in this section and the two unit tangents are
$$
  X=(R+I(v)/\lambda,J_\lambda(v),Z),\qquad
  X_u=e_3,\qquad X_v=(\mu/\lambda,r_\lambda,0).
$$
In particular $X_{vv}$ is perpendicular to both tangents, so these are genuine geodesic arcs of the common metric. On $.0035<|v|<.0055$ the normal acceleration and mixed entry are
$$
                -\frac{\mu'(v)}{\sqrt{\lambda^2-\mu(v)^2}}<0,\qquad 0 .
$$
The common $K$ on each such arc is $-\theta'(d+L)\mu'<0$. The accelerated direction is opposite to the inward normal. The neighboring port uses the quarter-turned copy with the opposite transverse sign at its near side. These simultaneous formulas apply with the same $\lambda$ on all eight ends. They give noncharacteristic data for a transverse saddle extension. The remaining arcs between the ports would have to accommodate the large change of $R$.

## Thickness and the two types of displacement

First use the unperturbed spheres with zero graph and $\mu=0$. At initial time $q\le \sin\theta+\sqrt{1-\lambda^2}$, so
$$
 Z_0<1.01+(T+d+L)\sqrt{1-.9995^2}<1.168 .
$$
The horizontal radius is at most $.30(1.005)+T+d+1.01=4.7115$. Thus $D<9.71$. At the final time
$$
 Z_1\ge \frac{(T-.006)(1-.12)}{\arccos(.12)}
                          +(d+L)\sqrt{1-.12^2}>4.36 .
$$
Here the integral of $\sin\psi$ on the first turn is bounded below by integrating in $\psi$ with the speed upper bound. Consequently half the change in pole distance exceeds $3.19$.

At that time the meridian has $x\ge x_1\ge\sin\beta$ throughout the middle part, by $\psi'\le1$. The convex hull contains a round disk of radius $.30(.99)+\sqrt{1-.12^2}$ in every horizontal plane through that part. The range of heights there is at least $2(d+L)\sqrt{1-.12^2}$. Hence the final minimum width is greater than $2(1.289)$, whereas the initial one is below $2(1.168)$. Half the difference exceeds $.12$.

Now insert the small polar parameter and take $\mu$ equal to a sufficiently small positive multiple of the prescribed signed profile. Both changes tend to zero in $C^2$ uniformly in time. All three strict size and motion bounds in the statement follow from the preceding estimates. For reach use the normal map on $[-.99,.99]$ and the uniform stability proof in the preceding construction. It gives reach at least $.99$ including the cutoffs and the real saddle regions.

Finally, the unperturbed area changes strictly between the two ends. To see this, the area of a side parallel per unit meridian length is $.30\,\operatorname{perimeter}(C)+2\pi x$. The displacement $x$ along the first turn decreases with decreasing $\lambda$, by the expression for $\psi$. On the middle piece it is $x_1$ plus $\lambda$ times the nonnegative primitive of $\cos\theta$. Reflection handles the upper turn. The decrease is strict in the interior of the middle piece, and the cap areas are fixed. This area difference persists for the small perturbations above. Thus the geometric filling used to prove the global bounds still requires replacement for the full metric problem.
