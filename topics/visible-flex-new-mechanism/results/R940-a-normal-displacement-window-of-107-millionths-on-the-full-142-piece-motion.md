# A normal displacement window of 107 millionths on the full 142-piece motion

**Proved.** Write $X_t$ for the physical surfaces of the [unscaled 142-piece movie](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). Let $Y_t$ be a continuous family in spatial $C^2$ of $C^2$ immersions of the sphere. The following two pointwise tests suffice for global embedding and the required thickness. They are in the original physical units.
$$
 \sup_{p,t}\operatorname{dist}(Y_t(p),X_t)\le a=.000107,\qquad
                   |k_i(Y_t)|\le 1/b,\quad b=.2986651 .                     \tag{1}
$$
Indeed **all** the $Y_t$ are embedded, with
$$
         D(Y_0)<2.986650,\qquad \operatorname{reach}(Y_t)\ge b>.1 D(Y_0).
$$
Only one side of the distance comparison is needed. In particular the size of a tangential change of material coordinates does not enter (1).

Suppose also the new maps have the three original coordinate reflections with the same material actions. Then at some common time
$$
          \delta_{\rm mat}>.30008D(Y_0),\qquad \delta_{\rm E}>0 .
$$
No analyticity in time is necessary. In this symmetry class the metric correction on the whole movie may therefore be tested using only (1) and the local Gram inequalities, including when the correction completely changes the time parametrization of the residual inside a link but stays in (1) at each instant. Solving for such a correction with a single metric and errors tending to zero is still required.

## A neighborhood and a curvature test

Let $X$ be a closed $C^2$ embedded simply connected surface in three-space of reach at least $R$, and let $Y$ be a $C^2$ immersion of a connected closed surface, with image in the closed $a$-neighborhood of $X$, $0<a<R$. Assume $\|S_Y\|\le1/b$, $0<b\le R$. Put
$$
     C=\frac1{R-a}+\frac1b,\qquad
     L=\frac{1+a/R}{\sqrt{1-2aC}} .
$$
Sufficient conditions are
$$
            2aC<1,\qquad R\sin\frac{\pi b}{2RL}>b+a.                         \tag{2}
$$
We prove that $Y$ is embedded, the projection onto $X$ is a diffeomorphism of class $C^1$ whose inverse has differential of norm at most $L$, and the reach of $Y$ is at least $b$.

Let $D$ be signed distance to $X$. On the indicated neighborhood its gradient is the unit normal of the nearest point, and $\|D^2D\|\le1/(R-a)$, by differentiating normal coordinates with principal factors $1+D k_i$. Along every unit speed geodesic of the immersed surface, $D$ has absolute value at most $a$ and absolute second derivative at most $C$. Such geodesics exist in every initial direction for both signs of time and extend for all time by compactness and unit speed. This uses only the continuous Christoffel symbols of the induced metric. Taylor's estimate on the interval $[-h,h]$ gives $|D'(0)|\le a/h+Ch/2$, hence
$$
                      |\nabla_Y D|\le\sqrt{2aC}.
$$
Projection of each unit tangent to the plane perpendicular to $\nabla D$ thus has length at least $\sqrt{1-2aC}$. The inverse parallel factors in the derivative of nearest point projection are at least $1/(1+a/R)$. This proves local invertibility with the asserted inverse bound. A local diffeomorphism of a compact connected source to $X$ is a covering onto $X$, and simple connectivity makes it one-to-one. It follows in particular that $Y$ is embedded.

We recall the short chord estimate for $X$. Two sites $p,q$ at distance $d<2R$ satisfy
$$
                       d_X(p,q)\le 2R\arcsin(d/(2R)).                         \tag{3}
$$
The chord lies in the open normal neighborhood of radius $R$ since each site has distance at most $d/2$ to one of the two ends. At its fraction $t$ let $P$ be the projection and $u$ the distance to $X$. Along the projected chord the distance in $X$ to $p$ varies continuously. Every point of this path stays at Euclidean distance less than $2R$ from $p$ since
$$
                  |P-p|\le td+u\le td+(1-t)d=d .
$$
If the intrinsic distance first reached $\pi R$, a minimizing unit speed geodesic to that point would have chord at least $2R$, a contradiction. Indeed on any such geodesic of length $l\le\pi R$ the unit tangents turn at speed at most $1/R$, and their projections onto the middle tangent are at least $\cos(|s-l/2|/R)$. Integration gives chord at least $2R\sin(l/(2R))$. Applying the same estimate at $q$ gives (3).

Now two sites of $Y$ with chord less than $2b$ project to $X$ with chord below $2(b+a)$. By (2)–(3) the distance in $X$ is less than $\pi b/L$. Lifting the short path gives distance on $Y$ less than $\pi b$. This excludes two distinct nearest points of a center at distance less than $b$. In detail, let $\gamma$ be a minimizing geodesic between them, of length $l<\pi b$. For the center $c$ set $f=|\gamma-c|^2-b^2$. The acceleration bound gives
$$
             f''\ge 2-2|\gamma-c|/b\ge -f/b^2 .
$$
At the initial point $f'(0)=0$ and $f(0)<0$. The sine kernel of the inhomogeneous equation is nonnegative up to length $\pi b$, so $f(l)\ge f(0)\cos(l/b)>f(0)$, contrary to equality of the distances. This proves the reach assertion.

## Constants and the common time

In (2) take $R=.298773$ from the full motion proof and $a,b$ from (1). Direct substitution gives $2aC<.001435$ and $L<1.001076$. The angle deficiency $\pi(1-b/(RL))/2$ is below $.00226$. The cosine bound $1-z^2/2$ thus gives
$$
                      R\sin\frac{\pi b}{2RL}> b+a+.00000013 .
$$
The [initial radius test](./R940-a-continuous-thick-sphere-with-exact-material-area-and-sub-ppm-integrated-half-trace.md) gives $D(X_0)<2.986436$, so $D(Y_0)\le D(X_0)+2a<2.986650$.

Under the reflection assumption each marked axis pair of the sphere maps to the corresponding pair on the coordinate axis. Indeed its points are fixed under the other two coordinate reflections and exchanged under the first. The set of points fixed by these two reflections on the material sphere consists of just this pair. Projection onto $X_t$ is equivariant and one-to-one, so the new and old half-chords there differ by at most $a$, independently of the order of their endpoints.

Use the two labels with initial half-chord $y_0$ and terminal half-chord $x_0$ in the original input. By the [actual first link and its exchanged final link](./R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md), $x_0-y_0>.8964855613$. The half-chord on the exchanged last link ranges from $x_0-c$ to $x_0$ with $c>.000759422458$. Thus the new half-chord on this link covers the entire interval
$$
                      [x_0-a-.00001,\ x_0-a].
$$
Every value there exceeds the new initial half-chord by more than
$$
             .8964855613-2a-.00001>.30008(2.986650).
$$
Each such increase bounds the marked displacement below by the triangle inequality. All new images have unique inversion center zero, and the axis half-chords are critical values of the radial function away from zero by reflection symmetry. The initial critical values there have measure zero by the $C^2$ argument in the linked proof. A value outside that set therefore occurs in this interval. At that time the images cannot be congruent and the unmarked distance is positive by compactness of the orthogonal group and boundedness of the translations in a minimizing sequence. This proves the simultaneous tests.
