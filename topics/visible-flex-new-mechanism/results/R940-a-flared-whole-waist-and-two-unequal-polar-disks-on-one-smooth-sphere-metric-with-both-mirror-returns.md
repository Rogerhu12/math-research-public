# A flared whole waist and two unequal-curvature polar disks on one smooth sphere metric with both mirror returns

**Proved, with a seven-variable interval calculation.** There is a smooth sphere metric
$$
                dy^2+P(y)^2d\theta^2,\qquad \theta\pmod{2\pi},
$$
with one negative belt, two simple changes of sign and a positive constant curvature germ about each pole. On this **one metric** the following data exist together.

1. There is a real isometric embedding on the whole closed waist belt $|y|\le .96$, extending over both simple changes to entire open collars of positive curvature. At the short mirror the inclination from vertical is between $.699$ and $.701$ radians at $y=.96$. At the long mirror it is below $.040$. The marked discrepancy on the waist under a quarter translation exceeds $3.01$.
2. Each pole has a genuine isometric disk of intrinsic radius greater than $1.53$, with unequal positive polar curvatures in $(.239,.241)$ and equal to $.01$, respectively. The polar disks and the waist with collars together, including their edges, have reach at least $1.01$.
3. In each of the two orthogonal mirror planes there is a smooth unit speed meridian **all the way from pole to pole**, matching both of the preceding embeddings where defined. The two different meridian shapes use the same profile $P$ and the same two poles. The two free meridian arcs per quadrant have positive normal curvatures $n_i$ such that both $n_i$ and $K/n_i$ are below $.99$. In particular there are compatible choices of the full second tensor along each mirror. One can realize its Gauss and Codazzi equations **on the line** by smooth transverse jets.
4. All these positions are in the open ball of radius $4.94$. The angle motion on the embedded patches can also be accompanied by a change of image, keeping the one fixed metric and the strict inequalities above.

The positive returns exploit continued outward motion at the short mirror even after the change of curvature sign. Their construction solves two different endpoint angles, two positions on the axis, agreement of pole heights and the two metric closure conditions at the pole. Solving only the separate length equations would miss the last two constraints.

**Remaining gap.** Between the collar and the polar disk the equations are still needed on the open angular sectors between the mirrors. The prescribed traces are data on curves, without an assertion of elliptic extension there. In particular we have no two-sided tube claim for the missing sectors or for arbitrary pairs involving those curve data. This is a static input for the [one-belt transfer problem](R940-automatic-transfer-to-changing-images-for-one-negative-belt-and-a-planar-waist.md), with an actual polar disk and ample tilt. It does not yet give a closed isometric embedding or the hypotheses of that transfer.

## 1. The flared belt

Use the [characteristic estimates](R940-characteristic-turning-crosses-the-minimum-curvature-threshold-on-a-large-marked-stadium-and-both-sign-changes.md) in the arclength coordinate $x=r_0\theta$, with
$$
 p=.060,\quad r=1.02,\quad a_*=.218,\quad k=.20,\quad Y=.96,\quad
 r_0=\frac{2}{\pi}\left(\frac{a_*}p+r(\pi/2-a_*)\right).
$$
The limiting waist is a symmetric oval whose first quarter, from the short mirror to the long one, has curvature $p$ through turn $a_*$ and $1/r$ for the rest of the quarter. Thus the two half-diameters are
$$
 X_0=r+(1/p-r)\sin a_*,\qquad U_0=r+(1/p-r)(1-\cos a_*).
$$
Their difference exceeds $3.013$ and the maximum norm is $X_0<4.405$, by the two circular arcs. As in the linked proof, apply a narrow periodic Poisson smoothing to the curvature. This leaves the arclength and mirror symmetries unchanged, and the difference of radii remains above $3.01$.

Prescribe $P=r_0J$, $J=\cosh(ky)$ on $|y|\le Y$. In the notation of that proof $a,m,n$ are the entries of $dN$ in the orthonormal parallel and meridian frame $e,V$. The comparison there is valid since $J'(Y)<.03864<p$. In particular
$$
 \begin{gathered}
 B_c=J/\sqrt{c^2-J'^2},\qquad
 B_{1/r}\le R,S\le B_p,\quad a=2/(R+S),\quad m=k(R-S)/(R+S),\\
       0<-n\le k^2 B_p,\qquad \|dN\|\le \max(1/r,k^2 B_p)<.981.
 \end{gathered}                                                            \tag{1}
$$
Here $R,S$ are the two positive transport variables. There is a smooth periodic development, and all these bounds hold for the full closed belt. The sign of $n$ applies in the outward convention.

On a homogeneous circular sector with waist radius $d$, its mirror half-radius, height and signed turning angle from vertical toward the axis at $Y$ are
$$
 \rho(Y)=\rho(0)+d(J(Y)-1),\qquad
 z(Y)=\int_0^Y\sqrt{1-d^2J'(w)^2}\,dw,\qquad
 \phi(Y)=-\arcsin(dJ'(Y)).
                                                                            \tag{2}
$$
Indeed $m=0$, $a=1/B_{1/d}$, $n=-k^2B_{1/d}$ and $\rho'=-\sin\phi$, $z'=\cos\phi$, $\phi'=n$. For the long and short mirror respectively take $d=r,1/p$. The true smoothed mirror data tend to (2). To verify this without applying the spatially homogeneous solution at the shoulder of a different arc, the half-width of the backwards domain in a homogeneous solution is
$$
         \int_0^Y\frac{kd}{\sqrt{1-d^2J'(w)^2}}\,dw
       \ \le\ kdY\,\frac{\arcsin(dJ'(Y))}{dJ'(Y)}.
$$
Here $J'$ is convex on the upper half. The bound is below $3.49$ at the short mirror and $.197$ at the long one, within the two available half-widths $a_*/p$ and $r(\pi/2-a_*)$. For each comparison take a slightly larger backward cone by increasing its speed by a small positive constant, still inside the corresponding initial interval. While both variables are close to their homogeneous values the true speeds stay within this cone. Differences of the two solutions along actual characteristics are bounded by their initial errors times a fixed exponential, since the homogeneous solution has no spatial derivatives and the sources are Lipschitz on the bounded rectangle in (1). This closes the estimate by continuity. The smoothed curvature converges uniformly on the compact initial subintervals. Mirror symmetry gives $m=0$ on each mirror and (2) follows in the limit by integrating the frames. The limiting inclinations are $.699636\ldots$ and $.039419\ldots$.

## 2. Reach in spite of the tilt

The frame equations give $e_y=-mN$, $V_y=-nN$. Write $N_0=N(x,0)$ and $e_0=e(x,0)$. Since $\int_0^y k^2 B_p=\arcsin(J'(y)/p)$, on the upper belt
$$
      |V_h|\le J'/p,\qquad |e-e_0|\le ky,\qquad
      N\cdot N_0\ge\sqrt{1-(J'/p)^2-(ky)^2}>.740.
$$
The subscript $h$ denotes the horizontal projection, and $|N_z|\le |V_h|$. In the horizontal plane the component of $N$ along $e_0$ is at most $.260$ times its component along $N_0$ in absolute value. By $-n>0$ the same cone contains $V_h$ and the horizontal change $D=X_h-\gamma$ from the waist. Consequently
$$
        |D|<.309,\qquad |D\cdot e_0|<.081,\qquad |z-y|<.072.               \tag{3}
$$
For the last assertion integrate $V_z\ge\sqrt{1-J'^2/p^2}$, whose integral to $Y$ is above $.889$. The horizontal bound uses $(J(Y)-1)/p$. These estimates, with the same cone for $D$, hold by reflection as well.

For two points let $l$ be the shorter arclength gap on the waist, and $2b$ the corresponding tangent turn. The central symmetry gives $0\le 2b\le\pi$. Project the horizontal chord on the oriented tangent at half the turn. Before adding the two displacements $D$ this is at least
$$
                      2r\sin b+(l-2rb)\cos b,                             \tag{4}
$$
by reserving radius $r$ throughout the turn and using $\cos b$ on the remaining length. This expression decreases up to $b=\min(\pi/2,l/(2r))$. For $b\ge .27$ both displacements have nonnegative net contribution individually, since $\tan(.27)>.260$. For $b<.27$ a lower bound including both displacements is $l\cos(.27)-.162$.

If the intrinsic distance is at least $\pi$, then $l\ge \sqrt{\pi^2-u^2}/1.019$ with $u=|\Delta y|\le1.92$, by the straight parameter path. In particular $l>2.44$. The small-$b$ bound exceeds $2.18$. In the other case (4) is above $2.024$ for $u\le.90$. For larger $u$ it is above $1.89$ and the vertical separation exceeds $.75$, giving spatial separation above $2.03$.

At distance below $\pi$ a minimizing geodesic stays in the belt by $y''=JJ'(x')^2$, as in Section 4 of the linked proof. The middle-tangent projection there, using curvature below $1/1.01$, proves injectivity and excludes two nearest feet at distance below $1.01$, also for edge feet. Thus we have the stated reach. The spatial norm on this belt is below $\sqrt{(4.41+.309)^2+.96^2}<4.82$.

Continue over a short positive collar by Section 5 of the same proof. Let $K=-P''/P$ go smoothly from $-.04$ through a simple zero to $10^{-5}$, constant for a further short distance. The spatially analytic continuation of $a,m$ changes them arbitrarily little as the width tends to zero. To check the curvature throughout, at fixed terminal $a,m$ the matrix varies only in $n=(K+m^2)/a$, so the norm is bounded at the two extreme choices of $K$. The first is covered by (1). At the positive extreme the form is positive and its norm is at most its trace. Here $.0449<a\le1/r$, and for $a\le.85$ use $a+.04001/a<.95$ on this interval. For $a>.85$ use $|m|\le k(1-aB_{1/r})$ from (1), giving trace below $.985$. Thus the new norm is below $.99$ for a sufficiently short collar. The strict estimates in (3) and (4) persist, allowing an arbitrarily small further error in the horizontal displacements. Also $J<1.019$ and $J'>0$ on the new upper collar. The strict bounds for the two distance cases persist by continuity, so the entire extended belt has reach at least $1.01$.

## 3. A polar disk based at a nonumbilic point

Put $T=1.536$, $b=.01$, $A\in(.239,.241)$ and $K_*=Ab$. Use the surface
$$
 \begin{gathered}
      \rho(u)=b^{-1}\cos(\sqrt{K_*}u),\qquad
      f(u)=\int_0^u\sqrt{1-\rho'(v)^2}\,dv,\\
      (f(u),\rho(u)\sin(bw),H-b^{-1}+\rho(u)\cos(bw)).
 \end{gathered}                                                             \tag{5}
$$
Use its point $u=w=0$ as the material pole, at world height $H$. The metric is
$du^2+\cos^2(\sqrt{K_*}u)dw^2$. This is the round metric of curvature $K_*$ in equatorial latitude and longitude arclength coordinates, so the intrinsic polar radius function is $\sin(\sqrt{K_*}v)/\sqrt{K_*}$ at pole distance $v$. The whole geodesic disk $v\le T$ lies in $|u|\le T$, $|w|<1.55$ by the metric bound, and is embedded by (5). Its normal curvatures are
$$
       A\cos(\sqrt{K_*}u)/\sqrt{1-\rho'^2},\qquad
       \sqrt{1-\rho'^2}/\rho .
$$
They are positive and below $.27$. In particular the pole tensor is unequal with entries $A,b$. The intrinsic angular action is generally not ambient. The two coordinate reflections are the two mirrors of the waist, with the $u$ axis corresponding to the long diameter.

This round disk is geodesically convex, with distances at most $2T<\pi$, so the middle-tangent argument gives reach at least $1.01$. Below we obtain $4.49<H<4.50$. Its horizontal norm is at most $T$ by distance from its center, and its height is at most $H$ and at least $H-.27T^2/2$ by the initial horizontal tangent of every radial geodesic. Thus the norm is below $4.76$ and the gap to the extended belt is greater than $3$ for a short enough collar. Use the waist reflection for the lower disk. This gives reach at least $1.01$ for the union of these embedded patches.

The points on the long and short mirrors at $v=T$ have respective radial coordinates, height drops from the pole and remaining inward turns
$$
 \begin{array}{lll}
   f(T), & (1-\cos(\sqrt{K_*}T))/b,
      &\arcsin(\sqrt{K_*}\sin(\sqrt{K_*}T)/b),\\
   \sin(bT)/b,&(1-\cos(bT))/b,& bT .
 \end{array}                                                               \tag{6}
$$
The remaining turn means the increase of $\phi$ to $\pi/2$ on the way to the pole.

## 4. Closing seven conditions together

First use the limiting waist data (2) at $y=Y$. After that point insert three intervals of length $T$. Let the long and short signed meridian curvatures in the $i$th interval be constants $l_i,s_i$, respectively. Prescribe the same positive $K_i=l_i s_i$ in the equation for the single material radius $P$. These constant intervals are used to locate an interior solution of the endpoint equations. They will be perturbed throughout their interiors.

For each mirror use the state $(\phi,x,z)$ from (2), with $x$ now denoting the radial world coordinate on that mirror. For its rate $c=l_i$ or $s_i$ propagate by
$$
 \phi_1=\phi+cT,\qquad
 x_1=x+(\cos\phi_1-\cos\phi)/c,\qquad
 z_1=z+(\sin\phi_1-\sin\phi)/c.                                             \tag{7}
$$
Start the material state at $(P,P')=(r_0 J(Y),r_0 J'(Y))$. For each of the three intervals and the further length $T$ of the polar disk propagate with $q=\sqrt{K_i}$ or $\sqrt{K_*}$ by
$$
 \begin{pmatrix} P_1\\P_1'\end{pmatrix}
 =\begin{pmatrix}\cos(qT)&\sin(qT)/q\\-q\sin(qT)&\cos(qT)\end{pmatrix}
 \begin{pmatrix}P\\P'\end{pmatrix}.                                         \tag{8}
$$
The seven variables are $d=(l_1,l_2,l_3,A,s_1,s_2,s_3)$. Define $F$ in this order of components.

* Twice each angle after the three intervals plus twice its remaining turn in (6), less $\pi$, long mirror first.
* Each radius after the three intervals less the matching radius in (6), long mirror first.
* The difference of pole heights computed by adding the height drops in (6) to the heights after the three intervals, long minus short.
* $P$ and $P'+1$ at the pole after all four intervals.

The center used for this calculation is
$$
 \begin{aligned}
 d_0=10^{-12}(&490564872134,116023102096,196411430225,239779913671,\\
              &123192574505,548479941714,796473676330).
 \end{aligned}
$$
There is an exact zero in the open sup ball of radius $10^{-8}$ about $d_0$. More precisely the fixed point test below is strict on the full closed ball. In particular it persists under sufficiently small uniform changes of the seven endpoint equations.

Run [the integer enclosure](../scripts/r940_enclose_the_two_flared_mirror_returns_and_the_unequal_polar_disk.js) with Node and no arguments. The script includes the center, a rational $7\times7$ matrix $B$ and every parameter above. For $h=10^{-7}$ let $D$ have columns $(F(d_0+he_i)-F(d_0-he_i))/(2h)$. The enclosures give
$$
       \|F(d_0)\|_\infty<10^{-10},\qquad
       \|B\|_\infty<9,\qquad
       \|I-BD\|_\infty<.01 .                                                 \tag{9}
$$
The upper bounds printed in this calculation, before rounding to these thresholds, are below $5.84\cdot10^{-12}$, $8.195$ and $.000253$ respectively. Over the entire ball the radius after each of the three intervals exceeds $1.5$, the long pole height is in $(4.49,4.50)$, and the squared world radii on the two mirrors at all subdivisions of the three intervals into 32 equal parts are below $23.24$. In particular every intermediate position has norm below $4.9+.024$ by unit speed. The radial coordinates in (7) stay positive, since the angle increases in $(-\pi/2,\pi/2)$ and any stationary radius is a maximum. The material radius stays positive between endpoints by (8), since each interval has $qT<\pi$. The pole conditions give the exact round profile back through the entire disk.

Here are error details for the enclosure. The script uses integer interval endpoints of mesh $10^{-32}$ with outward rounding. Square roots use integer bisection. All arguments of the trigonometric and hyperbolic series have norm at most $2$. The tails after the terms of degrees $40,41$ for the two parities are below $10^{-33}$ by the factorial series. Arcsines use bisection on $[0,1]$ with $\cos t>1/2$ in the overlap test. The displayed interval for $\pi$ can also be checked by the alternating arctangent series in $\pi/4=4\arctan(1/5)-\arctan(1/239)$ through power $51$.

For both integrals in (2) and the one in (5), scale to $t\in[0,1]$. Expand $\sqrt{1-Q(t)}$ in even powers by squaring the series, where $Q$ is a constant times $\sinh^2(kYt)$ or $\sin^2(\sqrt{K_*}Tt)$. In the first case $|Q|<.74$ on $|t|\le1.25$, and in the second $|Q|<.57$ on $|t|\le2$, using the hyperbolic majorants. The square root has modulus below $2$ on these circles. Cauchy bounds therefore give tails below $10^{-19}$ after degrees $220$ and $90$, respectively. Each integrated polynomial uses rational interval operations.

For the finite difference and the full nonlinear remainder, consider $F(d_0+\lambda v)$ for any real $\|v\|_\infty\le1$, $|\lambda|\le.01$. It is holomorphic there with component moduli below $50$. Indeed $|l_i s_i|<.17$ and $|K_*|<.0026$. In (8) or its differential equation, the norm $\max(|P|,|P'|/\sqrt{.17})$ grows by at most $\exp(4T\sqrt{.17})$ from below $3.26$, giving a bound below $42$. The remaining turns in (6) have arcsine argument of modulus below $.39$, and the square root in (5) has no zero. The piecewise linear angles in (7) have imaginary parts below $.05$, so integrating their sine and cosine bounds both radii and heights directly.

Cauchy's coefficient bound now gives
$$
       \|DF(d_0)-D\|_\infty
       \le 7\cdot5000\frac{10^{-10}}{1-10^{-10}}<4\cdot10^{-6}.
$$
At displacements $\|z\|_\infty\le10^{-8}$ the nonlinear remainder beyond the derivative is bounded by $50\cdot10^{-12}/(1-10^{-6})$. By (9) the map $d\mapsto d-BF(d)$ sends the closed ball strictly into itself. Brouwer's theorem gives the zero since (9) implies invertibility of $B$.

## 5. Smooth realization of these data

Replace the waist by the actual analytic smoothing in Section 1 and continue through the actual simple change of sign in Section 2. For a fixed smoothing take a sufficiently short collar. The two mirror states and the material state at its far end are then uniformly near the limiting starting data for (7) and (8). Use the three intervals after this collar, again of lengths $T$. The ends of the intervals are material locations, shared by the mirrors.

On these intervals replace the constant triple $(l,s,K)$ by smooth positive controls agreeing on a short initial neighborhood with the continued true collar and on a short final neighborhood with the backward continuation of the disk (5). Here the disk controls are functions of the remaining arclength measured from the pole, so depend on $A$ without knowing the eventual world height. Both true pieces have slightly larger neighborhoods available by construction. Interpolate by smooth cutoffs on arbitrarily short overlaps, using ordinary convex combinations of triples. At all interior points impose
$$
          0< l,s<.99,\qquad 0<K<.99\min(l,s).
$$
These strict inequalities hold on the pieces to be joined and are preserved by convex combination. One can arrange that the intervening near-constant portions have no exact constant subintervals, for instance by adding arbitrarily small smooth varying terms there. This avoids requiring any additional local translation symmetry of the positive annulus. Neither the sign-change locations nor the pole germs are perturbed in this step.

The new system is $\phi'=l$ or $s$, $x'=-\sin\phi$, $z'=\cos\phi$, $P''=-KP$. Endpoints depend continuously and uniformly on bounded controls under $L^1$ perturbations, by integration and the linear equation for $P$. Thus the fixed point test still holds by taking the smoothing sufficiently narrow, the embedded collar sufficiently short, and then the control perturbations sufficiently small. All seven equations hold exactly for the resulting smooth controls. The strict bounds on positions, signs and curvatures persist. On the last matching neighborhood the pole equations and uniqueness for these ordinary differential equations make (5) agree with both meridians, including their heights and directions, and with $P$. On the first matching neighborhood the meridians are the actual mirror curves in the collar. Reflect to the other half across the waist. The resulting common metric is smooth at the poles since the polar germs are round. The mirror meridians are simple. On each half the height increases to the pole, and the two horizontal directions perpendicular to one another have positive radial coordinates until that pole.

For precision about transverse jets, use $x=r_0\theta$ again. On a mirror in the remaining positive region let $m=0$, $n=l$ or $s$ and $a=K/n$. These are the required second form entries if the meridian has the given curvature and the mirror is realized. Set
$$
      a_x=n_x=0,\qquad m_x=(Ja)_y-J'n .
$$
This is the full Codazzi system on the line, with Gauss and its first transverse derivative. The same construction gives formal transverse jets of any finite order there. In fact eliminate $a=(K+m^2)/n$ and solve the two equations as
$$
            m_x=(Ja)_y-J'n,\qquad n_x=(J^2m)_y/J .
$$
Successive transverse derivatives of the right sides only use already determined functions and their meridional derivatives. This agrees with the true jets in the matching neighborhoods. This calculation does not establish convergence of the transverse series. Even for analytic subintervals, matching the developments from different mirrors is a further constraint.

## 6. Angular phases on the realized patches

Take the constructed static metric and keep it fixed. Vary the Poisson scale of the waist slightly. The belt equations with the now fixed $J$ still solve through both short positive collars by the same estimates and the analytic majorant, after restricting the width if necessary. The entire polar disks can be kept fixed as sets. Apply a common angular translation $\theta\mapsto\theta+t\pi/2$ on all realized patches, with a small smooth nonconstant interpolation of the smoothing scale between the endpoints. The resulting material family on these patches is continuous in spatial $C^2$ with the stated common first form, diameter and reach bounds. Only the static scale used to construct the metric is asserted to have the specified mirror returns.

Opposite long-axis marks on the waist go to opposite short-axis ends. The difference of half-chords exceeds $3.01$ for sufficiently small scale variation, proving the marked estimate against both rigid signs. The annular component has the waist as its unique shortest essential loop by $J>1$ away from it. Thus congruence would preserve the waist curvature function up to shift or reversal, impossible since at least one nonconstant Fourier coefficient changes its magnitude under the Poisson scaling. This gives positive unmarked separation on the realized patches. The remaining angular sectors on the positive caps must still be solved for a closed example.
