# An exact equatorial collar of the visible waist at the original metric

The material metric is the original R395 metric throughout. The equator is the R429 physical parallel obtained by scaling its length and using its arclength label. The two complete-field computations below use the 28-span field `c3f9ccfabc7130e591806069ef7e61e4a021c8785d88cbc78a309e2b4c0a701b`, whose XYZ corrections have zero two-jets at this parallel.

## Exact Cauchy data

Write the original metric in signed meridian arclength as \(ds^2+f(s)^2du^2\), with \(s=0\) on the equator. Work on the analytic one-sided outer wall and reflect its image across the equatorial plane. The source near this end is real analytic. The shooting condition and \(r_v(1)=0\) give \(B_v=C=C_v=f_v=0\) there. With \(b=\varepsilon B(1)\), the unscaled planar curve is \((r-3b\cos3\xi)e_r+b\sin3\xi\,e_\theta\). Its derivative has moving-frame components \((8b\sin3\xi,r,0)\). Scale the curve by \(\sigma=f/\operatorname{mean}|X_\xi|\) and write it using its constant-speed material angle. In particular these are actual points of the previously specified visible equator. The shooting root and mean-length quadrature in the directed source give

| Geometric quantity at the equator | Directed enclosure |
|---|---|
| Intrinsic Gaussian curvature | \([-.603271491,-.603268873]\) |
| Scale \(\sigma\) | \([1.0000184015,1.0000188068]\) |
| Signed parallel curvature \(k_u\) | \([.29201810,1.05776181]\) |
| Signed meridian curvature \(K_g/k_u\) | \([-2.06587017,-.57032582]\) |
| Difference of the two material triangle radii | \([.20822924,.20823288]\) |

Indeed \(K_g=-g_{uu,vv}/(2 e\,g_{uu})\) here and
\[
 k_u=\frac{r^2-24rb\cos3\xi+64 b^2\sin^2 3\xi}
 {\sigma(r^2+64b^2\sin^2 3\xi)^{3/2}} .
\]
The radius difference gives the lower bound on displacement after arbitrary Euclidean material registration by R417, independently of how the surface is extended.

Use \(e_1=X_s=e_z\) at the equator, choose the positive oriented unit tangent \(e_2=X_u/f\), and take \(n=e_1\times e_2\). Denote the coordinate second fundamental form entries by \(L,M,N\). Initially \(M=0\) and \(N=f^2 k_u>0\). The Gauss equation eliminates \(L=(K_g f^2+M^2)/N\). Codazzi gives the explicit analytic system
\[
 N_s=M_u+(f'/f)N+ff'L,\qquad M_s=L_u-(f'/f)M.
\]
Its right hand side is analytic in the data, the two unknowns, and their first angular derivatives on \(N>0\). The first-order Cauchy–Kowalevski theorem applies in its noncharacteristic form. Uniqueness patches finitely many angular neighborhoods on the compact initial curve and makes the solution periodic.

Integrate the Gauss–Weingarten frame and \(X_s=e_1\) starting with the actual closed curve, its tangent, and its vertical transverse derivative. The Gauss–Codazzi equations give compatibility of the angular frame equations. The initial angular equation holds because \(f'(0)=0\) and the initial curve is planar with its prescribed curvature. ODE uniqueness preserves both the frame equations and \(X_u=f e_2\). The initial frame and initial position are periodic, so the resulting position closes in angle with no period ambiguity. At the reflecting seam \(X_s=e_z\), \(X_{su}=0\), and \(X_{ss}=Ln\) lies in the equatorial plane. Reflection in signed arclength gives a genuine two-sided \(C^2\) collar at the prescribed metric. Rotation in space accompanied by the material angle shift gives the entire phase family on this common positive-width collar. The actual point-curvature bounds and compactness give a smaller positive collar on which both absolute principal curvatures are below 2.695. The certified statement supplies no numerical lower bound on collar width. The two outer ends of this annulus still require a complete extension.

## Actual finite positions

The direct space-curve velocity formula \(X_v=-f_v q' N_\mathrm{curve}/|T_\xi|+\sqrt{e-(f_vq'/|T_\xi|)^2}\,B_\mathrm{curve}\) also gives \(F=0,E=e,\partial_v|X_\xi|=f_v q'\) for a smooth exact solution. Its method of lines at \(v=.96\) yielded measured physical errors \(2.8391\,10^{-5},7.977\,10^{-7},1.600\,10^{-8},5.305\,10^{-10},2.805\,10^{-10}\) for cutoffs 18,30,42,54,72. The high frequencies degraded farther from this rim. A closed three-mode C² blend of the 30-mode front retained its two original fit maxima .00474514 and .00474684. It reduced the error at \(v=.975\) on its fully applied tail, from .00380667 to .000226584, while producing .00867857 at \(v=.925\). This experiment yielded no strict whole-field improvement.

The Codazzi program instead evolves \(N,M,e_1,e_2,n,X\) together. At every station it differentiates the actual Fourier position and velocity in angle to evaluate its whole first and second forms. For 256 angular samples and cutoffs 32,48,72, observed errors were

| Native meridian parameter | 32 | 48 | 72 | Measured maximum absolute curvature, 72 |
|---|---:|---:|---:|---:|
| .96 | 2.542e−7 | 1.532e−9 | 8.061e−13 | 1.69459 |
| .84 | 2.755e−6 | 8.143e−9 | 2.435e−12 | .95254 |
| .78 | 2.290e−5 | 7.137e−7 | 3.660e−9 | .90522 |
| .74 | 2.081e−4 | 2.415e−5 | 9.114e−7 | 1.58209 |
| .72 | 7.817e−4 | 1.826e−4 | 2.061e−5 | 2.49344 |

All three traces retained through .72. The actual curvature at .715 crossed the 2.695 selection threshold. These station values are numerical observations. The analytic collar existence above does not assert this entire measured interval.

Run `3f95_short_waist_equator_cauchy_data.py` for the directed equator. Run `3f95_short_waist_equator_codazzi_front.py PARENT --expected c3f9ccfabc7130e591806069ef7e61e4a021c8785d88cbc78a309e2b4c0a701b --samples 256 --degree K --end .70 --stations 61 --step .003 --out FRONT` for each listed cutoff. The independent velocity and low-harmonic blend programs use the same parent and require its matching coefficient digest.
