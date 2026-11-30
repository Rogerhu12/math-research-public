# R1199. Two exact moulding disks and a closed return of constant transverse speed with a common thick tube

2026-11-30 UTC. We use one frozen metric on a marked sphere. Two different disks realize their prescribed metrics at every phase, including the full two-dimensional R1193 metric on the upper disk. The entire return wall has its prescribed transverse speed and joins both disks to second order. The grip fixes the physical frame. On this same family
$$
 D_0<2.63,\qquad \inf_t\operatorname{reach}(F_t(M))\ge .265,\qquad
 d_H(F_0(M),F_1(M))\ge .58,\qquad \operatorname{diam}F_0(H)>.616,\qquad
 \delta_E>0.
$$
In particular the November 30 thickness criterion is satisfied. We give both remaining metric entries on the entire wall and exhibit a genuine angular error there. This leaves a spatial return problem. This is a new analytic input separate from Run152.

## 1. Signed normal convention and the two disks

Use the actual six cells of R1193 §1. More explicitly, on each of the six successive cells of width $w=.0615$ covering $[-3w,3w]$ put $\rho=k^2P^2/2$, $k=.18$, with the same positive unit pulse $P$, zero elsewhere. Its rise of duration $\ell=.47$ in the normalized cell has derivative equal to $1/(\ell-.002)$ on $[.002,\ell-.002]$, with cubic smoothstep ramps from and to zero of width .002. It then stays equal to one through $1-\ell$ and falls by reflection. Thus $0\le\rho\le .0162$ and $\int\rho<.00226$. The even taper $a$ is the R1193 smoothed cumulative triangle, equal to one on $[-.14,.14]$ and zero for $|x|\ge.395$, between zero and one everywhere. The decreasing half comes from the density triangle of unit mass on $[.1405,.3945]$ and convolution by the normalized compact kernel $(1-(x/.0005)^2)^8_+$. The bounds $|a'|<7.88,\ |a''|<62.01,\ |aa'|<4.36$ apply.

Write $b=-a^2/2$, $c=90(1+t)$ for $0\le t\le1$, $h_c=52.2/c$. Define a plane curve in the last two world coordinates by
$$
 \theta_c(y)=c\int_{-\infty}^y\rho,\quad
 T_c=(\cos\theta_c,\sin\theta_c),\quad N_c=(-\sin\theta_c,\cos\theta_c),
 \quad\Gamma_c(y)=\int_0^yT_c(v)\,dv .
$$
Our orientation gives $T'_c=c\rho N_c,\ N'_c=-c\rho T_c$. The total tangent rotation is below .407. With $A_c=b/c$, set
$$
 Z_c(x)=\int_0^x\sqrt{1-A_c'(\xi)^2}\,d\xi,\qquad
 \Phi_c(x,y,z)=\big(Z_c(x),\Gamma_c(y)+(A_c(x)+z)N_c(y)\big).
 \tag{1}
$$
Here $|A_c'|<.049$, so $Z_c'>0$. Differentiation of the single position gives
$$
 \Phi_y=(0,\Lambda T_c),\quad
 \Lambda=1-c\rho(A_c+z)=1+(a^2/2-cz)\rho,\qquad
 \Phi_c^*e=dx^2+\Lambda^2dy^2+dz^2+2A'_c\,dx\,dz.                 \tag{2}
$$
The cross coefficient follows from $(Z_c')^2+(A_c')^2=1$. In the entire solid $-2h_c\le z\le0$, $\Lambda\ge1$. In particular at $z=-2h_c$ the added term is **positive** $104.4\rho$. Reversing the sign of the curve curvature and of $A_c$ while keeping the same lower displacement would not give this regular solid.

Take the fixed planar region $\Omega$ to be the rectangle $[-.417,.417]\times[-.218,.768]$ with each corner smoothly turned inside its $.003$ end square. One explicit turn uses a monotone smooth tangent angle from $0$ to $\pi/2$, symmetric under reflection about the middle followed by angle complementation, stationary through every order at both ends (integrate the normalized density $\exp[-1/(v(1-v))]$ on $0<v<1$). Scale length so each Cartesian advance is $.003$, then rotate and translate. The straight sides and these four arcs form a convex smooth closed curve. The R1193 log-sum-exp hull is contained in its interior: that hull is contained in the old polygon plus $(.012+.0005\log 5)$ times the unit disk, hence in $|x|<.413,-.209<y<.763$. This also proves the containment at the cut corners by their actual abscissas.

The physical disks are $\Phi_c(x,y,0)$ and $\Phi_c(x,y,-2h_c)$ over $\Omega$. Equations (1) and (2) give their respective first forms
$$
 dx^2+(1+a^2\rho/2)^2dy^2,\qquad
 dx^2+\big[1+(a^2/2+104.4)\rho\big]^2dy^2.                     \tag{3}
$$
These are two different, phase-independent metrics. In the upper disk the complete R1193 metric is realized, with the same material abscissas and ordinates, beyond the smaller old disk. Choosing the primitive in (1) at zero fixes the axial translation at all phases. The two disk positions and all their boundary values have now been fixed; the lower disk comes from the same world space as the upper one.

## 2. A closed carrier with the physical length fixed

Use the rounded meridian of R1191 §1. For length $L$ its tangent angle is $\gamma(l)=(\pi/2)B(l/L)$, where $B(0)=0$ and $B'$ is $\min(v/\eta,1,(1-v)/\eta)/(1-\eta)$ with $\eta=1/40$. Set $q(l)=\int_0^l\cos\gamma$, $d(l)=\int_0^l\sin\gamma$, so $h(L)=q(L)=d(L)$. We recall the proved numerical enclosures obtained by bounding these scalar integrands on the original .18 interval:
$$
 .1139403461<h(.18)<.11402823674,\qquad
 \sup_l\sqrt{q(l)^2+(h(.18)-d(l))^2}<.115015 .
$$
The following scale-free consequences apply to the exact integrals at every phase:
$$
 1.018< K_m h(L)<1.022,\qquad
 \sup_l\sqrt{q(l)^2+(h(L)-d(l))^2}<1.010h(L),\qquad
 K_m=\pi/[2L(1-\eta)].                                           \tag{4}
$$
Choose $L=L_c$ by $h(L_c)=h_c$, write $L_0$ for the initial value (at $c=90$), and let $e_c=L_0-L_c$. The fixed wall station is $0\le u\le2L_0$. First travel straight out for length $e_c$, at $(q_c,z_c)=(u,0)$. Then travel the quarter $(q_c,z_c)=(e_c+q(l),-d(l))$, $l=u-e_c$, until $u=L_0$. Reflect the profile about $z=-h_c$ through $u\mapsto2L_0-u$ for its lower half. Thus $q_c(2L_0)=0,\ z_c(2L_0)=-2h_c$ and
$$
 (q_c')^2+(z_c')^2=1.
$$
The straight parts fill an actual flat margin outside the disk. Their length varies continuously from zero; all joins have matching position, tangent and second derivative. At the midpoint the tangent is vertical. The endpoint curvature is zero, as is the curvature at the first and last points of each inserted straight part. The piecewise formulas and their first two space derivatives are jointly continuous in phase on the compact parameter space, including when $e_c\downarrow0$. This gives strong $C^2$ time continuity.

Take positive arclength $s$ on $\partial\Omega$, with unit exterior normal $n(s)$ and tangent $p'(s)$; write $n'=\kappa_\Omega p'$. The whole wall is
$$
 (x,y)=p(s)+q_c(u)n(s),\qquad F_c(s,u)=\Phi_c(x,y,z_c(u)).       \tag{5}
$$
The two disk positions in (3) complete the carrier. In collar coordinates normal and tangential to the disk boundary, position, both first derivatives, and all three second derivatives agree at each lip: the outward planar continuation at the upper lip has $q'=1,z'=0,q''=z''=0$, and the corresponding reversed relations hold at the lower lip. These identities also match the mixed derivative $n'$ of the planar collar. Composing with the single smooth spatial map (1) preserves all these identities. These fixed charts define one closed marked $C^2$ sphere. Let $g=F_{90}^*e$ on that sphere for all phases.

The two first-form entries other than the $u$ entry can be read explicitly:
$$
 g_{ss}(c)=(1+\kappa_\Omega q_c)^2+(\Lambda^2-1)y_s^2,\qquad
 g_{su}(c)=(\Lambda^2-1)y_sy_u+A_c'x_s z'_c .
 \tag{6}
$$
Every hit of $\rho\ne0$ on the wall is on a straight vertical side with $y_u=0$ and $a'=0$. Indeed the corners and horizontal sides lie completely in the affine tails and project even farther out. A point in the $x$ taper on the wall occurs only on a straight horizontal side, where $x_u=0$ and $\rho=0$. These two observations prove on the *whole* wall that
$$
 g_{uu}(c)=1+(\Lambda^2-1)y_u^2+2A_c'x_u z'_c=1.                \tag{7}
$$
In (6) the first term in the mixed coefficient always vanishes. The second occurs only on the two horizontal ends. On the two active straight vertical sides the angular coefficient is exactly $(1-cz_c\rho)^2$. On the four rounded ends it is $(1+\kappa_\Omega q_c)^2$.

For example at the material midpoint the initial $q$ is .58. The final $q$ is $.29+L_0/2>.747$, using (4) or the original integral bound. At a point of each rounding $\kappa_\Omega>100$: its turning $\pi/2$ occurs on an arc of length at most $.006$ (both component advances are positive and sum to $.006$). At such a label the ratio of final to initial angular coefficients exceeds $[(1+100(.747))/(1+100(.58))]^2>1.64$. Moreover at any actual horizontal-end taper point with $A'_{90}\ne0$, taking $0<u<e_{180}$ gives a nonzero original mixed entry for interior $u$ but zero final one. The closed comparison therefore has a substantive remaining wall error, despite its exact disks and transverse lengths.

## 3. Diameter and a held-frame distance to every final point

At the initial phase associate to each footprint point $p=(x_b,y_b)$ the center
$$
 C(p)=(Z_{90}(x_b),\Gamma_{90}(y_b)+(A_{90}(x_b)-.58)N_{90}(y_b)).
$$
The map $(Z_{90},\Gamma_{90})$ is distance nonincreasing in the two Euclidean footprint coordinates. The change of the term $-.58 N_{90}$ between any two such centers is bounded by $.58(90)\int\rho<.118$, and the sum of magnitudes of the two $A_{90}$ terms is at most $1/90$. Since $\operatorname{diam}\Omega<\sqrt{.834^2+.986^2}<1.292$, the centers have diameter less than $1.422$.

Each cap point lies within $.58$ of its center. On the wall above a vertical side, $x_b=\pm.417$, $a=0$ also along its outward ray, and $y=y_b$. Thus its exact center distance is the quantity bounded in (4) by $1.010(.58)$. The rest of the wall has its footprint and outward ray in a single affine tail of $\Gamma_{90}$. In the orthonormal frame of that tail the ambient map is, up to a rigid motion, $\Psi_c(x,y,z)=(Z_c(x),y,z+A_c(x))$. The largest eigenvalue of its Gram matrix is $1+|A'_c|<1.049$. Hence these wall points lie within $1.025(1.010)(.58)$ of their centers. All pairs, including different caps, walls and corners, satisfy
$$
 D_0<1.422+2(1.025)(1.010)(.58)<2.63.                            \tag{8}
$$

Take the **closed** grip in the upper disk
$$
 H=\{|x|\le .1399,\ \ .195\le y\le .745\}.
$$
It lies in $a=1$ and in the upper affine tail. In its own orthonormal frame each grip image has the same positions $(x,y,\text{constant})$ up to translation. Fix the entire surface by the proper rigid motion matching this tail frame and one grip point to the initial ones. This yields a pointwise fixed grip with diameter $\sqrt{.2798^2+.55^2}>.616$ and nonempty interior. Orient its support height by $N_{\rm tail}$. Convex turning of $\Gamma_c$ gives $(\Gamma_c(y)-\Gamma_c(y_H))\cdot N_{\rm tail}\ge0$ for all $y$ and any $y_H$ in the positive tail: to the left, integrate the nonpositive function $T_c\cdot N_{\rm tail}$ backwards. We have $0<N_c\cdot N_{\rm tail}\le1$, $A_c+z\le0$ and $A_c+z\ge -1/(2c)-2h_c$. Thus after subtracting the grip height, the signed height of *every* physical point is at least $-2h_c$. The bottom point under each grip label attains the bound. An initial such point is at least $2h_{90}-2h_{180}=.58$ from the entire final image. This proves the held Hausdorff inequality without identifying a nearest material label.

## 4. A two-sided normal tube for the entire closed image

We give the details because a curvature bound on each piece alone would miss pairs from opposite caps or different wall sectors.

**Unbent carrier.** Temporarily take the actual positions $(x,y,z)$ of the disks and (5) before applying $\Phi_c$. Their boundary is convex. Its curvatures lie in $[0,K_m]$ in magnitude; along a rounded half the angular magnitude is $\kappa_\Omega\sin\gamma/(1+\kappa_\Omega q_c)$ and $\sin\gamma\le K_m q_c$, obtained by integrating $\gamma'\cos\gamma$. Both principal curvatures on the planar shelf are zero. There is a signed normal tube of radius $1/K_m$. One direct verification uses the horizontal unit exterior normal $n$ of the footprint. In the upper half the signed offset replaces $q_c$ by $q_c+v\sin\gamma$, the height by $z_c+v\cos\gamma$. For $|v|<1/K_m$ the new planar radius is nonnegative and the meridian derivative is multiplied by $1+v\gamma'>0$; the lower half is its reflection. In the flat regions the offset is a whole parallel plane piece. Each such signed level is the convex boundary given by these same parallel convex footprints and the turned meridian; it is embedded. The levels are strictly nested: their support values increase by $v$ in every unit direction, since corresponding regular points have the same exterior normal and move through distance $v$ in that normal. This proves full normal-product injectivity, also at the flat normals.

**Two auxiliary closed surfaces.** Extend either affine tail throughout the real $y$ axis in (1), with its constant normal. Up to a rigid transformation this replaces $\Phi_c$ by $\Psi_c$ on the *whole* carrier. Put $\delta=.049$. Then $\|D\Psi_c-I\|<\delta$: only the first column has changed, by $(Z_c'-1,0,A_c')$, and $|A_c'|\le4.36/90$, $1-Z_c'<.00118$. These are global bounds including on chords. In particular the auxiliary surfaces are embeddings.

On either cap the auxiliary shape has principal magnitudes at most $|A_c''|/Z_c'<1.39$ and zero, by the unit-speed $x$ curve; here $|b''|\le 7.88^2+62.01$. At wall points where this map can bend the surface, the original side is a straight horizontal end. Using $(x,u)$ there, both coordinate tangents have length one and the absolute mixed entry is less than $\delta$. The second position derivatives have bounds $|F_{xx}|<1.39,\ |F_{uu}|\le K_m,\ F_{xu}=0$. Thus the norm of the shape operator, in its induced metric, is at most $\max(1.39,K_m)/(1-\delta)$. Everywhere else on this auxiliary wall the deformation is a rigid translation. The same estimate applies at seams by continuity; it is below $3.71$ at all phases and below $1.86$ at the initial phase.

For completeness bound every auxiliary double-normal chord, including chords joining two different pieces. Write $w$ for its nonzero vector pulled back to the unbent carrier. Its physical direction makes angle at most $\arcsin\delta$ with $\widehat w$, by integrating $D\Psi_c$ along the entire Euclidean segment. At either endpoint, $D\Psi_c^T$ maps the physical normal to a vector parallel to the original normal, and turns its direction by at most $\arcsin\delta$. Therefore $|\widehat w\cdot n_{\rm original}|\ge\cos(2\arcsin\delta)=1-2\delta^2$. The original signed tube gives the tangent-ball inequality $|w|^2\ge 2|\langle w,n_{\rm original}\rangle|/K_m$. After applying $\Psi_c$, half the chord is at least
$$
 (1-\delta)(1-2\delta^2)/K_m
 > .951(1-2(.049)^2)(.29)/1.022>.268 .
$$
Together with the focal bound $1/3.71>.269$, the compact closed manifold reach dichotomy gives reach $>.268$ for each entire auxiliary, with both signs. The preliminary positive reach required by that theorem follows from compact embedded $C^2$ regularity; the local inverse function theorem for normal charts and compactness exclude a sequence of arbitrarily short distinct-base collisions. The global alternative in the theorem supplies a diameter chord through the center of the touching ball, hence orthogonal at both ends. See Aamari, Kim, Chazal, Michel, Rinaldo and Wasserman, *Estimating the Reach of a Manifold*, Theorem 3.4, [authors' text](https://geometrica.saclay.inria.fr/team/Fred.Chazal/papers/akcmrw-erm-17/reachEstimation.pdf).

**Middle strip and both tails together.** Use two cuts $y_-=-.199,\ y_+=.20$, in the affine tails and inside the straight vertical-side portions. For $y_-\le y\le y_+$ the original strip is invariant in $y$ before applying (1). Its entire transverse section consists of the two cap segments, any shelves, and both x-side meridians. In the moving orthogonal plane spanned by $e_x,N_c(y)$ write this section as $(X(l),s(l))$, where $s=A_c+z$ and $l$ is any regular oriented loop parameter. It is exactly the planar transverse section of either auxiliary surface in its straight middle strip. Along the real middle strip the longitudinal tangent is a positive multiple of $T_c$, while the section tangent is perpendicular to $T_c$. Thus its normals are the same planar section normals in the moving frame. For $|v|<.265$ the images of the complete signed normal product have the representation
$$
 \big(X_v(l),\Gamma_c(y)+s_v(l)N_c(y)\big),\qquad s_v(l)\le .265 .
 \tag{9}
$$
The planar product $(l,v)\mapsto(X_v,s_v)$ is an injective immersion by its occurrence inside the auxiliary tube. In particular it includes the two opposite sides, cap centers and both returns.

The *whole* plane normal fan $(y,s)\mapsto\Gamma_c(y)+sN_c(y)$ on $s\le.265$ is one-to-one. For fixed $s$ the first plane component is strictly increasing from $-\infty$ to $+\infty$: its derivative $(1-c\rho s)\cos\theta_c$ is positive, with $1-c\rho s\ge1-180(.0162)(.265)=.22726$. At fixed value of that first component, the second increases with $s$ at rate $1/\cos\theta_c$. This follows by implicit differentiation of the first component; it proves the assertion for all $s\le .265$. Consequently all middle signed offsets are regular and injective jointly.

It remains to check that offset parts from the exterior tails stay on their own side of the cuts in these fan coordinates. In each affine tail the actual normal product is the observed part of its auxiliary product. On a cap the world normal has zero component along the affine-tail tangent. On a tail side the pre-offset tangential coordinate along that line corresponds to $y_b+q_c n_y$. The signed offset adds $v n_y\sin\gamma/|D\Psi_c^{-T}n_{\rm original}|$ to it, since $\Psi_c$ preserves that coordinate and does not mix it into the other two. The positive denominator has reciprocal at most $\|D\Psi_c\|<1.025$ by the exact Gram matrix of $\Psi_c$. On either half
$$
 q_c-.265(1.025)\sin\gamma\ge0,
 \qquad .265(1.025)(1.022)<.29 .
$$
The same inequality covers the shelves. At the upper corners and the upper horizontal end $n_y\ge0$, and at the lower ones $n_y\le0$; the other exterior points have $n_y=0$. The physical tangent ordinate is consequently beyond its cut or stays unchanged. The other signed coordinate in that affine normal frame is $s\le.265$, since the unoffset point has $A_c+z\le0$. Thus *both* exterior pieces also have unique fan coordinates, on opposite sides of the middle cuts. At the cuts the two descriptions describe the same normal coordinates on an open overlap inside the true straight affine tails. Injectivity within each outer piece follows from its own auxiliary. This treats the cross-piece pairs and proves globally that the signed normal product for $|v|<.265$ is an injective immersion. Taking a nearest point to the compact surface proves the stated reach bound.

**Rigid-motion quotient.** Initially the exterior auxiliary pieces have shape norm below $1.86$. In the middle strip the material section and the $y$ direction are principal directions: the mixed position derivative is parallel to $T_c$. The first curvature has the same bound as the corresponding planar auxiliary section. The other is bounded by $c\rho/(1-c\rho s)\le90(.0162)$ because $s\le0$. Thus initial $\max|\kappa|<1.9$. At the final straight vertical wall, choose a fixed non-corner $y$ and a station on the constant-angular-speed part of the upper return. There $a=0$ and the transverse curve in $(e_x,N_c(y))$ has exactly the meridian curvature $K_m>1.018/.29>3.5$. It is a principal curvature since the other tangent is parallel to $T_c$. This station is on the return, not on the top disk. Absolute curvature is invariant under all rigid motions and reflections. The compact initial and final images are not congruent, and the infimum of their Hausdorff distance over $E(3)$ is positive: a sequence of translations making the distance tend to zero would be bounded, and $O(3)$ is compact.

The remaining two wall functions are (6) with the phase-zero functions as targets. Their true corner and taper discrepancies are independent of the established reach, grip, held distance and quotient conclusions. Any further change of the physical wall must return to both fixed disk boundaries with their full marked second jets, or replace those data explicitly in a new fixed input.
