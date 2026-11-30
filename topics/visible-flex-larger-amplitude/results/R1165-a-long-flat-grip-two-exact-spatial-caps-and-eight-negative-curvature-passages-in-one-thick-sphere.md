# R1165. A long flat grip, two exactly deforming spatial caps and four genuine negative-curvature passages from each cap into a thick macroscopic sphere

This is a new complete initial sphere, specified below once. The lower grip is a long planar open rectangle. It meets none of the open positive-curvature pieces of the lower cap. In two separated physical horizontal strips both caps have controlled initial cylindrical curvature. The strips cut *through* the positive-curvature taper and enter a full negative-curvature latitude. Their curvature signs and the Cauchy data at their inner ends are computed from the new initial metric.

For one explicit closed comparison every phase has initial diameter normalization $D_0<9.90$, reach at least $1$, grip diameter at least $2$, whole-image held Hausdorff displacement greater than $1.990$, and strictly positive shape distance modulo all Euclidean isometries. Every material point of both marked inner disks moves exactly isometrically, with nonplanar moving boundary circles. The complete field has relative Gram error less than $.038$ and has an actual terminal error greater than $.016$ on the outgoing channel. Its phase-dependent cap positions and first and second derivatives are explicit. No refinement of this fixed comparison removes the latter error.

A second result on **the very same initial metric and cap data** is a true three-Gram continuation from each full cap through four open angular windows. Every window crosses the whole $.36$ taper and penetrates to the material station $l=2.00$ of the respective $2.85$ channel. It approaches neither via a reselected metric nor via a phasewise remeshed cone. Its width is positive but not estimated macroscopically. Joining the angular complements, the two remaining channel segments and the complete outer turn on one exact shell remains necessary. The signed normal bound on the complete sphere pertains to the specified comparison.

## 1. One five-chart spherical input before the spatial deformation

Write
$$
 A=1.37,\quad S=2.85,\quad a=.32,\quad R=1.05,\quad r_d=1.06,
 \quad\eta=10^{-6},\quad\delta=10^{-7},\quad\omega=a+\delta .
$$
Use the quintic $P(v)=10v^3-15v^4+6v^5$ and the septic $P_7(v)=35v^4-84v^5+70v^6-20v^7$, both clamped to $0,1$ outside $[0,1]$. They increase monotonically. Convolve the clipped line $\max(-a,\min(a,x/R))$ with the even unit-mass kernel $(15/16\eta)(1-(x/\eta)^2)^2$ on $|x|\le\eta$, zero elsewhere, to obtain $\Theta$. For $0\le t\le\pi/2$ put
$$
 c(t)=S-.34-(S-.68)2t/\pi,\qquad
 \alpha_t(l)=\Theta(l-c(t))+\delta(2P_7(l/S)-1),
 \quad Y_t(l)=\int_0^l\sin\alpha_t,\quad
 r_t(l)=A+\int_0^l\cos\alpha_t .
$$
The material period in $\phi$ is $2\pi$. Write $d_t=Y_t(S)$, $B_t=r_t(S)$. The lower and upper channels, each labeled outwards from its own cap, are $(r_t(l),Y_t(l))$ and $(r_t(l),J+2d_t-Y_t(l))$. Join their far ends by one turning curve with angle $\psi=\omega+(\pi-2\omega)P(v)$ and
$$
 (dr,dz)=(\cos\psi,\sin\psi)[(.002+1.70k(v))\,dv+r_d\,d\psi],
\quad k(v)=\frac{35}{32\zeta}\big(1-((v-1/2)/\zeta)^2\big)_+^3,\quad \zeta=.002.
$$
Here the positive part is before the cube and $0\le v\le1$. Then $J=2r_d\cos\omega+\int (.002+1.70k)\sin\psi$, the actual rise of the turn. The two caps are rotational graphs before the spatial map in §2. The lower rim has height zero, the upper rim height $H_t=J+2d_t$. On $r_f=1.01\le r\le A$ define $v=(r-r_f)/.36$ and
$$
 W(v)=P(v/.03)P((1-v)/.03),\qquad
 Q(v)=\frac{\int_0^v W}{\int_0^1 W},\qquad
 p(r)=\sin\omega\,Q(v),\qquad
 Z_c'(r)=-p(r)/\sqrt{1-p(r)^2},\quad Z_c(A)=0 .
$$
Set $p=0$ below $r_f$ and continue $Z_c$ constantly there. Since $\int_0^1 W=.97$ and $W\le1$, $|p'|<.903$. This prescribes the absolute sine of the physical tangent angle, so this is the exact cap meridional curvature bound. The cap height $h=Z_c(r_f)$ is less than $.36\tan\omega<.121$. The inner disk on each head has radius $r_f$; its full radial extension up to $A$ is called its taper. The cap graphs are $Z_c(r)$ and $H_t-Z_c(r)$. Add the marks $-10^{-9}(1-r^2/.015^2)_+^3$ on the bottom and $+10^{-9}(1-r^2/.019^2)_+^3$ on the top. Revolve and apply $L=\operatorname{diag}(1.003,.997,1)$. Denote the resulting complete comparison by $X_t=(X,Y,Z)$ in world coordinates. These are the five material charts, with true polar Cartesian charts at their centers. Both caps and the physical turn use fixed material clocks. At each seam the position, the full tangent frame and the two spatial derivatives agree after using true meridional arclength. The angle derivatives at the ends vanish as required. The marks are $C^2$ and have a jump in third normal derivative.

For use on all the pieces, the following are bounds for $X_t$. The complete front stays within the channel interval, since $.34>Ra+\eta=.336001$. Oddness of the smoothed transition gives
$$
 |d_t-(S-2c(t))\sin a|\le S\delta,\qquad
 .682<d_{\pi/2}<.684,\quad -.684<d_0<-.682,\quad 3.711<J<3.716 .
 \tag{1}
$$
The full excess in $\int\cos\Theta$ over $\int\cos a$ is bounded by $(2/3)Ra^3+2a\eta\sin a$ by integrating the unsmoothed linear turn and bounding its convolution error by total variation. All partial integrals of this nonnegative excess are bounded by the same number. In particular $B_t<4.100$, including the weak background. The upward part of the initial lower channel has vertical gain less than
$$
 (.34-Ra)\sin a+R(1-\cos a)+2a\eta+\delta S<.055.                \tag{2}
$$
By symmetry the turn's dwell adds at most $.0083$ to its maximal intermediate radius and lies within $.85$ of its own centered axial height, apart from the $.002$ seed. The whole initial turn before $L$ fits the ball with axial center $z_m=d_0+r_d\cos\omega+.85$ and radius
$$
        \sqrt{(4.100-r_d\sin\omega)^2+.85^2}+r_d+.0083+.002<4.934 .
 \tag{3}
$$
The whole initial pair of channels and marked caps fit the very same ball by $r\le4.100$, $|z-z_m|<2.10$. At arbitrary phase the whole horizontal radius before $L$ is less than $4.100+r_d(1-\sin\omega)+.0083+.002<4.85$.

The pre-affine signed normal product has radius $r_b=1.04$ for *every* phase. Here are the global pair checks. The absolute meridional curvature on a channel is at most $1/1.05+2\delta\max P_7'/S<.95239$, that on the turn at most $1/1.06$, and on the marked cap it is below $.903$ (the mark Hessian is less than $30\,10^{-9}/.015^2$). The absolute angular curvature on a taper is at most $\sin\omega/1.01$, on the channels at most $\sin\omega/A$, and on the turn at most $1/B_t$. Thus no principal direction is focal up to $r_b$. At signed distance $v$ the two channels have equal shifted radii at matching outward labels and strictly increasing radius from their respective caps. At a common radius their axial gap is $J+2\int_l^S\sin\alpha_t-2v\cos\alpha_t(l)$. Every tail integral is at least $d_0$ by monotonicity in phase and convexity of $Y_0$ with $Y_0(S)<0$. Thus the shifted channels remain vertically disjoint. At the same signed parameter opposite cap heights, even at different radii, differ by at least $J+2d_0-2(.121+10^{-9})-2r_b>.02$. Their radii are monotone and terminate at the common shifted inner mouth; no higher-radius turn meets either disk. The shifted outer turn remains outside the common far mouths, has one radial maximum and strictly increasing height. The two pole continuations are regular. These give simple meridian offsets at each signed parameter. Adjacent offsets are strictly nested by their nonzero transverse normal speed and local compact tubular coordinates; transitivity over the compact interval gives disjointness for *different* signed parameters. Revolution and the two ordinary polar charts give the whole product. The two-signed tangent-chord inequality transforms under $L$ as in R1151 §3, giving, uniformly for $X_t$,
$$
          \operatorname{reach}(X_t(M))\ \ge r_b\, .997^2/1.003>1.0306 .
 \tag{4}
$$

## 2. The pre-bent strips and actual cap movement

Set $y_1=.045$, $y_2=.085$, $\epsilon_y=10^{-5}$. Choose the even cutoff $b$ equal to one on $|v|\le1/2$, to $1-P(2|v|-1)$ on $1/2<|v|<1$ and zero outside. For the derivatives in the sideways Cauchy argument only its constant core is used. Take $g(0)=g'(0)=0$ and
$$
  g''(Y)=-.54\sum_{j=1}^2 b((Y-y_j)/\epsilon_y).
$$
There is no compensating large positive second derivative. On $|Y|\le5$ we have $|g'|\le.0000216$ and $|g|\le.000108$. Let
$$
 S_z(Z)=-1+2P((Z-.13)/1.92),\quad f(Y)=P((Y-.025)/.1),\quad
 \mu=.000020,\quad \theta(Y,Z,t)=\mu (2t/\pi)f(Y)S_z(Z).
$$
Use $P_7$ in place of $P$ in the three definitions of $b,f,S_z$ in this section, so these cutoffs have matching third derivatives; the $P$ in the reference taper and turn of §1 keeps its stated meaning. The resulting bounds are $|f'|<21.88$, $|S_z'|<2.28$, $|S_z''|<4.11$ (differentiate the displayed septic). In the $(Y,Z)$ plane use the properly oriented planar rotation $R_\theta$ and define
$$
 C_t(Y,Z)=\int_0^Y R_{\theta(w,Z,t)}
                    \binom{1}{S_z(Z)g'(w)}\,dw,\qquad
 G_t(X,Y,Z)=(X,(C_t)_1,Z+(C_t)_2),\qquad F_t=G_t\circ X_t.       \tag{5}
$$
The *one material metric* used henceforth is $g_*=(F_0)^*e$; in particular
$G_0=(X,Y,Z+S_z(Z)g(Y))$. The two narrow initial curvature strips are present at phase zero. A change of numerical resolution would not change $g$, $\mu$, any cutoff or $g_*$. The symbol $g(Y)$ in (5) means the specified one-variable graph function, not the target metric $g_*$.

On a constant-$Z$ disk the two horizontal parameters $X,Y$ induce
$$
             dX^2+(1+S_z(Z)^2g'(Y)^2)\,dY^2.                    \tag{6}
$$
By (1) and $h<.121$, $S_z=-1$ at the whole lower cap and $S_z=+1$ at the whole upper cap in *all* phases. The two marked cores use $Y<.025$, on which $g=f=0$ and (5) is exactly the identity. Consequently both complete inner disks, including both curved marks and their entire rim two-jets *from the cap*, keep $g_*$ exactly. The material seam is at $r_f=1.01$; formulas (5) and §1 give identical positional two-jets from either side. One can use any slightly smaller cut to obtain a genuine two-sided exactly paid disk collar. All $t$ and all longitudes occur in these assertions. For $t>0$ the cap circle is spatial: an open arc with $Y<0$ retains its original plane and the same arc has three noncollinear points. The complementary arcs have the nonconstant height integral from (5). Already at phase zero there is a small cylindrical pre-bend; on either core $g''=-.54$ it has nonzero curvature. The curvature of the true cap directrix at fixed $Z$, including signs, is
$$
  k_c=\frac{\partial_Y\arctan(S_zg')+\theta_Y}{\sqrt{1+g'^2}} .
 \tag{7}
$$
Its change is nonzero inside both pre-bent strips at any $t>0$. Thus no rigid motion takes the entire *marked* cap from one of these phases to another.

The lower open rectangle $|X|<1.000,\ |Y+.125|<.005$ is strictly inside the lower planar material part: $r\le\sqrt{(1/1.003)^2+(.130/.997)^2}<1.01$, and its $Y$ interval is disjoint from the mark and all the bend strips. The whole rectangle is fixed pointwise. Its diameter is at least $2$. There is genuine material between this fixed set and both of the pre-bent areas. In particular (5) has not silently fixed an entire strictly positive $K$ collar to serve as the grip.

The initial diameter for the *new* complete surface is at most $2(1.003)(4.934)+.000216<9.90$, by (3) and $|G_0-I|\le.000108$ on the original sphere. The initial upper support of $X_0$ is below $J+d_0+.055$ by (1),(2) and the cap-height bound; the new initial support adds at most $.000108$. At the final upper rim on $Y=0$ the new point has height exactly $H_{\pi/2}$. Its gain over the whole initial surface is greater than $3(.682)-.055-.000108>1.990>.2D_0$. The only non-$C^3$ image curves are the two marked ellipses with different semiaxes: every other positional formula, seam and the $G_t$ map are at least $C^3$ there. The nonzero jump in the third normal derivative is unchanged on both marks. Their center separation changes by $2(d_{\pi/2}-d_0)>0$. No proper or improper rigid isometry identifies the initial and final surfaces. The attained endpoint quotient distance is positive by compactness of bounded rigid alignments. Strong $C^2$ dependence holds directly for (5) on the complete closed sphere.

## 3. No loss of the normalized tube in a narrow strip of substantial curvature

It would give the wrong estimate to charge the full $.54$ second derivative equally in all tangent directions. We first bound the shape operator in its real meridional and angular directions, and then check the short and long signed chords separately.

On the convex world box $|Y|\le5$ differentiation of (5) gives
$$
 \|DG_t-I\|<.00054,\qquad
 D^2G_t=e_t\,S_zg''(Y)\,dY^2+\mathcal R,\quad
 |e_t|=1,\qquad \|\mathcal R\|<.00165.                           \tag{8}
$$
Here $e_t$ is the rotated second planar coordinate vector in the last two coordinates. The two columns of $D(G-I)$ have bounds $\mu(1+|g'|)+|g'|$ and $5(2.28)(\mu(1+|g'|)+|g'|)$, respectively. For the regular second derivatives the $YY$ contribution costs $21.88\mu(1+|g'|)$, $YZ$ costs $2.28(\mu(1+|g'|)+|g'|)$ and $ZZ$ costs
$$
 5[(4.11\mu+(2.28\mu)^2)(1+|g'|)+
          2(2.28\mu)(2.28)|g'|+4.11|g'|].
$$
Their sum with the mixed contribution counted twice is below $.00165$. The inequalities hold also between two points of the surface within the convex box.

Use the orthonormal meridian and angular basis *before* $L$. In the second fundamental form of $G_t LX$ in this basis the old diagonal second form is multiplied by the positive factor $1/|(DG_t L)^{-T}n_{\rm old}|\le1.003(1.00054)$. The remaining contribution is the projection of the Hessian in (8) on the true new normal, evaluated on the two $L$-transformed tangents. The nonsingular remainder has operator norm at most $.00165(1.003)^2$. On a nonflat sheet at a bump of $g''$ the components of $dY$ on those tangents are bounded by $|Y|/r$ and $.997$, respectively: in fact they are $Y r_l/r$ and $.997\cos\phi$. Here $|Y|<.0851$. On the taper $r\ge1.01$, and the two old principal absolute bounds are $.903$ and $\sin\omega/1.01$. On the channels $r\ge1.37$, and the bounds are $.95239$ and $\sin\omega/1.37$. On the turn $r\ge B_t\ge A+S\cos\omega>4.07$, and the bounds are $1/1.06$ and $1/B_t$. For example on the channels an entrywise absolute bound *before* the remainder is the symmetric matrix with diagonal at most $.959,.770$ and off diagonal at most $.034$. Its largest eigenvalue is below $.966$. On the taper the corresponding bounds are $.912,.852,.046$, giving largest eigenvalue below $.939$; on the turn they are $.948,.784,.012$, giving less than $.950$. With $g''=0$ only the diagonal multiplier and the stated regular remainder occur. On the flat inner disks the large term itself is a rank-one operator of norm at most $.54(1.003)^2$; the marks are disjoint from it. Divide the resulting bound by the smallest eigenvalue of the actual first form in the same basis, at least $(.997(1-.00054))^2$. In particular the **actual** absolute principal curvatures on the whole sphere are less than $.980$ in all phases.

For the signed chord bound first take a pair at distance $d\ge.50$ on $X_t(M)$, the already embedded affine image (4). Its tangent unit normal moves by at most $2(.00054)/(1-.00054)$ under the near-identity derivative. The change in the chord vector is at most $.00054d$. Therefore its ratio $2|n'(p)\cdot(q'-p')|/|q'-p'|^2$ in the new image is bounded by
$$
 \frac{1/1.0306+2[.00054+2(.00054)/(1-.00054)]/.50}{(1-.00054)^2}<1 .
 \tag{9}
$$
For a pair with $d<.50$, project the straight chord between its old endpoints back to $X_t(M)$. It stays within distance $.25$ of that surface. From (4), the differential of the nearest foot has norm at most $(1-.25/1.0306)^{-1}$ there (the signed normal coordinates on the compact embedded sphere give this immediately). Thus the intrinsic distance in the *new* sphere is less than $(1.00054)(.50)/(1-.25/1.0306)<.67$. The near-identity map in (8) is injective on the convex box, so the new sphere is embedded. A minimizing unit-speed geodesic of length $s<.67$ in it has world curvature at most $k=.980$. Projecting its tangents on the middle tangent gives chord length at least $2\sin(ks/2)/k$. Their projections on either normal at the start have absolute value at most $\sin(ku)$ at arclength $u$, since $ku<\pi/2$. Thus the normal displacement is at most $(1-\cos(ks))/k$. The signed-chord ratio is at most $k$. These two estimates and (9) prove reach at least $1$ for the *entire* $F_t(M)$, exceeding $.1D_0$. No pair near opposite heads or between the narrow strips is omitted.

For comparison, on all of $X_t$ its relative metric error against $X_0$ is less than $.035$. The proof is direct in the $(l,\phi)$ frame of R1151 (5). Uniformly $|r_t-r_0|\le(2/3)Ra^3+2a\eta\sin a+2\delta S\sin\omega<.0230$, $|r_{t,l}-r_{0,l}|\le1-\cos\omega<.051$, and $r_0\ge A$ where the radius can vary. In the reference diagonal frame with angular vector divided by $r_0$, the three absolute difference bounds are $.006009\sin^2\omega$, $.006(.0230/A+.051)$, and $1.003^2(2(.0230/A)+(.0230/A)^2)$. The largest row sum divided by $.997^2$ is less than $.035$. With both $DG_t$ and $DG_0$ from (8) the upper and lower relative bounds against $g_*$ give full error below $.038$. At $l=S/2,\phi=0$ the true spatial map is the identity in an open $Y$ interval at both times. The final excess $r_{\pi/2}-r_0$ exceeds $2R(a^3/3)(1-a^2/6)-2a\eta\sin a-2\delta S\sin\omega>.0224$. It follows by integrating $\sin a-a\cos a=\int_0^a x\sin x\,dx$ over the one complete shifted front. The original radius there is at most $A+S/2=2.795$. Thus evaluating the **actual angular vector** gives relative error greater than $.016$. These are bounds for the actual one comparison, not for the exact sectors of §§4–5.

## 4. The two complete cap traces and the true sign structure of their fixed metric

The strips change the fixed metric, not just the later boundary data. Work in the actual world $X,Y$ horizontal coordinates before the final graph addition in (5). Write $r=\sqrt{(X/1.003)^2+(Y/.997)^2}$. On the initial lower cap and subsequent outgoing channel as far as $l=2.00$, $S_z=-1$. Before the mark this sheet is the graph
$$
           z=Z_0(r)-g(Y),                                       \tag{10}
$$
where $Z_0=Z_c$ on the taper, and $Z_0=Y_0(l)$ with $r=r_0(l)$ on the channel. The upper chart is the vertically reflected graph with its prescribed additive constant and has the same intrinsic curvature. Around either core $|Y-y_j|<\epsilon_y/2$ we have $-g''=.54$. The two signs of $X$ give four distinct windows at either end.

In the taper for $r_f<r\le A$, $Z_0'<0$, $Z_0''\le0$. In particular the $XX$ entry $Z_0''r_X^2+Z_0'r_{XX}$ of the graph Hessian is strictly negative, including at $r=A$, since $Y$ stays strictly positive in these windows. The absolute value of its untwisted $YY$ entry is below $.35$:
$$
 |Z_0''|\le .903/\cos^3\omega<1.06,\quad
 r_Y^2\le (.0851/(.997 r_f))^2/.997^2,\qquad
 |Z_0' r_{YY}|\le \tan\omega/(.997^2r_f).
$$
Adding the actual $+.54$ makes the $YY$ entry positive, above $.19$. Thus the true $K$ is strictly negative on the entire taper in all four windows. At its inner edge $K=0$; the complete cylindrical cap there has rank one, not rank zero. At the original input the complementary open angles with $Y<0$ have the entire original positive-curvature taper. Indeed on this entire half they contribute at least
$$
   \frac{.997^3}{\det L}\,\pi(1-\cos\omega)>.157
$$
in positive normal area, using the lower bound on the sphere Jacobian of the affine normal action. These open parts do not meet the fixed rectangle in any strictly positive-curvature region. The four negative strips separate the angular positive components within the taper. An enclosing cut from the grip rectangle cannot simply be treated as the old complete fixed, strictly sloped circle of R1161.

This negative transmission region extends far outward. For $.0\le l\le2.00$ the initial front is not yet reached, since $S-.34-Ra-\eta>2.17$. Then $Z_0'=\tan\alpha_0<-.33$ and $0\le Z_0''=\alpha'_0/\cos^3\alpha_0<2\,10^{-7}$. Throughout the windows $r<3.38$ and
$$
 |Z_0'|r_{XX}\ \ge
 \frac{.33(.0449/.997)^2}{1.003^2(3.38)^3}>1.6\,10^{-5}.
$$
Thus the actual $XX$ Hessian is still strictly negative, and the $YY$ Hessian above $.19$. The determinant is negative even without using the mixed entry. The same inequalities hold slightly beyond $l=2.00$. In addition, for a small positive interval just beyond $l=0$ the *whole* initial latitude has negative curvature. Off the support of $g''$ the graph Hessian determinant equals the original one; within those supports the actual addition to it is $(-g'') (Z_0''r_X^2+Z_0'r_{XX})\le0$. On the outgoing small positive interval $Z_0'Z_0''<0$ and the original determinant is negative. The reflection gives the upper counterpart. These assertions concern the initial metric used in the equations, including its narrow strips and its true material gluing. They do not assert general unique continuation or nonuniqueness across a flat face.

## 5. Full three-Gram propagation from the moving disks through the complete passages

We give the actual local-to-long construction. Each initial disk moves by (5) on the complete disk including its mark. In neighborhoods of the four entrance points all cap quantities are analytic from the taper side. The constant part of $b$ is used, $f$ is a single polynomial there, and the flattened angle has a polynomial one-sided branch at $r_f$. Fix the horizontal material coordinate $Y=y_j$ and either sign of $X$, with $r=r_f$. The angular parameter on this rim is $\phi$. In a small neighborhood of this point the cap cylinder has second form in $(X,Y)$ proportional to $dY^2$. Its actual normal curvature in the $Y$ unit tangent is (7). On both windows this curvature has absolute value greater than $.53$ for all phases, including the initial phase: $|g''|=.54$, $|g'|\le.0000216$, $|\theta_Y|\le.000438$. Also $|Y_\phi|=.997r_f|\cos\phi|>.99$. It follows that the covariant coefficient $II_{\phi\phi}$ is bounded away from zero there uniformly in phase.

Use coordinates $r,\phi$ near this incoming curve. With $A_1=II_{\phi\phi}$, $B_1=II_{r\phi}$, solve Gauss algebraically for
$$
                 II_{rr}=(K\det g_*+B_1^2)/A_1 .
$$
The two Codazzi equations have $\partial_r(A_1,B_1)$ on the left, angular derivatives of $(B_1,II_{rr})$ and the known Christoffel terms on the right. Their coefficients are analytic with the true taper formulas on the *exterior* side, and their noncharacteristic denominator has the bound just given. One-sided analytic continuation of those formulas to a coordinate neighborhood and the Cauchy–Kowalevsky theorem give a genuine exterior solution on a common neighborhood of each selected entrance, from exactly the two prescribed cap functions. The analytic constants may be large because the physical strips are thin, but are finite for these fixed strips. The analytic jets, their analytic norms on slightly smaller complex neighborhoods, and the denominator are uniform over the compact phase interval and also for $0\le\mu\le.000020$. The usual majorant construction, or a finite cover in these analytic parameters, supplies a common positive size and continuous dependence. No analytic continuation through the cutoff edges at $|Y-y_j|=\epsilon_y/2$ is being used.

Here is the verification needed to continue each window for a fixed meridional distance. Set $h_1=r-r_f$. The lower (10) has
$$
 Z_0'=-c_1 h_1^4+O(h_1^5),\qquad
 Z_0''=-4c_1 h_1^3+O(h_1^4),\qquad c_1>0.                      \tag{11}
$$
This follows from the cubic start of $P$ in $W$ and the extra integration in $Q$. Its graph determinant is $-C(\phi) h_1^3+O(h_1^4)$ with $C(\phi)>0$. Indeed the leading rank-one part of the old Hessian is $-4c_1 h_1^3 dr^2$, and the transverse summand is $+.54\,dY^2$, with $r_X\ne0$. Conversion to $K\det g_*$ multiplies by a positive smooth factor. The upper sphere has the identical determinant statement. The reference metric differs by $O(h_1^4)$ from the extended cylinder metric $dX^2+(1+g'^2)dY^2$. Angular differentiation preserves this vanishing order in the coordinates $r,\phi$.

For the new exterior solution, continue the actual cap cylinder formula artificially to $h_1>0$ for this comparison only. Its second form is exactly a scalar multiple of $dY^2$ throughout this coordinate patch. The new $A_1,B_1$ and the cylinder values agree through order three in $h_1$. To see this directly use the first-order recursion in the two Codazzi equations. The Christoffel coefficients differ by $O(h_1^3)$ and $K\det g_*=O(h_1^3)$. At order zero, one and two the equations for the next Taylor coefficients of $A_1,B_1$ therefore coincide with the cylinder equations, since the angular data and their spatial derivatives from all preceding orders agree. The eliminated $II_{rr}$ differs by $O(h_1^3)$. On conversion back to $X,Y$ this proves $II_{XY}=O(h_1^3)$, while $II_{YY}$ remains bounded away from zero. Consequently
$$
       II_{XX}=\frac{K\det(g_*|_{X,Y})+II_{XY}^2}{II_{YY}}
$$
has a **strict sign** on a sufficiently small positive exterior interval, the same sign as the original $XX$ component with the same cap orientation. This uses the strict third-order determinant term in (11), rather than treating the original rank-one seam as a uniformly strictly hyperbolic initial line. All choices above can be made on compactly contained windows and positive intervals common to all phases.

Take a fixed short $h_1>0$ in this true patch. From there extend the material line $Y=y_j$ all the way across $r=A$ and beyond $r=r_0(2.00)$, with the same sign of $X$. The $XX$ diagonal of the original shape is nowhere zero along this remaining compact curve by §4. Prescribe the two covariant functions $(a,b)=(II_{XX},II_{XY})$ on this whole material line as follows. Use the exact new disk-continuation data on an initial open interval. In a later subinterval still *inside that patch* interpolate smoothly in $X$ between those two known functions and the true original functions, using a cutoff constant at each end. In the rest use the original functions. For $a$ the two choices have the same strict sign everywhere on the interpolation; all parameters and this compact interval are fixed, so it stays away from zero. The cap orientation is kept consistent throughout, and at $\mu=0$ these data reduce to the actual reference ones. The interpolation is only of **one-dimensional incoming Cauchy data**. No interpolation between two solutions in a surface region is performed.

On a sufficiently small neighborhood of this entire line the fixed $K$ is strictly negative. In the evolution direction $Y$, Gauss gives $II_{YY}=(K\det g_*+b^2)/a$. The principal part of the two Codazzi equations for $(a,b)$ is
$$
  \partial_Y\binom{a}{b}=
  \begin{pmatrix}0&1\\-(K\det g_*+b^2)/a^2&2b/a\end{pmatrix}
  \partial_X\binom{a}{b}+\text{connection and fixed-curvature terms}.       \tag{12}
$$
Its real eigenvalues are $(b\pm\sqrt{-K\det g_*})/a$. They are separated uniformly near the compact incoming states. A smooth positive symmetrizer follows from the two eigenprojections. On an $X$ interval a little larger than the one to be retained, the periodic-localization or finite-domain-of-dependence proof for the one-dimensional symmetric hyperbolic Cauchy problem yields a solution on a uniform *positive $Y$ width around the entire long line*. One can extend the smooth line data and strictly negative coefficients a little beyond both ends before solving and use the middle interval. No physical boundary is discarded at the cap-to-channel seam.

For clarity about regularity, the only interior radial seams of the reference are the ends of the cap-weight clock pieces and $r=A$. At the latter, $Z_0''$ has a third-order zero on both sides, using $P_7$ on the channel; at the cap-weight joins the piecewise polynomial weight is $C^{2,1}$. On this passage $\Theta$ is constant. The resulting $K$ and metric coefficients have at least two Lipschitz-differentiable orders in the sense $K\in W^{3,\infty}_{\rm loc}$ in the spatial coordinate, with the analogous bounded derivatives needed for the Christoffel coefficients. One may verify this separately from the explicit radial formulas on the two sides of each join; the second curvature derivatives have the same trace. Thus the source containing $\partial_X(K\det g_*)$ has the two bounded spatial derivatives required by the usual $H^2$ energy. Smooth approximation with these common bounds, one-dimensional $H^2\hookrightarrow C^1$, the symmetrizer estimate and uniqueness give (12) also at these actual joins. Solutions and the reconstructed positions have the required continuous $C^2$ dependence on phase on a compactly smaller width. Constants can depend on both chosen strips and on the positive initial $h_1$. No estimate uniform in a vanishing strip width is claimed.

Over the initial open $X$ interval where the two incoming functions were unchanged, hyperbolic uniqueness for (12) makes the new two-dimensional solution agree with the preceding exact patch on an open overlap. Keep the domain from the disk to that overlap in the first patch and continue across the entire taper and channel interval using (12). The fundamental frame equations of $g_*,II$ are compatible on every patch. Integrating them, and then integrating the true position, with the world frame and position of the cap on the overlaps produces one immersion on each resulting simply connected tongue. Position, frame, and all second derivatives agree where the patches meet, not just scalar metric values. Those four tongues attach at disjoint angular windows to the *same* whole marked lower disk. The same construction attaches four to the prescribed moving upper disk, with its actual translation $H_t-H_0$. Both disks have complete $2\pi$ position and orientation periods by (5). The tongues have individual actual, freely changing outgoing frame and position data as obtained by these integrations. A full extra circumference, or a joint periodic outer turn made from their ends, has not been inferred from them.

If a common signed sheet tube is desired on just the exact cap-and-tongue pieces, freeze their widths a little smaller. At $\mu=0$ they are the true corresponding parts of $F_0$, with the independent prescribed axial translation added on the upper part. On either head separately their signed normal products have radius at least one by §3. For the chosen material ranges the lower heights are at most $.121+.000108$ and the upper heights are at least $H_t-.121-.000108$, since $Y_0(l)\le0$ for $l\le2.00$. Thus between the two different pieces there is a gap greater than $2$ even when $\mu=0$ and the upper head is translated. The exact disk and tongue constructions depend continuously in $C^2$ on $\mu$. For all sufficiently small positive $\mu\le .000020$ the signed sheet product on the retained two pieces is injective at least to radius $.996>.1D_0$. In detail take compact enlargements through the true overlap and the tongue tips; near the unused portions of the flat-disk boundary its smooth cylindrical formula extends by itself in chart coordinates. Uniform $C^1$ convergence of the normal product to the regular reference product controls its derivative on sufficiently small coordinate neighborhoods. On the union, where a tongue meets the disk the map extends on an open two-dimensional patch about the joining arc; one can trim the angular edges inside the open patch before taking the indicated compact edges. This and the compact reference separation of pairs in different neighborhoods prove injectivity there. The inter-head gap handles the different translations. This last smallness choice keeps the *same* $g_*$, and supplies no numerical lower bound on the permissible positive $\mu$. In contrast, the full comparison (5), the full-cap solution (6), and the exact disk-to-channel windows without this additional signed tube restriction all apply to the stated $\mu=.000020$.

The new complete comparison fixes exactly the long open planar grip specified above and meets the revised whole-surface thickness and displacement ratios. Its measured mathematical deficiency is a finite two-sided bound on the full physical error, including a strictly positive lower floor. The exact disk-and-passage construction resolves part of the incompatible cap attachment encountered with the earlier rigid circle, on the new fixed input. Achieving the requested whole-surface tolerance and its fixed-input refinement still requires matching the angular complements and the complete turn while preserving both actual cap poses or allowing further physically accounted cap motion. The determinant signs and positive normal-area supply by themselves grant none of those remaining matches.
