# Adding the same constant to squared pitch and squared axial speed gives complete moving helicoidal return bands

The revised physical screw has a two-parameter family of return surfaces indexed by its time \(h\in[-.245,1.557]\) and a fixed choice \(0\le\gamma\le4\). For every \(\gamma\), the new surface has a complete periodically closed meridian and its full material metric is independent of time. At corresponding material points its **signed mean curvature** equals the original mean curvature. Its two principal curvatures satisfy \(|\kappa_i|<1/.885\) over the entire two-parameter family. A periodic material shear can be chosen separately for the return band and kept fixed during the motion. This leaves all these assertions valid.

## Physical position, periodic closure and full metric

Use the original functions \(j(w)>0,\ K_m(w)>0\), where the material transverse arc variable is \(d\rho=\sqrt{K_m}\,dw\). Write \(J=j^2,\ u=(dj/d\rho)^2,\ T=h^2,\ Y=\omega(h)^2\). The original embedding on the complete screw parameter cylinder has cylindrical radius \(r=\sqrt{J-T}/\omega\), height \(\zeta+h(s+U)\), and angle \(\omega(s+U)\). Its signed transverse derivative \(\zeta'\) switches smoothly at the verified maximum of \(Ju/[(J-T)]\) and obeys \(\zeta'(w+2\pi)=-\zeta'(w)\). Here and below primes on \(\zeta,U\) denote \(w\) derivatives. The original meridian coefficients are \(2\pi\)-periodic. [Original meridian, interval coefficients and unique frequency](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js)

Define
\[
 J_\gamma=J+\gamma,\qquad h_\gamma=\sqrt{h^2+\gamma},\qquad
 \zeta_\gamma'=\sqrt{1+\gamma/J}\,\zeta',\qquad
 U_\gamma'=L_*'(w)-h_\gamma\zeta_\gamma'/J_\gamma .
\]
Here \(L_*\) is any fixed smooth \(4\pi\)-periodic function. The integral of each new transverse derivative over \(4\pi\) is zero, since its part involving \(\zeta'\) is antiperiodic and \(\int L_*'=0\). Choose continuous integration constants. The actual new position is
\[
 X_\gamma=\bigl(r\cos(\omega(s+U_\gamma)),\
                r\sin(\omega(s+U_\gamma)),\
                \zeta_\gamma+h_\gamma(s+U_\gamma)\bigr).
\]
Its axial squared speed is \(\omega^2r^2+h_\gamma^2=J_\gamma\). Its mixed coefficient is \(J_\gamma L_*'\). Subtracting the squared mixed coefficient divided by \(J_\gamma\) from the transverse coefficient gives
\[
 r'^2+\frac{J_\gamma-h_\gamma^2}{J_\gamma}\zeta_\gamma'^2
 =r'^2+\frac{J-h^2}{J}\zeta'^2=K_m.
\]
Thus its first form \(J_\gamma(ds+L_*'dw)^2+K_mdw^2\) is exact for every \(s,w,h\). For \(\gamma>0\) the return pitch passes smoothly through the time where the original pitch vanishes. At \(\gamma=0\) the positive-root convention gives \(|h|\); this assigns the original positive-pitch geometry to both signs of \(h\), and provides continuous time dependence. The opposite root also works. A longitudinal rescaling and overall spatial scaling produce \(J_*=a^2J+b,\ K_{m,*}=c^2K_m,\ h_*^2=a^2h^2+b,\ \omega_*=a\omega/c\), with \(a,c>0,\ b/a^2=\gamma\).

## Mean curvature and the joint two-sided focal bound

Put \(k=-j_{\rho\rho}/j\), the original Gaussian curvature. The lifted warp satisfies
\[
 u_\gamma=Ju/(J+\gamma),\qquad
 k_\gamma=\frac{Jk}{J+\gamma}-\frac{\gamma u}{(J+\gamma)^2}.
\]
The radial component of the oriented surface normal \(N=(X_s\times X_w)/|X_s\times X_w|\) is \(\omega r\zeta'/\sqrt{JK_m}\). The square-root multiplier in \(\zeta_\gamma'\) preserves this radial normal component pointwise, and \(r\) is unchanged. Hence the normal curvature \(q\) along the screw orbit satisfies \(q_\gamma=Jq/(J+\gamma)\). Its square and the square of the mixed shape-operator entry obey
\[
 q^2=\frac{Y(J-T)-Ju}{J^2},\qquad m^2=\frac{TY}{J^2}.
\]
The first follows either by differentiating the axial helix or by subtracting intrinsic geodesic curvature from its spatial curvature. The mixed entry follows by differentiating its moving radial frame. Gauss' equation gives \(q\,\mathrm{tr}S=k+q^2+m^2\). The numerator on the right scales by \(J/(J+\gamma)\) under the lift, because \(J_\gamma k_\gamma-u_\gamma=Jk-u\). The signed trace is therefore unchanged where \(q\ne0\), and at the isolated turning latitudes by continuity.

The calculation uses the previously verified bound \(|\kappa_i|<1/.92\) on the original physical input. It implies \(|\mathrm{tr}S|\le k_0+k/k_0\), \(k_0=1/.92\). Away from a zero of \(D=Y(J-T)-Ju\), one also has the exact identity
\[
       (\mathrm{tr}S)^2=(Jk-u+Y)^2/D .
\]
For each \((w,h)\) cell the evaluator encloses \(k_\gamma\) over 32 closed subintervals of \([0,4]\). With \(c=1/.885\), it verifies \(k_\gamma<c^2\) and \(|\mathrm{tr}S|<c+k_\gamma/c\), either using the old wall or using the displayed identity where the directed lower bound of \(D\) is positive. The latter two inequalities are equivalent to both principal curvatures lying in \((-c,c)\). All combinations of \(w\in[-\pi,\pi]\) and \(T\in[0,1.557^2]\) are covered, including \(T=0\); the other half of the physical meridian has the same squared trace and Gaussian curvature. Increasing \(T\) increases the maximum defining \(Y\), which gives directed endpoint bounds on each time cell.

The run visited **527,754** cells, closing **50,648** by the transferred trace bound and **213,741** by the direct expression, with **zero** unresolved cells. D independently replayed the full directed test, including the original frequency computation. C independently checked the signed trace and the zero-turn continuation. The base input blob is `2bc919093bba73b198cb544d000a2d9ac776a414`. This focal proof applies to the full screw extension and all its restricted open strips. A proposed return on a thick closed surface must additionally control distant feet, initial diameter, orientation and its physical joints. [Reproducible script](../scripts/r940_price_a_continuum_of_closed_meridians_after_adding_the_same_constant_to_the_metric_and_squared_pitch.js)

## Matching the full area-weighted mean-curvature distribution on two distinct bands

At each \(w\) choose a fixed physical screw-coordinate width \(b(w)>0\) for the original strip, and give the lifted strip width \(b(w)\sqrt{J(w)/(J(w)+\gamma)}\). Material points may be paired by copying the relative axial coordinate within their respective intervals. Each strip has a fixed smooth material domain over time. All the local invariants above are independent of the axial coordinate. Since the area elements before tapering are respectively \(\sqrt{JK_m}\,ds\,dw\) and \(\sqrt{(J+\gamma)K_m}\,ds\,dw\), for any bounded Borel function \(F\) the two true integrals of \(F(w,H)\) agree at each time. In particular, at each latitude the two bands contribute equal area and equal integrated mean curvature in the displayed orientations. A closure in which the two displayed normals have opposite outward signs would cancel their two contributions to the signed total mean curvature. The finite-placement calculations use their own widths and outward signs.
