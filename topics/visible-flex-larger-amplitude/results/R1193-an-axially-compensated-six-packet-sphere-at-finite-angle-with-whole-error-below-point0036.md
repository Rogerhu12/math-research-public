# R1193. An axially compensated six-packet sphere at finite angle, with whole-surface error below .0036

2026-11-30 UTC. This new physical surface uses the phase-balanced idea of the sibling R397 and R407 and the rounded meridian of R1191, at different finite parameters. Its longitudinal correction is an exact orthogonal-coordinate flow on its actual physical graph. It returns to the identity at every height zero and preserves all image sets.

We prove for one strongly $C^2$ continuous family of closed embedded spheres
$$
 D_0<1.365,\quad \inf_t\operatorname{reach}(F_t(M))\ge .141,\quad
 d_H(F_0(M),F_1(M))>.28,\quad \operatorname{diam}F_0(H)>.2799,\quad \delta_E>0 .
$$
The hold set is closed with nonempty interior. The whole continuum relative error on one frozen positive metric satisfies $U<.0036$, with a genuine two-phase lower bound $.0008$ for any fixed metric on this particular marked position family. These results supply a starting field, not the required one-part-per-million solution or fixed-metric convergence.

## 1. The finite physical surface

Use $k=.18$, $w=.0615$, $\ell=.47$, $e=.002$. On the rising branch $0\le v\le\ell$ define a pulse $P$ from 0 to 1 by the derivative
$$
 P'(v)={1\over\ell-e}
 \begin{cases}
 3j^2-2j^3,\ j=v/e,&0\le v\le e,\\
 1,& e\le v\le\ell-e,\\
 3j^2-2j^3,\ j=(\ell-v)/e,&\ell-e\le v\le\ell .
 \end{cases}
$$
Set $P=1$ to $1-\ell$, reflect about $1/2$ on the falling branch, and extend by zero outside $[0,1]$. It is $C^2$ and its integral is $C^3$. Let $H_j=\int_0^1 P^j$. Symmetry on the rise gives $H_1=1-\ell=.53$. For $j=2,4$ use $P(v)\le(v/\ell)/(1-e/\ell)$ to obtain $H_2<.377$, $H_4<.252$. Also $H_2>.35$ by $P(v)\ge(v-e)_+/\ell$ on the rise.

On the three successive cells of $[-3w,0]$ take
$$
 f'_t(Y)=k\cos(\pi(1-t)+2\pi j/3)P((Y+3w-jw)/w),\qquad j=0,1,2 .
$$
Reflect oddly across zero for the other three cells and set $f_t(-\infty)=0$. The sum of the three cosines vanishes, so $f_t(0)=0$ and $f_t$ is compact and even. The initial slope on the negative outermost plateau is $-k$, the terminal slope $+k$.

The partial sums of the complex unit directions $e^{2\pi i j/3}$ describe edges of the triangle with vertices $0,1,1+e^{2\pi i/3}$ in the closed unit disk. The same holds for doubled phases. These triangles bound every partial pulse as well as each completed cell. Write $p(Y)=P$ in the occupied cells with reflected positive values on the other three cells, zero elsewhere, and $r(Y)=k^2p(Y)^2/2$. Then
$$
 |f_t|\le kwH_1<.00587,\quad |f_t'|\le .18,\quad |f_t''|\le k/[w(\ell-e)]<6.26,
$$
$$
 L_2=\int f_t'^2=\int r=3k^2wH_2<.00226,\quad
 L_4=\int f_t'^4=(9/4)k^4wH_4<.0000367,\quad
 \left|\int_{-\infty}^u(f_t'^2-r)\right|\le k^2wH_2/2<.000376 .
 \tag{1}
$$
For the last estimate subtract the constant from $\cos^2$, integrate the doubled unit directions with the increasing primitive of $P^2$, and use zero sum after each three-cell block.

Use the R1191 taper $a$, now smoothing with the even normalized mollifier $(1-(v/.0005)^2)^8_+$. Before smoothing, $-a'$ for $x>0$ is the triangular density of mass one on $[.1405,.3945]$ with its apex at the midpoint; start at one and end at zero. Reflect evenly about $x=0$. Thus $a=1$ on $|x|\le.14$, $a=0$ on $|x|\ge.395$, $0\le a\le1$, $|a'|<7.88$, $|a''|<62.01$. In addition $|aa'|<4.36$. On the first half before smoothing the product has magnitude $(2/.254)s(1-s^2/2)$ for $0\le s\le1$, whose maximum is below 4.29. On the second half the maximum is at most $1/.254$. The product of the two convolutions differs from the convolution of the product by at most $7.88^2(.001)<.063$, by subtracting the two values of $a$ inside the double integral.

The moving top has physical graph $z=a(X)f_t(Y)$. Take $T$ with vertices $(\pm.40,\pm.196),(0,.75)$. Define the smooth strictly convex $\Omega$ by the support function
$$
 h(\phi)=.012+\tau\log\sum_{v\in T_{\rm vertices}}\exp(v\cdot n(\phi)/\tau),\qquad \tau=.0005 .
$$
Here $h+h''=.012+\tau\mathcal H+\operatorname{Var}(v\cdot n')/\tau\ge .012$, where $\mathcal H$ is the entropy of the five exponential weights. Also $h_T+.012\le h\le h_T+.012+\tau\log5$. The entire top rectangle, its collars, the floor marks and the tip at $(0,.75)$ fit. Use the R1191 upper/lower normal quarters scaled to $L=.235$. Their height satisfies $.1487<h_S<.1490$, side distance from the middle carrier is below $(.235/.18).115015<.1502$, and both principal curvatures are below $\pi/[2(.235)(1-1/40)]<6.86$. Keep the three bottom marks of R1191. The top Hessian is bounded entrywise in absolute value by $(.365,1.419;1.419,6.26)$, of spectral radius below 6.60. The bottom Hessian norm is below .01. As in R1191, for each signed offset $|v|<.141$, projection of each of the top and bottom graphs has positive Jacobian and is the identity in its edge collar. Hence it is a one-sheeted graph. The top may have negative height here, but separation remains at least $2h_S-.00587-2(.141)-10^{-9}>0$. The upper/lower quarters project outside $\Omega$ and are strictly ordered in height down to their midpoint because $1+v\gamma'>0$. The embedded signed offsets have outward normal speed one and are strictly nested by local compact tubular neighborhoods and subdivision. This proves the full reach bound. Including both signs of the top and all cross-shell pairs,
$$
 D_0\le\sqrt{.40^2+.946^2}+.024+.001\log5+
             2\max(.1502,.1490+.00587)<1.365 .
 \tag{2}
$$

## 2. Exact axial compensation and true transverse arclength

Set $b=f_t(Y)^2/2$, and solve one scalar flow in $b$ for all starting labels $x$:
$$
 X(x,0)=x,\qquad X_b=-a(X)a'(X)/D,\qquad D=1+2b\,a'(X)^2 .
 \tag{3}
$$
Its vector field is smooth enough and bounded globally on $0\le b\le(.00587)^2/2$. The scalar variational equation gives $X_x>0$. Outside the tapered region and on the whole grip plateau $X=x$. In coordinates $(x,Y)$ the actual position $(X(x,b),Y,a(X(x,b))f_t(Y))$ has diagonal metric $(E_*,G_*)$ with
$$
 E_*=D X_x^2,\quad G_*=1+\beta f_t'^2,\quad \beta=a(X)^2/D,\qquad
 (\log\sqrt{E_*})_b=-a(X)a''(X)/D^2 .
 \tag{4}
$$
The old mixed entry is $aa'f_t f_t'$ and $b_Y=f_t f_t'$, so (3) cancels it exactly. The new $G_*$ is its Schur complement. Differentiating $\log(X_x\sqrt D)$ along (3), including the variation of $a'$ with $X$, cancels all the terms in $a'^2$. This bound on the longitudinal derivative does not divide by $a'$ or assume it has a definite sign.

Set $S=\sqrt{G_*}$, $I(x,Y,t)=\int_{-\infty}^Y(S-1)$, $\bar I(x,y)=(a(x)^2/2)\int_{-\infty}^y r$, and $\Delta L(x,t)=I(x,\infty,t)-\bar I(x,\infty)$. Let $q$ be the cumulative distribution of the uniform law on $[-.095,.095]$ convolved with the even polynomial mollifier above scaled to radius .005. Then $q=0$ below $-.100$, $q=1$ above $.100$, and $0\le q'\le1/.19<5.27$. Determine $Y$ from the true arclength
$$
 Y+I(x,Y,t)=y+\bar I(x,y)+\Delta L(x,t)q(y).
 \tag{5}
$$
The left derivative in $Y$ is $S\ge1$. The right derivative is $\lambda=\bar\lambda+\Delta L q'$, where $\bar\lambda=1+a(x)^2r(y)/2$ and $\lambda>.99995$ by §3. The two changes of coordinates compose to an orientation-preserving diffeomorphism. At both transverse edges the complete primitives agree in (5) and $f_t=0$, so the maps are exactly the identity. For $|x|\ge.395$ the same holds because $a$ and all required jets vanish. Keep the static labels on the rest of the sphere. The graph images and all their signed tubes from §1 are unchanged.

Writing $U=S Y_x$ now gives the three exact entries
$$
 E=E_*+U^2,\quad M=\lambda U,\quad G=\lambda^2,\qquad
 U=\bar I_x(x,y)+\Delta L_x q(y)-I_x(x,Y,t).
 \tag{6}
$$
Freeze $g=dx^2+\bar\lambda(x,y)^2dy^2$ on the top and the static first form on the remainder. The agreement on the collars is exact.

## 3. Explicit continuum bounds

Throughout, $1\le D<1.00215$, $|X-x|\le4.36(.00587)^2/2<.000076$, and
$$
 |\log E_*|\le62.01(.00587)^2<.00214,\quad |X_x-1|<.0022 .
$$
For the second estimate use $X_x=\sqrt{E_*/D}$. Consequently $|\beta-a(x)^2|<.00283$. Differentiating gives
$$
 \beta_x=X_x\left(2aa'/D-4b\,a^2a'a''/D^2\right),\qquad
 |\beta_x-2a(x)a'(x)|<.095 .
$$
The first term's evaluation shift costs at most $2(7.88^2+62.01)(.000076)$, its factor $X_x/D$ at most $8.72(.00436)$, and the last term at most $2(.00587)^2(7.88)(62.01)(1.0022)$. Thus
$$
 |\beta_x/(2S)-a(x)a'(x)|<.0475+4.36(.18)^2/2<.119.
 \tag{7}
$$
Since $|\sqrt{1+v}-1-v/2|\le v^2/8$ for $v\ge0$, (1) gives
$$
 |\Delta L|\le .00283L_2/2+L_4/8<.0000078,\qquad |Y-y|<.00114 .
$$
For the latter $0\le I,\bar I\le L_2/2$. In (6) subtract $a(x)a'(x)f_t'^2$ from the integrand in $I_x$. Its pointwise remainder is at most $.119 f_t'^2$ by (7). The contribution from its total integral times $q$ minus its prefix has absolute value at most $.119 L_2$, since the coefficient $q-{\bf1}_{s\le Y}$ in that integral has magnitude at most one. The leading complete integral of $f_t'^2-r$ vanishes. Use (1) on its partial integral and the actual $Y-y$ estimate on the reference primitive. This proves
$$
 |U|<4.36\big(.000376+(.18^2/2)(.00114)\big)+.119(.00226)<.00201 .
$$
The bounds on the absolute values of the first diagonal, off diagonal and last diagonal of $g^{-1/2}(I_t-g)g^{-1/2}$ are $.00216,.00202,.000084$ respectively, by (4),(6), $\bar\lambda\ge1$ and $|\Delta Lq'|<.0000412$. The spectral radius of this entrywise bound is below .0036. Every direction, pulse junction, chart, and time is included.

## 4. Held image, unrestricted quotient, and actual residual

Use the closed rectangular $H$ with $|x|\le.13999$, $|y+5w/2|\le.00015$. All its physical $Y$ lie in the outermost negative-cell plateau, since $.00114+.00015<.03w$. There $q=0$, $a=1$, and $X=x$. The slope is constant along the strip at each time. By (5) its tangent has exactly the common physical length $\bar\lambda=1+k^2/4$. The whole material rectangle therefore undergoes one proper rigid motion, including its boundary. Register the sphere in the inverse of this motion. The fixed grip diameter exceeds $.2799$. The final-to-initial rotation is $-\delta$, $\delta=2\arctan(.18)$, by the time convention in §1. The registered bottom tip goes below the entire initial supporting floor by at least
$$
 (.75+5w/2-.00114)\sin\delta-2(.1490)(1-\cos\delta)-2(.00587)>.28.
$$
The sine and cosine equal $.36/(1+.18^2)$ and $(1-.18^2)/(1+.18^2)$. The bound allows each of the two real heights of the grip center to take any value in $[-.00587,.00587]$. Before registration the three differently sized, noncollinear cubic floor marks force any endpoint congruence to fix three points. Their non-$C^3$ circles are distinct from the large carrier joins, and all pulses and tapers are smoother in position. The options are the identity and reflection in the common floor. Reflection contradicts the supporting floor, and at a point of the first pulse with nonzero integrated height $f_1=-f_0$ disproves the identity. Compactness of $O(3)$ and boundedness of translations for a minimizing sequence yield $\delta_E>0$.

For a true marked residual use $x=.1405+(.254/2)\sqrt{2/3}$, $y=-2w$. Before smoothing the magnitude of $aa'$ exceeds 4.28 there. Its change on smoothing is at most $(7.88^2+62.01)(.0005)<.063$, so $|aa'|>4.21$. At this cell boundary $q=q'=0$, $r=0$, $\lambda=1$. Compare the time when the first pulse has unit cosine magnitude and the time when it has zero amplitude. At $y$ the two differences of the integrated $f_t'^2$ from its common reference have opposite signs, each of magnitude $k^2wH_2/2>.000348$. The shift to the actual $Y$ and the integrand remainder in (7) cost at most $4.36k^2(.00114)+.119(.00226)<.000431$ at either time. Therefore the actual mixed entries have opposite signs and each has magnitude above $4.21(.000348)-.000431>.00103$. For one of the two true material test vectors $(1,1),(1,-1)$ the difference of the squared lengths between the phases has magnitude at least $2|M_+-M_-|>.00412$. Their sum is below $4.014$ by §3 and $G=1$. Any common positive metric fitting both lengths must have relative error at least the difference divided by the sum, in particular greater than $.0008$. This lower bound applies to the actual marking, independently of which continuous metric one would fit afterwards. Subsequent refinement must change the positions or material map of this comparison.
