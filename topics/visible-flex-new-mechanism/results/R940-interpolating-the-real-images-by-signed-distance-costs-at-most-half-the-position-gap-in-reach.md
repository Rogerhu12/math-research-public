# Interpolating the real images by signed distance costs at most half the position gap in reach

**Proved.** Let $X_0,X_1$ be two $C^2$ embeddings of the same connected closed surface into Euclidean three-space, each of reach at least $R$, with
$$
                    d=\sup_p|X_1(p)-X_0(p)|\le R/4.
$$
Write $a,b$ for signed distances to the two images, positive outside. For every $0\le t\le1$, the **whole** zero set
$$
                         S_t=\{(1-t)a+t b=0\}                     \tag{1}
$$
is a connected closed $C^2$ embedded surface with
$$
                  \operatorname{reach} S_t\ \ge\ R-d/2 .          \tag{2}
$$
It is a continuous motion in spatial $C^2$ in suitable material coordinates. This uses no derivative closeness of the input embeddings. The reach bound includes distinct-foot pairs and focal limits. It is a physical interpolation between the original images. Control of the actual material labeling will use the additional hypotheses of the [position chain construction](./R940-linking-position-nets-of-thick-spheres-with-only-quadratic-added-metric-error.md).

## The signs are consistent

First $|a-b|\le d$ globally. For the same signs use the unsigned Hausdorff bound. If $|a(x)|>d$, the straight homotopy of the two maps avoids $x$, so their mod-two enclosing degrees about $x$ agree. These degrees detect the bounded complementary components of closed embedded surfaces, by counting intersections of a transverse ray. Thus opposite signs require $|a(x)|\le d$. Starting at such a point, move on its first normal fiber away from the first image until the same sign of $a$ has magnitude $d+\epsilon<R$. There $b$ has that sign. The intervening segment meets the second image, so $|b(x)|\le d+\epsilon-|a(x)|$. Let $\epsilon$ tend to zero. Points on either image already satisfy the bound.

For the estimates rescale $R$ to one and write $\delta=d/R$ in these units. At $x\in S_t$ put $c=1-t$, $p=ct$ and $z=|a(x)-b(x)|\le\delta$. Thus the pair of signed distances is $(tz,-cz)$ or its negative. They both lie in the smooth normal tubes, with unit gradients $u=\nabla a(x)$ and $v=\nabla b(x)$.

## The gradient gain when the two signed distances differ

Consider first $(a,b)=(tz,-cz)$. The two points
$$
                 x+(1-tz)u,\qquad x-(1-cz)v
$$
have first signed distance $1$ and second signed distance $-1$, respectively, by continuity along normal fibers up to the proposed tube radius. Their separation is at least $2-\delta$ by the global sign estimate and 1-Lipschitz continuity of signed distance. For the other case reverse both displacements, giving the same inequality. Put $D=(1-tz)(1-cz)=1-z+p z^2$. Squaring yields
$$
                   2D(1-u\cdot v)\le (2-z)^2-(2-\delta)^2.
$$
For $w=cu+tv$, therefore,
$$
  1-|w|^2\ \le\frac{p(4\delta-\delta^2-4z+z^2)}{D}
           \le \frac{4\delta-\delta^2-4z+z^2}{4(1-z)}
           \le \delta-\delta^2/4-z/2 .                           \tag{3}
$$
The last step follows by subtracting the middle expression from $\delta-\delta^2/4$, giving $z(4-4\delta+\delta^2-z)/(4(1-z))\ge z/2$. Hence
$$
                          |w|\ge 1-\delta/2+z/4 ,
$$
by subtracting squares and using $|w|+1-\delta/2\le2$. In particular (1) is regular everywhere, including at coincident points of the two inputs.

## A bound for arbitrary pairs of zero-set points

For either signed distance $f$ and any point $x$ of its open unit tube let $n=\nabla f(x)$. The signed distance at $x+(1-f(x))n$ is one, so for any $y$ in the tube,
$$
   1-f(y)\le |y-x-(1-f(x))n|.
$$
Squaring gives, with $h=y-x$ and $\Delta f=f(y)-f(x)$,
$$
         n\cdot h\le\Delta f+\frac{|h|^2-(\Delta f)^2}{2(1-f(x))}.
$$
The opposite bound follows using $-f$. Apply these inequalities with $f=a,b$ and weights $c,t$ to any $x,y\in S_t$. The linear differences cancel **exactly**. For either sign $\sigma$,
$$
   \sigma w\cdot h\le \frac{|h|^2}2
          \left(\frac{c}{1-\sigma a(x)}+\frac{t}{1-\sigma b(x)}\right).
$$
The reciprocal of the parenthesis equals
$$
           1-\frac{p z^2}{1-\sigma(cb(x)+ta(x))}
                 \ \ge\ 1-\frac{z^2}{4(1-z)}\ \ge\ 1-z/12 .
$$
Here $ca+tb=0$ and $z\le1/4$. After normalizing $w$, the radius available for each sign is at least $|w|(1-z/12)\ge1-\delta/2$, by (3) and $|w|\le1$. This proves the two-point normal inequality, hence (2) after undoing the scaling. In particular this estimate holds on every component without any assumption on the convexity of the images.

## One material motion

The zero sets all lie in a fixed compact set and stay uniformly inside both open tubes. Signed distance to a $C^2$ embedding is $C^2$ there by the normal coordinates and the formula for its gradient. At each time one can choose a smooth ambient vector field transverse to the current zero set by uniformly approximating its continuous unit normal. The implicit function theorem along the lines of this field gives graphs of all nearby zero sets, depending continuously in spatial $C^2$ on time. Compactness excludes extra components outside the graph neighborhoods: any sequence of such points with times tending to the given time would have a limit on its zero set. Since $S_0$ is the first image, the number of components stays one and the surfaces keep the same topology. Successive local graph identifications on a finite subdivision give a continuous family of $C^2$ embeddings. This argument alone does not prescribe the material map at the second end.
