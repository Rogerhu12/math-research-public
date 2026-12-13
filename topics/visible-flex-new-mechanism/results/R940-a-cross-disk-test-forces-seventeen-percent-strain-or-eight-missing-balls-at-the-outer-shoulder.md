# A cross-disk test forces seventeen percent strain or eight missing balls at the outer shoulder

**Proved with a finite enclosure.** Consider the [five-face torus with a translating transverse corner](R940-a-fifth-face-carries-a-translating-transverse-round-and-real-distances-through-the-corner.md) in its own length units. Its common area form and common metric on the specified network do not extend to a sufficiently accurate common metric on the whole surface. With the prescribed correspondence on the network the necessary relative metric error is **above $.17$**, including arbitrary changes of correspondence inside the free disks. In fact two labels and two poses suffice.

There is also a quantitative requirement on changing the physical filling. Keep the two labels, their initial tangent planes and the two endpoint locations at both poses, with the same data in all reflections. For any new closed surface motion with reach at least $.994$ and common relative error at most $10^{-6}$, each one of the eight terminal octants must have an **empty closed ball of radius $.18$** centered on one of seventeen explicit probes of the old terminal surface before smoothing. All eight balls are disjoint. The assertion holds for every choice of the old terminal face coefficient $d\in[.212,.241]$. It does not require that the new disk be a graph or that it use the old material coordinates. All these conclusions persist for sufficiently small perturbations of the given endpoint positions and initial tangent planes. In particular the one-sided distance from each old smoothed sector to the new surface must exceed $.18$ for sufficiently small fixed smoothings.

The radius $.994$ is below the target $.1D_0$ if one keeps the original full through arms. Their initial opposite $x$ crests alone have separation greater than $9.94$, as checked below. The test therefore applies to closing the eight gaps with those arms retained. It does not exclude physically different motions with the requisite empty balls.

## A calibrated bound for paths through a tube

Let $S$ be a closed $C^2$ embedded surface of reach at least $R$. For a rectifiable unit-speed path of length $L$ in its open radius-$R$ tube with both endpoints on $S$, put $d(s)=\operatorname{dist}(\gamma(s),S)$, $D=\max d(s)$ and $c_*=1-D/R$. The length of the nearest projection satisfies
$$
 L_{\rm proj}
 \le \frac{L-2R\sqrt{1-c_*^2}}{c_*}+2R\arccos c_* . \tag{1}
$$
Indeed the speed of the projection is at most
$$
 \frac{\sqrt{1-(d')^2}}{1-d/R}
$$
almost everywhere, by the normal coordinate differential and the curvature bound. On the zero set the derivative of the distance vanishes almost everywhere. With $M=1/c_*$ and $g(d)=1/(1-d/R)$, Cauchy–Schwarz gives
$$
 g(d)\sqrt{1-(d')^2}\ \le\ M-\sqrt{M^2-g(d)^2}\,|d'|.
$$
The subtracted term integrates to at least twice the integral of the square root from $0$ to $D$, by splitting at a maximum. Substitution of $1-d/R$ gives (1). The right side increases with $D$ as long as $2R\sqrt{1-c_*^2}\le L$.

For a segment of length $l$ whose endpoints are within $\eta$ of $S$, with $l/2+\eta<R$, every point of the segment satisfies
$$
 d\ \le\ R-\sqrt{(R-\eta)^2-l^2/4}. \tag{2}
$$
If the maximum exceeds $\eta$ it is interior and the segment is perpendicular there to the projection normal. The radius-$R$ open tangent ball on that side has no point of $S$. Both segment endpoints are at least $R-\eta$ from its center. Apply Pythagoras to the nearer endpoint. The length assumption already puts the segment in the open tube. When $\eta=0$, (1) and (2) give $L_{\rm proj}\le 2R\arcsin(l/(2R))$.

## The two labels

Use the notation of the five-face construction. Take
* $P$ on the waist at arclength $3.96$ from the positive $x$ tip toward positive $y$, height $.118$,
* $Q$ on the center of the positive $x$ arm at upper meridian station $3.177$ from the waist.

They are inside the prescribed strips, away from the compensated bends and the switch. Use the original poses with $t=0,1$ before smoothing. Denote the normal of each label by $N$ with subscript. The initial position and normal entries in the following table are within $10^{-7}$.

| Label | Initial position | Initial normal |
|---|---|---|
| $P$ | $(2.896154786,3.933439662,.118)$ | $(.855299486,.518133949,0)$ |
| $Q$ | $(4.274401286,0,2.545622920)$ | $(.856611432,0,.515962067)$ |

For details, write $s=1.001$, $C=2.012$, $H=2.12$, $A=2.0142$, $a=a_x$, $h=h_x$, and let $u,m,c$ be the waist extent, diagonal coefficient and constant of that construction. Denote the $x$ crest radius, height and two angles by $X,Z,\beta,\phi$. The roots $\beta$ at the two poses are respectively in the intervals
$$
 [1.2496657513,1.2496657515],\qquad
 [.0265089224,.0265089226] .
$$
Substitution into $h+C\beta+\sqrt{(X-A)^2+(H-Z)^2}-4.04$, with $X=a+C(1-\cos\beta), Z=h+C\sin\beta$, gives values below $-10^{-10}$ at the left endpoints and above $10^{-10}$ at the right endpoints. Use monotonicity from the original arm geometry. At the initial pose $u$ is within $10^{-8}$ of $3.414787579$. The waist point is on the horizontal round at core position $(a,u,.118)$ with normal $(\cos\theta,\sin\theta,0)$, $\theta=(3.96-u)/s$. The arm point is on the round at $(X,0,Z)$ with normal $(\cos\alpha,0,\sin\alpha)$, $\alpha=(3.177-h-C\beta)/s$. Add $sN$ in both cases. The radial direction of $(X,0,Z)$ also lies within that same full crest cone, since its polar angle is between $.53$ and $.54$, inside $[-\beta,\phi]$. The distance across the two opposite radial contacts, also reflecting height, exceeds $2(3.974+1.001)$. These scalar enclosures follow for instance by the alternating sine and cosine series through degrees 19 and 18 and squaring the positive square-root bounds.

At the terminal pose put
$$
 M=\arctan(1/m),\quad
 e=3.96-u-sM,\quad
 (\xi,\zeta)=(\cos\phi,\sin\phi)=
 \frac{(H-Z,X-A)}{\sqrt{(H-Z)^2+(X-A)^2}} .
$$
The point $P$ is now on the diagonal with
$$
 P=(a-e\sin M+s\cos M,\ u+e\cos M+s\sin M,\ .118).
$$
The point $Q$ is on the straight return with
$$
 Q=(A+f\zeta+s\xi,0,H-f\xi+s\zeta),\qquad f=4.04+s\phi-3.177 .
$$
Numerically the terminal constants $m,c,\xi,\zeta$ and the coordinates of $P,Q$ differ by less than $10^{-8}$ from the constants at the start of the verifier. For example use $M=\pi/2-\arctan m$ and $\phi=\pi/2-\arctan((H-Z)/(X-A))$ with the arctangent series through degree 39. These checks concern only the two scalar roots and the displayed elementary formulas.

## Initial lower bound

Use the unit vector $E=(-.309,.801,-\sqrt{1-.309^2-.801^2})$, oriented from $Q$ toward $P$. Let $\theta_i=\arcsin |E\cdot N_i|$ for $i=P,Q$. A minimizing unit-speed geodesic on any admissible initial surface has ambient curvature at most $1/R$ with $R=.994$. On an initial length $R\theta_Q$ its tangent makes angle at least $\theta_Q-s'/R$ with $E$, for arclength $s'$ from $Q$. The corresponding final estimate uses $\theta_P$. These intervals are disjoint by the endpoint chord and $\theta_i\le\pi/2$. Integrate one minus the tangent component along $E$ to obtain
$$
 d_0(P,Q)\ge E\cdot(P-Q)+R\sum_i(\theta_i-\sin\theta_i)>4.8495. \tag{3}
$$
Indeed the first term exceeds $4.82133$ and the two absolute normal components exceed $.15073$ and $.52925$. The positive Taylor terms of $\arcsin x-x$ through degree 9 suffice. The reflected labels give the same result in every octant.

## Terminal probes and their actual membership

The [finite checker](../scripts/r940_verify_the_seventeen_interior_probes_between_the_x_arm_and_the_outer_waist_of_the_five_face_torus.js) contains the list of seventeen rows $(r,u_*,y_*)$ in order. The third entry is optional. Use the following definitions for their exact locations. Put $l=r-.12$, $\lambda=\max(0,-u_*)$ and
$$
 x=\begin{cases}
 u_* &u_*>0,\\
 A+(H-r)\zeta/\xi &u_*<0 ,
 \end{cases}\qquad
 y=c+d l^2-mx
$$
unless $y_*$ is supplied, in which case use $y=y_*$. Set
$$
 N_D=(m,1,-2dl)/\sqrt{1+m^2+4d^2l^2},\qquad
 N_X=(\xi,0,\zeta),\quad
 N=\frac{(1-\lambda)N_D+\lambda N_X}{|(1-\lambda)N_D+\lambda N_X|}.
$$
The probe is $(x,y,r)+sN$.

The first five core feet are on the $D$ face. The sixth through fourteenth are on its true intersection with the $x$ return, and the final three are on that return alone. To check all constraints, $2.68\le x<4.001$, $.209\le y<1.285$, and $x+.60y<4.51$. These follow by substituting the two endpoint values of $d$ in the rows. The first five $x$ coordinates are below $A+(H-r)\zeta/\xi$ by more than $.005$ and are below the waist value $5.044$, hence meet the axial condition even before the return. All other heights exceed $1.18>Z$. The last three supplied ordinates are below the $D$ bound by more than $.21$. All ordinates are below $b=2.016$ and below even the smallest $y$ return intercept $A$. The $L$ condition follows from
$$
 (m-.29)(x-1.865)>.19> (.241-.22)(1.433-.12)^2 .
$$
The hole does not meet this sector. Thus these are active unit normals, including the full intermediate combinations, and the rolling proof for the five-face core gives actual points of the terminal parallel surface. All probe centers have each coordinate above $.20$. For the height use $N_z\ge-2dl/\sqrt{1+m^2}$, since $N_D$ and $N_X$ have nonnegative horizontal components and the combination only raises the signed vertical angle from its negative endpoint.

## Finite verification and the two consequences

Join $P$, the seventeen probes and $Q$ in this order by straight chords. With $l_j$ their lengths, the following strict bounds hold for the entire parameter interval,
$$
 \max_j l_j<.260,\qquad \sum_j l_j<4.074,\qquad
 \sum_j 2\arcsin(l_j/2)<4.084 . \tag{4}
$$

Run the checker under Node without arguments, source commit `cf29cadfaaf9a1a5dde0156cfbe9fce3ca5236ea`. Its V8 output SHA-256 for one JSON line with LF was `6556fd658a0766f17cf83b26eb0b23f49ccb9bd63dd7baef98a3d0c402276a30`. The returned upper bounds including margins were $.258738813,\ 4.073886839,\ 4.083673281$. The script uses the first four terms of $\arcsin x/x$ and bounds the tail by $x^8/(1-x^2)$, since each series coefficient is at most one.

For the interpolation errors use $32768$ equal panels of the $d$ interval and one midpoint per panel. Only the first fourteen probes move with $d$. Each speed is below $6$. The core speed is $l^2$ and the speed of $N_D$ is at most $2l/\sqrt{1+m^2}$. The norm before the final normalization is above $.58$, since $N_D\cdot N_X>-.31$ directly from the constants. The sum $l^2+s\,2l/(.58\sqrt{1+m^2})$ is below $6$. Hence the three costs have derivative bounds $12,168,170$, the last since the derivative of $2\arcsin(l_j/2)$ is at most $1/\sqrt{1-.13^2}$ after the first check. These are Lipschitz bounds also at zero.

For arithmetic errors the $10^{-8}$ input allowances for $\xi,\zeta$ give error below $9\cdot10^{-8}$ in $\zeta/\xi$ by the reciprocal formula. This ratio is used only for $r\ge1.182$, so the corresponding error in $x$ is below $8.5\cdot10^{-8}$ and that in $y$ below $10^{-7}$. In fact the tighter error $10^{-9}$ on $m,c,\xi,\zeta$ follows by the same two root intervals and formulas, which use no inverse trigonometric values for these four quantities. With this tighter bound the errors in $x,y$ are below $10^{-8}$ each. For the two normalized directions use the derivative bound of inverse norm on the segments of inputs, with norms above one and $.58$ respectively for the two normalizations. The output probe error in Euclidean norm is below $5\cdot10^{-8}$. For the binary arithmetic itself each point formula takes fewer than 80 operations, with magnitudes below 12, denominators above $.42$ and squared norms before the two normalizations above $.33$. Bounding elementary operation error by $3\cdot10^{-15}$ and propagating through the ratio, first direction and final normalization separately gives less than $10^{-10}$ additional error. The chord norms are Lipschitz in the endpoints and the square-root norm evaluations have relative rounding error below $10^{-14}$ on these bounded nonzero lengths. The first two positions $P,Q$ only need the $10^{-8}$ component allowances. Thus the checker margins $10^{-6}$ per maximum and $5\cdot10^{-6},6\cdot10^{-6}$ on the two sums cover these errors, including summation and the elementary tail polynomial.

**For the old disks** take probes on their sufficiently close smoothed and area-corrected surfaces. The strict bounds (4) persist by uniform approximation and the two true endpoint labels converge to the stated limits. The reach is above one. Applying the segment result following (2) with $R=1$ gives $d_1(P,Q)<4.084$. If both poses are within relative error $\epsilon$ of one common metric then
$$
 \epsilon\ge
 \frac{d_0(P,Q)^2-d_1(P,Q)^2}{d_0(P,Q)^2+d_1(P,Q)^2}>
 \frac{4.8495^2-4.084^2}{4.8495^2+4.084^2}>.17 .
$$

**For any replacement disks** use the new actual terminal endpoint labels, still connected by the same polyline of fixed test centers. Small changes of the two endpoints preserve (4). Suppose all seventeen centers are within $.18$ of the new surface in one octant, where the distance is to the entire new surface. Use (2) with $R=.994$ and
$$
 c_0=\sqrt{(.994-.18)^2-.13^2}/.994>.80840 .
$$
Then $c_*\ge c_0$ in (1) on the entire polyline. Its length is at least the chord of $P,Q$, which exceeds $3$, so the monotonicity condition holds. Consequently
$$
 d_1(P,Q)\le
 \frac{4.074-2R\sqrt{1-c_0^2}}{c_0}+2R\arccos c_0
 <4.844 .
$$
The last bound follows by replacing $c_0$ by $.80840$ and bounding the inverse cosine with the alternating cosine series. This contradicts (3), since the required terminal distance at error $10^{-6}$ is above $4.8494$. The estimates remain strict for a sufficiently small increase of $.18$, giving the stated one-sided distance claim even after sufficiently small original smoothings. Reflection in the three coordinate planes gives all eight simultaneous tests, with disjoint balls by the coordinate margins.

This establishes a physical displacement cost for the missing parts of the five-face construction. Meeting that cost is only necessary. It gives neither a metric on the missing disks nor a bound excluding other physical fillings.
