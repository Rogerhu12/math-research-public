# R1874. The aligned large disks fail the near-isometry test at every positive height

Keep precisely the initial hard pieces, the initial positive ordered geodesic and the terminal registrations in [R1857](R1857-one-initial-mirror-geodesic-rules-out-every-positive-final-height-of-the-aligned-large-saddles.md). In particular the full disk radius is $6/5$. Let $r=D_0/10$ and assume both closed embedded $C^2$ images have reach at least $r$. The terminal upper center height $H>0$ is free. Then it is impossible that the ratio of terminal to initial speeds lies in $[K^{-1},K]$ for every nonzero material tangent, where
$$
 K=1.000003.
$$
Thus even common-metric operator errors of one part per million at the two ends are excluded. This includes the case of component errors at most one part per million in a common orthonormal frame, by the two-dimensional operator bound and $\sqrt{(1+2\cdot10^{-6})/(1-2\cdot10^{-6})}<K$. A component test in an arbitrary oblique basis needs a separate conversion. Neither derivatives of the metric error nor terminal symmetry are assumed.

## Uniform bounds from the initial and terminal hard data

Let $L$ be the true initial arc length. The verified initial calibration of R1857 uses no terminal metric. Combining its first two, third, and last two radius intervals gives
$$
 L-1.51r <
 \begin{cases}
 6.043368 & .903<r<.95,\\
 6.185185 & .95\le r<.975,\\
 6.332118 & .975\le r\le1 .
 \end{cases}                                                     \tag{1}
$$
In particular $L<7.843$.

The auxiliary marked pair on the negative $y$ side used in R1857 still excludes $0<H\le1.8$. Its intrinsic distance would be below $\pi r$ at the end and above $3.7$ at the start, whereas $\pi r K<3.7$. The actual opposite tangent balls then give exactly the same bound
$$
 H>1.0899+1.988r+\sqrt{4r^2-1.197^2}.
$$
These steps need only the two separate reach bounds and the given orientation of the hard pieces. Consequently $H>4.23$ for all $r$, $H>4.45$ for $r\ge.95$, and $H>4.56$ for $r\ge.975$. Denote the terminal endpoint chord of the positive-$x$ geodesic by $d$. Its horizontal projection has magnitude in $(3.132,3.133)$ and its upward projection is greater than $H+1.1599$. Direct squaring gives
$$
 d>6.22,\quad d>6.42\ \text{if }r\ge.95,\quad
 d>6.51\ \text{if }r\ge.975 .                                   \tag{2}
$$
The two terminal launch angles $\beta_0,\beta_1$ measured into the arc from the respective chord directions satisfy
$$
 \frac{\pi}{2}<\beta_0<\frac{\pi}{2}+\frac{3.133}{5.3899}<2.16,\qquad
 3.416<\beta_0+\beta_1=\pi+\arctan(\sqrt2/5)<3.425.
$$
This uses the two actual hard tangents, as in R1862. In particular $1.256<\beta_1<1.855$.

## Comparison arcs in place of a transported geodesic

On each end of the initial geodesic continue backwards a length $h$ into its true hard patch, and use the forward length $b$ of the table. Both continuations are geodesic. The first is a straight line in the planar plate and the second is the radial symmetry line of the initial disk. The marked hard intervals at the end still have unit speed, with curvature bounded by $c/r$. The two forward intervals are disjoint since $KL\ge d>6.22$.

| Start | $h/r$ | $b/r$ | $c$ | $e/r$ upper bound | angle loss $\epsilon$ |
|---|---:|---:|---:|---:|---:|
| belt | .040 | 2.2 | 0 | .000056 | .058 |
| disk | .025 | 1.9 | 1 | .000038 | .065 |

For clarity, apply the short-arc energy estimate of [R1862](R1862-short-geodesic-energy-excludes-near-isometry-on-the-aligned-raised-shoulder.md) on $[-h,b]$ with length $l=h+b$. The initial unit geodesic is minimizing since $l<\pi r$. If $Z$ is its terminal image and $\gamma$ the terminal minimizer with the same ends and constant speed $v$, then $K^{-1}\le v\le K$ and
$$
 \int |Z'-\gamma'|^2\le e=\frac{(K^2-K^{-2})l}{1-(Kl/(\pi r))^2}.
$$
The table follows using $\pi>3.1415$ and $K^2-K^{-2}<.000012$. Comparing the hard tangent at zero to the terminal minimizer's tangent by averaging over the hard interval gives Euclidean unit-vector difference at most
$$
 (K+c)h/(2r)+\sqrt{Ke/h}<2\sin(\epsilon/2)
$$
in each row. Furthermore $|\gamma(0)-Z(0)|\le\sqrt{he}$ and $\gamma(b)=Z(b)$.

Put $\theta_i=\beta_i-\epsilon_i$. The bounds above imply $0<r\theta_i<b_i/K$. A minimizer's tangent turns by at most $vs/r$ from zero to $s$. Integrating the projection along the respective chord direction gives at most $vb_i-r(\theta_i-\sin\theta_i)$ for the comparison arc. Combining the two terminal free arcs with the trivial speed bound on the remainder, and using $\sum_i\sqrt{h_i e_i}<.0025r$, gives
$$
 KL-d>r(3.416-.123-.0025-\sin\theta_0-\sin\theta_1).
$$

If $d\le6.65$, then $\beta_0>\pi/2+\arcsin(3.132/6.65)$. Using $\arcsin x\ge x+x^3/6$ gives $\theta_0>1.999$ and hence $\sin\theta_0<.912$ by the cosine Taylor bound at $1.999-\pi/2$. Thus $KL-d>1.378r$. Since $(K-1)L<.000024$, we get
$$
 L-1.51r>d-.132r-.000024.
$$
By (2) this is above each corresponding entry of (1). If $d>6.65$ use both sines at most one. Then $KL-d>1.29r$ and $L-1.51r>6.65-.22-.000024>6.332118$. Both cases contradict the initial calibration.

This uses the original R1857 rational certificate with no second search. A different initial incidence, a failure of polar ordering, a change in the material registration or a smaller disk requires fresh estimates.
