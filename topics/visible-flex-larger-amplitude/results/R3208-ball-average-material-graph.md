# R3208. Averaging the pullback along normal rays to remove the derivative of curvature

Use $P$ of R3116 with $X=F_0$ and $g_*=X^*e$. Keep the material scalar $h$ and the tangent label correction $V$ of R3188, allowing arbitrary time supports away from the two endpoints. Keep the **complete** degree-nineteen price of that paper, including both gradient squares. This gives a second way of turning those prices into a motion. The local tube test below uses only the two-jets of $P,h$ and a first derivative bound on $V$. It also permits a larger derivative of the tangent correction.

## Sufficient test

Write $a=P^*e$, $K=3.025$ and $e_0=2.035\cdot10^{-9}$. Use ordinary units except where ppb is indicated. Require
$$
 |h|\le H=10^{-7},\qquad |dh|_a\le10^{-5},\qquad
 \|\nabla_a^2h\|_{\rm op}\le .01,\qquad
 |V|\le 2\cdot10^{-8},\quad \|dV\|_{g_*}\le L=10^{-4}.
$$
Take $h,V$ continuous in time into spatial $C^2,C^1$, respectively, with both fields zero at the endpoints. Let
$$
 r=2\cdot10^{-7},\qquad b=H+r,\qquad m=1-Kb.
$$
At each center on the moving surface take $k\le K$ bounding both absolute principal curvatures at that center. Take $d,B$ bounding $|dh|_a$ and $\|\nabla_a^2h\|_{\rm op}$ respectively in the **intrinsic** closed ball of radius $r/m$ at the center. Use the global bounds above as additional caps. Require everywhere
$$
 \frac{1}{1-2.02\cdot10^{-9}}\left(
 \frac{k}{1-kH}+\frac{B+3.25K d}{m}
 \right)<3.02429.                                      \tag{1}
$$
A small finite collection of box bounds suffices if it covers these neighborhoods. For example a larger ambient chord neighborhood of radius $r/m$ on the same surface suffices in place of the intrinsic ball, and in coordinates the neighborhood can be enlarged using a lower stretch bound along all paths of this length.

For $g_*$-unit $\xi$, let $p$ bound the absolute value of
$$
 (a-g_*)(\xi,\xi)-2dX\xi\cdot dV\xi-2h T(\xi,\xi)+|dh\xi|^2-|dV\xi|^2 ,
$$
with $T$ the signed triple product of R3188, using its orientation. There exists a continuous spatially $C^2$ motion starting at $X$ with both R3116 endpoints, the same terminal displacement witnesses and reach $>.330655>D_0/10$. Its whole-time relative Gram error is bounded by
$$
 \frac{p+2HK(1+e_0)e_0+H^2K^2(1+e_0)+6.2\cdot10^{-14}}
 {(1-L)^2-2\cdot10^{-14}} .                            \tag{2}
$$
In particular a verified full-motion $p\le .00984$ ppb would suffice for the $.01$ ppb goal. The assumptions, especially this small price, have not been verified for the experimental coefficients.

## The averaging calculation

At a fixed time use the signed distance $\rho$ and nearest point $\pi$ onto $P$, defined in its open tube. Identify $h$ with its scalar on the image. Define
$$
 f=h\circ\pi,\qquad A(y)=(\nabla_a h)(\pi y),\qquad E(y)=\nabla f(y)-A(y),
$$
where the intrinsic gradient is lifted to its ambient tangent vector. At $y$ with $|\rho(y)|\le b$, the projection differential is the tangent projection followed by $(I-\rho(y)S)^{-1}$, in the sign convention $dn=-S$. Hence
$$
 \|D\pi\|\le m^{-1},\qquad |E|\le Kb\,d/m,\qquad
 \|DA\|\le(B+K d)/m.                                  \tag{3}
$$
The last inequality differentiates the lifted tangent gradient. Its tangential derivative uses the intrinsic Hessian and the normal part is bounded by the second form times the gradient. No derivative of $S$ occurs. In these estimates the bounds $d,B$ need only cover the projected points being used.

For $z=x+\lambda n(x)$ with $x$ on $P$ and $|\lambda|\le H$, average over a three-dimensional ball,
$$
 \eta(z)=\frac{1}{|B_r|}\int_{B_r}f(z+u)\,du .
$$
The same definition applies on an open neighborhood of these $z$. All projected segments $\pi(z+tu)$, $0\le t\le1$, have length at most $r/m$ by (3), so the local constants in (1) suffice. In particular $|\eta|\le H$. The function $\eta$ is $C^2$. Indeed $\nabla f$ is continuous, and the directional derivative of its average against the indicator of the ball is the boundary integral with factor $\nu\cdot w$ for direction $w$ and outward unit normal $\nu$. This follows by smooth approximation of the continuous integrand on a larger compact tube and uniform convergence of both integrals. For the $A$ part directly average $DA$. For the $E$ part use the boundary formula. For every unit $w$ the surface integral of $|\nu\cdot w|$ divided by $|B_r|$ is $3/(2r)$. Consequently
$$
 \|D^2\eta(z)\|
 \le \frac{B+K d}{m}+\frac{3}{2r}\frac{K b\,d}{m}
 = \frac{B+3.25K d}{m}.
$$
The first-order errors have stronger bounds. By (3) and by subtracting the mean-zero linear term $A(z)\cdot u$ before integrating,
$$
 \begin{aligned}
 |\nabla\eta(z)-A(z)| &\le ((B+K d)r+K b\,d)/m <2.02\cdot10^{-9}=\epsilon,\\
 |\eta(z)-h(x)| &\le ((B+K d)r^2/2+K b\,d r)/m <2.03\cdot10^{-16}=\delta .
 \end{aligned}                                         \tag{4}
$$
For the second row integrate the derivative of $f$ along the segment from $z$ to $z+u$, separating $A(z+tu)-A(z)$ and $E(z+tu)$. Here $f(z)=h(x)$ for all these centers. Both strict numerical comparisons use the global bounds. The vanishing of the **normal** component of $A(z)$ makes $|\nabla\eta(z)\cdot n(x)|<\epsilon$ even if the tangential gradient is larger.

## Image, differential and labels

On every normal ray the equation $\lambda=\eta(x+\lambda n(x))$ has a unique solution in $[-H,H]$ by (4). The image $Y=x+\lambda n$ is the regular level $\rho-\eta=0$ there. At that solution the gradient of the defining function has norm at least $1-\epsilon$, and the signed-distance Hessian has norm at most $k/(1-kH)$. The level-set formula gives (1) as a bound on curvature. The normal changes from $n$ by less than $.000021$ by (4). Together with the position change at most $H$, this leaves positive the R3116 weighted support at $.3308$. For example adding $.000001+.000021(1.99+2\cdot.3308)$ to the R3116 loss still leaves it below $.11476$. The same two-sided offset argument gives the stated reach.

Differentiating the scalar equation along $P$ gives
$$
 d\lambda(w)=\frac{\nabla\eta(Y)\cdot (I-\lambda S)w}
 {1-\nabla\eta(Y)\cdot n},\qquad
 |d\lambda-dh|_a\le
 \frac{\epsilon(1+KH+d)+KH d}{1-\epsilon}<2.03\cdot10^{-9}=\gamma .
$$
Thus for $g_*$-unit directions the true squared speed of this position in ray labels differs from that of $P+hn$ by at most
$$
 (1+e_0)\big(2K(1+KH)\delta+(2d+\gamma)\gamma\big)
 <4.2\cdot10^{-14}.                                   \tag{5}
$$
Here one compares the two squared first forms $|(I-\lambda S)w|^2+|d\lambda(w)|^2$ and its analogue with $h$. Discarding both gradient squares separately would give a much weaker bound.

For completeness the averaged function and its first two spatial derivatives are continuous with the time parameter on a common neighborhood in the moving tube. The projection and its first derivative are continuous there by the normal inverse formula, and the ball and sphere integrals are over fixed compact sets in the translation variable. The signed distance is likewise spatially $C^2$ and continuous in that topology. Parametrize the level using the R3087 centered distance differences instead of the exact normal in the ray equation for the level. These directions converge to the unit normal in spatial $C^1$ and have spatial $C^2$ regularity. Transversality gives uniform convergence of the resulting maps to the ray maps in $C^1$. They cover the same level since they are close local diffeomorphisms of degree one after nearest projection to $P$. They preserve $P$ exactly where $h$ vanishes identically. Their error in (5) can use the strict margin there.

Finally follow R3188 for the inverse change of material labels, keeping the gradient square of $V$. In its projection bound take $m_V=2\cdot10^{-8}$ and $h_0=K m_V^2/2$. The increase to $L=10^{-4}$ still gives
$$
 \left(Km_V+\frac{(1+L)Km_V}{1-Kh_0}\right)^2
 +(1+L)^2((1-Kh_0)^{-2}-1)<1.9\cdot10^{-14}.
$$
Use $2\cdot10^{-14}$ including the approximation of the projection by spatially $C^2$ labels. The two remaining charges in (2) are the area normalization of $T$ and the term $h^2|Sw|^2$ from R3188. This proves (2) for the actual relabeled motion without any hypothesis on spatial third derivatives.

