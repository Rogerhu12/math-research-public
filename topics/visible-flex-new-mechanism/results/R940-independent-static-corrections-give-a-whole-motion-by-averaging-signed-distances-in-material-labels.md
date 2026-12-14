# Independent static corrections give a whole motion by averaging signed distances in material labels

**Proved sufficient criterion.** Let $X_t$ be the unscaled [142-piece motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), on its material sphere with $g=X_{1/2}^*e$. All operator norms on the material tangent space use $g$. The following are **independent static** tests. For every $t$ suppose there exists a $C^2$ immersion $Y$ of the same material sphere, equivariant for the three original coordinate mirrors, satisfying everywhere
$$
 \begin{gathered}
 |Y-X_t|<a=.0001,\qquad \|dY-dX_t\|<q=.00036,\\
 \|Y^*e-g\|<\eta=.35\cdot10^{-6},\qquad
 |k_i(Y)|\le1/R,\quad R=.2986653 .
 \end{gathered}                                                       \tag{1}
$$
The differences use the same material point and the same physical frame. There is no time regularity requirement on the choices. Then there are equivariant embeddings $F_t$ continuous in spatial $C^2$ with
$$
 \begin{aligned}
  |F_t-X_t|&<.000100053,\\
 -.948\cdot10^{-6}g &< F_t^*e-g < .706\cdot10^{-6}g,\\
 {\rm reach}(F_t)&>.29866518 .
 \end{aligned}                                                       \tag{2}
$$
In particular $D(F_0)<2.986650$, reach is above one tenth of this diameter at every time, and at one common time the marked displacement is above $.30008D(F_0)$ and the unmarked displacement is positive, by the [107-millionths test](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md). If each static input is known to be embedded with reach at least $.298773$, the new reach is above $.29877288$.

This gives a local-to-global test at a fixed tolerance. The existence of the static inputs (1) and refinement at the fixed metric remain open. The estimates never require a numerical bound for second derivatives of the material parametrizations. The tangential components of these derivatives need not agree even approximately on overlaps.

## Finite local choices

First each single input in (1) is embedded with reach at least $R$. Apply the neighborhood and curvature criterion of the [same test](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) to the one immersion. With $R_X=.298773$, $C=1/(R_X-a)+1/R$ and $L=(1+a/R_X)/\sqrt{1-2aC}$ one has $2aC<.00135$, $L<1.00101$, and
$$
 R_X\sin(\pi R/(2R_X L))>R+a+.000006 .
$$
The last inequality follows by writing the sine as a cosine and using $\cos x\ge1-x^2/2$. In the stronger version take $R=.298773$ directly in what follows.

At each time keep that one map fixed, using the strict first two inequalities of (1) and continuity of the seed to extend it over an open relative neighborhood. Choose a finite subcover and a nonnegative partition of unity $w_i(t)$ with supports contained in the corresponding neighborhoods. Denote the finitely many maps by $Y_i$. All sums below have weights $w_i$ and terms with zero weight can be omitted. Define
$$
 P(p)=\sum_i w_iY_i(p),\qquad D(x)=\sum_i w_i D_i(x),
$$
where $D_i$ is the signed distance to $Y_i$. Choose signs by the oriented parametrizations, with every map using the same orientation of the material sphere. The $D_i$ are invariant under the mirrors, as a material reflection and the corresponding spatial reflection both reverse orientation. Use the usual normal coordinates on the open tubes of radii $R$. The signed distance is spatially $C^2$ there, with
$$
 |\nabla D_i|=1,\qquad \|\nabla^2D_i\|\le1/(R-|D_i|).
$$
These follow by differentiating the normal coordinates with tangential factors $1\pm D_i k_j$.

Put $A_i=dY_i$, $A=dP$ and $s=1.000001$. The variance identity, tested in every unit material direction, gives
$$
 \begin{gathered}
 \|A\|\le s,\quad
 (1-\eta-q^2)g\le P^*e\le(1+\eta)g,\quad
 \sum_iw_i|(A_i-A)v|^2\le q^2|v|_g^2,\\
 \sum_iw_i|P-Y_i|^2\le a^2,\qquad |P-Y_i|\le 2a .
 \end{gathered}                                                       \tag{3}
$$
Indeed the variance about a weighted mean is no larger than the second moment about $X_t$ or $dX_t$, respectively. All these bounds are pointwise.

Let $n_X$ be the normal at the corresponding seed point and $n_i=\nabla D_i(Y_i(p))$. Then
$$
 |n_i-n_X|< r=.0003601 .
$$
In fact the smallest singular value of $dX_t$ is at least $m=\sqrt{1-.000106}$, so the tangential projection of $n_i$ onto the seed plane has norm at most $q/m$. The normals form an acute angle, by applying the same estimate along the segment of differentials from $dX_t$ to $A_i$ which stays of rank two. Hence the chord of the normals is at most $2\sin(\tfrac12\arcsin(q/m))<r$.

## The correction of the material mean

Use
$$
 B=5.3\cdot10^{-8},\qquad K=3.351,\qquad N_*=.99999975 .
$$
For $|x-P(p)|\le B$ all the relevant signed distances have absolute value at most $2a+B$ and Hessian norm at most $1/(R-2a-B)<K$. By Taylor expansion and cancellation of $\sum w_i n_X\cdot(P-Y_i)$,
$$
 |D(P)|\le ar+Ka^2/2\le5.2765\cdot10^{-8}.
$$
On that same ball, each $\nabla D_i(x)$ has distance at most $r+K(|P-Y_i|+B)$ from $n_X$. By the triangle inequality in weighted $L^2$ and the unit lengths,
$$
 |\nabla D(x)|\ \ge\ n_X\cdot\nabla D(x)
 \ \ge\ 1-\tfrac12(r+K(a+B))^2>N_* .                                  \tag{4}
$$
Write $\nu_0=\nabla D(P)/|\nabla D(P)|$. This equivariant field is continuous in time into spatial $C^1$ with $\|d\nu_0\|\le Ks/N_*$. Choose an equivariant spatial $C^2$ unit field $\nu$, continuous in time in that norm, with uniform spatial $C^1$ error below $10^{-9}$. Such approximations follow from a finite time partition on the continuous family, spatial smoothing in a finite atlas, averaging over the finite group and normalization. Use sufficiently small initial errors to accommodate those operations.

Define the material map by
$$
 F=P+h\nu,\qquad D(P+h\nu)=0,\qquad |h|< B.                            \tag{5}
$$
For $|h|\le B$ the derivative in $h$ exceeds $N_*-10^{-9}-KB>.999999$. The bound on $D(P)$ therefore gives a unique such zero. The maps are equivariant and continuous in time into spatial $C^2$, by the implicit equation with this uniform derivative bound and the same regularity of all its coefficients. Locally in time one only needs the finitely many distance functions whose supports meet the neighborhood. The support condition puts their evaluations inside their open tubes. This also proves the position bound in (2).

## The full pullback in the original labels

The derivative bound $\|d\nu\|<3.352=:H$ follows from (4). The component of $A$ along $\nu$ is much smaller than the crude normal-angle bound. For a unit material vector $v$, expand
$$
 \begin{aligned}
 \nabla D(P)\cdot Av
 &=\sum_iw_i(\nabla D_i(P)-n_i)\cdot Av\\
 &\quad+\sum_iw_i(n_i-n_X)\cdot(A-A_i)v .
 \end{aligned}
$$
Here $n_i\cdot A_i v=0$, and the terms with $n_X$ cancel. Thus
$$
 \|\nu^\top A\|\le (Kas+rq)/N_*+s\,10^{-9}< .0003353=:u.               \tag{6}
$$
Moreover the unit normal $\widehat N=\nabla D(F)/|\nabla D(F)|$ differs from $\nu$ by less than $KB/N_*+10^{-9}<2\cdot10^{-7}=:\alpha$, by differentiating the normalized gradient on the segment from $P$.

Put $T=A+h\,d\nu$. Projection onto $\nu^\perp$ eliminates $\nu\,dh$ from $dF$ exactly. Since $\nu^\top d\nu=0$ and $\widehat N^\top dF=0$, in any unit direction the result satisfies
$$
 \begin{aligned}
 |dFv|^2&\ge |Tv|^2-|\nu^\top Av|^2
      \ge 1-\eta-q^2-2sBH-u^2>1-.948\cdot10^{-6},\\
 (1-\alpha^2)|dFv|^2&\le |Tv|^2
      \le 1+\eta+2sBH+B^2H^2 .
 \end{aligned}
$$
Dividing the last bound by $1-\alpha^2$ gives less than $1+.706\cdot10^{-6}$. These inequalities include all mixed terms and prove immersion. The image is a compact surface in the regular part of the zero level of $D$, locally open there by the inverse function theorem. The material sphere covers this surface with finite degree by compactness. Its image is oriented by $\widehat N$, so its Euler characteristic is even. As the Euler characteristic of the domain is two, the degree is one and $F$ is embedded.

## A two-sided reach estimate with quadratic loss

Take any two image points $x,y$, let $\Delta=y-x$, $d_i=D_i(x)$ and $d_i'=D_i(y)$. For either sign $\sigma$ the center
$$
 c_i=x+\sigma(R-\sigma d_i)\nabla D_i(x)
$$
has signed distance $\sigma R$ by continuity along the normal segment. Signed distance is globally 1-Lipschitz, including across the separating surface, hence $|y-c_i|\ge R-\sigma d'_i$. Squaring and cancelling gives
$$
 \sigma\nabla D_i(x)\cdot\Delta
 \ \le\ \sigma(d'_i-d_i)+
 \frac{|\Delta|^2-(d'_i-d_i)^2}{2(R-\sigma d_i)} .
$$
Both signed-distance means are zero. Use
$$
 \frac1{R-\sigma d_i}
 =\frac1R+\frac{\sigma d_i}{R^2}
       +\frac{d_i^2}{R^2(R-\sigma d_i)} .
$$
The linear term also cancels. At $x=F(p)$, $\sum w_i d_i^2\le\sum w_i |x-Y_i(p)|^2\le a^2+B^2$ by (3) and the mean property. Summing the inequalities and using (4) now yields
$$
 |\widehat N(x)\cdot\Delta|\le\frac{|\Delta|^2}{2R_*},
 \qquad R_*=\frac{R N_*}{1+(a^2+B^2)K/R}.
$$
For each point of distance less than $R_*$ to the surface, any nearest point $x$ gives a normal representation $x+s\widehat N(x)$ with $|s|<R_*$. The inequality makes its squared distance to any different $y$ strictly larger than $s^2$. This proves reach at least $R_*$, which exceeds $.29866518$ for $R=.2986653$, and $.29877288$ for $R=.298773$.

The time cover may contain many unrelated static solutions. The cancellation in the signed-distance equation controls both signs at every pair of points without comparing tangential components of second derivatives.
