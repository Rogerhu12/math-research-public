# R1313 — A scalar Gauss residual controls an actual closed Cartesian shoulder

This construction starts at the true generalized cylinder of a mirror waist and ends at a true rolled, intrinsically Euclidean disk. It keeps finite-residual iterates closed. It does not provide a small residual for the complete shoulder of the 2228 world. The linear Codazzi interpolation and its two ends were already addressed in R1308; the purpose here is the physical reconstruction and its error.

## One tensor and the real boundaries

Take unit meridian distance $0\le s\le S$, angle $\theta\in\mathbb R/(2\pi\mathbb Z)$, radial metric $g=ds^2+r^2d\theta^2$, and $r>0$ throughout this shoulder. Write $h=r'/r$. At a cylindrical initial circle use $r_0=L_\Gamma/(2\pi)$, $r'(0)=r''(0)=0$, and arclength angle on the actual curve. At the boundary of a rolled flat disk of radius $\rho$, with $s$ increasing toward its center, use $r(S)=\rho,\ r'(S)=-1,\ r''(S)=0$. Use consistent registered angle and normal $n=e_1\times e_2$, where $e_1=X_s,e_2=X_\theta/r$ at the two genuine initial circles. No position or curvature of an unrolled substitute is used.

Let $a,b,c$ denote the three entries of the second form in this orthonormal frame, and set $H=ra,\ B=r^2b,\ P=rc$. Supply $p_0=r_0c(0,\theta)$ from the signed curvature of the true planar waist. For a trial $H$ put
$$
 J(t,s)=\int_t^s r(v)^{-2}dv,\qquad
 B=\int_0^s H_\theta(t,\theta)\,dt,\quad
 P=p_0+\int_0^s [h(t)H(t,\theta)+J(t,s)H_{\theta\theta}(t,\theta)]\,dt .
$$
Then $B_s=H_\theta,\ P_s=B_\theta/r^2+hH$, precisely the two Codazzi equations. The only Gauss error is
$$
 {\cal F}=HP-B^2/r^2+rr''=r^2(ac-b^2-K_g).
$$
This formula is regular on the flat angular sectors of the physical cap. Impose $H(0)=0,\ H(S)=\rho a_{\rm cap}$ and the endpoint functions $B(S)=B_c=\rho^2b_{\rm cap},\ P(S)=P_c=\rho c_{\rm cap}$. In particular the meridian second entry on any open flat cap sector is obtained from its actual trace even when $P_c=0$.

For Fourier mode $n\ne0$ the last two requirements are just
$$
 \int H_n=B_{c,n}/(in),\qquad
 \int (h-n^2J(t,S))H_n=P_{c,n}-p_{0,n}.
$$
For the constant mode require $B_{c,0}=0,\ \int hH_0=P_{c,0}-p_{0,0}$. The mirror of the actual rolled disk gives the first relation. Two smooth interior pulses of unit integral and ordered disjoint supports give an invertible two-row system if $n^2+rr''-r'^2>0$ between and on their supports: the second row weight has derivative $(n^2+rr''-r'^2)/r^2>0$. Check this condition on the chosen reference. For the constant mode use a pulse with nonzero $h$-moment. The radial functions can be free off both fixed geometric end collars.

## A closed reconstruction at every residual size

Use orthogonal column frames $E=(e_1,e_2,n)$ and the skew matrices
$$
 U=\begin{pmatrix}0&0&-a\\0&0&-b\\a&b&0\end{pmatrix},
 \qquad
 V=\begin{pmatrix}0&-r'&-B/r\\r'&0&-P\\B/r&P&0\end{pmatrix}.
$$
Integrate $E_s=EU,\ X_s=e_1$ twice, first from the true registered waist and then backwards from the true registered cap. The two solutions are denoted $L,R$. At each initial end $E_\theta=EV$ follows from the actual end curve and the asserted tensor traces. The radial ODE preserves orthonormality. Periodic data make both solutions periodic by uniqueness. Align $R$ by a single proper Euclidean motion so that its frame and position equal those of $L$ at any fixed $(s_m,0)$. By uniqueness they agree all along that meridian.

Set $D_i=(E_i)_\theta-E_iV$, $G_i=D_iE_i^T$. Direct differentiation gives $(D_i)_s=D_i U+E_iW,\ (G_i)_s=E_i W E_i^T$, where $W=VU+U_\theta-UV-V_s$. Its only nonzero entries are $W_{12}={\cal F}/r,\ W_{21}=-{\cal F}/r$. Let
$$
 A=\sup_\theta\int_0^S |{\cal F}(t,\theta)|/r(t)\,dt .
$$
At each $(s,\theta)$, $\|G_L\|+\|G_R\|\le A$, by integration from the two ends. The relative rotation $Q=E_R E_L^T$ has $Q_s=0$ and $Q_\theta=G_RQ-QG_L$. The two $V$ terms cancel in these common spatial coordinates. Since $Q(0)=I$, the shorter circular arc gives $\|Q-I\|\le\pi A$. Write $d_i=(X_i)_\theta-r e_{2,i}$. Then $(d_i)_s=G_i e_{1,i}$, $d_i=0$ at the corresponding end. In particular
$$
 |d_L|+|d_R|\le SA,\qquad
 |(X_R-X_L)_\theta|\le(\pi r+S)A,\qquad
 |X_R-X_L|\le\pi(\pi r+S)A.
$$
The last estimate again uses the common zero meridian.

Take $0\le\chi(s)\le1$ smooth, zero on the waist end and one on the cap end, with compact transition in $r>0$. Define the physical shoulder $Y=(1-\chi)X_L+\chi X_R$. At both ends its actual positions, tangents and Cartesian second derivatives glue to the supplied components. The end curves give $X_{\theta\theta}$, the end frames give $X_{s\theta}$, and $X_{ss}=a n$ there. This conclusion holds for nonzero ${\cal F}$. Reflect the joined hemisphere at its actual straight cylindrical waist. The resulting map is defined on the entire material sphere; its injectivity and thickness require geometric verification for the new world.

On the transition, elementary differentiation gives
$$
 |Y_s-e_{1,L}|\le \pi[1+|\chi'|(\pi r+S)]A,\quad
 |Y_\theta/r-e_{2,L}|\le(\pi+S/r)A .
$$
Let $\eta$ there be the square root of the sum of the squares of these right sides. On an unblended side use its own frame and the smaller double integral: on the left $\eta=r(s)^{-1}\int_0^s(s-t)|{\cal F}(t,\theta)|/r(t)\,dt$, and on the right reverse the integration limits and the difference. The true relative Gram norm is at most $2\eta+\eta^2$ at each point by expanding the Gram of its two normalized columns about an orthonormal pair. The bound is for the actual closed shoulder. Angular translation preserves $g$, so its spatial supremum pays every phase. The unchanged disk with a transported graph mark uses the disk's own fixed metric as before. Numeric samples of ${\cal F}$ alone do not establish a continuous integral bound.

## Regularity and actual curvature

A sufficient regularity class has $r\in C^2$ and $H,B$ together with their first two angular derivatives jointly continuous. Differentiating the radial ODE twice in its periodic parameter gives continuous $X_\theta,X_{\theta\theta},X_{s\theta}$, while $X_{ss}=a n$ is continuous. Piecewise radial coefficients with these common traces therefore suffice. Rigid poses and $\chi$ preserve this regularity. The angle action is jointly strongly $C^2$ in phase on the compact sphere: on the common cylinder and shoulder it is ordinary translation in the material angle; near each disk pole it is ordinary planar rotation in material Cartesian coordinates.

The actual cap has curvature equal to a clipped quintic smoothstep times its frozen curvature constant in the developed roll coordinate. Its end tensors are $C^{2,1}$ in angle. To retain two continuous angular derivatives for $B$ one may extend $H_c$ as $\chi_c(s)\int\phi(z)H_c(\theta-(S-s)z)dz$ with a smooth compact unit kernel and an end cutoff equal to one near $S$. It is smooth in angle inside and has uniform bounded third angular derivative. The first two angular derivatives converge to the cap trace. Integration in $s$ therefore gives continuous third angular derivatives for $\int H$, $\int hH$ and $\int JH$ by dominated convergence. This also accommodates any added smooth interior trial. For the two moment corrections write $H=H^*+\beta_1U_1+\beta_2U_2$. On the nonzero modes $U_1+U_2=T=\partial_\theta^{-1}B_c-\int H^*$ is $C^3$. With $h_j=\int h\beta_j,\ J_j=\int J(t,S)\beta_j(t)dt$, the other equation reads $(h_2-h_1)U_2+(J_2-J_1)U_2''=P_c-p_0-\int hH^*-\partial_\theta^2\int JH^*-h_1T-J_1T''$ on these modes. The right side is $C^1$. The ordered supports have $J_2\ne J_1$, and the nonzero-mode condition above makes this periodic constant-coefficient ODE invertible there; hence both corrections are $C^3$. The zero mode is handled separately. It follows that $H,B$ have the stated angular regularity, including at the true projected seams. Finite angular approximants need an actual end-trace completion before using this argument.

For a near-pair curvature audit also bound $A_1=\sup_\theta\int|{\cal F}_\theta|/r$; a piecewise bounded weak derivative suffices for the following bounds. Put $C_V=\sup\|V\|+A$. Differentiating the integral for $G_i$ now gives $\|(G_i)_\theta\|\le A_1+2C_VA$ and $|(d_i)_\theta|\le S(A_1+3C_VA)$. The actual side jets are
$$
 (X_i)_{ss}=a n_i,\quad
 (X_i)_{s\theta}=r'e_{2,i}+rb n_i+G_i e_{1,i},\quad
 (X_i)_{\theta\theta}=-rr'e_{1,i}+rP n_i+rG_i e_{2,i}+(d_i)_\theta .
$$
For the blend the extra terms are $2\chi'\Delta e_1+\chi''\Delta X$ in $Y_{ss}$ and $\chi'\Delta X_\theta$ in $Y_{s\theta}$. These give concrete bounds for the discrepancy of the three $g$-normalized covariant second derivatives $Y_{ss},(Y_{s\theta}-hY_\theta)/r,(Y_{\theta\theta}+rr'Y_s)/r^2$ from $a n_L,b n_L,c n_L$ on the blend (use each side's own frame off it). If their bilinear discrepancy norm is at most $d_2$, then the true principal-curvature norm is at most $(\|[a\ b;b\ c]\|+d_2)/(1-\eta)^2$ for $\eta<1$, by projecting onto the actual unit normal and using the lower bound for the true first form. A reach certificate additionally needs the new whole-body embedding and nonlocal bound. The diameter, material amplitude, image distinction, fixed-input refinement and final meshes must be checked on the resulting physical family.
