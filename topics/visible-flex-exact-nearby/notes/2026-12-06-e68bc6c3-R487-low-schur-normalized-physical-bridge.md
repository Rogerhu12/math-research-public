# The exact scalar differential on the physical shooting interval

Use the final R497 state **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203** and its fixed physical metric. Change only its scalar to $v_b+c$, $|c|\le10^{-8}$. Normalize the area coordinate by $d\tau\,d\theta/(2\pi)$ and use the flat material $H^1$ norm. The full real meridional zero-nodal problem of R496 for the **actual differential of the R499 equation** has coercivity above $.02058205$ and inverse below $48.587$ on this entire physical interval. The angular Galerkin problems on $[4.65,6.60]$, with zero Dirichlet traces at both circles and **all** radial functions, have the following true dual-to-energy bounds:

| Retained physical frequencies | At the final base $c=0$ | All $|c|\le10^{-8}$ |
| --- | ---: | ---: |
| $\cos(3j\theta)$, $0\le j\le3$ | $578.610$ | $581.904$ |
| $\cos(3j\theta)$, $0\le j\le7$ | $13838.94$ | $17776.76$ |

The equation here is $\mathcal E_\chi=-w^2lN+\kappa l_b b$, with $l=(-B_{\theta\theta})^{-\chi}$ and the output divided by its fixed positive base multiplier $l_b$ (and with an immaterial common overall sign). Along this whole constant-scalar interval $l=l_b$. The nonzero trial multiplier and its genuine scalar dependence are included; the two gauges and optical equation are separate. A global bordered inverse would additionally require the true exterior ports, the angular complement and the material parameter rows.

**Material bilinear form.** Put $C=B_{\theta\theta}<0,M=B_{s\theta},A=B_{ss}$, $t=W+2c$, $F_c=F-2Kc$. For the symmetric type-fixed operator the absolute radial, mixed and circular coefficients are obtained from $C,M,A-\chi F_c/C$ by multiplication by $t^{-3/2}$. The conformal mass coefficient to retain is $V_c=2kt^{-3/2}+3w^2F_ct^{-5/2}$ up to the common sign convention. Here $w<1.722$, $w^2<2.966$, $|k|<9.543$, $|K|<9.582$, $t>.63157590$, $t<7.00036202$, $-C>.38823342$, and $|C|,|M|,|A|<7.524385,1.140087,8.151067$. All these bounds are cut-to-cut and include both turning circles. Thus $|F_c|\le1.93525\,10^{-7}$. Differentiating only the displayed rational coefficients along the constant path gives the following absolute derivative bounds, writing $t_0=.63157590$, $z=.38823342$ and $F_0=1.93525\,10^{-7}$:
$$
d=3|C|_{\max}t_0^{-5/2},\qquad s=3|M|_{\max}t_0^{-5/2},\qquad
a=3(|A|_{\max}+F_0/z)t_0^{-5/2}+2|K|_{\max}t_0^{-3/2}/z,\qquad
v=12|k|_{\max}t_0^{-5/2}+15w_{\max}^2 F_0t_0^{-7/2}.
$$
In particular $\max(d+s,a+s,v)<361.246$. This is a material $H^1\to(H^1)'$ bound per unit $c$ for the symmetric part, by the row sum bound on the two gradient components and the independent mass term.

By R499 the remaining scalar drift in the conformal weak form is $(\phi_\theta z_\theta-u\phi z_\tau)y$, with $\phi=\chi F_c/(t^{3/2}C)$. Its signs are immaterial here. The frozen KW term satisfies $|\kappa D b[z]|\le|\kappa|(19.127w^2|z|+12.780w|\nabla_{\rm flat}z|)$, hence costs less than $2.655\,10^{-12}\|z\|_{H^1}\|y\|_2$ in this same material norm. On the angular span $0\le j\le m$ integrate the $\phi_\theta$ term once by parts on the circle, retaining the complete unprojected $\phi$. Since $\|z_{\theta\theta}\|\le3m\|z_\theta\|$ and $|u|<1.001$, the drift plus KW costs at most
$$
 \|\phi\|_\infty[1+(3m+1.001)L]+2.655\,10^{-12},
 \qquad L\ge\|y\|_2/\|y\|_{H^1}.
$$
For the two Dirichlet circles take $L=(1+(\pi/1.95)^2)^{-1/2}<.527372$. At the base use $|F|<1.885\,10^{-9}$. On the entire real constant path $|\phi|<9.932\,10^{-7}$. The base weak perturbations are below $6.070\,10^{-8},1.220\,10^{-7}$. Along the path add $361.246|c|$ for the symmetric part. The total costs at $m=3,7$ are below $9.844\,10^{-6},1.61286\,10^{-5}$ respectively. The previously certified all-radial inverse bounds are $578.589,13815.628$. The elementary inverse bound $U/(1-Ue)$, using unrounded costs, gives the table. On the full annulus with both mouths free use $L=1$; the base field perturbation costs below $1.065\,10^{-7},2.226\,10^{-7}$ respectively, independently of the finite meridional grid or the choice of gauges. The Dirichlet result does not supply an inverse on that free-mouth problem.

**All angular indices on the meridional subspace.** For the physical R496 meshes $h_j\le(4000+12000|j|)^{-1}$ a zero-nodal meridional test satisfies $\|z_\theta\|,\|z\|\le\beta\|z_\tau\|$ with $\beta=1/12000$. The genuine R499 lowering of the real coercivity in that norm is at most
$$
 \beta^2(2.451\,10^{-6}+14890|c|)+\beta(9.683\,10^{-9}+98.447|c|)
 +2.655\,10^{-12}\beta\sqrt{1+2\beta^2}.
$$
The full unperturbed coercive lower bound along the path is
$$
 z/(7.00036202)^{3/2}-2\beta |M|_{\max}t_0^{-3/2}
 -\beta^2t_0^{-3/2}(|A|_{\max}+F_0/z+2|k|_{\max}+3w_{\max}^2F_0/t_0).
$$
Subtracting the preceding weak perturbation proves the claimed all-mode meridional inverse by coercivity. All polar traces of these tests vanish exactly.

**Physical columns at the base.** In the same true equation, with fixed $\chi$ and frozen output multiplier, each of the R496 physical metric columns gains, up to the common sign, precisely $\chi w^2 N\,\delta C/C$ at the base, $N=F/W^{3/2}$. Here $\delta C=-2\gamma(C+1)+(\delta u)P/w$, $P=v_\tau/w$. In the true angular and meridional $L^2$ norm, $\|N\|<2.565\,10^{-9}$. The real $C$ interval gives $|1+1/C|\le1/z-1$, and $|P|<1.510108$. The direct change to either full material functional costs at most
$$
 2.565\,10^{-9}\left[2(2.966)(1/z-1)\|\gamma\|_\infty+
 \frac{(1.722)(1.510108)}{z}\|\delta u\|_\infty\right].
$$
For $(\|\gamma\|,\|\delta u\|)\le(1.235,13.261)$ or $(1,5)$ this is respectively $2.575\,10^{-7}$ for the physical amplitude and $1.099\,10^{-7}$ for the compact phase metric. No change arises in the polar rows from $l$ itself, as $\chi$ vanishes identically at the mouths. For this *additional* zeroth-order source, elimination by the true meridional block and the material mixed-block bound $15.163843$ multiplies each price by at most $1+\beta(48.587)(15.163843)$; the two reduced source corrections cost $2.733\,10^{-7}$ and $1.167\,10^{-7}$. The mixed norm follows from R496's real base $15.163840$ plus the full unprojected drift and KW bound $2.452\,10^{-6}$. Applying a Schur complement to a pre-existing whole border also moves that border through the changed scalar inverse.

[Exact nonlinear equation and genuine drift](../results/R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md) · [All-radial Dirichlet inverses](2026-12-06-e68bc6c3-R487-low-schur-central-dirichlet.md) · [Whole meridional and mixed norms](2026-12-06-e68bc6c3-R487-low-schur-actual-reduced-forcing.md) · [Physical metric columns](2026-12-06-e68bc6c3-R487-low-schur-weak-material-borders.md) · [Directed scalar kernel](2026-12-06-e68bc6c3-R487-low-schur-normalized-physical-bridge.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-normalized-physical-bridge-receipt.json)
