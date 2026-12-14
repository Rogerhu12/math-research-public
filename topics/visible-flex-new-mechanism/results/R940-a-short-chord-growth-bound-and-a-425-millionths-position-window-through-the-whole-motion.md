# Short-chord growth and a position-only window of 425 millionths

**Proved.** Let $X_t$ be the actual images in the [106 ppm physical movie](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). In each row of the table below, at every time the following two tests suffice on a $C^2$ immersion $Y$ of a closed connected surface:
$$
           \sup_p\operatorname{dist}(Y(p),X_t)\le a,\qquad
                            \max_i|k_i(Y)|\le1/b.                     \tag{1}
$$
The immersion is an embedding of a sphere of reach at least $b$. The projection to $X_t$ is a diffeomorphism of class $C^1$. In particular one may take **$a=.000425$ and $b=.29866$**, without any direct bound on the derivative of the displacement.

For the marked conclusions take a continuous family in spatial $C^2$ with the same material sphere and the same three coordinate reflections as the old family. At the initial time alone, tighten $a$ to $a_0$ as indicated. Then for $D_0=D(Y_0)$ the motion satisfies
$$
        \operatorname{reach}(Y_t)>.1D_0\quad\text{at all times},\qquad
        \delta_{\rm mat}>.3D_0,\quad \delta_{\rm E}>0
                             \quad\text{at one common time}.
$$
Two rows need no separate initial condition. The distance in (1) is one-sided throughout, so changing material coordinates does not affect the geometric test. The spectral condition for a fixed metric must be checked separately.

| $a$ | $b$ | $a_0$ | Upper bound for $L$ | Lower bound $\ell$ for $\pi b/L$ | Lower bound for $f(\ell)$ |
|---:|---:|---:|---:|---:|---:|
| .000438 | .298645 | .000006 | 1.00443 | .93408 | .5981681 |
| .000435 | .298650 | .000030 | 1.00439 | .93413 | .5981708 |
| .000425 | .298660 | .000070 | 1.00429 | .93426 | .5981778 |
| .000395 | .298700 | .000090 | 1.00399 | .93466 | .5981994 |
| .000355 | .298750 | .000110 | 1.00358 | .93520 | .5982285 |
| .000245 | .298900 | .000175 | 1.00248 | .93669 | .5983088 |
| .000210 | .298950 | .000210 | 1.00212 | .93719 | .5983358 |
| .000175 | .299000 | .000175 | 1.00177 | .93767 | .5983616 |

## A uniform lower bound for chord growth past the ordinary radius

Fix $X=X_t$, write $d_X$ for intrinsic distance, and let $N$ be the outward normal. Use $R=.298773$ from the 106 ppm proof. The other input is [inequality (4) for anisotropic support](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#transfer-inequality). With $A=\operatorname{diag}(1,1,.0491648)$ it implies, at each $p\in X$, that
$$
        m\cdot A(p-.30m)>0
       \quad\text{for every unit }m\text{ with }|m-N(p)|\le.054.      \tag{2}
$$
Indeed use the expansion there with no position displacement. We only need (2) on the original image.

Set
$$
 f(s)=\min\big(\{.60\}\cup\{|p-q|:p,q\in X,\ d_X(p,q)\ge s\}\big),
 \qquad \eta=.0539,\qquad s_0=.90642 .
$$
Then
$$
              f(s)\ \ge\ \min\{.60,\ .5966773+\eta(s-s_0)\}
                                      \qquad(s\ge s_0).               \tag{3}
$$
At $s_0$ the [ordinary inverse chord bound](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md#a-neighborhood-and-a-curvature-test) gives $f(s_0)\ge 2R\sin(s_0/(2R))$. Indeed $s_0<\pi R$, and chords at least $2R$ already suffice. As $s_0>R(\pi-2\eta)\ge2R\arccos\eta$, this is at least $2R\sqrt{1-\eta^2}>.5966773$.

Consider a pair of Euclidean distance $d\in[.5966773,.60]$ and unit chord $v=(q-p)/d$. The tangent projection of $v$ has length at least $\eta$ at **one** of the two endpoints. Otherwise each endpoint normal lies within
$$
                     \sqrt{2(1-\sqrt{1-\eta^2})}<.054
$$
of one of $v,-v$. If the two signs agree, take the radius $R$ ball at $p$ in the normal direction closer to $v$, and the one at $q$ in the normal direction closer to $-v$, allowing both directions of each normal line. They lie on opposite sides of $X$ and their centers are separated by at most $|d-2R|+2R(.054)<2R$. The open balls cannot overlap. If the signs differ, let $m_p,m_q$ be the two approximating units chosen from $v,-v$. For the common midpoint $c$ the vectors $c-p$ and $c-q$ are multiples of $m_p,m_q$, each multiple at least $-.30$. Positive definiteness and (2) give
$$
                m_p\cdot Ac>0,\qquad m_q\cdot Ac>0 ,
$$
contradicting $m_q=-m_p$.

To prove (3), suppose $f(s)<.60$. Then $f(r)<.60$ for $s_0\le r\le s$, and it is attained by a pair at every such $r$. At the endpoint found above follow a unit-speed geodesic of length $h>0$ in the direction of the tangent projection toward the other endpoint. The Euclidean chord to the fixed endpoint has initial derivative at most $-\eta$. Its second derivative is bounded above by $1/R+1/(.5966773-h)$, using the acceleration bound on the moving endpoint. Its intrinsic distance to the fixed endpoint drops by at most $h$ by the triangle inequality. Hence for small $h$ with $r-h\ge s_0$,
$$
                        f(r-h)\le f(r)-\eta h+3 h^2 .                  \tag{4}
$$
In fact the displayed second derivative bound is less than 6 for $h<.01$. Divide $[s_0,s]$ into equal steps and sum (4) backwards, then let their lengths tend to zero. This proves (3). No differentiability of the minimum function, uniqueness of geodesics or regularity of a cut locus is needed.

## Transfer to the new immersion

Write
$$
              C=\frac1{R-a}+\frac1b,\qquad
              L=\frac{1+a/R}{\sqrt{1-2aC}} .
$$
Along the immersed surface, the absolute signed distance to $X$ is bounded by $a$, and its second derivative on every unit-speed geodesic has magnitude at most $C$. The two-sided Taylor estimate gives a tangential gradient of norm at most $\sqrt{2aC}$. Thus for $2aC<1$ the nearest projection is a local diffeomorphism with inverse differential bounded by $L$, by the [normal projection argument](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md#a-neighborhood-and-a-curvature-test). It is a diffeomorphism by compactness, connectedness and simple connectivity of $X$. In particular $Y$ is embedded. These steps only need $a<R$ and $2aC<1$, including when $b>R$.

Every row satisfies $2aC<.006$ and the last three columns by direct substitution in (3) and the formulas for $C,L$. For example the bounds on $L$ can be checked by squaring, and $3.1415926<\pi<3.1415927$ suffices. In each case $f(\ell)>2(b+a)$. Any two sites of $Y$ at chord distance below $2b$ therefore project to a pair at intrinsic distance less than $\ell$ on $X$. Lifting a shortest path gives distance less than $\pi b$ on $Y$.

For clarity, if two distinct nearest points to a center $c$ existed at distance below $b$, let $\gamma$ be a minimizing unit-speed geodesic between them, of length $d<\pi b$. Then $u=|\gamma-c|^2-b^2$ satisfies $u''+u/b^2\ge0$ by the acceleration bound, $u'(0)=0$ and $u(0)<0$. Integration against the nonnegative sine kernel gives $u(d)\ge u(0)\cos(d/b)>u(0)$, which is impossible. This proves the reach bound.

## Diameter and both displacements

Use the [old diameter and marked half-chords](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md#constants-and-the-common-time). The nearest projection is equivariant and bijective, so each axial pair is matched to the corresponding pair and its half-chord differs by at most the indicated one-sided position bound. In every row
$$
 D_0<2.986436+2a_0<10b,\qquad
         .8964855613-a_0-a>.3(2.986436+2a_0).
$$
Continuity therefore supplies an interval of axial half-chords whose increase gives the required material displacement. Each image has inversion center zero, unique by compactness. The axial points are critical for radius on that surface, by the two fixing reflections. The positive critical values on the initial surface have measure zero by Sard's theorem. Choosing a value in the interval outside this set rules out congruence, giving positive unmarked displacement at that same time.