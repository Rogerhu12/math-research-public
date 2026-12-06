# From a true polar Dirichlet graph to the bridge trial conormal

This calculation is for the prescribed physical R487 regular cap and its *actual full Dirichlet trace* on the signed center branch $d_0<0$. It retains the discrepancy between the raw bridge normal derivative $p_b$ and the full R484 cap derivative $p_c$. Its resulting extra cost can be added to the genuine cap energy price before meridional transport. A pointwise cap derivative residual alone would not control the mixed conormal coefficient.

Use the true outward cap clock at either end. The complex coefficient norm is $\sum_j 1.01^j |v_j|$ for the even physical cosine series (sine for angular derivatives), and $n=3j$. Freeze both endpoint rows of the balanced field, changing the north outward derivative sign. The disk automorphism recurrence computes the actual coefficients of $v$ and $p_b$ signed through $j=560$ on a $2^{-1074}$ grid. In particular subtraction $p_{b,j}-n v_j$ happens before absolute values. On the contour $|z|=7/5$ use $|(z-a)/(1-az)|<2.44$ as in the [original physical trace proof](2026-12-06-e68bc6c3-R487-low-port-charts.md). Beyond 560, the ratio of successive radial tails weighted by $n^s(1.01)^j$, $s\in\{0,1,2\}$, is below $.74$. Cauchy's inequality and this geometric sum pay both complete tails.

Write $x=\|T\|/(1-.010847)$, $d=.000343201x$, $\beta=1.0315x$. Check $\|T\|<.00296745$ and the R484 cap geometry. Its inverse gives $\|A\|\le x$, $\|D\|\le d$, $\|B\|\le\beta$ and $|a_0|\le.013x$. Here $D$ is the mean-free R484 scalar support correction at the cut. The bound $\|D\|\le d$ uses the fixed-center derivative estimate along the segment from $A=0$, where $D=0$. The exact identity with $E=B(1+D)-T$ is
$$p_c^\circ-|D_\theta|v^\circ=w\rho d_0 I E,\qquad \|E\|\le(.0315+.010847+1.0315d)x.$$
Use $\|I\|\le1/3$ for the value and $\|\partial_\theta I\|=1$ for its derivative. Thus the complete endpoint data give both analytic prices $X=\|(p_b-p_c)/w^2\|$ and $Y=\|\partial_\theta(p_b-p_c)/w^2\|$ after adding the mean error.

For that mean, $p_{c,0}=(w/u)[w+d_0\rho(1+a_0+\langle AD\rangle)]$. Initially bound $|d_0|$ by the true mean between $\sqrt{2\bar v/1.001604}$ and $\sqrt{2\bar v}$. To improve it use $h=h_0+h^\circ$, with
$$ h_0=[w/d_0+\rho(1+a_0+\langle AD\rangle)]/u,\quad
 \|h^\circ\|\le u\rho\|\phi\|+\rho\beta(1+d)/3. $$
Consequently $2\bar v/d_0^2$ lies between $1+h_0^2$ and $1+h_0^2+\|h^\circ\|^2+d^2+\rho^2\|\phi'\|^2$, using $\langle h^\circ\rangle=\langle D\rangle=0$. Four interval intersections suffice for the reported arithmetic. This enclosure uses the exact scalar mean and the full material angular trace.

At a fixed cut the two fields share $w,u,v$ and every tangential derivative of $v$. Thus
$$
 \delta W=-(2p_c\delta p+\delta p^2)/w^2,\quad
 \delta B_{\theta\theta}=u\delta p/w^2,\quad
 \delta B_{s\theta}=\partial_\theta\delta p/w^2 .
$$
The cut lies outside the residual correction. Write the meridional and mixed entries of the R476 matrix $D_c=W_c^{-3/2}B_{\theta\theta,c}$ and $E_c=-W_c^{-3/2}B_{s\theta,c}$, with subscript $b$ for the bridge. The outward derivative graph is $J=Dp_c[v]$. The bridge linearized graph uses $D_bJ+E_b\partial_\theta$ with the actual bridge coefficients; the same cap graph using the true cap coefficients is $D_cJ+E_c\partial_\theta$. Their difference is exactly
$$
 m(D_cJ+E_c\partial_\theta)+n\partial_\theta,\quad
 m=D_b/D_c-1,\quad
 n=W_b^{-3/2}\left(-\delta B_{s\theta}+\frac{B_{s\theta,c}}{B_{\theta\theta,c}}\delta B_{\theta\theta}\right).
$$
On the signed cap $W_c=d_0^2(1+D)^2$, $B_{\theta\theta,c}=d_0(1+D)\rho(1+a_0+A)/w$, and $B_{s\theta,c}/B_{\theta\theta,c}=B/(1+a_0+A)$. These identities bound the full analytic inverses by convergent geometric series. Set $t=\|\delta W/W_c\|$ and $s=\|\delta B_{\theta\theta}/B_{\theta\theta,c}\|$. The code bounds $\|m\|\le(1-t)^{-3/2}(1+s)-1$ and $\|n\|$ by the displayed expression. It checks $t<.1$ directly. This comparison uses no second meridional derivative of either scalar.

On $H^{\pm1/2}$ the norm of multiplication by any analytic $m$ is at most $8\|m\|$ in this cap norm. Indeed for the Bessel weights $d_i=(1+9i^2)^{1/4}$ both needed ratios of shifted weights are at most $(1+3|j|)^{1/2}$. Young's convolution inequality applies, and $\sup_{j\ge0}\sqrt{1+3j}/1.01^j<8$ by one-variable maximization using $\log1.01>.0099$. The trigonometric $\ell^1$ norm dominates the two-sided complex Fourier norm with these weights. Since $\|\partial_\theta\|_{H^{1/2}\to H^{-1/2}}\le1$ and the [true cap energy estimate](2026-12-06-e68bc6c3-R487-low-port-energy.md) gives $\|D_cJ+E_c\partial_\theta\|\le1.024a_*$, the additional full, dimension-independent interface cost is at most $8(1.024a_*\|m\|+\|n\|)$. Including $.024a_*$ provides the bridge graph's price relative to the nominal $a_*|D_\theta|$, with the outward elliptic sign. The same estimate applies to any angular compression.

Finally the northern fixed-Dirichlet scale derivative is $2g(p_c-Jv)$ with $g=\partial_\eta\log w$. Insert the particular variation $\delta v=v$ in the two full R484 tangent rows; the principal nonconstant part cancels in $p_c-Jv$, and its mean uses the preceding exact mean identity. Multiplying by the actual bridge $|D_b|$ gives the stated cap contribution to the physical parameter flux. The southern physical scale derivative is zero. These boundary prices still require actual state input; the explicit spherical constant-trace test gives an additional interface bound below $3.5\,10^{-13}$.

[Directed complete trace and flux comparison](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs)
