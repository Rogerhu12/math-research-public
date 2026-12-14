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

## A larger cone from a monotone vertical field

**Proved.** The same conclusions about embedding, projection and reach hold in (1) with
$$
                   a=.001764,\qquad .298645\le b\le .30.                \tag{5}
$$
The bound on $a$ is one-sided and applies to every time. The initial diameter and both displacements follow under the same symmetry and continuity assumptions as above if the initial and terminal one-sided bounds $a_0,a_1$ also satisfy
$$
          2.986436+2a_0\le10b,\qquad 1.6 a_0+a_1\le.00055476 .
$$
For example one can use $b=.29866$, $a_0=.000080$, $a_1=.000425$, keeping (5) at intermediate times. For $b=.299$ the choice $a_0=a_1=.000212$ works. The diameter test by itself even permits $a_0=.001764$ when $b=.299$. These statements follow from the equivariant projection and marked half-chords above.

Here is a more general tube test, independent of any reference surface. For a compact connected boundaryless $C^2$ immersion $Y$ with continuous unit normal $M$, take
$$
   V(x,y,z)=(x,y,w(z)),\qquad
   w(z)=(z-c)_+-(-z-c)_+,\qquad c=.8754462 .
$$
If the curvatures have magnitudes at most $1/b$ and $M\cdot V(Y-bM)>0$ throughout, then $Y$ is an embedded sphere of reach at least $b$. In fact approximate $w$ uniformly on the bounded range in question by smooth strictly increasing odd functions with bounded derivative and derivative bounded below by a positive constant. Convolution with a smooth even nonnegative kernel of unit integral followed by addition of $\epsilon z$ suffices. The support inequality persists by compactness. For the smooth field, squared radius increases strictly from zero to infinity along every nonstationary integral curve, by upper and positive lower linear bounds for the radial velocity. The unit sphere is thus a smooth global section of this flow on punctured space. On every parallel $Y+sM$, $|s|<b$, the normal dot product with the field is positive by monotonicity. The [proof with the linear flow](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-transversality-criterion) applies literally with that smooth flow in place of the matrix exponential. Each parallel is a single graph, and at fixed flow line the derivative of the flow parameter with respect to $s$ is the reciprocal of that positive dot product. This proves the test.

### A quantitative transfer inequality

Write $r=.30$, $q=.1536$. The interval calculation below verifies, on the entire original motion, that for every unit vector $m$ with $|m-N|\le q$,
$$
          m\cdot V(X-rm)> r (q^2-|m-N|^2).                             \tag{6}
$$
In particular a sufficient tube test with arbitrary point matches to that motion, at any $0<b\le .30$, is
$$
       |Y-X|+r|M-N|^2\le rq^2=.007077888,\qquad |k_i(Y)|\le 1/b .
$$
Indeed $V$ is 1-Lipschitz and monotone. Thus (6) gives strict positivity at $Y-rM$ and hence at $Y-bM$.

For (5) one can also use the following sharper normal estimate from a one-sided distance alone. Let $d$ be signed distance to the old image. First the elementary two-sided Taylor estimate above gives $|\nabla_Y d|^2\le 2aC<.024$ and establishes the projection diffeomorphism, so choose $M$ with $M\cdot N>0$. Put $y=|d|$ at the point under consideration and use its nearest old point $X$. Then
$$
 |M-N|^2\le H(y)
   =\frac{2(a-y)}{R-y}\left(1+\frac{2R-a-y}{2b}\right).                \tag{7}
$$
To prove this, use the old empty tangent ball of radius $R$ centered at $O=X\pm RN$ on the side of the new point. Choose either side if $d=0$. Every new point lies at distance at least $R-a$ from $O$. The point in question is at distance $R-y$. If the two normals agree we are done. Otherwise follow a unit geodesic of the new surface initially in the direction of fastest approach to $O$. Denote its distance to $O$ by $u$, and put $v=\sqrt{1-u'^2}$. Initially $u'<0$ and $v=M\cdot N$. On the interval of decrease, while $v>0$, the bound on acceleration and its orthogonality to the velocity give
$$
      u''\le \frac{v^2}{u}+\frac{v}{b},\qquad
      \frac{d}{ds}\left(uv+\frac{u^2}{2b}\right)
               =u'\left(v+\frac{u}{b}-\frac{uu''}{v}\right)\le0 .
$$
One can avoid division at $v=0$. The nonnegative function $v$ is the norm of the component of the unit radial vector perpendicular to the velocity, hence locally Lipschitz. Its derivative vanishes almost everywhere on its zero set, where the derivative of the displayed expression is $uu'/b<0$. Thus the displayed monotonicity holds on the full interval of decrease, even if $v$ vanishes. Stop at the first $u'=0$. If there is none, take a sequence tending to infinite arclength with $u'\to0$, which exists by bounded decrease and completeness. In either case the initial value is at least $(R-a)+(R-a)^2/(2b)$. Substitution of $u(0)=R-y$ and $v(0)=1-|M-N|^2/2$ proves (7).

For (5), $H(0)<.023587<q^2$. Differentiation gives $H'(y)\le-2(R-a)/R^2<-6$ on $[0,a]$. Hence $y+rH(y)\le rH(0)<rq^2$. This verifies the quantitative transfer test with nearest matches.

### Verification over the full position and time cells

Write $t=X_z-rN_z$ and let $h$ denote horizontal components. Set $m=N+u$ and let $\lambda$ be a secant slope of $w$ from $t$ to $t-ru_z$. A zero increment allows any local slope. Then
$$
 m\cdot V(X-rm)=N\cdot V(X-rN)+u\cdot T-r(|u_h|^2+\lambda u_z^2),
 \qquad T=(X_h-2rN_h,w(t)-r\lambda N_z).
$$
As $u\cdot N=-|u|^2/2$, (6) follows from
$$
 N\cdot V(X-rN)-rq^2 >
          q |T\times N|+\tfrac12 q^2(T\cdot N)_+ .                    \tag{8}
$$
Check (8) at $\lambda=0$ when $|t|<c-rq$, at $\lambda=1$ when $|t|>c+rq$, and at both endpoints of $[0,1]$ otherwise. The right side is convex in $\lambda$.

The [interval script](../scripts/r940_strict_transversality_on_a_wider_cone_by_an_odd_vertical_support_field_with_one_break.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/e244a5932298af5f47514db4fa26bb06e8f1d719/.github/workflows/angular-projection-at-seventeen-spheres.yml) of e244a5932298af5f47514db4fa26bb06e8f1d719 reproduce [run 49362281739](https://github.com/Rogerhu12/math-research-public/actions/runs/49362281739), job 151912370828. Archive 16796861396 has SHA-256 935a70091bd53c348e6cfbcfcc2c46c16f641e25a5585d5d1b54a9226f55e0a4. The numerical search only suggests the constants. The verification uses the [previous full physical box enclosures](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#interval-verification-of-4) from 347a16113ba2d21eafa954b9afe782ab35f6e730, including polar cancellation. It replaces their test by (8), encloses $w$ by monotonicity at the endpoints, and takes the norm of the componentwise absolute upper bounds on $T\times N$. Coordinate mirrors and exchange of horizontal axes preserve (6). Both portions completed at depth at most four with no angular subdivision and no unresolved boxes.

| Portion | Original boxes | Accepted leaves | SHA-256 of sorted-key output |
|---|---:|---:|---|
| 28 cubics | 470400 | 670807 | ddde4d82cd7d0b4696fd680fdb932552ecb277c112da849a74210ae5c5511474 |
| 43 affine links | 1052640 | 1352825 | 4141af06df74f1624dce07f47992f461a9e171ffaf8cffcb9786acf9ad02b4eb |
