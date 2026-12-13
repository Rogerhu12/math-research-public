# A fixed width hyperbolic waist and two complete caps on one thick folding sphere

**Proved.** The [original five-mode waist](R940-a-five-mode-intrinsic-curvature-oval-for-the-two-mirror-reconstruction-has-both-large-material-signs.md) admits a full common metric on a belt of specified width inside an actual closed motion with both displacements. The construction uses the original five coefficients, including the $.004$ shape change, and the original shift of labels. The surface is a $C^2$ embedded sphere continuous in spatial $C^2$ for $0\le t\le1$. It satisfies
$$
 D_0<2.97,\qquad \operatorname{reach}\ge .301,\qquad
       \delta_{\rm mat}(1)>.90403>.3D_0,\qquad \delta_{\rm E}(1)>0 .
$$
On the whole annulus
$$
       s\bmod 2\pi C,\qquad |r|\le .20,\qquad C=1.0477
$$
the exact material metric at every time is
$$
         dr^2+\cosh^2(.20r)\,ds^2 .
$$
Its area exceeds $2.63$. The full negative Gaussian curvature on this region is $-.04$. The meridians normal to the waist give an intrinsic registration. The other two pieces are disks. **Their common metric remains unsolved.** We give actual thick closed fillings of the two disks, including the transition out of the saddle and all the normal layers through the two end planes.

The method gives an explicit width by a scalar wave equation even when the curvature along the waist has a large ratio of maximum to minimum. We will need bounds for tilt and horizontal curvature inside the belt, for its change to circularly rounded caps, and for the global ordering of all the normal layers.

## Waist data and the initial radius

Use $\phi=s/C+\pi t/2$ and
$$
 \begin{aligned}
 (a_1,\ldots,a_5)&=(1.2862+.004t,.6673,.2500,.0567,.0038),\\
 \alpha(\phi)&=\phi+\sum_{j=1}^5 a_j\frac{\sin(2j\phi)}{2j},\qquad
                  q=\partial_\phi\alpha,\\
 T&=(-\sin\alpha,\cos\alpha,0),\qquad E=e_z,\qquad
 N=(-\cos\alpha,-\sin\alpha,0).
 \end{aligned}
$$
Use the centered primitive $O$ with $O_s=T$. It is the strictly convex planar oval of the cited proof. Its principal intercepts are
$$
            (P,Q)= C\int_0^{\pi/2}(\sin\alpha,\cos\alpha)\,d\phi .
$$
From that proof,
$$
 .18\le q\le 3.268,\qquad P(0)<1.42311,\qquad
 Q(1)>.51906,\qquad P(0)-Q(1)>.90403715 .                               \tag{1}
$$

We also need the largest and smallest supports. The initial Bernstein coefficients of $10^4 q$ in $\cos^2\phi$ have consecutive differences
$$
                219.2,\quad1109.6,\quad-259.2,\quad900,\quad28830.4 .
$$
One bisection by repeated adjacent averaging gives positive Bernstein coefficients for this degree-four list on each half interval, with minimum above $219$. The time term is increasing in $\cos^2\phi$. Thus $q$ is decreasing on the first quadrant and the curvature radius $C/q$ is increasing there as a function of the normal angle. For the support $p$ in normal angle $\varphi$ we have $p''+p=C/q$. Consequently $w=p'$ satisfies $w''+w\ge0$ with zero values at $0,\pi/2$ by the two symmetries. It follows that $w\le0$, for instance by the Dirichlet kernel for $-d^2/d\varphi^2-1$ on this interval, equal for $x\le y$ to $\sin x\cos y$. Hence the largest support is $P(t)$ and the least is $Q(t)\ge Q(1)$. In particular every initial waist point has norm at most $P(0)$.

## A wave equation with quantitative control on a full period

Put $k=.20$, and along the waist introduce $u$ by
$$
 \beta_0=\arctan\big(q/(Ck)\big),\qquad
             du/ds=1/\cos\beta_0 .
$$
Use $u=0$ at $\phi=0$, and work periodically with the resulting $u$ period. There is no reason to identify $u$ itself as a material coordinate across poses. On $|v|\le .60$ solve
$$
 \beta_{uu}-\beta_{vv}=k^2\sin\beta\cos\beta,\qquad
               \beta(u,0)=\beta_0(u),\quad\beta_v(u,0)=0 .              \tag{2}
$$
For $v\ge0$ the integral equation for $\beta$ is the average of $\beta_0(u+v)$ and $\beta_0(u-v)$ minus
$$
       \frac{k^2}{2}\int_0^v\int_{u-v+y}^{u+v-y}
                                     \sin\beta(x,y)\cos\beta(x,y)\,dx\,dy .
$$
Its integral operator has Lipschitz constant at most $k^2(.60)^2/2<.008$ in the uniform norm. This gives a unique periodic solution, even in $v$. Differentiation of the integrals at their endpoints gives smoothness successively from continuity, and smooth dependence on the data follows from the contraction for the linearized integral with the same bound. One can use the lifted real $u$ line throughout or translate the origin of a characteristic triangle before differentiating the data.

Initially $.7097<\beta_0<1.507$. The deviation from the average is at most $k^2v^2/4$. This first places $\beta$ between zero and $\pi/2$, making the deviation nonpositive. Thus
$$
                 .706<\beta\le\max\beta_0\le\arctan(3.268/(Ck)).
                                                                            \tag{3}
$$
A second consequence is
$$
 \left|\int_0^v\beta_u(u,y)\,dy\right|
 \le \frac{\max\beta_0-\min\beta_0}{2}+\frac{k^2v^2}{4}.                  \tag{4}
$$
Indeed the integral of the differentiated initial average is the half difference of the two endpoint values. Differentiating the inner integral at its endpoints gives an error of size at most $k^2y/2$ at height $y$.

Use the orthonormal frame $(T,E,N)$ initialized as above, with $N$ pointing inward. Define the immersion $X$ from $O$ by
$$
 \begin{array}{ll}
 T_u=\beta_v E+k\sin\beta\,N,          & T_v=\beta_u E,\\
 E_u=-\beta_v T,                       & E_v=-\beta_u T-k\cos\beta\,N,\\
 N_u=-k\sin\beta\,T,                   & N_v=k\cos\beta\,E,\\
 X_u=\cos\beta\,T,                     & X_v=\sin\beta\,E .
 \end{array}                                                               \tag{5}
$$
The $u$ equations hold initially since $\alpha_u=k\sin\beta_0$. Directly the mixed derivatives agree by (2), with the $T$ equation using $\beta_{vv}+k^2\sin\beta\cos\beta=\beta_{uu}$. Integrating in $v$ gives the full system by uniqueness of the linear equations for the $u$ discrepancies. This also proves periodicity, mirror symmetry in the waist plane and time continuity. The metric is $\cos^2\beta\,du^2+\sin^2\beta\,dv^2$. With $S$ the derivative of the outward normal, the two principal directions are $T,E$, with respective rates
$$
                       k\tan\beta,\quad -k\cot\beta .
$$
In particular $\|S\|<3.12$ by (3).

## Tilt, convexity and the material width

Compare the vertical transport in (5) with transport dropping only the $k\cos\beta$ rotation. The comparison uses the relative rotation of the two orthonormal frames. Conjugating the omitted angular velocity preserves its size, so the rotation distance is at most $k|v|\cos(.706)$. By (4),
$$
 \angle(E,e_z)\le \tfrac12(1.507-.7097)+.0036+.60k\cos(.706)<.495 .
$$
Also $N$ moves from its initial horizontal direction by angle at most $.153|v|$. With $z=X\cdot e_z$ this yields
$$
            z_v=\sin\beta\,E\cdot e_z>.57,\qquad
       S_{11}=\langle S e,e\rangle
        \ge k\tan(.706)\cos^2(.495)-k\cot(.706)\sin^2(.495)>.078          \tag{6}
$$
for a horizontal unit tangent $e$. Indeed $|E\cdot e|\le\sin(.495)$. Every section at $|z|\le .27$ is a periodic regular curve. Its outward horizontal normal is the normalized horizontal projection of $-N$. The turning has constant sign by (6) and degree one by continuation from the waist. A curve with this property is strictly convex and embedded, as its normal angle parameter gives a unique maximizing point for each direction. Thus these sections define an embedded annulus.

Here are details verifying that (2) gives the stated **common** metric over a fixed material domain. Develop the abstract metric of (5) into the hyperbolic cylinder with metric $dr^2+\cosh^2(kr)ds^2$, $s\bmod 2\pi C$, taking the waist to $r=0$. For an explicit construction in Minkowski space with signs $(-,+,+)$, use
$$
   Y(s,r)= k^{-1}(\cosh(kr)\cosh(ks),\,\cosh(kr)\sinh(ks),\,\sinh(kr)).
$$
Initialize along $r=0$ with the two unit tangent directions of increasing $s,r$. For the developing map $Y$ solve $Y_u=\cos\beta\,A,\ Y_v=\sin\beta\,B$ along with
$$
 \begin{array}{ll}
 A_u=\beta_v B+k^2\cos\beta\,Y, & A_v=\beta_u B,\\
 B_u=-\beta_v A, & B_v=-\beta_u A+k^2\sin\beta\,Y .
 \end{array}
$$
The equations preserve the Minkowski products, and the mixed derivatives agree by (2). They produce a local isometry on the whole strip. Increasing $u$ by its period acts on $Y$ by the boost corresponding to $s\mapsto s+2\pi C$, by the initial data and uniqueness. This gives the claimed cylinder target.

Starting at the waist, lift all its normal segments up to $|r|\le .38$. The lift is defined by the local inverse, since reaching the edge $|v|=.60$ would need length at least $.60\sin(.706)>.38$. Compactness modulo the period gives continuation. The resulting inverse on $|r|\le .38$ is injective, since its composition with the development is the identity. It contains all points with $|v|\le .37$: the path at fixed $u$ from the waist to such a point has length at most $.37$ and its developed path lifts uniquely. In particular it includes all points with $|z|\le .21$ by (6). Conversely $|r|\le .20$ implies $|z|\le .20$ by the length of the normal segment. The entire claimed common annulus is inside the portion we retain.

## Turning the saddle into a stationary vertical tangent

Write $p(\varphi,z)$ for the support of the horizontal sections just constructed. With $n=(\cos\varphi,\sin\varphi)$ and $e=(-\sin\varphi,\cos\varphi)$, the position and outward normal are
$$
              (pn+p_\varphi e,z),\qquad
              \mathcal N=(n,-p_z)/\sqrt{1+p_z^2}.
$$
For $0\le z\le .27$ the bound on $N$ gives
$$
              |p_z|\le \tan(.153\,z/.57)\le .27 z<.074 .                \tag{7}
$$
Set $\rho=p+p_{\varphi\varphi}$, $D=1+p_z^2$. In the orthonormal basis consisting of $e$ and $(p_z n,1)/\sqrt D$, direct differentiation gives the quadratic form
$$
  S(\xi,\zeta)=\frac{(\xi-p_{\varphi z}\zeta/\sqrt D)^2}{\rho\sqrt D}
                             -\frac{p_{zz}}{D^{3/2}}\zeta^2 .
$$
In particular $S_{11}=1/(\rho\sqrt D)$, and
$$
        0<\frac{p_{zz}}{D^{3/2}}=\frac{k^2}{S_{11}}<.514.                \tag{8}
$$
Thus $p_z\ge0$ on this half by reflection.

Keep the actual surface through $H=.21$. For $H\le z\le Z=.33$ take $W=.12$, $w=(z-H)/W$ and replace the support by $p(\varphi,\eta(z))$ with
$$
               \eta=H+\tfrac W2\left(w+\frac{\sin(\pi w)}{\pi}\right),
               \qquad h=\eta'=\tfrac12(1+\cos(\pi w)).
$$
This gives $\eta(Z)=.27$, $h(Z)=0$, $\eta''(H)=\eta''(Z)=0$. It matches through two derivatives at both ends, at the second end to a straight extrusion. Write $D_*=1+h^2p_z^2$ and $d=\sqrt{D/D_*}$. From the quadratic form the new shape satisfies
$$
            S_*(\xi,\zeta)=d\, S(\xi,h d\,\zeta)
                                      -\eta''p_z\,\zeta^2/D_*^{3/2}.
$$
The first coefficient in the absolute quadratic form bound is at most $3.12d<3.13$. The second is bounded by
$$
    3.12 h^2 d^3 +.074(\pi/W)\sqrt{h(1-h)}
        \le 3.146 h^2+1.938\sqrt{h(1-h)} <3.301 .                         \tag{9}
$$
One exact short check for the last inequality is to loop $i=0,\ldots,999$ and compare
$$
 (3.301-3.146(i+1)^2/10^6)^2>1.938^2(i+1)(1000-i)/10^6
$$
for each consecutive interval of length $.001$. Also the new second derivative of the support with respect to height, divided by $D_*^{3/2}$, has absolute value below one. Indeed its contributions from $h^2p_{zz}$ and $\eta''p_z$ have opposite signs, with separate bounds $.514d^3$ and $.074\pi/(2W)$.

The transition has Gaussian curvature **strictly greater** than $-k^2$ in its interior. In fact its determinant is
$$
                -k^2 h^2 d^4-d S_{11}\eta''p_z/D_*^{3/2},
$$
and $hd^2<1$ for $h<1$ because $h p_z^2<1$.

## Closed disks and the global reach

At $Z$ the horizontal curve has curvature radius above $1/3.13$ by (9). Denote its support by $p_*$ for this paragraph. Add an inward rounding in the vertical normal plane as follows. Use arclength $\ell$ from zero to $U=.48$. The angle $\psi$ from the vertical starts at zero and ends at $\pi/2$. Its derivative is constant $(\pi/2)/(U-\epsilon)$ except for two terminal ramps of length $\epsilon=.001$, where it is multiplied by
$$
                   h_5(x)=10x^3-15x^4+6x^5
$$
at the distance from the closest end divided by $\epsilon$. The integral is exactly $\pi/2$ by symmetry. Put
$$
   a'=\sin\psi,\qquad j'=\cos\psi,\qquad a(0)=j(0)=0 .
$$
Use the horizontal support $p_*-a(\ell)$ at height $Z+j(\ell)$. Put $b_*=2(U-\epsilon)/\pi$ so $.304<b_*<.305$ and $0\le b_*\psi'\le1$. Then
$$
 \begin{aligned}
 b_*(1-\cos\psi)&\le a\le b_*(1-\cos\psi)+\epsilon,\\
 b_*\sin\psi&\le j\le b_*\sin\psi+\epsilon .
 \end{aligned}                                                            \tag{10}
$$
This follows by integrating with $b_*\psi'$ and then with the remaining nonnegative factor of integral $\epsilon$. The terminal common value $a_*=a(U)=j(U)$ is less than $.306$. All the inward curves are strictly convex. Close by the planar disk at that height and reflect the entire cap in the waist plane. At the initial and terminal ends the profile has zero curvature, so the joins are $C^2$. For instance at the terminal end continue in the same coordinates with $a'=1,j'=0$ on a planar collar. The inward rate there stays regular since $a_*<1/3.13$. The two principal rates on the rounding are $\psi'$ and $\cos\psi/(\rho_*-a)$ with $\rho_*=p_*+p_*''$. Both are below $1/.301$, since
$$
                         a_*-a\ge b_*\cos\psi .
$$

Here is a check including all separated points. Use signed normal offset $\lambda$ in $(-.301,.301)$ with positive direction outward. On the central and transition parts write $p$ now for the applicable support. The new height at fixed normal angle is
$$
                z_\lambda=z-\lambda p_z/\sqrt{1+p_z^2}.
$$
Its derivative in $z$ is positive by (8) and the bound after (9). It ranges from $-Z$ to $Z$ with the same endpoints. The offset is regular by the rate bounds. Its horizontal section at fixed new height has horizontal normal $n$ and is a regular curve parameterized by $\varphi$. This follows from normal preservation under the offset, and from invertibility of the new height parametrization. Thus the horizontal curve is strictly convex with outward normal $n$, also by continuity from zero offset. Its support is $p+\lambda/\sqrt{1+p_z^2}$ at the corresponding preimage height. At fixed new height its derivative in $\lambda$ is $\sqrt{1+p_z^2}>0$ by implicit differentiation.

On the upper rounding the horizontal support and height of a layer are
$$
             p_*-a+\lambda\cos\psi,\qquad Z+j+\lambda\sin\psi .
$$
The first still describes a strictly convex section by $a_*-a\ge b_*\cos\psi$. The second increases until the terminal plane, since its derivative is $(1+\lambda\psi')\cos\psi$. At a fixed interior height the support increases in $\lambda$ with derivative $1/\cos\psi$. This strict nesting persists up to the terminal plane of the smaller layer by continuity and strict increase on the remaining interval. The terminal disks of different layers have different heights. Reflection handles the bottom part. These tests prove each layer embedded and all layers disjoint. Any point at distance less than $.301$ from the original compact closed surface has a normal nearest segment, so it has only one nearest point. This proves the uniform reach.

## Diameter, motion and registration

At time zero (1) and (7) give the horizontal support bound
$$
           P(0)+.27(.27)^2/2<1.434
$$
through height $Z$. At the upper rounding the horizontal norm is bounded by $1.434-a$ and the height by $Z+j$. By (10), the norm in space is at most
$$
              .306+\sqrt{(1.434-.304)^2+.332^2}<1.485 .
$$
The same estimate covers both terminal planes by convexity, and covers the earlier portions as well. This proves the initial diameter estimate.

There is one continuous registration in spatial $C^2$ with the exact Fermi coordinates on $|r|\le.20$. Indeed the physical spheres are radial graphs. On the central part and transition, the support of the tangent plane is positive because $p\ge Q(1)>.51906$ and $|z p_z|\le .33\cdot .074$. On the rounding both contributions from horizontal and vertical supports are nonnegative, with their sum positive, and the planes are immediate. Radial projection is therefore a local diffeomorphism, hence a covering of the sphere by compactness and a diffeomorphism by simple connectedness. These radial charts and their inverses are continuous in spatial $C^2$ by the explicit construction. In the open part $|r|<.21$ prescribe the projected Fermi labels from (5) and the development. Their motion is smooth in space and time there. Its velocity on the radial sphere, multiplied by a smooth cutoff in $r$ equal to one through $.20$ and zero near $.21$ in absolute value, extends by zero to a smooth time-dependent field. Its flow extends the prescribed marking by uniqueness. Compose with the radial inverse for the claimed registration.

The opposite waist labels $s=0,\pi C$ give half-chord change $P(0)-Q(1)>.90403715$ by (1). This works for either orthogonal alignment sign. For the unmarked displacement, a congruence would carry the waist to a closed geodesic lying in the locus of curvature $-k^2$. By the strict transition estimate and nonnegative curvature of both roundings and both end planes, that locus lies within $|z|\le .21$, inside the Fermi chart proved above. Its only closed geodesic as an image is the waist. In fact the geodesic equation
$$
          r''=k\sinh(kr)\cosh(kr)(s')^2
$$
precludes a positive maximum or negative minimum for a regular unit-speed geodesic. The waist maximum curvature is $(3.264+.004t)/C$ and changes strictly. Thus the initial and last surfaces are incongruent. The Hausdorff infimum over rigid motions is positive since any sequence approaching zero has bounded translations and a convergent subsequence.

## Reproduction and fixed-input convergence on the belt

Use the [JavaScript generator](../scripts/r940_integrate_a_fixed_hyperbolic_waist_on_a_closed_thick_folding_sphere.js) with Node. From the topic directory, examples are

```sh
node scripts/r940_integrate_a_fixed_hyperbolic_waist_on_a_closed_thick_folding_sphere.js
node scripts/r940_integrate_a_fixed_hyperbolic_waist_on_a_closed_thick_folding_sphere.js 0 768 8 > initial.obj
node scripts/r940_integrate_a_fixed_hyperbolic_waist_on_a_closed_thick_folding_sphere.js .5 768 8 > middle.obj
node scripts/r940_integrate_a_fixed_hyperbolic_waist_on_a_closed_thick_folding_sphere.js 1 768 8 > final.obj
```

The inputs are time, the angular grid count $N$ and a mesh subdivision count $n$. Position labels on $|r|\le.20$ use fixed $s$ and signed $r$. Outside that belt the mesh samples the images. The radial flow above gives one choice of smooth registration there. Each of these meshes has $10370$ vertices and $20736$ triangles. The script checks the two opposite incidences per edge and Euler characteristic two.

Here are details of the approximation so the metric on the belt can be held fixed under refinement. The code integrates $u$ and the horizontal waist by composite Simpson quadrature in $\phi$, inverting $u$ by table lookup and Newton updates. For step $l$ equal to the $u$ period divided by $N$, approximate (2) on $v=j l$ by
$$
    b_{i,j+1}=b_{i+1,j}+b_{i-1,j}-b_{i,j-1}
                -l^2 k^2\sin b_{i,j}\cos b_{i,j}.
$$
Use even reflection for the first step. The position and frame on the Fermi rays are integrated along the lifted geodesics. For the velocity $-\sin\gamma\,T+\cos\gamma\,E$ in (5) these obey
$$
     u'=-\sin\gamma/\cos\beta,\qquad
     v'=\cos\gamma/\sin\beta,\qquad
     \gamma'=-\beta_v u'-\beta_u v',\qquad \gamma(0)=0.
$$
One can continue to height $H$ on the same rays: the rate bound $3.12$ gives $z_r\ge\cos(3.12r)$ up to $r=.28$ and $z(.28)>.21$. At that level the rays traverse the section once regularly, by the Fermi inverse and height transversality. The remaining transition sections are sampled along lines of constant $u$, by using the horizontal points of the original patch at height $\eta(z)$. At the end the horizontal normal is used for the inward rounding. The faces use subdivided radial segments. The short ramps use Simpson quadrature on $4n$ panels.

For clarity, the scalar scheme converges uniformly on this fixed domain. One may work in exact arithmetic. Smoothness gives initial angle and period quadrature errors $O(l^4)$ and the same order in the inverted angle since the speed is positive and the Newton updates start at error $O(l^2)$. Equivalently compare at the exact grid locations with the true period, the change in $l$ being $O(l^5)$. Taylor expansion gives a recurrence residual $O(l^4)$ and first-step error $O(l^4)$. In the zero-source recurrence the solution from a first-step impulse $d_i$ and zero initial value is the sum of the $j$ terms $d_{i-j+1+2a}$ for $0\le a<j$ by direct substitution. With nonzero initial error, subtract the freely propagated average of its two translates first. Thus the total error through $j$ is bounded in sup norm by
$$
             O((1+j^2)l^4)+ k^2 l^2 j(j+1)\,\max|{\rm error}|/2 .
$$
The last coefficient is below $.02$ for sufficiently fine grids through the strip and the extra interpolation rows. This gives uniform $O(l^2)$ error. The four-point cubic interpolation in each direction then gives first derivative errors $O(l)$ directly by its stencil weights. All bounds can be uniform in time by compactness and smoothness of the data. The ordinary equations use fourth-order Runge–Kutta steps of size $O(l)$ or smaller. Comparing their stages with the exact smooth field, the $O(l)$ field error changes a single update by $O(l^2)$, and the exact-field step has Lipschitz factor $1+O(l)$. Iteration gives uniform position error $O(l)$. In particular differences of positions with spacing proportional to $l^{.65}$ converge to the true derivatives, hence all three metric entries on the fixed belt converge. The height solves can use arbitrarily many bisections, with even one bisection already giving $O(l)$ position control for a bracketing step of length $O(l)$.

**Numerical checks.** With no arguments the script runs fixed Fermi Gram checks at $t=.25$ on $16$ angles and three positive radii. Its reported sampled maximum relative spectral errors, using centered four-point derivative differences, are

| $N$ | Error on the belt sample |
|---:|---:|
| 384 | $1.112\cdot10^{-6}$ |
| 768 | $2.287\cdot10^{-7}$ |
| 1536 | $4.219\cdot10^{-8}$ |
| 3072 | $7.225\cdot10^{-9}$ |

The exact domain and metric in this test are unchanged. The two full-disk images and the reach were proved geometrically above. These numerical errors refer only to the belt. The uncovered metric problem concerns the two complete disks from the two Fermi edges, including the transitions and the plane faces.
