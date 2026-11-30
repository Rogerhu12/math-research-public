# An exact opposite-slope position for the entire original receiving disk and terminal bridge germ

Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC. In R329 the material disk metric itself is $a^2[(1+w(R)^2)dR^2+R^2du^2]$, $a=1/2$, with ordinary flat metric inside $R_c$. Therefore the existing complete strong problem admits the following distinct physical cap position without changing its disk metric, its coordinate marks, its bridge target, or the arm motion. Write $r=aR$, $r_0=.675$. Extend $w=0$ inside $R_c$. Use the upper position
$$
 X(r,u)=(r\cos u,r\sin u,Z(r)),\qquad
 Z(r)=1.55+\int_r^{r_0} w(v/a)\,dv .
$$
Use its horizontal-plane reflection for the lower cap. The whole disk's first fundamental form is exactly $(1+w^2)dr^2+r^2du^2$. R329 gives $w,w_R\to0$ at the inner cuff. The central flat disk reaches the ordinary Cartesian origin, hence the position is $C^2$ on the entire material disk. The phase action $R_\eta X(r,u-\eta)$ equals the same position pointwise. The two moving arms continue to supply the held-motion and quotient witnesses when attached to a suitable complete bridge. This cap is a replacement position on the same target. The previous M15 position, its numerical refinement and its cap-specific endpoint coefficients remain separate.

On the outer macro annulus and its continuation $w=.000055(a/r)^{17}$. Set $r=r_0+L(1-t)$, $L=\operatorname{binary64}(1.23)$, $s=Lt$. The original frozen bridge target on $1-1/30000\le t\le1$ is its native endpoint germ. In the existing correlated consumer this germ uses the binary64 literals for $.675$ and $.000055$, while the R329 physical boundary is the rational $27/40$. The same closed formula
$$
 Z(r)=1.55+\frac{.000055a^{17}}{16}(r^{-16}-r_0^{-16})
$$
continues the physical cap smoothly through that entire terminal bridge interval. The largest normalized Gram discrepancy there is below $1.4\,10^{-16}$ with the original binary64 germ. Indeed, write $d=|\operatorname{binary64}(.675)-27/40|$, $b=\operatorname{binary64}(.000055)$, and $m=\max(b,.000055)(a/r_0)^{17}$. The angular relative difference is at most $2d/r_0+(d/r_0)^2$. The radial speed discrepancy is at most $q=|b-.000055|(a/r_0)^{17}+17md/r_0$, and the relative radial metric difference is at most $(2m+q)q<4\,10^{-28}$. These are exact rational inequalities in the accompanying source. If both germ constants are defined as the matching decimal rationals the difference is zero; the reported bound covers the actual binary64 consumer. The complete material disk remains an exact isometry. In the rotating frame its six jets are
$$
 P=r e_r+Z e_z,\quad P_s=-e_r+w e_z,\quad P_u=r e_\theta,\quad
 P_{ss}=(17w/r)e_z,\quad P_{su}=-e_\theta,\quad P_{uu}=-r e_r .
$$
At $r=r_0$ both true axial derivatives are positive, with $Z_s=3.34725365980286\,10^{-7}$ and $Z_{ss}=8.43012032839240\,10^{-6}$ to display precision. This removes the old opposite endpoint sign for the increasing meridian. The two narrow high-curvature intervals observed just inside this germ's left neighbor still require a different physical position or a different bridge design.

For all of this enlarged disk, R329 and R332 give $R_c>.838$, $0\le w<.0011$, $|w_R|<3.178$. The radial and angular Cartesian Hessian eigenvalues of its graph height are $Z_{rr}=-w_R/a$ and $Z_r/r=-w/r$. In the flat center both vanish. Their absolute values are bounded by $K=6.356$. Since the horizontal map is the identity, on the convex horizontal disk each unit proximal normal $v$ at $P$ satisfies $v\cdot(X(Q)-X(P))\le K|Q-P|^2/2\le K|X(Q)-X(P)|^2/2$, including the outer-rim conormal. This gives two-sided reach at least $1/K>.1573$. The full cap plus true germ has height $1.549999<Z<1.55029$, norm $<1.691$, mixed distance bound $<3.382$, and outward radial support $>1.5499$. For the last bound the numerator of $X\cdot\nu$ is $Z+r w$ and its denominator is $\sqrt{1+w^2}$. The complete upper and lower cap positions, the same metric, and their exact seam are thus all explicit. The remaining bridge and the attached complete closed family have no certificate from this cap result alone.

Run `python scripts/3f95_strong_round_r329_cap.py` to recompute all rational bounds and true endpoint rates. Its optional `--render-samples` evaluates the original packet clock for numerical mesh-height samples and separately prints the quadrature and omitted-packet height bounds. The mathematical definition uses the exact integral above.
