# Signed finite physical transfers immediately inside the turning circles

Work on either negative shoulder of the [explicit rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md). For every integer \(H\ge354\) and \(d\le .00014(354/H)\) retain the full input and output material bands \(P_H\) including the mean. No projection is inserted between the two sections. In the actual drift \(\Xi\), write \(y=h\circ\Xi\), \(\ell=B_x p\circ\Xi\), \(B_x=\partial_x\Xi\). Orient the conormal so that \(y'=\alpha\ell,\ \ell'=L(t)y\) with \(L(t)y=\partial_x(\kappa D_0y_x)-VB_xy\). All constants and coefficients have the [complete physical shoulder normalization](2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.md).

For initial \((h,p)\), form the signed approximation
\[
 m(t)=\int_0^t\alpha,\qquad y_0=h+m(t)p,\qquad
 \ell_1(t)=p+\int_0^t L(u)y_0(u)\,du,\qquad
 y_1(t)=h+\int_0^t\alpha(u)\ell_1(u)\,du .
\]
At the terminal section return both components to physical coordinates as \((y_1\circ\Xi_d^{-1},(\ell_1/B_d)\circ\Xi_d^{-1})\), with \(B_d=B_x(d)\). The rigorous table bounds the operator norms of \(P_H(T-T^{(1)})P_H\) on the four physical \(L^2\) blocks, separately for all the stated \(H,d\).

| End | height from height | height from conormal | conormal from height | conormal from conormal |
|---|---:|---:|---:|---:|
| South | 1.672e−7 | 3.407e−10 | .001459 | 3.469e−6 |
| North | 1.609e−10 | 3.176e−13 | 1.216e−6 | 2.803e−9 |

With only \((h+mp,p)\) as the pullback approximation the corresponding four bounds at maximal depth for \(H=354\) are (.000649,5.334e−7,2.830,.003104) south and (.00001955,1.807e−8,.07391,.00009110) north. They continue to bound all the stated bands. In the height-from-conormal column the error divided by the actual \(d\) costs \(<.003810/.0001291\). The previous positive lower bounds for the exact \(P_HT_{12}P_H/d\) can therefore be used alongside the signed terms.

## Weak bounds for the first pressure correction

Use \(d_*=.00014,\ n_*=1062,\ s=354/H\). First write the calculation at \(s=1\), \(d=d_*\). Denote the real bounds for \(\alpha,D_0,VB_x,|\alpha_x|, B_x^{\pm1},|\partial_xB_x|\) by \(A,D,V_J,A_x,B,J_x\). Their complex counterparts on the initial drift strip \(r_0=.0024/B_c\) are \(A_c,D_c,V_c B_c\). For the new remainder use the intermediate pair of widths \(a,h_c=.00095,.0006\) south and \(.0008,.00065\) north. The ordered-series ratio for the three-component analytic state from width \(a\) to \(h_c\) is \(\omega=e d[k_0+k_1/(a-h_c)]<.381953/.182973\). Write \(G=(1-\omega)^{-1},\ b=r_0-a\).

Let \((e_y,e_\ell)\) be the driven state with initial zero and inhomogeneity \(L(t)y_0\) in its momentum equation. Thus \(e_y=y-y_0\), and \(e_\ell=\ell-p\). For unit initial height its forcing costs \(C_D t+C_V\) in the \(a\)-strip Hardy \(L^2\) norm, with
\[
 C_D=e^{na}K D_c(n^2+n/b),\quad C_V=e^{na}V_c B_c,\qquad \kappa(t)\le Kt.
\]
For unit initial conormal use \(B_D t^2+B_Vt\), where
\[
 B_D=e^{na}K A_cD_c(n^2+3n/b+3/b^2),\qquad B_V=e^{na}V_cB_cA_c .
\]
The \(1/b\) terms follow from differentiating \(D_0\) and \(m\) on that same strip. The \(2/b^2\) second-derivative Cauchy cost for \(m\) is included. For either forcing bound \(f(t)\), Duhamel and the complete analytic propagator give
\[
 \|e_y(t)\|_2\le GA\!\int_0^t(t-u)f(u)\,du,\qquad
 \|\partial_xe_y(t)\|_2\le (GA_c/h_c)\!\int_0^t(t-u)f(u)\,du.
\]
These estimates use the angular derivative of the product \(\alpha e_\ell\) on the \(h_c\) strip.

The signed momentum error is the time integral of \(L(t)e_y\). For a unit physical \(P_H\) test \(q\), its drift test \(q\circ\Xi_d\) has value and derivative norms \(\le\sqrt B,\ n\sqrt B\). The height error has a second time integral with test \(\alpha(v)B_d(q\circ\Xi_d)\), \(t\le v\le d\). Its corresponding bounds are \(A\sqrt B,\ \sqrt B[A_x+A(J_x+nB)]\). Integrating the resulting positive polynomials gives the table. For example the height-launch momentum error is at most
\[
 G\sqrt B\left\{\frac{nKDA_c}{h_c}
   \left(\frac{C_Dd^5}{30}+\frac{C_Vd^4}{8}\right)
   +V_J A\left(\frac{C_Dd^4}{24}+\frac{C_Vd^3}{6}\right)\right\}.
\]

At general \(s\) scale \(d_*,a,h_c\) by \(s\) and use \(b\ge s(r_0-a)\), \(n=n_*/s\). The initial Fourier factor is unchanged and the propagator ratio decreases. \(C_D,B_D\) grow at most as \(s^{-2}\), and each angular test derivative costs at most \(s^{-1}\). The displayed integrals have surplus positive powers of \(s\), including the normalized height-from-conormal remainder. They increase with \(d\) at fixed cutoff. For the coarser approximation use the original widths .0012/.0008 and energy scaling \(\rho_s=\sqrt s\,\rho_1\), so \(\|y_x\|\le C/s,\ \|y\|\le 1+d_* A C\rho_1\); integration gives the second set of bounds. The [directed source](2026-12-08-e68bc6c3-R607-signed-near-turn-material-transfer.mjs) reuses the pinned complete local coefficients. The signed transfer approximates the full transition tested at finite faces. Additional exterior and mid-band equations retain their own data.

## Two finite height observations

Set \(A=T_{11},\ B=T_{12}/d,\ C=d T_{21},\ D=T_{22}\) after the two physical compressions, and likewise for the signed approximation with subscript 1. For initial and terminal low heights \(h_0,h_d\), the two low momenta in the same orientation are
\[
 dp_0=B^{-1}(h_d-Ah_0),\qquad dp_d=Ch_0+DB^{-1}(h_d-Ah_0).
\]
The lower port gives \(M=\|B^{-1}\|<11.650884/.817633\). The computed normalized errors satisfy \(M\delta B<1\). Hence \(G_1=M/(1-M\delta B)<11.651215/.817634\) bounds \(\|B_1^{-1}\|\), and \(\|B^{-1}-B_1^{-1}\|\le g=M G_1\delta B\). Bound \(\|A\|,\|D\|\) by their true pullback norms plus the second table. The initial momentum errors against \((h_0,h_d)\) cost \(g\|A\|+G_1\delta A,\ g\). The terminal momentum costs \(\delta C+v\|A\|+(\|D\|+\delta D)G_1\delta A,\ v\), with \(v=\delta D\,M+(\|D\|+\delta D)g\). Each of the four errors is below .000381 south and \(4.122\,10^{-9}\) north. The initial Cauchy data in this graph are low, and the terminal data are tested in the same physical band. Its high terminal components remain available for exterior matching.