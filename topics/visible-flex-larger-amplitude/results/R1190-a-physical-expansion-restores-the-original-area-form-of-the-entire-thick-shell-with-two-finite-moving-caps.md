# R1190. A physical expansion restores the original total and pointwise area of the complete thick shell with both finite moving caps

The area shortfall of R1188 is removed by changing the actual horizontal sections, with the original R1176 metric kept fixed. Throughout the path the same two caps have parameter $\lambda=1+.01t^2$, the same upper displacement $-1.92t^2e_z$, their original metric on their complete material disks, and the original lower open grip. A scalar parameter moves the physical surface between a narrow body of deficient area and a wider body with area strictly in excess of the original. We show strict positive area derivative, solve the scalar equation at every phase, and give the actual relative area-preserving marking. The resulting *one* closed field has the original two-dimensional area element pointwise, signed reach $\ge.94$, and terminal whole-image displacement $\ge1.92>.2D_0$. It does not yet solve the trace-free metric equations.

## 1. Physical bodies and the unchanged initial metric

Use the original $G,J,M,p$ of R1176 in material coordinates $(X,Y,z)$, with halfwidths $A=1.04$, $B=.08$, $C=2.90$. Write $\tau=t^2$, $d=1.92\tau$, $\lambda=1+.01\tau$. Use the positive coordinate primitives
$$
 x_\lambda'=\sqrt{1+(1-\lambda^2)G'^2},\qquad
 y_\lambda'=\sqrt{1+(1-\lambda^{-2})J'^2},
$$
anchored at zero. Define the spatial horizontal potentials by $U(x_\lambda(X))=\lambda G(X)$, $V(y_\lambda(Y))=\lambda^{-1}J(Y)$. Only the finite domain of positive primitive radicands below is used. The new sphere in physical coordinates $(x,y,Z-d/2)$ is
$$
                         U(x)+V(y)+H(Z)=.98.                                \tag{1}
$$
Here $Z$ is height relative to $o=-de_z/2$. Let $c=2.90-.96\tau$, $k=1-.96\tau/2.80$, $\rho=1-.02\tau$, $c'=c+.505(1-\rho)$. Use two even functions
$$
 H_n(Z)=\rho M((|Z|-c')_+/\rho)+(1-.60\tau)p(Z/k),\qquad
 H_w(Z)=S(|Z|)-(c+.505).
$$
With $w=.65$, define even $S$ by $S(Z)=|Z|$ outside $[-w,w]$, and $S''(Z)=Q((w-|Z|)/.08)/.61$ inside. The integral of this second derivative on $[0,w]$ is one, so $S'$ vanishes at zero, $0\le S'\le1$ on the upper half, and $S$ and its requisite jets match the absolute value on the outer collar. In particular $|Z|\le S(Z)\le w$ for $|Z|\le w$, and $0\le S''<1.64$. Let $H=(1-v)H_n+vH_w$, $0\le v\le1$. At $\tau=v=0$ equation (1) is exactly the actual finite three-lobe initial sphere. There is no phase-dependent target metric.

We have $D(Z)=H_n-H_w\ge0$. Where $|Z|\ge w$ this follows from $M(u)\ge u-.505$ and the nonnegative waist. Where $|Z|<w$, $H_w\le w-(c+.505)<0$. The equality at the tail is exact for $|Z|\ge c'+1.01\rho=3.91-.96\tau-.0101\tau$. The two physical levels on those graph ends are therefore precisely $Z=\pm(4.385-d/2-U-V)$. In particular the complete R1184 caps with original $G+J\le.475$ occur in these graph regions: their minimum $|Z|$ is at least $3.91-.96\tau-.00475\tau$. The difference pays the change of the rim under the finite cap deformation. On the core $|Z|\le2.80k$, and on the plateau up to $c'$, the narrow profile is nonnegative and at most $.12015$. Where $p$ is active,
$$
 |H_n'| \le (1-.60\tau).1335/k\le .134,\qquad
 |H_n''| \le (1-.60\tau).15/k^2<.161 .
$$
For the last bound, $(1-.60\tau)/(1-(.96/2.8)\tau)^2<1.07$ by differentiating on $[0,1]$. On the outer shoulders $0\le H_n'\le1$ on the upper side and $0\le H_n''\le1/.98$. The supports of the narrow shoulder and of $p$ are disjoint.

## 2. Strict growability of the physical area

On every nondegenerate section put $b=.98-H$, $L_h$ its actual perimeter, $l=\sqrt{2b}$, $q=\sqrt{U'^2+V'^2}$ and $\kappa_h$ its horizontal curvature. Except at the plane tops the level curve is a convex Jordan curve, with total curvature $2\pi$ including its true flat arcs. All such sections in the central region $|Z|\le c'$ satisfy $l>1.31$, and throughout the entire varying body $l<2.97$. Write $a=x_\lambda'$, $e=y_\lambda'$. One has
$$
 U'=\lambda G'/a,\quad V'=\lambda^{-1}J'/e,\qquad
 U''=\lambda G''/a^4,\quad V''=\lambda^{-1}J''/e^4 .
$$
There $G'^2,J'^2\le1.01l^2$; the unwarped sum of squares is at least $l^2/1.01-.0002$. From these inequalities, on $l\ge1.31$,
$$
           .90l<q<1.13l,\qquad L_h<4.68+6.87l .                             \tag{2}
$$
For the gradient use $a^2\ge1-.0201(1.01)(2.97)^2>.820$, $e^2\le1+.02(1.01)(2.97)^2<1.179$, and the displayed square-sum bounds. For the perimeter, $L(s)\ge (s-.01)_+^2/2$ implies that the preimage horizontal domain lies in the box of halfwidths $(A+.01,B+.01)$ plus the disk of radius $\sqrt{1.01}\,l$. The primitive map is the identity on each flat coordinate interval and expands the excess coordinates by at most $\sqrt{1.179}<1.086$. Its convex image (the potentials $U,V$ are convex) is thus contained in the box of halfwidths $(A+.011,B+.011)$ plus the disk of radius $1.086\sqrt{1.01}\,l$. Planar perimeter monotonicity gives (2).

For fixed $\tau$ increasing $v$ makes the spatial surface move outwards with normal speed $D/\sqrt{q^2+H'^2}$. Its sum of principal curvatures in the outward-divergence convention is
$$
 \frac{U''(V'^2+H'^2)+V''(U'^2+H'^2)+H''q^2}{(q^2+H'^2)^{3/2}} .
$$
The slice area element is $\sqrt{q^2+H'^2}\,d\ell\,dZ/q$ with $d\ell$ actual horizontal arclength. The first variation of area is therefore the integral over $Z$ of $D$ times the integral of this curvature sum against $d\ell/q$. In regions $H''\ge0$ this integral is nonnegative. In the only possible negative region, $|Z|\le2.80k$, $|H''_-|<.161$. The horizontal numerator contains $\kappa_h q^3$, in addition to nonnegative terms. The section integral is strictly positive if
$$
 |H''_-| <
 \frac{2\pi q_{\min}^2}{q_{\max}L_h}
 \left(\frac{q_{\min}^2+H'^2}{q_{\max}^2+H'^2}\right)^{3/2}.
$$
Using (2), the right side is greater than
$$
 2\pi\,\frac{.90^2}{1.13}\frac{1.31}{4.68+6.87(1.31)}
               (.90/1.13)^3>.21 .
$$
This also gives strict positivity on central sections where $H''=0$. The central set has $D>0$ and positive height, so the whole physical area is strictly increasing in $v$, uniformly on the compact parameter rectangle. Smoothness of this area as a function of $\tau,v$ follows by taking regular level charts where the level changes; its true pole graphs outside the common tail are fixed when $v$ varies and have regular Cartesian charts. No monotonicity of area for arbitrary nested nonconvex surfaces has been assumed.

## 3. The narrow and wide areas lie on opposite sides of the original area

Here is a sharper upper bound $A_0<124.5$. The original convex reference with $p=0$ is included in the horizontal box of halfwidths $(1.05,.09)$ plus a solid of revolution with straight axial halfheight $2.91$, initial cross radius $1.40$, and squared radius $1.96-2M_\sharp((|z|-2.91)_+)$. Here $M_\sharp(v)=v^2/2$ up to $v=1$ and $M_\sharp(v)=v-.5$ thereafter. This follows from $L(s)\ge(s-.01)_+^2/2$ and $M(v)\ge M_\sharp((v-.01)_+)$, the latter by integrating the lower bound $\min((v-.01)_+,1)$ on $M'$. Both bodies are convex. In the enclosing body each level has four circular quadrants and four flat arcs of total length $P_b=4(1.05+.09)=4.56$. Write $J_1(r)=\int_0^r\sqrt{1+s^2}\,ds=(r\sqrt{1+r^2}+\operatorname{arsinh}r)/2$. Direct integration of its cylinder, two circular meridian pieces and two outer paraboloid graphs gives area
$$
 \begin{split}
 &(P_b+2\pi\,1.4)(5.82)+4\pi(1.4)
       +2P_b(1.4)\arcsin(1/1.4)\\
 &\qquad +\tfrac{4\pi}{3}[(1+.96)^{3/2}-1]+2P_bJ_1(\sqrt{.96})
       +8(1.05)(.09).
 \end{split}
$$
For example on $0<v<1$ the radial profile is $\sqrt{1.96-v^2}$ and the circular corner contribution per unit $v$ per half is $2\pi(1.4)$. The end graphs have radial derivative of magnitude $r$ in the horizontal excess coordinates. The last term is the two flat rectangles. Convex area monotonicity follows by integrating planar projection areas. Restoring the true nonnegative $p$ can add at most $.42$ by the perimeter and $|p'|/q$ estimate of R1188 Section 4. Using $\arcsin(1/1.4)<.797$, $J_1(\sqrt{.96})<1.122$ bounds the total including $.42$ by $124.5$.

For $v=0$ start by compressing just the original waist $|z|\le2.80$ linearly by $k=1-.96\tau/2.80$ in centered height and translating the two remaining pieces towards its ends. This is a regular surface even though the height label used to calculate its area is piecewise linear: $p$ vanishes with its derivatives on its ends and the exterior is a straight level there. Each original waist section has perimeter $>12.70$, as it contains the box $(A,B)$ plus the radius-$1.31$ disk. Its spatial area speed per unit horizontal arclength and per original $dz$ changes from $\sqrt{1+(p'/q)^2}$ to $\sqrt{k^2+(p'/q)^2}$. Thus the actual area decreases by at least
$$
              12.70\,\frac{1.657}{2\sqrt{1+.103^2}}(1.92\tau)>20.0\tau .
$$
Damp the waist to $(1-.60\tau)p(Z/k)$. During this damping its maximum absolute principal curvature is $<.764$: the level Hessian norm is at most one even for undamped $p$, because $.15/k^2<.35$, and $q>1.31$. Its perimeter is at most $13.91$ and the area per unit height is $<14.1$. The variation speed for a unit change in the damping coefficient is $p(Z/k)/|\nabla_{\!3} {\rm level}|\le p(Z/k)/1.31$. Also $\int p(z)dz<.226$: in each width-$4b$ lobe the first half plus its translate by $2b$ is the maximum $.15b(b-.01)$ as functions of the local coordinate, by the signed second derivatives and endpoint values. Integrate this over the three half-lobes. The total possible area gain from damping is consequently less than $.60\tau(1.53)(14.1)(.226)/1.31<2.25\tau$.

Replacing $M((|Z|-c)_+)$ by the displayed scaled narrow shoulder can add less than $.5\tau$. To see this extend $M$ by zero on the negative axis and differentiate $\rho M((u-.505)/\rho+.505)$ in $\rho$. The derivative is $M(w_0)-(w_0-.505)M'(w_0)$, with its maximum at $w_0=.505$ since its $w_0$ derivative equals $-(w_0-.505)M''(w_0)$. It is nonnegative, vanishes at either exterior, and is at most $.505^2/2<.128$. The level thus drops at most $.00256\tau$ and changes only where the old or new shoulder is below its affine end. On those levels the horizontal gradient has magnitude $>.96$. Their convex section support in each horizontal direction increases by at most $.003\tau$, by integration of the inverse magnitude of the horizontal gradient at the maximizing mark (or its limiting facet). After temporarily removing the identical waist perturbation, the full two solids are convex, and the larger is contained in the smaller plus the ball of radius $\delta=.003\tau$. The smaller lies in a ball of radius $5.3$. Each of its planar projections has perimeter at most $2\pi(5.3)$, and its projected parallel-body area increase is at most $2\pi(5.3)\delta+\pi\delta^2$. Surface area is four times the directional mean of projected area. This yields the asserted bound. The waist perturbation can be reinstated after taking the difference since it is unchanged and vanishes throughout the changed region.

Finally apply the horizontal change sending $G,J$ levels to $U,V$ levels, independently in the two coordinates, without changing the attained heights. This particular Lipschitz comparison is for estimating areas of sets, not for assigning cap labels. For the active excess coordinate $u$ first map it to $u'$ defined by $L(u')=\gamma L(u)$ with $\gamma=\lambda^{-1}$ or $\lambda$, and leave the flat halfwidth untouched; then apply $x_\lambda$ or $y_\lambda$. For $u>0$ the logarithmic derivative in $\gamma$ of $\partial u'/\partial u$ is $1-L(u')L''(u')/L'(u')^2$, of magnitude at most three. Indeed $L\le uL'$ and $uL''\le4L'$: $Q(s)/s^3$ is nonincreasing on the positive real axis, hence integrating gives the second inequality. Therefore the first map's Lipschitz constant is at most $\lambda^3$ also across the continuous join to the flat interval. On the narrow body $G'^2,J'^2<2.0$ after this coordinate scaling. The primitive step expands by at most $\sqrt{1+.04\tau}$. The combined Lipschitz factor is at most $1+.052\tau$, hence its area increase is at most $.107\tau$ times the preceding area, which is no more than $A_0$. We conclude
$$
                         A(\tau,0)<A_0-3.8\tau\quad(\tau>0).                  \tag{3}
$$

For $v=1$ put $T=.98+c+.505=4.385-.96\tau$ and $r=\sqrt{2(T-w)}\ge\sqrt{5.55}>2.355$. Outside $|Z|\le w$ the true boundary is the pair of graphs $Z=\pm(T-\lambda G-\lambda^{-1}J)$ with coordinates $(x_\lambda,y_\lambda)$. The metric of either graph pulled back to $(X,Y)$ is exactly that of the graph $G+J$ by the two primitive squares and $\lambda\lambda^{-1}=1$. This measures the whole wide wings, not just the originally specified caps. Where both coordinates are active use $\xi=\operatorname{sgn}(X)\sqrt{2G}$ and $\upsilon=\operatorname{sgn}(Y)\sqrt{2J}$. Their inverses have derivatives of magnitude at least one because $G'^2\le2G$, $J'^2\le2J$. The graph area density is therefore at least $\sqrt{1-.0002+\xi^2+\upsilon^2}\,d\xi d\upsilon$ on $\lambda\xi^2+\lambda^{-1}\upsilon^2\le r^2$. Transform to a round disk with determinant one. On each circle pair angles interchanged by swapping their squared sine and cosine. For $c_1>0$, $a b=1$, $x+y=1$, $x,y\ge0$, the product $[c_1+s^2(ax+by)][c_1+s^2(ay+bx)]$ is at least $(c_1+s^2)^2$, since $a+b\ge2$ and $(ax+by)(ay+bx)\ge1$. The mean of the two square roots is therefore at least $\sqrt{c_1+s^2}$. On the two wings together the four curved-quadrant contribution is at least
$$
              \tfrac{4\pi}{3}[(1-.0002+r^2)^{3/2}-(1-.0002)^{3/2}]>65.9 .
$$
On the one-coordinate strips the corresponding integrands are at least $\sqrt{1-.0001+s^2}$, with radii $r\sqrt{\lambda}$ for the width associated to $A$ and $r/\sqrt{\lambda}$ for that associated to $B$. The primitive of this positive increasing integrand is increasing and convex. Since $A\ge B$ and $(\sqrt\lambda+1/\sqrt\lambda)/2\ge1$, the weighted sum is at least its value at $r$ times $A+B$. Both wings thus contribute at least $8(A+B)\sqrt{1-.0001}\,J_1(2.355)>34.0$ from these strips, and $8AB>.665$ from their flat rectangles.

For $|Z|\le w$ the horizontal domain always contains the spatial box of halfwidths $(A,B)$ plus a disk of radius $2.29$. Before the primitive warp it contains that box plus a disk of radius $r_0=\sqrt{5.55/1.01}>2.343$, using $L(u)\le u_+^2/2$. For $0\le u\le r_0$, rationalizing the $X$ primitive yields excess length at least
$$
 u\left[1-\frac{.0201\,r_0^2}{3(1+\sqrt{1-.0201\,r_0^2})}\right]>.980\,u.
$$
Here $L'(u)\le u$. The other primitive expands and both fix their own flat halfwidth. The image contains the box plus a disk of radius $.980r_0>2.29$ by the coordinatewise inverse inequality. Its perimeter is at least $4(A+B)+2\pi(2.29)$. The central area is at least this perimeter times $2w$, since true area per unit height dominates section length. Together these lower bounds imply
$$
                    A(\tau,1)>65.9+34.0+.665+1.30[4.48+2\pi(2.29)]>125 .
$$
The unique root $v(\tau)$ of $A(\tau,v)=A_0$ now exists on the whole phase interval, equals zero at zero, and lies strictly between zero and one thereafter. Section 2 supplies a strictly positive derivative with respect to $v$. The implicit function theorem and uniqueness therefore continue this same root throughout time, including the one-sided endpoint at zero. One may locally extend the defining formulas slightly past $v=0$ for that theorem. No derivative loss in a function-space inversion is involved.

## 4. Whole signed tube for every intermediate physical body

All bounds below hold for *every* $v\in[0,1]$, so the area root cannot spend a radius margin. The regular level's absolute principal curvatures are bounded by the operator norm of its diagonal Hessian divided by its full gradient length. Its spatial horizontal gradient obeys (2) also for $.97\le l\le1.31$ by the same estimates on the actual squared slope. When $l\le1.8$ and $l\ge.97$ one has $q<1.052l$, $U''<1.16$, $V''\le1$. For $l\ge1.8$ throughout the body $U''<1.51$, $q>.90l\ge1.62$. In the central region $|Z|\le c'$ we have $l>1.31$, hence these horizontal Hessian ratios are $<1.16/(.90\cdot1.31)<.985$, or $<1.51/1.62$. For $|Z|\le w$ specifically,
$$
 l^2\ge (1-v)(1.96-2\cdot.12015)+5.55v,\qquad
 |H''|\le.161(1-v)+1.64v .
$$
The square root of the first lower bound dominates $(1-v)(1.31)+v\sqrt{5.55}$ by concavity. Thus the vertical Hessian ratio is less than $.78$. On $w<|Z|\le c'$ it is at most $.161/q$.

On the outer narrow shoulder, $c'<|Z|<c'+1.01\rho$, write $u=(|Z|-c')/\rho$. Here $p=0$ and, on the upper half, $H'\ge H_n'=M'(u)$ because the wide derivative is one. Also $l^2\ge1.96-2\rho M(u)\ge1.96-2M(u)$. We have $2M(u)-M'(u)^2<.021$ up to $1.01$: it is at most $.0001$ before the end smoothing starting at one and then increases with derivative at most two on length $.01$. In particular $l>.97$ on this shoulder, and
$$
 |\nabla_{\!3}{\rm level}|^2\ge .90^2(l^2+M'^2)>.81(1.939).
$$
The vertical Hessian is bounded by $1/.98$ and the horizontal bounds already apply. On the remaining affine graph wings $|Z|\ge c'+1.01\rho$ the material squared slope $G'^2$ or $J'^2$ is less than one since $2(1.01)(.98-.505\rho)<1$. There the two physical graph Hessian entries give $|\kappa_i|\le1.01/(1-.0201)^2<1.053$. These estimates give $.94|\kappa_i|<1$ globally.

We check the nonlocal condition from R1182 directly. Use the unnormalized outward level gradient $n=(U',V',H')$ and take dot product with $(x,y,Z)$ from the physical center $o$. Write $q_0^2=G'^2+J'^2$. Since $x_\lambda(X)/X\ge a(X)$ and $|y_\lambda(Y)|\ge|Y|$, the horizontal part of the dot product is at least
$$
 \min(\lambda,\lambda^{-1}/e)\,[q_0^2+.08q_0].
$$
For $l\ge.97$ this is $\ge .91(.989l^2+.079l)$, using $q_0^2\ge l^2/1.01-.0002\ge.989l^2$. For $l\le1.8$ in the same range improve $.91$ to $.955$. The only possible negative vertical contribution is in the damped waist; its magnitude is at most $.241$ since $|zp'(z)|<.241$ and $z=Z/k$. Moreover $|H'|\le1$ everywhere, and if $ZH'<0$ then $|H'|<.134$.

* If $l\ge1.8$, the dot product is at least $.91(.989l^2+.079l)-.241>.94\sqrt{(1.13l)^2+1}\ge.94|n|$. The strict difference holds at $1.8$ and increases thereafter.
* If $1.31\le l\le1.8$ and $ZH'\ge0$, the lower bound $.955(.989l^2+.079l)$ exceeds $.94\sqrt{(1.052l)^2+1}$. If $ZH'<0$, subtract $.241$ but use the upper bound $.94\sqrt{(1.052l)^2+.134^2}$ instead. Both differences are positive at $1.31$ and then increasing.
* If $.97\le l<1.31$ before the affine tail we are on the narrow shoulder with $H_n\ge(1.96-l^2)/2>.121$. Since $\rho M(u)\le u^2/2$ we have $M'(u)\ge u-.01>.48$, and $|Z|\ge c'\ge1.94$. The dot product exceeds $.955(.989\cdot.97^2+.079\cdot.97)+1.94(.48)>.94\sqrt{(1.052\cdot1.31)^2+1}$.
* On the entire affine tail $|H'|=1$, $|Z|\ge c'+1.01\rho>2.93$, while the true level gradient has length below $1.6$, including at the flat axial poles.

Thus $(F-o)\cdot N>.94$ on the entire sphere. The horizontal convex sections close to the two graph ends and give regularity and embeddedness; outside the caps the central level is positive and has a unique positive intersection with each horizontal ray. With the principal-curvature inequalities already proved, R1182 now gives the full signed normal tube of radius at least $.94$. In fact every signed offset up to this radius has radial projection about $o$ a one-sheeted cover of the direction sphere, and its radial distance on a fixed ray increases strictly with signed offset. All components of the true tube are covered, including two points on different ends or at different $Z$.

## 5. Physical marking, exact area form, whole amplitudes and scope

For clarity we specify one common marking before correcting area density. On the original belt $|z|\le3.92$ take the material polar ray $s$ and original point $C=R(s,z)e(s)=(X,Y)$ from R1188. Define the new angular argument as $\theta=\arg(x_\lambda(X),y_\lambda(Y))$. Choose $Z=\zeta(z)+d/2-\sigma_*(z)[(\lambda-1)G+(\lambda^{-1}-1)J]$, where $\zeta=z-dP(z)$ with $P$ as in R1186, replacing its symmetric quintic by the normalized integral of $u^4(1-u)^4$ on the unit interval, extended constantly past its endpoints. It has the same easing width, half-integral, mass $5.10$, and $\zeta'>.623$. Take $\sigma_*=2Q_5((z+1)/2)-1$ with that same extended step $Q_5$, so $|\sigma_*'|<3$ and $\sigma_*=\operatorname{sgn}z$ for $|z|\ge1$. At the prescribed angle and centered height take the unique positive horizontal radius of (1). On the outer caps retain the exact material graph maps (5) of R1184. They agree on a true open overlap by Section 1, since the chosen angle and height then belong to those exact caps.

Here is a quantitative check that this belt projection gives one copy of the correct annulus. The original true horizontal label satisfies $|C_z|<3.09$, $|C|\le2.862$, $|C|\ge q_0+.08>1.04$ and $|C_s|/|C|\le |C|/(q_0+.08)<2.76$ from the radial derivative of the level, with $q_0>.96$ on this belt. In both horizontal primitives the coordinate derivative differs from one by at most $.020$ there, and the positional perturbation has size $\le.020|C|$. The cross products computing $\theta_s$ therefore differ from $\det(C,C_s)=|C|^2$ by at most $.041|C||C_s|$, so $\theta_s>.85$. Similarly $\det(C,C_z)=0$ and hence $|\theta_z|<.14$. In the chosen $Z$, $|\nabla_{XY}[(\lambda-1)G+(\lambda^{-1}-1)J]|\le.014$, so $|Z_s|<.12$, $Z_z>.623-.014(3.09)-3(.0098)>.55$. The joint determinant is strictly positive. At each fixed original $z$ the angle wraps once; at fixed outgoing angle the height is strictly increasing. With exactly the two prescribed boundary curves this proves the desired global angular period and full belt marking. At $\tau=0,v=0$ it is the original embedding. The spatial maps are at least $C^3$ in their material charts, continuously in $\tau$; all root denominators stay positive on the compact regular belt. The new $Q_5$ here only assigns labels and does not alter the area root, tube or physical cap functions.

Now write $m_0,m_\tau$ for the smooth positive area densities in belt coordinates before and after this marking, and put $\Delta=m_0-m_\tau$. Their whole integrals agree by (3) and the unique area root, since both full open ends are isometric. For an explicit boundary-relative Moser field on the cylinder, use
$$
 b(z)=\frac1{2\pi}\int_0^{2\pi}\Delta(s,z)\,ds,\qquad
 Y^z=\int_{-3.92}^z b(r)\,dr,\qquad
 Y^s=\int_0^s[\Delta(\alpha,z)-b(z)]\,d\alpha .
$$
The angular component is periodic and $\operatorname{div}Y=\Delta$. Both components vanish on both true cap collars, using the zero full integral also at the upper collar. For $u\in[0,1]$ flow $Y/[(1-u)m_0+u m_\tau]$. The derivative in $u$ of the pulled-back interpolated area form is zero by the divergence identity. The endpoint diffeomorphism is the identity on the open end collars and pulls the actual full area form back to $m_0$ pointwise. All data have two continuous spatial derivatives there, the denominator has a uniform positive lower bound, and the parameter is compact. The flow and its two spatial derivatives therefore vary continuously in $\tau$, starting at the identity. Extend by identity on the remaining polar disks. This realizes
$$
                         \det g_t=\det g_0
$$
on the whole actual marked closed surface, in every chart, preserving the same whole tube and both finite cap maps.

The original open lower grip remains pointwise fixed, with diameter greater than two. The original top pole has height $4.385$ and the highest new point at terminal phase has height $4.385-1.92$ by (1) and its polar graph; this height is attained on the same vertical axis. Hence the whole-image held witness is $1.92>.2D_0$. Congruence including reflections is excluded by diameter. At terminal phase every horizontal section has horizontal radius (distance from the vertical axis) at most $1.07+1.10l$ by the box-plus-disk bound behind (2). For $|Z|\le.65$ use $l^2\le2(3.425)$; beyond $.65$ use $l^2\le2(3.425-|Z|)$, since $H\ge H_w$. The three ranges $.65\le|Z|\le1.60$, $1.60\le|Z|\le2.60$, and $2.60\le|Z|\le3.425$ then give upper bounds for distance to $o$ respectively $\sqrt{(1.07+1.10\sqrt{5.55})^2+1.60^2}$, $\sqrt{(1.07+1.10\sqrt{3.65})^2+2.60^2}$, and $\sqrt{(1.07+1.10\sqrt{1.65})^2+3.425^2}$. These and the central bound are below $4.25$. The terminal diameter is below $8.50$, while the two original poles are $8.77$ apart. Thus the Euclidean quotient Hausdorff distance has a positive lower bound. The same original $D_0<9.17$ gives the required all-phase tube fraction.

This construction supplies a physically restored area, then a pointwise area form on that same new closed image. It does not transfer the angular form of R1186 or the radial form of R1188 to the area-corrected marks. The remaining two independent shape distortions of the first form, including shear, require further genuine control. No assertion of one-part-per-million relative Gram error follows from the determinant.
