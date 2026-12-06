# Direct coupling of the actual R487 low operator to its complete far angular tail

Use the first fixed scalar and the real metric tube $|\eta|\le1.5\,10^{-6}$ with zero compact physical control, as in [the continuous type certificate](2026-12-06-e68bc6c3-R487-low-schur-type.md). Write $\varphi=3\theta$. In the entire annulus, on every one of the 847 continuous time panels, these angular coefficients are holomorphic for $|\operatorname{Im}\varphi|\le.025$. In the unprojected conformal Hamilton system put
$$
 a=D^{-1},\quad b=-E/D,\quad d=G-E^2/D,\quad V_c=w^2V .
$$
Uniform bounds on that whole complex strip are
$$
 |a|<235,\qquad |b|<15.1,\qquad |d|<165,\qquad |V_c|<2863 .
$$
With the canonical units $q_j=(1+9j^2)^{1/4}y_j$, $p_j=(1+9j^2)^{-1/4}\pi_j$, let $\mathcal H$ be its *full* homogeneous first-order evolution generator. Both instantaneous maps $P_{46}\mathcal H Q_N$ and $Q_N\mathcal H P_{46}$ have norms below the following first column. Here $P_m$ retains $|j|\le m$, $Q_N$ retains $|j|>N$. The other two columns bound the complete normalized far tails of the *annular forcing* per unit physical metric amplitude and per unit frozen scalar multiplier.

| $N$ | Either homogeneous coupling | Metric column tail | Frozen KW column tail |
|---:|---:|---:|---:|
|1024|$2.785\,10^{-4}$|$1.031\,10^{-4}$|$3.864\,10^{-11}$|
|1536|$9.373\,10^{-10}$|$2.323\,10^{-10}$|$8.710\,10^{-17}$|
|2048|$2.982\,10^{-15}$|$5.554\,10^{-16}$|$2.083\,10^{-22}$|

**Complex extension of the real certificate.** Use the same interval radial Bernstein controls and Fourier multiplication by $J=dy/d\theta$ as for the true real type. For each interval Fourier row let $s=\sum\sup|c_j|$ and $d_r=\sum\sup|c_j|(e^{jr}-1)$. Then $|f(x+it)|\le s+d_r$ and $|f(x+it)-f(x)|\le d_r$ for $|t|\le r$. For real even cosine data the real-part displacement is bounded more sharply with $\cosh(jr)-1$. At $r=.065$ in the Möbius angle $y$, the uniform displacement in $W=2v-(p^2+v_\theta^2)/w^2$ is $<.094557$, by adding $2d_r(v)$ and $(2s+d_r)d_r$ for each normalized derivative. The real-part displacement in $B_{\theta\theta}$ is $<.309519$. The real certificate gives $\Re W>.5373$ and $-\Re B_{\theta\theta}>.079$ in this strip. The value displacement is $<.016419$, so $\Re v>.299$ by $v\ge W_{\rm real}/2$. The same interval sums give $|v|<2.212$, $|v_\tau/w|<1.514$, $|v_\theta/w|<.530$, $|B_{ss}|<8.161$, $|B_{\theta\theta}|<8.107$, $|B_{s\theta}|<1.191$, and $w<1.721$. Hence $|W|<7$. For $|z|=e^{.025}$ the circle automorphism $(z-a)/(1-az)$ has maximum modulus $(e^{.025}-a)/(1-ae^{.025})<e^{.065}$, and its reciprocal obeys the corresponding inner-radius bound. This puts the whole claimed physical strip inside the checked Möbius strip.

A directed 100-cell derivative calculation encloses $|k|=|K w^2|<9.512$ on the complete bridge and uniformly in the indicated metric tube. Each accepted cell bounds $|u_0'+g_r''|+1.5\,10^{-6}|c_1'|<9.6$, so also $|c_1'|<6.4\,10^6$. The lower bridge base radius is $>.9989$; even after its relative $e^{-.00000186}$ change, $w>.9988$. The explicit R487 polar formulas give $|K|<1$ and $|k|<1$ off the bridge. Thus globally $|K|<9.55$. Use $D=W^{-3/2}B_{\theta\theta}$ and $E=-W^{-3/2}B_{s\theta}$. In $d$, the uncorrected expression is $(B_{ss}-B_{s\theta}^2/B_{\theta\theta})/W^{3/2}$ and the fixed-turn expression is $K/(B_{\theta\theta}\sqrt W)$. Their real radial convex combination yields the claimed bound. The identity
$$ V_c=3w^2(B_{ss}B_{\theta\theta}-B_{s\theta}^2)W^{-5/2}-kW^{-3/2} $$
gives the fourth bound, including the residual contribution to the Jacobi potential. The branch of $\sqrt W$ is fixed by $\Re W>0$. [Complex interval kernel](2026-12-06-e68bc6c3-R487-low-schur-far-strip.mjs) · [metric derivative kernel](2026-12-06-e68bc6c3-R487-low-schur-metric-upper.mjs)

**Fourier norm.** The equations are $y'=a\pi+b y_\theta$, $\pi'=\partial_\theta(b\pi-dy_\theta)+V_c y+f$. Moving the Fourier integration contour gives a bound by the corresponding strip supremum times $e^{-.025|i-j|}$. With $d_j=(1+9j^2)^{1/4}$, the $2$-by-$2$ block of the normalized generator is bounded in Frobenius norm by
$$ d_i d_j e^{-.025|i-j|}\left(290+\frac{2863}{d_i^2d_j^2}\right). $$
Here $290>\sqrt{2(15.1)^2+235^2+165^2}$. The same majorant applies in the reverse direction. Writing $r=e^{-.05}$ and summing the squares for $|j|\le m$, $|i|>N$ gives the factor
$$
 (290+2863/[3(N+1)])e^{-.025(N+1-m)}
 \sqrt{2(2m+1)(1+3m)\left[\frac{1+3(N+1)}{1-r}+\frac{3r}{(1-r)^2}\right]} .
$$
This Hilbert--Schmidt bound on the complex periodic space also bounds its reflection-even sector.

**The two forcing tails.** The frozen finite harmonic coordinate is an angular cosine series whose nonconstant time coefficients are convex averages of the piecewise linear interpolant of the stored coefficients (with constant extensions for these modes). Hence $|\Im H|\le\sum_{j\ge1}\max_i|H_{ij}|\sinh(.025j)<.001507$ by the held 848-by-25 table. In particular $|\tanh(H-\mathrm{center})|\le1$, and the stored normalization and cutoff give $|\zeta|\le2$. The annular frozen KW source $f_\lambda=-w^2\zeta\sqrt W/(4v^2)$ has magnitude $<45$.

For $g=\partial_\eta\log w$, $|g|<1.235$ by the established amplitude primitive bound. The certificate used for real type gives $|\partial_\eta u|<1100$ and this term vanishes off the bridge. Thus $|\delta W|=|2g(p^2+v_\theta^2)/w^2|<6.4$, the absolute variations of $B_{ss},B_{\theta\theta}$ at fixed $v$ are $<1692$, and $|\delta B_{s\theta}|<588$. Indeed $\delta B_{ss}=-2g(B_{ss}+1)-(\delta u)p/w^2$, $\delta B_{\theta\theta}=-2g(B_{\theta\theta}+1)+(\delta u)p/w^2$ and $\delta B_{s\theta}=-2gB_{s\theta}-(\delta u)v_\theta/w^2$. Differentiate $w^2F=w^2\det B-kW$ and then its factor $W^{-3/2}$, using the preceding $|\delta k|<6.4\,10^6$. Including the held $|\lambda|<10^{-6}$ term, bounded by $|\lambda f_\lambda|(2|g|+|\delta W|/(2|W|))$, gives $|f_\eta|<1.2\,10^8$. Each bound $C$ produces the far forcing price $C e^{-.025(N+1)}[2/(3(N+1)(1-r))]^{1/2}$ in the normalized momentum row. [Reproduction and oracle parameters](2026-12-06-e68bc6c3-R487-low-schur-far-check.mjs) · [short receipt](2026-12-06-e68bc6c3-R487-low-schur-far-receipt.json)

These are direct angular couplings of the entire first-order operator at a common time and two complete annular sources. The modes $47,\ldots,N$, their possible near-resonances, the high inverse, and transport through a finite time interval require separate prices. Eliminating the Galerkin mass matrix after compression also differs from compressing its full pointwise inverse. The estimate for the frozen KW forcing does not establish pairing with a true global harmonic coordinate.
