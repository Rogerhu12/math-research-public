# A single full polar disk with a planar Neumann waist

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. This changes the outer-boundary construction. The signed radial coordinate $s$ runs from the pole to the top of the central vertical band. The metric there has $f=1$, $f'=K=0$. With $C=(0,0,.24)$ prescribe $\rho_s=-.11$ on the whole waist. The incoming R327 profile supplies the desired shoulder shape for later fitting. The nonlinear disk can choose its other waist coefficients.

**Planarity and cylindrical continuation.** For an exact regular solution with $h>0$ and $n\ne0$ on the waist, R356 gives $m=(\partial_u\rho_s-f'\rho_u/f)/(fh)=0$ and $l=(K+m^2)/n=0$. Consequently the physical unit radial direction $V$ has $\partial_u V=0$, and $X_u\cdot V=0$. The waist is a planar unit-speed curve. After aligning the threefold axis, $V=-e_z$ and the selected Neumann constant places it in $z=.35$. The second jets match its straight vertical cylinder: $X_{ss}=0$, $X_{su}=0$, and $X_{uu}$ is the second derivative of the common curve. The lower cap may be reflected at the other end of the central band. This is a conditional exact sewing statement. For a finite reconstruction the source separately imposes the physical waist jets by a quintic lift, with the resulting first fundamental form reevaluated.

The fixed circular shoulder on $0\le q=\pi/3-u\le.79$ requires the additional trace
$$
 \rho(u)=\tfrac12\{d^2+R^2+2dR\cos(.617q)+.11^2\},\qquad R=1/.617,\quad d=A-R.
$$
Here $A=.9027109043003549$ is the numerical centre parameter of the R327 comparison. Its exact definition remains in R327. The entire Neumann boundary condition by itself imposes no circular shoulder. For a planar equioriented unit-speed waist its curvature is $(1-w'')/\sqrt{2w-(w')^2}$ where $w=\rho-.11^2/2$ and the outward support is positive. The code reports this shoulder discrepancy separately.

**Mixed-curvature profile.** A positive-curvature inner portion uses a tangent angle $\psi=\psi_T[(1-b)h_1(v)+bh_j(v)]$, where $h_n(v)=((n+2)v^n-nv^{n+2})/2$ and $v$ is normalized meridian arclength. The negative outer portion has length $L_-$ and $\psi=\psi_e+k L_-(1-v^2)/2$. Radius and height integrate $\cos\psi$ and $-\sin\psi$. The join angle, derivative and radius fix $\psi_e,k$ and the inner length. This cap continues across the reversed quartic and constant-negative-curvature sleeve down to the waist. Its top height is determined by $z=.35$ there. The formulas preserve $f,f',K$ at the joins. Evaluation uses 16-point Gaussian quadrature for the meridian integrals. It is numerical, without an outward rounding bound in this source.

The reference radial Darboux linearization acts on $v(s)\cos(3mu)$ by
$$
 h k_\theta v''+
 \left(h k_s\frac{f'}{f}+2K\rho_s\right)v'
 -\left(h k_s\frac{(3m)^2}{f^2}+2K\right)v=0.
$$
A regular transfer is started close to the pole with logarithmic derivative $3m$. For $L_-=.05$, $b=.88$, $j=5$, the first nonconstant Neumann derivative changes sign near sleeve length $Y=.16488$. The finite computations then solve the full nonlinear equation with a nonzero first Dirichlet coefficient. The mixed-type operator and its higher angular modes would require additional estimates for an exact bifurcation theorem.

At first coefficient $.025$, piecewise residual minimization with localized radial functions has so far produced the following direct, physical full-cap measurements. These are design levels because $Y$ is refined in the solve. All rows use 73 radii, 145 half-sector angles and integration split at the three actual meridian breakpoints.

| Angular order | Global + three local orders | $Y$ | Physical Gram peak | Sampled reconstructed-form curvature |
| ---: | --- | ---: | ---: | ---: |
| 6 | 9 + 3×4 | .164786864626 | .000118058604 | 3.08624 |
| 9 | 11 + 3×6 | .164851462020 | .000009205499 | 3.08561 |
| 13 | 13 + 3×8 | .164880978636 | .000002483277 | 3.08558 |
| 17 | 15 + 3×10 | .16488284831806424 | .000000796251 | 3.08555 |

At 17 modes this full open cap has a sampled physical Gram peak below $10^{-6}$. It is still a changing-$Y$ design measurement, before physical seam repair and continuous-domain enclosure. At 13 modes the actual waist height, radial velocity and radial acceleration differed from the planar vertical sewing values by at most $1.314\cdot10^{-6},1.315\cdot10^{-6},1.533\cdot10^{-6}$ on that grid. The waist is noncircular with radius near $.975$ to $1.025$. The separate option `--reflect` exports finite position, first radial derivative and second radial derivative into radial quintics, forces the exact planar sewing and measures the resulting cap and central strip on common knots. The `--elements` option uses four $C^2$ radial elements with genuine interior value/derivative/second-derivative degrees of freedom. The fixed-metric switch freezes the numeric $Y$ at every level.

~~~sh
node scripts/3f95_strong_waist_neumann.cjs
node scripts/3f95_strong_waist_neumann.cjs --elements --reflect
node scripts/3f95_strong_waist_neumann.cjs --elements --reflect --fixed-Y --Y .16485
~~~

The entire waist Fourier data from the original R327 sampled meridian have first coefficients $.09137104242,.01901529588,.00647173837$. With only the first coefficient fixed at $.025$, a separate global scalar solve gives actual scalar output coefficients $.00129350,.00013218$ at orders two and three. Larger first amplitudes generate a stronger waist deformation, but the first tested $.091371$ design had physical Gram $.04959$ at low order and a shoulder curvature range $.4924$ to $.9960$ in its scalar reconstruction. It does not supply the rigid moving arms. A closed mother obtained by reflection also needs arms or another image-changing motion to contribute to the problem's held and Euclidean-quotiented displacement.
