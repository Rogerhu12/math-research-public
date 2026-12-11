# R1713. An upper shoulder forced by the three moving arms

This examines arbitrary closed continuations of the actual disk of [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md). The missing surface may have handles and need not have any symmetry. We use only the initial and final placements of the given disk, a tube bound and a comparison of intrinsic lengths.

**Proved with a finite upper sum.** For all sufficiently close members, no closed continuation can meet the sufficient pair of bounds $D_0\le2.85$ and reach at least $.285$ from R1709, even when these uniform tube bounds are used only at the two endpoints. A compulsory horizontal section would yield three paths of average augmented length below $3.357$. Each would require length above $3.39$. This uses a fixed tube radius. When $D_0<2.85$ the topic requirement $.1D_0$ can be smaller than $.285$, and it remains to test that regime and the larger diameters. 

Let $R=.285$. Assume all material curve lengths compare between the initial and final surface within factor $1.0000011$ in both directions. This follows from the stated one part per million spectral metric tolerance against one common metric. Suppose the reach at both times is at least $R$, and the initial whole diameter at most $D\le2.85$. We take the R1709 member sufficiently close to its planar-core limit. Lengths in this note do not scale with the eventual diameter.

## A necessary level circle

Use horizontal polar angle $\theta$ at the initial time and the coordinates of R1709 with the core horizontal in the limit. The body enclosed by an embedded closed continuation contains the inner tangent balls of radius $R$. It has diameter at most $D$, by taking extreme supporting planes, so every two centres of these balls have separation at most $D-2R$. Any inner centre and any exterior centre have separation at least $2R$. On the core the interior normal must point upwards. In the other orientation the inner ball at the vertical tangent of the first bending window would have centre radius tending to at least $1+1/3.45+R$, while the opposite unbent radius $1.09$ would have an inner centre tending to that opposite horizontal radius. This already violates the centre diameter.

Write $\delta(\theta)$ for distance to the nearest multiple of $2\pi/3$. Put
$$
 a(\theta)=\min(1.09999,.99999/\cos\delta(\theta)),\qquad b=a(\theta+\pi).
$$
The initial known surface contains a part converging in $C^1$ to the plane over every radius up to $a(\theta)$. The little angular margin guarantees this uniformly. In the limiting placement the enclosed body contains the upper inner tangent balls there. Thus its section at height $Z=.50$ contains radii up to $a(\theta)+\sqrt{R^2-(Z-R)^2}$. For the real disks every surface point at that height has radius
$$
 r\ge a+.18706 .
$$
Indeed the limiting radii extend by $\sqrt{.035}>.18708$. At a level point let $x$ be the radial component of its **outward** normal, $y$ its angular component and $z$ the vertical component. Its inner centre must satisfy
$$
 r-Rx\le D-2R-b+.00001 .
 \tag{1}
$$
As $a+b\ge2.09998$, this implies $x>0$. Every outward horizontal ray at this height therefore exits the body just once. It starts inside and all boundary crossings would be transverse exits. This gives one regular closed radial graph about the axis, without a topological assumption on the completion.

By testing the distance of the inner centre to the opposite lower inner centre and of the exterior centre to the same-angle lower inner centre, we also obtain, for $d=Z-R$,
$$
 \begin{split}
 (r+b)x+dz&\ge [(r+b)^2+d^2+R^2-(D-2R)^2-.00002]/(2R),\\
 (r-a)x+dz&\ge [3R^2-(r-a)^2-d^2-.00002]/(2R).
 \end{split}
 \tag{2}
$$
All the fixed slacks in these tests hold for sufficiently close true members by uniform convergence and boundedness.

## Which paths must be long at the final time

On each arm take the two material points of R1709's developed cylinder with $w=.75,\ y=\pm.154$ at time zero. Here $y$ is the coordinate along the ruling, separate from the normal component in (2). They belong to the arm since $\arctan(.154/1.75)<.088$ and the radial truncation there exceeds $1.77$ for $p$ sufficiently close to one. At time zero their radial-axis coordinate $X$ is between $1.152$ and $1.155$, and their height differs from $Z$ by less than $.038$. To verify this in the limit, $\beta(.75)\in[3.45(.749),3.45(.75)]$. In the integral for $X-1$ substitute $\sin\beta/\kappa$ plus $\int_0^{.001}(1-\beta'/\kappa)\cos\beta$, and for height substitute $(1-\cos\beta)/\kappa$ plus the same remainder with sine. Here $\kappa=3.45$.

Consider the positive mark of one arm and the negative mark of the next. Any chain joining them initially by minimizing geodesic steps with successive ambient chords at most $.331$ and intermediate points at height $Z$ has length greater than $3.39-2(.154)$.
Indeed the short-chord upper bound for intrinsic distance on a surface of reach $R$ is
$$
 \ell(c)=2R\arcsin(c/(2R)),\qquad c<2R .
$$
One proof first uses the two-point normal-ball inequality to bound the tangential projection of the chord from a fixed point below by $c\sqrt{1-(c/(2R))^2}$. Descending distance to that point at unit intrinsic speed gives the asserted integral. Each geodesic step therefore has height at least $.446$ throughout. At an interior minimum the tangent is horizontal and rising to either end of the step costs at least the angle-limited time for curvature $1/R$. The shorter half gives a rise at most $R(1-\sqrt{1-(.331/(2R))^2})<.054$. The endpoints of the complete chain are themselves above $Z$.

Every label of this path is thus at initial intrinsic distance at least $.607$ from the material core out to radius $.9999$ in limiting plane coordinates. A shortest geodesic from any such core point starts almost horizontally. Its vertical advance in length $l\ge\pi R/2$ is at most $l-R(\pi/2-1)+o(1)$, by integration of the maximal tangent inclination. Shorter lengths cannot give the rise. This proves the stated bound with slack. At the final time the Euclidean distance from every path point to every one of those core labels is at least $.498$ by the length comparison and the short-chord bound. The final image of the core still covers the limiting radial disk up to $.9999$ with errors tending uniformly to zero.

For clarity, rotate the final positions back by $.94$ and use the angular bisector of the adjacent marks' original axes as horizontal $X$ axis. Use horizontal $Y$ perpendicular to it and height $Z'$ measured from the limiting core plane. For the unbent endpoints the coordinates would be
$$
 (x_*,\pm y_*,0),\quad
 x_*=1.75/2+\sqrt3(.154)/2,\quad y_*=\sqrt3(1.75)/2-.154/2 .
$$
At the first mark the limiting window coordinate $w=1.75\cos(.94)-.154\sin(.94)-1$ is negative, so it is unbent. This point also lies outside the next window. At the second, $0<w=1.75\cos(.94)+.154\sin(.94)-1<.157$. Its horizontal correction is inward along the second window direction, which makes angle $\pi/3-.94$ with the bisector. Its norm is at most $\kappa^2w^3/6<.0077$, and its height is at most $\kappa w^2/2<.0426$. In particular $1.0083<x_*<1.0085$ and $y_*>1.4385$.

Take the two core-extension marks that in unbent terminal coordinates would be $(x_*,\pm.425,0)$. Both lie in the known material disk since their radii are below $1.096$. At time zero their directions are within $.41$ radians of the middle of the initially unbent gap, so the clearance argument applies to these labels as well. At the final time in the limit the negative-$Y$ mark is unbent. The positive-$Y$ mark has $0<w<.050$ by projecting onto the window direction of angle $\pi/3-.94$, so its horizontal correction has norm less than $.00025$ and its height lies in $[0,.0044]$.

On the transported path take successive crossings of $Y=-.425$ and $Y=.425$. The $XZ'$ distance of the first crossing to the first path endpoint exceeds $.497$ by the clearance at the negative-$Y$ mark. At the second crossing the $XZ'$ distance to the last path endpoint exceeds $.454$. Indeed the horizontal separation between that endpoint and the positive-$Y$ mark is less than $.0081$ in the $X$ component, their height difference is below $.0427$ and the $Y$ difference between the mark and this plane is below $.0003$. These inequalities allow the uniform errors of close real members. Both end portions cover more than $1.0125$ in the $Y$ direction, and the middle portion covers $.85$. Hence the initial path length is at least
$$
 \big(\sqrt{1.0125^2+.497^2}+\sqrt{1.0125^2+.454^2}+.85\big)/1.0000011
 > 3.39-2(.154).
$$

## An upper bound using adjacent level points and whole-body widths

Use a multiple of three sectors of angles as follows. In each gap between neighbouring arms take $n$ equal angular steps $h=2\pi/(3n)$ on the level graph, with $n$ even. Write $r_i$ for the radius and $x_i$ for the outward radial normal component. The two marks with index 0 and $n$ of a single gap have radius in $[1.197,1.203]$ and $x_i<.70$. The first and last interior radii lie in $[1.197,1.203]/\cos h$. Indeed in the known window the cosine of the angle at height $.50$ is within $.0001$ of $1-3.45(.50)$ in the limit, since the error in the integrated sine caused by the initial ramp relative to $(1-\cos\beta)/\kappa$ is at most $\kappa\varepsilon^2$. Thus the sine is between $.687$ and $.691$, and the axial coordinate $X$ is in the indicated interval by the cosine formula with remainder between zero and $\varepsilon$. The first interior point is still on that straight horizontal part since $n\ge22$ and its ruling coordinate has magnitude at most $1.203\tan(2\pi/66)<.116$, within the actual arm width. The bounds hold with slack for close members also by the transverse intersections. All other radii are tested in the full allowed interval.

A chain within one gap starts at the positive shoulder mark used above. Its first level point is index $2$, and its last is $n-2$. It ends at the negative shoulder mark of the next arm. The cost of a link is the short-chord upper bound $\ell$ evaluated at an upper bound on the chord. Add a bookkeeping length $.15401$ at each end. Every such total must exceed $3.39$. For the shoulder links, the squared chord is at most
$$
 \max_{X\in[1.152,1.155]}
   \big((r_2\cos(2h)-X)^2+(r_2\sin(2h)-.154)^2+.038^2\big)
$$
and similarly at the other end. The fixed slack covers the convergence errors for true members, since the bound on the height difference is strict even before allowing the horizontal coordinate bounds. All used link chords are checked to be at most $.331$.

At height $.50$ the axial coordinate extends along the ruling over $|y|\le.170$. Indeed $1+w<1.693$ by the cosine estimate and the initial ramp of length $.001$. Hence the required developed radius is below $1.702$, and the magnitude of the material angle is below $.101$ for all sufficiently close members. In this interval the cutoff of R1709 gives developed radius above $1.71$. These strict inequalities hold first on the limiting cylinder and persist at any fixed transverse section for close members. In particular when $n\ge30$ even the second and penultimate interior points are known, since $1.203\tan(4\pi/90)<.170$.

For consecutive level points take the chord maximum over the two radius intervals. The square is convex in each argument, so one checks the four corners. The centres at opposite sample angles satisfy
$$
 (r_i-R x_i)+(r_{i+3n/2}-R x_{i+3n/2})\le D-2R .
$$
For a fixed nonnegative multiplier $\lambda$, subtract $\lambda h(r_i-Rx_i)$ at each angle. Each arm's central level point is counted once, at the beginning of its following gap. The average **per gap** of the original costs is bounded above by the maximum modified cost on one gap plus $\lambda(2\pi/3)(D/2-R)$. The three gaps need no symmetry in their unknown radii or normals. They all obey identical upper bounds because their known data repeat after rotation.

### Feasible states

Store a radius bin $[l,u]$ and a bin $[q-g,q+g]$ for the normal ratio $y/x$. Write $m,M$ for running bounds on $x$. The first lower bound comes from (1) and (2). For the bound from (2) use the smaller numerator and larger coefficient of $x$ on each bin to give $z\ge H-Kx$ twice. This implies $H\le Kx+\sqrt{1-x^2}$. When $H>1$ we therefore have
$$
 x\ge\frac{HK-\sqrt{\max(0,1+K^2-H^2)}}{1+K^2} .
$$
If the radicand before truncation is negative, the original pair is impossible. Thus retaining such a state with this lower bound is safe. The resulting $m$ is positive, at least $.024$, so bins with centres on a mesh ranging out to $\pm1/m$ cover all ratios. The first interior points, and the second for $n\ge30$, have known normals in the limit, with horizontal component of magnitude in $[.687,.691]$ along the arm axis. We use the ratio bin centred at the exact limiting signed tangent of the angle to that axis with radius $.00001$ and relax the magnitude interval to $[.686,.692]$.

For the other bins use the lower balls at angles shifted from the sample and its opposite by $\gamma=jh,\ |j|\le6$. Write $a,b$ for the two values at the shifted angles. In the first line of (2) replace $(r+b)x$ by $(r+b\cos\gamma)x+b\sin\gamma\,y$ and replace $(r+b)^2$ by $r^2+2rb\cos\gamma+b^2$. In the second line replace $(r-a)x$ by $(r-a\cos\gamma)x-a\sin\gamma\,y$ and replace $(r-a)^2$ by $r^2-2ra\cos\gamma+a^2$. These are the same two distance tests. For each lower bound $z\ge H-Kx$ so obtained use again the most permissive $H,K$ on the bin. If $A=1+(\max(0,|q|-g))^2$, require
$$
 H\le Kx+\sqrt{1-Ax^2}.
$$
Always impose $x\le1/\sqrt A$. For $H>0$ the smaller quadratic root
$$
 \frac{HK-\sqrt{A+K^2-AH^2}}{A+K^2}
$$
is a necessary lower bound if $H>1$. The larger root gives an upper bound if $K<H\sqrt A$. A negative discriminant precludes the state for $H>0$ by Cauchy-Schwarz.

Further test the known ruling point with transverse coordinate $\pm.170$ on the nearer arm. Let $G$ be an upper bound for the squared distance to it by interval corners. The chord's axial component in magnitude, multiplied by $2R(.686)$, cannot exceed $G$ in the limit by its two tangent balls. Moreover the difference of the two normals has norm at most $\sqrt G/R$ by (3) below. The code uses these bounds with slack, enlarging $G$ by $10^{-8}$ and the angular component interval of the known normal to a radius of $.003$ about the value for horizontal magnitude $.689$.

### Coupled constraints on adjacent states

For level points with difference vector $D_{12}$ and outward normals $n_1,n_2$, the two opposite pairs of inner and exterior balls give
$$
 R^2|n_1-n_2|^2+2R|D_{12}\cdot(n_1+n_2)|\le |D_{12}|^2 .
 \tag{3}
$$
Here the first term controls turns of the graph which would otherwise make the length upper bound too large.

Take two successive states with true radii $r,s$ and true ratios $q_1,q_2$. Put
$$
 a=s\cos h-r+q_1s\sin h,\qquad b=s-r\cos h+q_2r\sin h .
$$
Then $D_{12}\cdot n_1=ax_1$ and $D_{12}\cdot n_2=bx_2$. With $C$ the chord upper bound, the ordinary tangent-ball inequalities first bound $|a x_1|,|b x_2|\le C^2/(2R)$. Use intervals $[a_-,a_+]$, $[b_-,b_+]$ computed at bin corners. With $H_1,H_2$ the horizontal vectors of radial component one and angular component the corresponding **bin centre**, in their own polar frames, a necessary condition is
$$
 F(t,v)=.8R^2|H_1t-H_2v|^2+2Ut+2Vv\le C^2+4R^2(g_1+g_2)^2
$$
at $t=x_1,v=x_2$, separately for
$$
 (U,V)=(0,0),\quad R(a_-,b_-),\quad -R(a_+,b_+) .
$$
Indeed dropping the vertical component and using $|w+e|^2\ge.8|w|^2-4|e|^2$ proves the estimate since the norm error from the two ratio bins is at most $g_1+g_2$.

To lower-bound $F$ on a rectangle, use a tangent plane at either endpoint $t_0$ of the current $t$ interval and the minimizing $v_0$ on its interval there. The latter is the critical value of a scalar quadratic clipped to its interval. Then $F_v(t_0,v_0)(v-v_0)\ge0$, so the lower bound is affine in $t$. Discard the edge only if the lower bound exceeds the permitted value everywhere. For positive $t$ derivative one may reduce the upper bound on $t$ before evaluating the cost.

Start each state at index 1 with $.15401-\lambda h(1.197-.70R)$. Moving from index $i$ to $i+1$ for $1\le i<n-1$ adds the appropriate link upper bound minus $\lambda h(l_i-R M_i)$, using the resulting upper bound on $x_i$. For $i=1,n-2$ the link charged is from the corresponding shoulder mark to the level point indexed $2,n-2$ as above. At every new state keep the largest accumulated value from all incoming edges. This is safe since the next tests depend only on the new state. At the last state add another $.15401$ and charge the last interior sample's width term. Take the maximum and restore the fixed width correction. This upper-bounds the required per-gap average over **all** possible surfaces.

### Numerical upper sums

The [coupled calculation with the known ruling](../scripts/r1713-ruling-contact.cpp) at $D=2.85,n=24$, maximum radial bin width $.001$ before padding and ratio step $.023$ gives $3.3560519991405$ at $\lambda=.4$. The coarser run with widths $.002,.036$ gives $3.3765088609184$ at the same $n,\lambda$. Only the first value is needed.

Here are error allowances for reproducing that first bound. Use binary64 with round to nearest and the default compiler settings shown below.

* All angles in the sine and cosine polynomials have magnitude below $1.06$. Taylor tails after degree $28$ are below $10^{-29}$ and Horner errors below $10^{-14}$ by summing the absolute terms with $60$ unit roundoffs. The explicit $10^{-10}$ padding on both radial bin ends covers the errors in the radius limits, the subdivisions and their overlaps. The ratio bins overlap by $2\cdot10^{-6}$ of a step. No exact integer subdivision count is required.
* The first lower bound on $x$ is in fact above $.13$. If $l\ge a+.225$, use (1). Otherwise $u-a<.227$, hence the second lower bound for $z$ has $H>1.18$ and $K<1.06$. This proves the assertion already when intersecting the unit disk. Thus $|q|<8$. In the shifted tests $|H|<18,\ |K|<54,\ 1\le A<66$. The two trigonometric errors and fewer than $40$ rounded operations in the coefficients cost less than $10^{-10}$ in each of $H,K$. They are relaxed by $10^{-8}$ before testing. With those relaxed coefficients fixed, the rounded evaluation of $A+K^2-AH^2$ costs less than $10^{-9}$, using $20$ unit roundoffs times the sum of absolute terms and the error in $A$ below $10^{-12}$. The added $10^{-8}$ inside the root therefore covers the entire error even at a double root. In the preliminary unshifted test $A=1$, $|K|<13$ and the corresponding guard is $10^{-10}$ with $10^{-9}$ on the lower endpoint. In both cases the remaining root and quotient rounding is bounded by $10^{-11}$. Comparisons at $H=1$ and $K=H\sqrt A$ can only switch on an endpoint bound at zero or $1/\sqrt A$, with the same explicit endpoint margin. The tests against the known ruling use a $10^{-8}$ squared-distance guard.
* The squared chord formula with a difference of radii and $1-\cos h$ costs less than $10^{-12}$ before the root. Its unrounded chord exceeds $.09$ for the consecutive level steps here. The length calculation sums the first $17$ terms of the positive arcsine series and bounds the tail by a geometric series with ratio $(c/(2R))^2<.34$. The chord and length additions of $10^{-10}$ and $10^{-9}$ cover rounding. The shoulder formula has a separate $10^{-9}$ guard.
* The pair coefficients $a_\pm,b_\pm$ are enlarged by $10^{-9}$. For the quadratic tangent test, the norms squared and inner products of the horizontal vectors are below $66$, and $|U|,|V|<2$. The denominator of the scalar critical value is at least $.8R^2>.064$. Computing the three quadratic coefficients from the stored bin centres and clipped trial points costs below $10^{-11}$ each, using $40$ unit roundoffs and the trigonometric errors above. The error in that critical value is below $10^{-10}$ before clipping. A displacement of this size from the exact clipped minimum can reduce the affine lower test by at most $2(.8R^2)66\cdot10^{-10}$ from the dropped derivative term, and its actual coefficient error is smaller since the numerator and denominator use the same inner products. More directly, the dropped derivative contribution is bounded by twice the residual error in $.8R^2(|H_2|^2v_0-H_1\cdot H_2\,t_0)+V$ before clipping, below $10^{-10}$. This avoids division by a small denominator. With the other evaluations the affine lower test loses less than $10^{-9}$. The code allows $10^{-8}$ on the permitted value and an additional $10^{-9}$ on the tangent test before either rejection or division to tighten an upper endpoint. The quotient update is used only on a positive slope and after verifying the lower endpoint, so the amount subtracted is at most the interval width up to the explicit slack. Its final rounding is covered by the added $10^{-8}$.
* Every stored cost is a maximum of sums of at most $26$ terms, each of size below $3$. Impossible entries start at $-10^8$ and cannot dominate. The remaining additions, multiplications and final correction have error below $10^{-9}$ in total. Even rounding the upper bound outward to $3.357$ gives a contradiction with $3.39$.

### Reproduction and scope

All three runs used the native Ubuntu runner with source named `four.cpp` and `g++ -std=c++17 -O3 -o four four.cpp`, followed by `./four | tee four.txt`. Each source includes all parameters, subsidiary mesh sweeps and diagnostic extremizers. The output fingerprints here identify the small native raw streams before any rounding.

| Calculation | Native run / job | SHA-256 of four.txt |
|---|---|---|
| [Triples of radii](../scripts/r1713-radius-triples.cpp) | [48691140159 / 149666533713](https://github.com/Rogerhu12/math-research-public/actions/runs/48691140159/job/149666533713) | `e9bc9dc09b590f52377ce86bfee077565ebfecc5e70f11c8bb72fd8099565a85` |
| [Coupled normals](../scripts/r1713-adjacent-normals.cpp) | [48692208614 / 149670213935](https://github.com/Rogerhu12/math-research-public/actions/runs/48692208614/job/149670213935) | `1db2912ce59a7ea74ce96e8b1987f3b06ed7f8824e128435c959f5e7c0968397` |
| [Ruling contact](../scripts/r1713-ruling-contact.cpp) | [48692823294 / 149672319421](https://github.com/Rogerhu12/math-research-public/actions/runs/48692823294/job/149672319421) | `7cd620cf52c63077e916f5e19dfccefd36dd064df24d947e6361cc2573418253` |

The first exploration kept two consecutive radius bins, tested a triple against tangent planes at the middle sample and allowed saving length by skipping a point on alternating subchains. At $D=2.85,n=28$ with width $.0018$ the full shoulder estimate was still $3.7209219457217$ at $\lambda=1.65$. The rows labelled by a zero shoulder switch are separate level-only diagnostics. The second exploration incorporated (3) but only fixed one interior point per end. At $D=2.85,n=26$ and widths $.0016,.032$ it still gave $3.4281257614168$ at $\lambda=.85$. Neither exploratory estimate is used for the proof. In the final bound the extra straight ruling inside the given arms controls the adjacent turn.

The necessity of the level graph used the lower full disk and the unbent extension into the gaps. Cutting those gaps deeply as in [R1717](R1717-three-full-transverse-cuts-on-the-moving-polar-disk-with-room-between-the-arms.md) removes that hypothesis. Neither a general bound on material motion nor an obstruction to the local crossing of a slant cut follows.

