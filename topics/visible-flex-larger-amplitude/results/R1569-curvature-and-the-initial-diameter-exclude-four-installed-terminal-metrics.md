# Four physical flat tails exceed the curvature allowed by the initial diameter

The four radial tensors in the [R1563 physical terminal experiments](../notes/2026-12-10-r1563-spatial-annuli-and-terminal-budgets.md) give a quantitative obstruction before any angular height or shooting parameter is chosen. Suppose an embedded, closed initial $C^2$ surface realizes one of those tensors on the specified annulus, and its outer flat disk collar includes the installed horizontal Euclidean circle of radius $R=1.425$ with a common vertical normal. Write $D$ for the true Euclidean diameter of the entire initial surface and $\tau$ for its reach. Then
$$
                    \frac{\tau}{D}<0.087 .
$$
The curvature comes from the prescribed first fundamental form. The claim therefore covers any isometric realization that retains the indicated circle installation. This excludes the required $0.1$ ratio for these four physical inputs, independently of their finite shooting errors. The proof uses two radii in one cell.

## Curvature and the two interior tangent balls

Write the metric as $g=(1+w(r)^2)dr^2+r^2dq^2$ and $\nu=w/\sqrt{1+w^2}$. Meridian arclength is $ds=dr\,\sqrt{1+w^2}$. Differentiating $r_s^2=1-\nu^2$ gives
$$
                   K_g=-r_{ss}/r=\frac{(\nu^2)_r}{2r}.
$$
For $r_0<r_1\le R$ with $\Delta=\nu(r_1)^2-\nu(r_0)^2>0$, a point of this interval has
$$
       K_g\ge\frac{\Delta}{r_1^2-r_0^2}.
$$
The Gauss equation at a $C^2$ isometric immersion of this smooth annular metric gives $|\kappa_i|\ge\sqrt{K_g}$ for at least one principal curvature there. Each embedded $C^2$ surface of positive reach has $|\kappa_i|\le1/\tau$. Both facts apply to the initial surface alone.

The two interior tangent balls of any radius $0<t<\tau$ based at antipodes of the flat circle have centers separated by $2R$. The two open balls lie in the enclosed region and its closure has diameter $D$ (a maximizing pair can only be on its boundary). Taking the two extremal points in the line of centers by a limit gives $D\ge 2R+2t$. Let $t$ increase to $\tau$. This is the two-ball argument of R1454, applied only at this installed flat circle. Consequently, if $r_0/r_1=\exp(-\eta h/2)$,
$$
 \frac{\tau}{D}
 \le \frac{1}{2+2R/\tau}
 \le \frac{1}{2+2\sqrt{\Delta/(1-e^{-\eta h})}}
 < \frac{1}{2+2\sqrt{\Delta/(\eta h)}} .
$$

## The two exact endpoint evaluations

The [literal terminal profile](../scripts/r1511-explicit-outer/alternating_physical_tail.py) has $c_n=2^{-n}c$, $h=\log(R/r_j)/[(N+n)^2(2+3\eta)\sum_{k=N}^\infty k^{-2}]$. In its third leg the logarithmic slope interpolates between $\log(c_n h/a)$ and $\log(c_n b/h)$ over a $\log r$ width $\eta h$. The selector equals $1/2$ at its midpoint and $1$ at its endpoint. Taking the two radii there gives
$$
 w_0=c_n\sqrt{b/a},\qquad w_1=c_n b/h,\qquad
 \Delta=\frac{w_1^2}{1+w_1^2}-\frac{w_0^2}{1+w_0^2}.
$$
Only these two values are used, so the endpoint estimate also applies to any smooth selector with the same midpoint and endpoint values. Here all displayed input decimals denote the exact stated physical parameters. The bounds have strict margins which also cover their binary64 representations.

* Words 0 and 1 have $r_j=.91,c=.012,a=b=.78,\eta=.8,N=1$. Choose $n=3$. The estimates $\log(285/182)<.45$ and $\pi^2/6>1.64$ give $h<.004$. Hence $w_0=.0015$, $w_1>.2925$, and $\Delta>.077$. In particular $\eta h<.0032$.
* Words 2 and 3 have $r_j=.99,c=.018,a=.63,b=.68,\eta=1.2,N=2$. Choose $n=2$. Now $\log(95/66)<.37$ and $\pi^2/6-1>.64$ give $h<.0065$. Thus $w_0<.0047$, $w_1>.4707$, $\Delta>.180$ and $\eta h<.0078$.

For the logarithmic inequalities it suffices to use $e^u>1+u+u^2/2+u^3/6$ at the indicated positive $u$; for the sums, $\pi>3.14$ suffices. Squaring the positive rational bounds in the final display of the preceding section gives the stated ratio in both cases.

The terminal proof of R1563 concerns the existence of finite-order formal jets. Its free parameters include many other metrics. The present obstruction applies to the two specific numerical tails (each shared by two of the four original words) and their fixed circle of known size. The calculation gives no numerical lower bound on relative $C^0$ Gram error, which does not directly control derivatives of the metric. The later four physical $2/5$ terminal tensors and the associated linear programs are different inputs; their full budget is recorded [separately](../notes/2026-12-10-r1569-primary-phase-controlled-physical-bridges.md).
