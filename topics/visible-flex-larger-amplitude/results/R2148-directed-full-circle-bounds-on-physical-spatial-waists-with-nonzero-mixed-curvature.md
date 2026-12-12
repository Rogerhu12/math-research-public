# R2148. Directed full-circle bounds on physical spatial waists with nonzero mixed curvature

**Proved on the R1808 fixed metric.** The actual spatial waists at clocks 30 and 32 below have a nonzero mixed second-form entry. The full-circle bounds persist under every centrally compatible functional perturbation of vertical velocity and heading rate of the stated size. In particular these are closed physical Cauchy data on which the mixed entry stays nonzero somewhere, with a uniform noncharacteristic margin and a principal-curvature bound.

| Clock | Radius $r$ | Lower $k_n^2$ | Upper $\max_i|\kappa_i|$ | Lower and upper $\sup_q|{\rm II}_{xq}|$ |
| --- | ---: | ---: | ---: | ---: |
| 30 | $0$ | $.03023$ | $1.35473$ | $(.04934,.06198)$ |
| 30 | $.0025$ | $.02937$ | $1.35731$ | $(.03744,.08293)$ |
| 32 | $0$ | $.04338$ | $1.33457$ | $(.03317,.04704)$ |
| 32 | $.0025$ | $.04235$ | $1.33720$ | $(.00879,.07645)$ |

The 30 curve is the selected centrally symmetric joint waist from [run 48908760833](https://github.com/Rogerhu12/math-research-public/actions/runs/48908760833), artifact 16588457037. The 32 curve uses the accepted independent-chart selection from [run 48910623346](https://github.com/Rogerhu12/math-research-public/actions/runs/48910623346), artifact 16588898091. The exact stored binary controls set an eight-term heading polynomial as in R2132 and an eight-term vertical velocity correction in harmonics $1,3,5,7$, each coefficient divided by its squared frequency. Add any antiperiodic perturbation to the vertical velocity $w$ and any half-periodic zero-mean perturbation to the heading rate $\rho$, with respectively $\max_{j\le2}\|\partial_q^j\delta w\|_\infty$ and $\max_{j\le1}\|\partial_q^j\delta\rho\|_\infty$ at most $r$. The two opposite tangent velocities then cancel, since $v=\sqrt{g_{qq}}$ is half-periodic and the heading gains $\pi$ per half-turn. These curves close and induce the prescribed angular metric.

Write $\partial_s=v^{-1}\partial_q$, $s_0=w/v$, $c=(1-s_0^2)^{1/2}$, and express $T=cH+s_0e_z$ by the horizontal heading $H$. In the perpendicular frame $U=e_z\times H,\ V=T\times U$ one has
$$
 T_s=pU+lV,\qquad p=c\rho/v,\qquad l=(s_0)_q/(cv),\qquad
 k_n=-\sqrt{p^2+l^2-k_g^2}.
$$
The material conormal is $D=uU+zV$ with
$$
 u=(pk_g+lk_n)/(p^2+l^2),\qquad z=(lk_g-pk_n)/(p^2+l^2).
$$
The spin $U_s\cdot V=s_0\rho/v$ supplies the signed geodesic torsion
$$
 \tau={s_0\rho\over v}+{\partial_s k_g-p_su-l_sz\over k_n}.
$$
Indeed differentiate $k_g=T_s\cdot D$ and use $T_s\cdot(T\times D)=k_n$. With $a=g_{xq}/v,\ b=\sqrt{g_{xx}-a^2}$, the matched transverse velocity is $aT+bD$ and its mixed entry is $v(ak_n+b\tau)$. In the orthonormal frame the other diagonal entry is $\ell=(K+\tau^2)/k_n$ by Gauss. Thus the maximum absolute eigenvalue equals $|k_n+\ell|/2+\sqrt{(k_n-\ell)^2/4+\tau^2}$. For analytic perturbations the same compatible noncharacteristic data give local analytic isometric collars by the Cauchy construction in [R2140](R2140-independent-angular-and-mixed-curvatures-on-closed-physical-waists.md).

The [directed checker](https://github.com/Rogerhu12/math-research-public/blob/d04e53e92aaa18f50a2e899af3a8bc6d6a731d44/.github/workflows/larger-6b811939-osc-frozen-metric.yml) first encloses the heading's global normalization integrals as in [R2132](R2132-two-nonconstant-heading-controls-on-actual-closed-waist-curves.md). A second pass encloses the preceding expressions on all 16,384 closed angular cells, enlarging the values and derivatives by the full perturbation radii independently. In each row both square-root margins are checked. For the tabulated lower bound on the maximum, it takes the largest of the cell lower bounds on the absolute mixed entry. For the eigenvalue upper bound it takes the square root after upper-bounding both nonnegative squared summands. The same checker on the two *unperturbed heading-only* R2132 families gives $\max_i|\kappa_i|<1.35864$ and $1.34269$, respectively, on the larger $r=.01$ box. The output ZIPs are artifact 16591609075, SHA-256 28dbed158e25000fe3c4e7d8cc9d0d84253da784ca331bf66a12e01a8c3cb33c (clock 30), and artifact 16591803935, SHA-256 c7215d28c0f1a7ce64326a1e95121c296b7eedc74577d2e885c6d60675a821dd (clock 32). The table concerns the two perturbed spatial candidates and does not assert continuation to the polar cap. [Jobs 30 and 32](https://github.com/Rogerhu12/math-research-public/actions/runs/48917369185)
