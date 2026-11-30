# R940B. What a complete spatial latitude determines about the transverse second form

Consider a $C^3$ regular space curve prescribed as one complete material latitude of a candidate $C^2$ isometric surface. The fixed target on the adjacent sleeve is $m(t)^2dt^2+D(t)^2dp^2$. Use true arc length $l$ along the oriented latitude, its Frenet frame $(T,n_F,b_F)$, its curvature $\kappa>0$ and its signed torsion $\tau_F$. The curve must have length $2\pi D$ and use its positive arc-length registration. A constant angular offset is free. The following statements concern this labelled curve and this target. In particular, they do not impose an obstruction on a different physical ring produced by changing the surface.

Write $X_t=mU$. The transverse unit vector $U$ is perpendicular to $T$. Differentiate $X_t\cdot X_p=0$ in $p$ and $|X_p|^2=D^2$ in $t$. This yields $U\cdot(\kappa n_F)=-D'/(mD)$. Put
$$
 c=-\frac{D'}{mD\kappa},\quad s=\sqrt{1-c^2}.
$$
A value $|c|>1$ excludes that exact ring. On each connected region with $s>0$, the only two possible transverse directions are $U=c n_F+\sigma s b_F$, with $\sigma\in\{-1,1\}$ constant there. A regular circle satisfying $s>0$ throughout admits one choice of sign for the entire circle. The two directions are the Frenet propagation directions used in the earlier whole-latitude constructions. The issue here is what their angular derivatives force, before choosing any radial acceleration.

Set $N=U\times T=\sigma s n_F-c b_F$ and $B=\kappa s$. In the orthonormal parameter frame $(m^{-1}\partial_t,D^{-1}\partial_p)$,
$$
 b_{22}=\sigma B,\qquad b_{12}=w=\sigma c_l/s-\tau_F .
$$
Indeed $T_l=\kappa n_F$, $n_{F,l}=-\kappa T+\tau_F b_F$, and $b_{F,l}=-\tau_F n_F$. Taking $N\cdot U_l$ and using $ss_l=-cc_l$ proves the second expression. The regularity of the surface supplies its mixed derivative; this computation differentiates only the realized ring and the forced $U$ along it. The Gauss equation now gives $b_{11}=(K_g+w^2)/(\sigma B)$. The radial acceleration required at that circle is
$$
 X_{tt}=m' U+m^2 b_{11}N .
$$
This follows from the tangential Christoffel component $\Gamma^t_{tt}=m'/m$, $\Gamma^p_{tt}=0$. These three conclusions include the circular case. At $s=0$ the undivided Gauss equation still applies, while the quotient formulas above require a separate limit or direct regular treatment.

For reach at least $r$, put $k=1/r$. The two actual principal curvatures must both belong to $[-k,k]$. For the forced symmetric second form above this is equivalent to
$$
 |K_g|\le k^2,\qquad |B^2+w^2+K_g|\le B(k+K_g/k).
$$
In fact $\det(kI\pm b)=k^2+K_g\pm k\,\mathrm{tr}(b)$, and $B|\mathrm{tr}(b)|=|B^2+w^2+K_g|$. If an eigenvalue were strictly above $k$ or strictly below $-k$, the appropriate determinant would be negative unless the other eigenvalue lay on the same wrong side, including its endpoint, in which case the determinant bound on $b$ excludes it. In particular,
$$
 -(k+B)(B+K_g/k)\le w^2\le(k-B)(B-K_g/k).
$$
The lower inequality can cost real room when $K_g$ is negative. A finite sample of the torsion or even of the whole second form is a diagnostic until the arc length, angle registration, derivatives and domain have been verified with bounds. Satisfying these equations at a single ring supplies necessary jets; compatibility between rings, the two end pieces and all global thickness and displacement conditions remain separate.
