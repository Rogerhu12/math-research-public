# Two flat entries with moving straight lines and a common exit around the long bend

**Proved.** A whole straight inlet of a thick closed sphere can carry the [moving straight characteristics at a planar lip](R940-a-moving-straight-characteristic-between-two-fixed-mirrors-at-a-flat-material-lip.md) on both walls, with an exact continuation into and around the main moving bend. The common part contains all of the following simultaneously.

* A complete stationary end up to the two vertical planar lips.
* A fixed positive axial length of **closed transverse sections** immediately after the lips. In their two vertical walls straight characteristics move by $.30$ in height on each side of the equator. Both rounded ends of the sections in height are stationary.
* A connected low belt all the way out, around the terminal cap and back to the other wall. At each inlet it traverses a change from strictly negative curvature to an exact vertical product. The bend angle contributed by the first low mirror can be transmitted to the far end.

The resulting $C^2$ spheres admit a common region of area greater than $90$, have fixed area form, volume and integrated mean curvature, and satisfy
$$
 D_0<9.964,\qquad \inf_t\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.084,\qquad \delta_{\rm E}>1.611 .
$$
Two distal disks still need a common metric. In contrast with the [circular crossing](R940-a-full-transverse-band-across-the-onset-of-the-real-turn-on-both-walls-of-the-long-bend.md), here the entering wall is entirely flat, there are actual straight characteristics, and a moving sign change of normal curvature occurs inside the exact full sections.

## 1. The inlet with stationary top and bottom

Use the [long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md) with its own notation $B=2.93,b=1.004,H=2.69,h=.24,F=3.65,G=1.92,D=BF$. First prescribe a short stationary straight portion around its original cut. On it $u$ denotes axial arclength from a station in its interior, $x$ denotes height along the wall. Use local Cartesian coordinates on each wall with the third direction toward the center of the original bend, so positive low curvature bends each wall in the same sense. Fix a small axial length $d>0$, with the straight portion including $[-2d,10d]$.

Use the flat lip construction with $p=3$ and
$$
 j''=\mu^2 u^4 j,\qquad j(0)=1,\quad j'(0)=0,\qquad
             g=du^2+j^2 dx^2,\quad 0\le u\le 8d ,                    \tag{1}
$$
where $\mu>0$ will be small after $d$ is fixed. Indeed, multiplying the three second form entries of that proof by $\mu$ makes its system (1) unchanged with the new $j$. In its notation $\lambda=O(\mu^2 u^6)$ and $\beta=O(\mu^2 u^4)$. Thus the transport construction is uniform through $8d$ by taking $\mu$ small at fixed $d$. One can use any required finite number of derivatives away from $u=0$ and the straight characteristics. The maps are $O(\mu)$ from the original plane in two derivatives on this rectangle. They have the same position and frame along the entire lip $u=0$, with zero second form there.

For $x\ge0$ start with an end mirror at height zero and go up to a straight characteristic at
$$
          x=L(t),\qquad L(F)=.60,\qquad L(G)=.30
$$
with linear interpolation between them. Choose the sign giving positive normal curvature on the first mirror. Place a reflected pair of half-cells after this characteristic, each of length $(1.50-L(t))/2$, with the sign giving the correct mixed entry at the join. The second straight characteristic is at the fixed height $1.50$. Append a fixed half-cell of length $.80$ there. All positions and frames on the last half-cell are fixed because its starting straight line has the universal frame of the flat lip construction. Reflect at zero height for the other half. These are exact common walls through $|x|\le2.30$. Beyond $1.50$ the stationary portions allow smooth return by multiplying the difference from the plane by a cutoff ending before $2.25$, with the full graphs retained through $1.70$. The remaining heights, including the shoulders, are the old stationary surfaces. The cutoff is away from the moving lines.

In particular the low mirror is a planar unit-speed curve. Write its curvature as $\mu P_t(u)$. Section 4 of the flat lip construction gives
$$
        P_t(u)=u j(u)c_{L(t)}(1+o(1)),\qquad c_L=c_1 L,\quad c_1>0,  \tag{2}
$$
with $o(1)$ uniform as $\mu\downarrow0$ at fixed $d$. Its unit transverse tangent is the fixed vertical vector. On compact intervals inside $0<u\le8d$, $P_t$ stays positive with uniform bounds above and below and any prescribed finite derivative bounds for small $\mu$.

## 2. Turning the corner in the material coordinates

For each wall use Fermi coordinates $(s,v)$ from the low mirror, with $s=u$ on the mirror and $v$ signed transverse geodesic arclength upward. These are common material coordinates because (1) is common and the low mirror is a material geodesic. On $d/2\le s\le 7d$ and a sufficiently small $|v|$ the chart is a smooth perturbation of the identity of order $O(\mu^2)$ in any fixed smooth norm, by the geodesic ODE. It lies strictly between the two moving straight characteristics. Write its old coordinate as $u=u(s,v)$. The metric here is $J^2 ds^2+dv^2$, $J(s,0)=1,\ J_v(s,0)=0$, with $J_{vv}=\mu^2 u(s,v)^4 J$.

We change the metric past the first part of this strip. On $v\ge0$ take
$$
 k(s,v)=u(s,v)^2\chi(s+v),\qquad
 J_{vv}=\mu^2 k^2J,\quad J(s,0)=1,\quad J_v(s,0)=0,                   \tag{3}
$$
with $\chi$ smooth nonincreasing, one through $4d$, zero from $5d$. Reflect in $v=0$. This keeps an open overlap with the old metric through $s=3d$ if the width is small. The reflected $k$ need only be continuous across the mirror. The resulting $J$ is $C^2$ across it. Use the actual $P_t$ through $5d$ and extend it by convex interpolation to a fixed positive constant $P_*$ by $6d$. Take the interpolation coefficient independent of the clock. We use $P_*$ through $7d$. All choices can be made on slightly larger intervals.

We justify the Cauchy continuation through this change, including its flat part, because both the initial curvature and the square root of $-K$ tend to zero here. Write $\mu(A,M,C)$ for the second form entries in the orthonormal directions $J^{-1}\partial_s,\partial_v$. In the upper strip the equations after division are
$$
 \begin{aligned}
   AC&=M^2-k^2,\qquad Q=J_v/J,\\
   A_v&=M_s/J+Q(C-A),\qquad M_v=C_s/J-2QM,\qquad
   (A,M)|_{v=0}=(P_t,0).
 \end{aligned}                                                       \tag{4}
$$
There is a positive width independent of small $\mu$ on which $A$ stays bounded away from zero and (4) has classical solutions, continuous in the clock. We need only a finite number of derivatives.

Here are details of the local estimate. On a slightly larger material chart extend the coefficients and positive data to an $s$ circle using a smooth map back into the extended interval equal to the identity where needed. For some fixed $\alpha>0,C_0<\infty$,
$$
                      k_v+\alpha |k_s|\le C_0 k .                      \tag{5}
$$
Indeed $u$ stays bounded below on the chart and the cutoff derivative contributes with the required sign for sufficiently small $\alpha$. This remains valid for $k+\rho$ with $\rho>0$ and $J$ recomputed by (3). Use the variables $z=M/A$, $\tau=1/A$. They satisfy, writing $k$ also for the regularized function,
$$
 \begin{aligned}
 z_v&=J^{-1}(z z_s-k^2\tau\tau_s-2 k k_s\tau^2)
            -Qz(1+z^2-k^2\tau^2),\\
 \tau_v&=J^{-1}(z\tau_s-\tau z_s)+Q\tau(1-z^2+k^2\tau^2).
 \end{aligned}
$$
The positive regularization gives ordinary diagonal transport for $z\pm k\tau$ until loss of a first derivative bound or positivity of $\tau$. With $n=8$, use
$$
          E=\|\tau\|_{H^{n-1}}^2+
          \sum_{i=0}^n \int\big[(\partial_s^i z)^2+
                                     k^2(\partial_s^i\tau)^2\big]\,ds .
$$
This is the absolute, short-time version of the [weighted strip estimate](R940-switching-smoothly-to-ruled-wings-on-over-76-units-of-the-two-turn-sphere.md). On a fixed bounded ball for $E$, with $|z|/J\le\alpha$ and $\tau$ in a compact positive range, one has $E'\le C$ independently of $\rho,\mu$. To see the one change from that argument, write $Z=\partial_s^i z,\ W=\partial_s^i\tau$. In half the energy derivative the principal mixed terms combine to $-k^2(\tau/J)(Z W)_s$ and all derivatives on that weight leave at least one factor $k$. The diagonal transport with the weight derivative gives
$$
                \int k(k_v-(z/J) k_s) W^2\,ds\le C_0\int k^2 W^2\,ds .
$$
In the first equation a top derivative of $\tau$ from a commutator or lower order product always has a factor $k$ from $k^2$ or $k k_s$. In the second it is paired with $k^2W$. All remaining products use at most $n-1$ derivatives of $\tau$ and $n$ of $z$, and the unweighted $\tau$ estimate through order $n-1$ uses $z$ through order $n$. The product bounds follow by the one-dimensional Sobolev inequality. Thus the ball persists on a common positive interval by the initial bounds, also keeping the pointwise restrictions by the equations and $z=0$ initially. Compactness yields a classical limit on that interval. The same estimate on differences at fixed $k$, two orders lower, gives uniqueness since the remaining coefficient differences multiply bounded derivatives of one solution, with the same factor $k$ on the top $\tau$ difference in the first equation. Compactness and uniqueness give clock continuity.

The solution agrees with the original entire inlet in the overlap near $s=2d$ for sufficiently small width: on a larger open interval the same positive $k$, metric and data are used and the characteristic speeds are uniformly bounded. Near $s=6d$ it is exactly a vertical product. Indeed on the flat portion $J=1$, $Q=0$, $z_v=z z_s$ with zero data gives $z=0$, then $\tau_v=0$. Integrate the frame with the true planar mirror data and the same vertical tangent throughout. The overlap identifies the actual position and frame, and the vertical product follows from the zero second form entries in the transverse direction. Reflection across the horizontal mirror gives a $C^2$ solution on both sides by $M=0$ and the prescribed mirror frame. Thus the entrance, the strip of changed curvature and the outgoing product share one exact metric, including at the reflected seam.

## 3. Continuation around the real terminal cap

After $6d$, use a vertical product and reduce $P_*$ smoothly to zero by $8d$ in its planar curvature prescription. The total turn made by the low line of either wall is now
$$
                  \Theta_t=\mu\int_0^{8d} P_t(s)\,ds .
$$
All parts of the interpolation in Section 2 have nonnegative weights. By (2) the difference $P_F-P_G$ is at least $.20c_1 s$ through $5d$ for small $\mu$, and is nonnegative on the remaining interpolation. In particular
$$
                    \Theta_F-\Theta_G\ge 2.5 c_1\mu d^2 .              \tag{6}
$$
The straight inlet thus gives a real net change of planar turning angle. The two walls have different starting positions, so their resulting planar rigid motions require a matching step.

Make the initial short straight portion by changing the curvature of the old axis to zero over that portion and using short fixed smooth ramps to $1/B$ on each side. Before the principal moving bend keep another short stationary circular interval for adjustment. The change to $t/D$ is made over a short transition after that interval. Use the original total lengths. The lengths of the added stationary and transition intervals can all tend to zero with $d$. Nonnegative curvature bounded by $1/B$ and the original large-chord gap preserve the planar normal radius $2.02$ as in the circular crossing proof. For clarity, on the part with turning at most $\pi$ the projection of the chord on the middle tangent has the same lower bound from the integrated turning, with any flat length contributing nonnegatively. For zero turning the positive arclength itself separates the normals. Larger turning uses compactness. Smooth the base and keep the needed exact product charts, stationary planes and interior circular subarcs by the local returns of that proof. Fix the low length exactly by the same one-bump adjustment in the moving part. Fix these choices before taking $\mu$ small.

Orient the planar tracks of both walls in increasing axial direction. Choose a single planar rigid motion $\mathcal T_t$ of angle $\Theta_t$, for example the one continuing the outer low product at $8d$ relative to the base straight. On the adjustment interval of each wall use three smooth curvature controls of compact disjoint support, keeping the arclength parameter fixed. Match position and tangent at its far end to the corresponding base curve followed by $\mathcal T_t$. To verify controllability, the derivative from a unit concentrated change at a point is an infinitesimal rotation about the true point acting on the end frame. Three distinct points on the circular subarc are noncollinear and give independent vectors in the three-dimensional space of planar motions. The independence persists for smooth bumps with small fixed supports and unit integrals. The mismatch at zero controls is $O(\mu)$ for fixed $d$ by integration of the inlet data. The implicit function theorem gives continuous $O_d(\mu)$ controls, with the subscript allowing constants to depend on the fixed base choices. The sum of their integrals is zero on each wall since the output and entering angle differences are the same and are small. Thus the change (6) is retained. The two adjusted products now connect to the **same** rigidly moved base product around the whole far end with its original arclength labels. No relative translation or corner remains.

## 4. Closing the material assignment on the sphere

The following details give room for the joins in the two free disks.

1. Choose a positive $h_*$ smaller than a tenth of the width of the strip in Section 2 and smaller than $.02$. Use the original material coordinates on the planar inlet away from a small neighborhood of the low mirror. Near the mirror in the overlap use the fixed Fermi coordinates $(s,v)$ instead. Concretely, in a neighborhood of $s=2d$ the chart transition from the product labels $(s,v)$ to the old $(u,x)$ differs from the identity by $O_d(\mu^2)$ in every required derivative. Extend this transition with cutoffs to equal the identity off $d<s<3d$, and outside a substrip of the available width, retaining the exact transition near $2d$ through $|v|\le 5h_*$. Take it equal to the identity also for $s\le d$. These are fixed material identifications, diffeomorphic by smallness. They do not depend on $t$.

2. On both walls keep the whole inlet and its stationary high return through $u=d$, using the continued chart up to the overlap. Near $s=2d$ switch to the solution of Section 2 through $|v|\le 4h_*$. The two immersions actually coincide there, on a slightly wider open chart. More explicitly, over a short $s$ interval about $2d$ blend the full inlet into the outgoing difference from the base multiplied by a height cutoff equal to one through $3h_*$ and zero from $4h_*$. This blend is identical on the open low core. All differences and their first two ordinary derivatives are $O_d(\mu)$, by the small second forms, near-identity coordinates, fixed planar initial frame and integration. The cutoffs are fixed independently of small $\mu$. Continue the outgoing low solution in this way onto the new products. On the products one may widen the assignment smoothly back to $h=.24$, with an open buffer, before the principal moving bend. The outlets in Section 3 and $\mathcal T_t$ work at every one of these heights. Cut their differences back to the base within the available product, well below the high adjustment supports of the long bend. For the fixed smooth base these changes tend to zero in two derivatives, including on the terminal cap. The construction is symmetric about the low horizontal plane.

3. The hard part now contains the stationary end, the **entire** inlet through $d$ with the stationary shoulders, and the connected low product and its two inlet transitions. The boundaries of the assignment inside the available overlaps may be rounded, leaving just one free disk above and one below. The area of the assignment tends to at least the original $90.0948$ lower bound by first choosing sufficiently short modified intervals and sufficiently small smoothing and then taking $\mu$ small. In particular the loss from narrowing the belt is over a length tending to zero with $d$ even if $h_*$ is very small. The base witnesses for the two displacements persist by uniform convergence. The strict normal radius persists by the same separated-pair and local small-slope graph estimates as for the long bend, since after the base is fixed all changes here are small in two derivatives.

4. We record regularity for relative area registration. The stationary lip itself has equal area form in every pose and is inside the common region. The only issue in the nonstationary cutoffs away from $u=0$ is the regularity of the moving characteristic. In fact the flat lip immersion is $C^3$ across that line for $u>0$, continuously in the motion parameter. Here is a verification using the variables and the auxiliary $t=-\log u$ of that proof, reverting to its notation just for this verification. On a half-cell write $S=s/x,\ R=r/x$ for distance $x$ from the straight line. The estimates of Sections 2–3 there give bounded $S,R$ and their first two $t$ derivatives: the extra derivative estimate for $J$ follows by the same backwards kernel with exponent $p'>2a$ after differentiating twice, since its sources are still $O(e^{2a\ell})$. From (2) there,
$$
 S=a+\lambda+O(x^2),\qquad
 R_t+s R_x=(1-2\lambda+O(x^2))R+\beta(a+\lambda)+O(x^2).
$$
The first identity follows by integrating $s_x=a+\lambda+O(x^2)$ at fixed $t$. The second has a unique bounded limiting value $R_*(t)$ determined by
$$
             R_*'=(1-2\lambda)R_*+\beta(a+\lambda)
$$
on the extended real $t$ line with the same cutoffs as in that proof. Indeed integrate backwards from the future with damping at least $1/2$. The difference $R-R_*$ tends uniformly to zero as $x\downarrow0$. Along future paths $dx/dt=s$ the time to a fixed small positive station tends to infinity since $S$ stays bounded. The bounded end discrepancy decays exponentially, and the integrated $O(x^2)$ source tends to zero by first cutting the integral at a large fixed time and using the growth bound $x(t+\tau)\le x(t)e^{C\tau}$ before that time. Interpolation in $t$ gives the same convergence of the first $t$ derivative. The equation now gives $x R_x\to0$ since $S$ is bounded below. Thus $r_x\to R_*(t)$ and $s_x\to a+\lambda$ independently of half length. The same choices of the auxiliary extension were made on each half. The odd extensions of $A,C$ and even extension of $B$ in the actual joining rule therefore match through one derivative. At a mirror $B=0$ for all $t$ implies $A_x=C_x=0$ by (1) there. The Gauss formula proves the asserted $C^3$ regularity. The transverse taper in Section 2 is used off the low mirror wherever its area form needs adjustment. There it has more than the required regularity by the finite-order estimates. Thus the density discrepancies are $C^2$, continuously in the clock, with support away from the hard part after retaining open buffers.

5. Finally use the same three independent smooth normal bumps per free disk in the middle of the principal bend as in Section 4 of the long bend. Their derivative columns for area, volume and integrated mean curvature remain independent by the nonzero shoulder Gaussian curvature and the two cylindrical signs. The discrepancies from the initial values are arbitrarily small: the ideal parallel volumes depend only on total length and height, smoothing errors tend uniformly to zero, and the new perturbations are small in two derivatives for the fixed base. Thus the implicit corrections and relative area registration on each free disk keep the area form, volume and integrated mean curvature fixed with the required $C^2$ regularity. They leave the full inlet, its moving straight lines and the common exit undisturbed.

This gives a closed carrier in the original diameter and thickness window with a genuine planar entry to a common negative region, both its high returns, and a common route from its low mirrors through the complete distal cap. The unresolved part starts beyond the complete inlet, on the high sides of the moving bend.
