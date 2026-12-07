# A polar perturbation with fixed pole jets and the Gauss area of its negative ring

**Status: proved.**

Use the exact rational $R,p,\ell,a,\beta$ of [R1378](../results/R1378-a-regular-elliptic-polar-core-with-a-sign-changing-outer-ring.md). With $t=v^2$, consider
$$
 H_m(t)=t^m(1-t)^2,\qquad B_{m,b}=(1-t)^3\beta(t)+bH_m(t),\qquad
 \lambda(v)=\ell e^{B_{m,b}(t)}/(1+at).
$$
The case $m=0$ is R1378. For $m=3$, the identity $H_3=(1-t)^2-(1+t+t^2)(1-t)^3$ implements the perturbation by using the original four controls. The change of $\log\lambda$ is $O(t^3)$ at the pole. The expression for $K$ in R1378 gives $K_b-K_0=O(t^2)$ there, so both the value and the $t$-derivative of the pole curvature are preserved. All $b$ retain the stated rim radius and its outward slope.

## One negative ring and a larger common elliptic core

Use $p_b(t)=dr/ds=P_b(t)/(1+at)$ for the outward meridian slope. Then
$$
 \frac{dp_b}{dt}=-\frac{2Q_b(t)}{(1+at)^2},\qquad
 K=\frac4{\ell^2}e^{-2B_{m,b}}Q_b .
$$
For $m=3$ the changes in the numerators are
$$
 P_b-P_0=2bt^3(1+at)(1-t)(3-5t),\qquad
 Q_b-Q_0=-b(1+at)^2t^2(9-32t+25t^2).
$$
The [rational verifier](../computations/certify_polar_ring_gauss_mass.py) evaluates the endpoints of each affine parameter interval. For $0\le b\le .15$ it gives $P_b>.674$ and $(1+at-P_b)/t>.415$ with the quotient continued to $t=0$. Thus $0<p_b<1$ away from the pole and $p_b(0)=1$. Throughout $0\le t\le .9$ it gives $Q_b>.145$. For $.9\le t\le1$, both $\partial_bQ_b$ and $\partial_t\partial_bQ_b$ are negative, and $Q_{b_*}'<-1$, where $b_*=(1-p^2)/8$. At $1$, $Q_b(1)=a-2b(1+a)^2$ for both $m$. These signs prove the same classification as in R1378. Below $b_*$ the whole disk is elliptic. At $b_*$ the only zero is on the rim. Above $b_*$ there is one simple interior zero $t_*(b)$, with $Q_b<0$ between that zero and the rim.

For $0\le b\le .11$ the common core $v\le .984$ has $K>.018$. For $0\le b\le .15$ the common core $v\le .973$ has $K>.014$. Here the verifier encloses $Q_b$ below and $B_{m,b}$ above in Bernstein form through each stated $v^2$, uses $e^{-2B}\ge1-2B$ and $\ell<1.181$, and checks the resulting bounds by rational arithmetic. Over the wider interval $0\le b\le .50$ the verifier gives $P_b>.384$, $(1+at-P_b)/t>.205$ and $Q_b>.029$ for $t\le .87$ (the first two bounds hold through $t=1$). On $[.87,1]$ it verifies $\partial_bQ_b<0$, $\partial_t\partial_bQ_b<0$ and $Q_{b_*}'<0$. The same argument therefore gives exactly one negative outer ring above $b_*$ throughout the wider interval. Four Bernstein subintervals of the respective cores show that $K>.015$ for $0\le b\le .30$, $v\le .9545$, and for $0\le b\le .50$, $v\le .9455$. The perturbation of $\log\lambda$ is at most $b(27/3125)\cdot4=b(.03456)$, since $H_3$ is largest at $t=3/5$. The isometric core coordinates remain $w=v/v_c$ with conformal factor $v_c\lambda(v_c w)$.

## The finite amount of negative Gauss area

For any isometric immersion of this metric, write $M_-=\int_{\{K<0\}}(-K)\,dA$. It vanishes for $b\le b_*$. For $b>b_*$, $r_{ss}=-Kr$ and $dA=r\,ds\,dq$ on the actual material annulus imply
$$
 \frac{M_-}{2\pi}=p-p_b(t_*),\qquad
 \int_{\rm disk}|K|\,dA=2\pi(1-p)+2M_- .
$$
The signs of the curvature polynomial enclose the zero. The positive slope numerator in that enclosure, divided by $1+at$, then encloses the mass. Here the displayed decimals in the last two columns give strict rational bounds.

| $m$ | $b$ | Interval for $t_*$ | Interval for $M_-/(2\pi)$ |
|---|---|---|---|
| 0 | .102 | (.875106732, .875106734) | (.00625018, .00625020) |
| 0 | .11 | (.8502977378, .8502977385) | (.01004744, .01004746) |
| 3 | .102 | (.976512011, .976512013) | (.00108281, .00108283) |
| 3 | .11 | (.970433557, .970433559) | (.00181494, .00181497) |
| 3 | .15 | (.948243120, .948243123) | (.00703612, .00703615) |
| 3 | .30 | (.912081439, .912081442) | (.03539968, .03539971) |
| 3 | .50 | (.894651792, .894651795) | (.07876909, .07876913) |

For both $m$ the minimum slope on the negative interval is nonincreasing in $b$. For $m=0$ the partial derivative $\partial_b p_b=-4t(1-t)$ is nonpositive. In the $m=3$ case every such minimum lies in $t>.87$, where $\partial_b p_b=2t^3(1-t)(3-5t)<0$. Evaluating the larger parameter at the previous minimizer proves the assertion.

The onset is quadratic. Write $\epsilon=b-b_*>0$, $A=2(1+a)^2$ and $c=-Q_{b_*}'(1)>0$. The implicit function theorem at $(t,b)=(1,b_*)$ gives $1-t_*=(A/c)\epsilon+O(\epsilon^2)$. Uniformly between $t_*$ and $1$,
$$
 Q_b(t)=-A\epsilon+c(1-t)+O(\epsilon^2).
$$
Integrating $dp_b/dt$ across this interval gives
$$
 \frac{M_-}{2\pi}
 =\frac{A^2}{c(1+a)^2}\epsilon^2+O(\epsilon^3)
 =\frac{4(1+a)^2}{c}\epsilon^2+O(\epsilon^3).
$$
The coefficient is in $(19.3842,19.3843)$ for $m=0$ and $(2.47165,2.47167)$ for $m=3$.

Every bounded normal test $f$ on the unit sphere satisfies $|\int_{\{K<0\}}f(N)K\,dA|\le M_-\|f\|_\infty$ on an oriented isometric realization. This measures the contribution of the new ring to signed Gauss moments. For the rotational reference, the absolute rim meridian curvature is $|1-p^2-8b|/(R\sqrt{1-p^2})$, approximately $4.48$ at $b=.50$. A nonrotational realization must pay its own two principal curvatures. Controlling the full-circle Codazzi actions also requires the actual angular and mixed second forms. The results concern one designed metric at a time. Nonrotational endpoint matching, whole-body amplitude and reach require a closed realization.
