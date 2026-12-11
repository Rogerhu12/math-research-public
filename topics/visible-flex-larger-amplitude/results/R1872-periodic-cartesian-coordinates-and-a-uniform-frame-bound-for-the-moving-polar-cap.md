# A periodic Cartesian realization of the full positive cap from its single height field

**Status: proved reconstruction formulas, with a finite numerical check on the complete physical disk.** At the fixed material circle $x_*=16/5$, R1878 prescribes the height of the marked positive cap from the balanced R1808 pair. This result develops the entire comparison cap into one three-dimensional position field, including its moving pole and its full boundary two-jet. At 25 time nodes and a second set of 24 times, independent position differentiation gives relative errors below $2.38\,10^{-11}$, $1.01\,10^{-11}$ and $1.15\,10^{-9}$ in the three metric components of the high-order realization. The mathematical comparison and its numerical representative are distinguished below. R1868, R1954 and R1958 concern the exact elliptic solutions and their quantitative normal balls.

## A signed radial formula on the actual disk

Let $r=1/G_{\rm mer}(x)$, $R=1/G_{\rm mer}(16/5)$ and $y=r/R$. Use the normalized material basis $e_r=\partial_r$, $e_v=r^{-1}\partial_q$. In this basis write the original cap metric as $(E,f,G)$, $D=EG-f^2$, with $K_g$ its intrinsic Gaussian curvature. For any regular trial height $z$, set
$$
 a=g-dz^2,\quad u^2=1-|dz|_g^2,\quad
 A=E-z_r^2,\quad B=f-z_r z_v,\quad J=\sqrt D\,u/\sqrt A.
$$
Suppose $u>0$. Write $h=\operatorname{Hess}_g z$, $p^v=(Ez_v-fz_r)/D$. Let $\gamma^v_{rr}$ denote the $e_v$ component of $\nabla^g_{e_r}e_r$. The following first-order construction requires a pole with positive horizontal Jacobian. It extends by limits to smooth Cartesian data at $r=0$.

Identify the horizontal plane with $\mathbb C$. At the pole take the upper triangular square root of the horizontal Cartesian metric. Thus the differential of the initial horizontal chart sends the first basis vector to a positive real number and the second to a complex number with positive imaginary part. Write $e^{i\theta(0,q)}$ for the direction of this differential applied to $(\cos q,\sin q)$. For every ray solve
$$
 \theta_r=(\gamma^v_{rr}-h_{rr}p^v/u^2)\,J/\sqrt A,\quad
 L_r=\sqrt A\,e^{i\theta},\qquad L_v=(B/\sqrt A+iJ)e^{i\theta}.
$$
The proposed position is
$$
 Y(r,q)=\int_0^r L_r(s,q)\,ds,\qquad F=(\Re Y,\Im Y,z).
$$
Its angular variable is periodic. In particular a separate period adjustment at the outer circle is unnecessary.

For the proof choose a positive orthonormal frame of $a$ with first vector $e_r/\sqrt A$, and connection $\omega$ defined by $\nabla e_1=\omega e_2$. Since $\nabla^a-\nabla^g=-\nabla_g z\otimes h/u^2$, $\omega_r$ is exactly the displayed right hand side for $\theta_r$. The curvature identity is $d\omega=-K_a\,dA_a$. The difference $d\theta-\omega$ has zero radial component and angular component
$$
 b(r,q)=\int_0^r K_a(s,q)\sqrt{D(s,q)}\,u(s,q)\,s\,ds .
$$
The integration constant is zero by the common Cartesian differential at the pole. If $\beta=L_r\,dr+rL_v\,dq$, the torsion-free frame equation gives $d\beta=i(d\theta-\omega)\wedge\beta$. Integrating its two components from the pole yields the actual two derivatives
$$
 Y_r=L_r,\qquad Y_q/r=L_v+\frac{i}{r}\int_0^r L_r(s,q)b(s,q)\,ds .
$$
Finally, the curvature formula for the metric $a=g-dz^2$ gives
$$
 K_a={K_g\over u^2}-{\det_g h\over u^4},\qquad
 K_a\sqrt D\,u=-K_g\sqrt D\,u^{-3}\left({\det_g h\over K_g}-u^2\right).
$$
Consequently the radial component of the metric of $F$ equals $E$ exactly. The signed double integral determines the other two components, also when the trial height has a nonzero scalar residual. When that residual vanishes, all three components agree with $g$. The center regularity follows directly for regular Cartesian input: parallel transport the original tangent vectors along the rays using the smooth metric connection in Cartesian coordinates, then integrate the transported radial vector along the straight segment from the origin. These operations depend smoothly on its Cartesian endpoint to the available order. This argument for a height field does not assign Cartesian center regularity to an arbitrary truncated tensor interpolant.

## Actual fixed controls, positions and normalization

Use the original 13 Chebyshev time controls, 23 Jacobi radial coefficients per angular order and cosine orders $0,\ldots,36$ of R1860. Add the R1878 prescribed height and the original zero-Dirichlet correction. The finite representative uses $b=.004$ and $d_0=2.9430145053315812\,10^{-6}$; the rigorous balanced parameter $d^*$ lies in its previously enclosed interval. The numerical tables refer to $d_0$. Both discretizations integrate the identical fields. One has 97 radial nodes, 193 angles and 13 time nodes, the other 145 radial nodes, 257 angles and 25 time nodes. The angles are $2\pi j/N$ without the duplicate endpoint. Time and radial nodes are ascending Chebyshev--Lobatto points on $[0,1]$. At each phase the horizontal pole is $(0,0)$ and the height is the original Dirichlet comparison height, with the upper triangular pole gauge above.

The three columns below are maxima of
$$
 {|F_r|^2-E\over E},\quad
 {(F_r\cdot F_q/r)-f\over\sqrt{EG}},\quad
 {|F_q/r|^2-G\over G}
$$
in absolute value. These derivatives were evaluated from the stored three-dimensional position using its Chebyshev and Fourier differentiation matrices. At the pole, $F_q/r$ is obtained from $\partial_qF_r$. The extra times use the single polynomial in time determined by the complete nodal positions. Each such time was also developed independently from the height controls.

| Actual finite input | Radial | Mixed | Angular |
|---|---:|---:|---:|
| 13 nodal phases | $7.69\,10^{-12}$ | $5.52\,10^{-12}$ | $1.134\,10^{-9}$ |
| 12 additional phases | $4.20\,10^{-11}$ | $6.85\,10^{-12}$ | $1.142\,10^{-9}$ |
| 25 nodal phases | $2.28\,10^{-11}$ | $9.23\,10^{-12}$ | $1.145\,10^{-9}$ |
| 24 additional phases | $2.38\,10^{-11}$ | $1.01\,10^{-11}$ | $1.145\,10^{-9}$ |

At half time the high discretization gives a scalar Darboux residual $1.1364\,10^{-6}$ and an actual angular Gram error $1.1380\,10^{-9}$. The signed radial integral explains why the curvature residual and position error have different magnitudes. At both marked ends the reconstructed positions agree with the physical end cap after horizontal pole centering within $1.78\,10^{-15}$ in Euclidean distance. The two normalized derivatives from the radial and angular reconstruction formulas agree with their original end data within $4.22\,10^{-15}$ componentwise.

The high archive stores `position[k,i,j,:]` and `rimSix[k,a,j,:]`. The entries $a=0,\ldots,5$ are $F,F_x,F_q,F_{xx},F_{xq},F_{qq}$ in fixed world Cartesian coordinates. Writing $\xi=G'_{\rm mer}/G_{\rm mer}$ at $x_*$, one has $r_x=-\xi R$, $r_{xx}=(\xi^2-\xi')R$. These identities supply both $x$ derivatives and the mixed derivative. The angular derivative uses the original marked angle in radians. Upper and lower disks can use the prescribed physical placements of the R1958 family; the two intervening annuli still require a common metric and quantitative normal reach. The finite tables give actual positional input for that problem. They do not certify the full three-variable domain or a closed realization.

## Uniform comparison to the true balanced cap and its rim

On the entire space-time disk and the R1808 balance interval write $\tau=t(1-t)$, $D=\det g$, $J=K_gD$, $E(z)=\det_g(\operatorname{Hess}_g z)/K_g+|dz|_g^2$, and $\mathcal F(z)=J(E(z)-1)$. The separate directed calculation gives
$$
 |E(z)-1|<1.25941\,10^{-5}\tau,\qquad
 |\partial_q\mathcal F(z)|/J<8.31253\,10^{-5}\tau
$$
for $0<t<1$. Both quantities vanish at the endpoints. It uses the comparison height at each actual physical parameter, including $d^*$. The bars enclose the zero-defect quotient by continuity at both endpoint times.

Here are the additions to the coefficient and degree proof of R1864. On each of its 24 radial strips and four angular cosine intervals, freeze the fourteen R1860 errors and the two time-series errors in their original enclosures. Let $N$ denote the resulting cleared numerator of the residual divided by $\tau$, with positive denominator $D J_N$ where $J_N=DJ$. Fit a degree $(4,8)$ tensor Chebyshev weight $W$ to the reciprocal of the denominator on this rectangle. Regard its binary coefficients as fixed exact inputs. A direct interval lower bound for $WDJ_N$ on every closed radial-angular cell proves positivity. On the Lobatto nodes bound $WN$ and $W\partial_qN$, then divide by this lower bound. For the derivative of $\mathcal F$ include the already bounded logarithmic term $2|D_q/D|$ from R1864. This procedure never differentiates the fitted weight.

Center the balancing interval at $.00000422$ with half-width $.00000246=h$ and use $d$ equal to the two endpoints and the center. Freeze $\sqrt{1+b^2+d^2}$ independently in its real interval; the remaining expression is polynomial in $d$. On the complex circle of radius $r_c=1/4$ centered at the same midpoint, the scalar ball products bound the polynomial and its $q$ derivative in modulus. The quadratic Lagrange interpolant on $-h,0,h$ has Lebesgue constant $5/4$. The Cauchy interpolation remainder is bounded by
$$
 M {h^3\over(r_c-h)(r_c^2-h^2)}
$$
when $M$ bounds the corresponding polynomial on the circle. Indeed $|\zeta(\zeta^2-h^2)|\ge r_c(r_c^2-h^2)$ there, $|\zeta-d|\ge r_c-h$, and $|d(d^2-h^2)|\le h^3$ in centered coordinates. This recovers every true balancing parameter from the same finite node tests. The weighted degrees in radius, cosine and time are at most $(312,104,23)$. Use the real Lobatto norm factors of R1864 at orders $(640,320,72)$. For the angular derivative the square of the sine times polynomial has degree at most 208 and its angular norm factor is taken to the power $1/2$. All 96 radial-angular rectangles and all times passed. The finite time polynomial, the actual admissible remainder parameters and the exact comparison-height amplitudes are the same as in R1864.

In particular the $2\,10^{-5}$ hypothesis in the six original R1864 physical rim coordinate tables now holds. Apply the same concave upper and lower barriers there with the smaller residual. The boundary conormal-height derivative lies in the narrower interval already used to propagate the physical frame. The horizontal heading in the half-turn centered gauge differs from its continuous comparison by less than $.00008574$ radians, position by less than $.000214$ and each of the three unit frame vectors by less than $.000108$. These bounds refer to the centered heading before the optional horizontal drift correction, in the gauge based at the $q=0$ rim point. Its vertical height is prescribed exactly. The six archived boxes for the true rim coordinates and frame become unconditional at $d^*$. The radial Cartesian representative above uses a pole-based gauge and the specified $d_0$.
