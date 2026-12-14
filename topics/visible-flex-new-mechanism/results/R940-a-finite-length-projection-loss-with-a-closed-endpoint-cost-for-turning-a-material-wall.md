# A finite length projection loss with a closed endpoint cost for turning a material wall

**Proved.** Let a spatially $C^2$ surface in three-space have both principal curvatures bounded in absolute value by $1/R$. Fix a constant unit vector $e$. On a unit speed path let $T,P$ be an orthonormal parallel frame of its tangent planes. The path need not be a geodesic, and the frame need not follow the path tangent. Set $x=T\cdot e$, $y=P\cdot e$. For any length $Rt$ along the path,
$$
 \int_0^{Rt}(1-x)\,ds\ \ge\ R\,V(t,x(0),y(0)).                              \tag{1}
$$
For $\theta=\arccos(\max(x,0))$, $G(\theta)=\theta-\sin\theta$, the explicit function is
$$
 \begin{aligned}
 V(t,x,y)&=G(\theta)-G((\theta-t)_+)+\rho(t)A(|y|),\\
 A(y)&=4-\pi+z^3-5z+4\arctan z,\qquad
       y=(1-z^2)\sqrt{1+z^2},\quad 0\le z\le1,\\
 \rho(t)&=
 \begin{cases}
 .58r-.05r^2-.018r^3,\qquad r=1-\cos t,& 0\le t\le\pi/2,\\
 \tanh(.58(t-\pi/2)+\operatorname{atanh}(.512)),&t\ge\pi/2 .
 \end{cases}
 \end{aligned}                                                               \tag{2}
$$
In particular $A(1)=4-\pi$, and $A(y)=y^2/4+O(y^3)$ near zero.

For a geodesic take $T$ to be its tangent. Apply (1) to two disjoint legs measured from its ends, using the forward tangent for both endpoint evaluations, since the frame can be followed backwards. For length $L$, endpoints $p_0,p_1$ and $R(t_0+t_1)\le L$, this yields
$$
           L\ge e\cdot(p_1-p_0)+R\sum_{i=0}^1 V(t_i,x_i,y_i).                \tag{3}
$$
Thus one can test a common metric by using **any** direction $e$ in another pose, with the initial geodesic length and its two incoming frame directions known from the material metric.

More generally use one parallel frame starting at each endpoint with $T$ initialized to the forward path tangent there. Let $\mathcal D$ be the sum over the two legs of the integrals of $|\gamma'-T|$. Then (3) holds with $L+\mathcal D$ on the left. If $k_g$ is the known geodesic curvature of the path, the integrand from either end is $2|\sin(\int k_g/2)|$ with the integral taken from that end. This gives a quantitative alternative when changing an initial geodesic seam to a nongeodesic one. The comparison uses a genuine intrinsic length and intrinsic directions or the separate parallel-frame cost. A small Gram bound alone is not used here to identify geodesics.

## Proof of (1)

Measure arclength in units of $R$. Parallel transport and the principal curvature bound give
$$
            \dot x^2+\dot y^2\le 1-x^2-y^2 .                                \tag{4}
$$
Indeed the two derivatives of the frame are normal with the sum of squared coefficients at most one. We construct a subsolution for (4).

For $0<y<1$, define
$$
 f(y)=\min_{0\le x<\sqrt{1-y^2}}
          \frac{(1-x)y}{\sqrt{(1-x^2)(1-x^2-y^2)}} .
$$
Differentiation gives the unique minimizer $u$ determined by $y^2=(1-u)^2(1+u)$ and
$$
            f(y)=\frac{1-u}{\sqrt{u(1+u)}}.
$$
This is increasing, and its primitive vanishing at zero is $A$ in (2) by substitution $z=\sqrt u$. Moreover
$$
                   A(y)\le(4-\pi)(1-\sqrt{1-y^2}).                          \tag{5}
$$
To see this, the ratio of the two derivatives $f(y)\sqrt{1-y^2}/y$ is $\sqrt{1+u-u^2}/(1+u)$, nondecreasing in $y$. Thus the ratio of the primitives is bounded by its endpoint value.

Now suppose $0\le x<1$, and write $h=\sin(\min(t,\pi/2))$ and
$$
          B=\cos((\theta-t)_+)-\cos\theta .
$$
We have $B\ge h(1-x)$. For $0\le t<\theta$ use the ratio
$$
    \frac{B}{1-x}=
         \frac{\sin(t/2)\sin(\theta-t/2)}{\sin^2(\theta/2)} .
$$
Its derivative with respect to $\theta$ has the sign of $\sin((t-\theta)/2)$, so the minimum up to $\pi/2$ occurs at $\pi/2$. For $t\ge\theta$ the assertion follows from $B=1-x$.

Let $0\le a\le h$. With $\xi^2=1-x^2-y^2$, the definition of $f$ gives
$$
  \xi^2\left(\frac{B^2}{1-x^2}+a^2 f(|y|)^2\right)
     \le B^2-\frac{y^2}{1-x^2}\big(B^2-a^2(1-x)^2\big).
$$
Consequently the difference between $B$ and the square root of the left hand side is at least
$$
 \frac{y^2}{2(1+x)}\left(h-\frac{a^2}{h}\right)
       \ge \frac{A(|y|)}{2(4-\pi)}\left(h-\frac{a^2}{h}\right),               \tag{6}
$$
interpreted by continuity at $h=0$. The last step uses $x\le\sqrt{1-y^2}$ and (5).

The function $a=\rho(t)$ in (2) has $0\le a\le h$ and
$$
                    a'\le .58(h-a^2/h)
$$
almost everywhere. For the polynomial part use $0\le r\le1$, $h^2=r(2-r)$, $r'=h$. The required inequality reduces to
$$
 (.10+.054r)(2-r)-.58(.58-.05r-.018r^2)^2\ge0,
$$
which holds by concavity and positivity at both endpoints. For the second part the differential inequality is an equality. Since $.58<1/(2(4-\pi))$, (6) yields
$$
                     V_t+\xi|\nabla_{x,y}V|\le1-x .
$$
Here the $x$ derivative of the first two terms of $V$ is $-B/\sqrt{1-x^2}$, and their $t$ derivative is $1-x-B$. For $x<0$ the spatial derivative in $x$ vanishes and the inequality follows from the case $x=0$.

For the endpoint $|y|=1$ first use $A((1-\epsilon)|y|)$ in place of $A(|y|)$ throughout the subsolution. Its derivative is no larger in absolute value, and (6) still suffices. These regularized functions are Lipschitz, including at $x=1$ by the displayed derivative bound. Follow the remaining time variable from $t$ down to zero. The chain rule along the path and (4) bound the rate of decrease of the regularized $V$ by $1-x$. At times spent on $x=0$ the derivative of $x$ vanishes almost everywhere there. Since $V(0,x,y)=0$, integration and then $\epsilon\downarrow0$ prove (1).

## Required initial widths for two actual turning profiles

Consider the [two clocks on a reverse and a forward bend](./R940-smooth-saddle-shoulders-on-a-moving-wall-including-its-straight-intervals-and-fixed-inflections.md). We price the transverse path over their junction. Use a forward turn of angle $\pi$ initially and $\beta$ finally, with fixed neutral arclength $a\pi$. Increase the preceding reverse angle by $\pi-\beta$, so the total turn remains unchanged. At the neutral junction use the paired opposite label from the **initial** pose. It lies $2(\pi-\beta)$ units into the opposite forward arc in the final pose by the clock $\ell=s-2\theta(s)$. Assume the indicated circular pieces here, or use the displacement and tangent limits of their smoothings. The final neutral curvature is $k=\beta/(a\pi)$ on the forward arc, and the opposite curvature in its own arclength is $k/(1-2k)$. Both lengths below put the paired mark strictly inside that arc.

Take $e$ to be the horizontal tangent at the **opposite final mark**, oriented forward. If the tested path has both endpoint tangents vertical, then
$$
 \delta=\frac{2(\pi-\beta)k}{1-2k},\qquad
       e\cdot(p_1-p_0)=\frac{\sin\delta}{k},\qquad
       x_0=x_1=0,\quad |y_0|=\cos\delta,\quad |y_1|=1 .                      \tag{7}
$$
Indeed the neutral starting mark is at distance $1/k$ from the common bend center, and the tangent at the opposite mark is perpendicular to that mark's radius. The normal planes of the vertical walls have horizontal tangents separated by angle $\delta$. The choice of $e$ retains both a large projected chord and the full second endpoint cost.

Two sets of dimensions give the following strict bounds for an initial transverse **geodesic** with an exact common metric in the final pose. The same bounds apply to any path length plus its parallel-frame cost in the final pose if $L\ge6.5R$ so the final pair of legs below fits. For shorter paths use the actual available leg lengths in (1).

| Reverse angle magnitude initially | $a$ | $\beta$ | Lower $R$ | $e\cdot(p_1-p_0)$ exceeds | $A(|y_0|)$ exceeds | Necessary $L$ exceeds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2.15 | 3.05 | 1.5 | .97 | 4.3459 | .2240 | 6.428 |
| 1.85 | 3.025 | 1.45 | .99 | 4.4333 | .2272 | 6.561 |

For reproducible bounds, use $3.14159265358979<\pi<3.14159265358980$. Substitution into (7) puts the two angles in $(.74823526,.74823527)$ and $(.74290210,.74290212)$. Taylor bounds for sine and cosine through degrees 15 and 16 with the next term suffice. Invert $y^2=(1-u)^2(1+u)$ by bisection to width $10^{-8}$ and use $z=\sqrt u$. For $\arctan z$ evaluate $\pi/4-\arctan((1-z)/(1+z))$ by the alternating series through degree 15 with next-term error. For times $(1.8,2.5,3.8,4)$ the lower bounds for $\rho$ are $(.6033,.8020,.9525,.9621)$ by (2), using for example $\exp(2\cdot .58(t-\pi/2))$ truncated below at order 20 in the positive exponential series. First apply (3) at $(1.8,2.5)$ since the chord already suffices for these lengths. This gives $L>6.25,6.38$ respectively. Next apply it at $(2.5,3.8)$, giving $L>6.42,6.55$. Finally use $(2.5,4)$ to get the last column. Small changes of the pose and endpoint data preserve slightly weakened strict bounds by continuity.

In particular for a proposed true transverse material geodesic of length $\pi+2(W-Z)$ consisting initially of a unit semicircle and two vertical runs, the first case needs $W-Z>1.643$ and the second $W-Z>1.709$. In the latter case a total height parameter $W=1.65$ cannot suffice even as $Z$ tends to zero. If the geodesic is replaced by a different intrinsic route one must account either for its extra length or for the parallel-frame term. This is a constraint on an extended initial metric as well as on the position of the hard wall edges. It does not rule out releasing the old transverse metric, and supplies no upper estimate for the width that could be filled with a common metric.
