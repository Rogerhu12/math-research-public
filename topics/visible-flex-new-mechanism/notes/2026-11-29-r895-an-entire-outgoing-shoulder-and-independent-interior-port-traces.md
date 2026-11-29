# R895 supplement. An entire outgoing shoulder on the fixed metric, with independent spatial traces at its outer cut

## 8. The rotational reference and a released outgoing shoulder

Keep the seven-section R895 construction, the R877 positive metric and the R893 stationary shell. Write \(s_c=.43+B,\ h=2/5,\ s_e=s_c+h,\ y=(s-s_c)/h,\ t_e=\operatorname{binary}(.82),\ C=1/512,\ \sigma=\operatorname{binary}(1.02)/\operatorname{binary}(.22)\). In the outer material let \(\xi=C(1-t)/(1-t_e)\), \(D=R_B-\sigma\xi\), \(z_B=\operatorname{binary}(-.61)\). R877 and R878 §5 give the rotational solution on the outside of the cone. Choose the height orientation that agrees with the R884 logarithmic port. Its complete world on the two incident subannuli is
$$
\begin{aligned}
X(s,\phi)&=D(s)e_r(\phi)+Z(s)e_z,\\
D(s)&=D_e-h\int_y^1\cos\vartheta(x)\,dx,\qquad
Z(s)=Z_e+h\int_y^1\sin\vartheta(x)\,dx,\\
D_e&=R_B-\sigma C,\qquad
Z_e=z_B+\sigma\int_0^C W(v)\,dv,\\
X(t,\phi)&=(R_B-\sigma\xi)e_r(\phi)
+\big[z_B+\sigma\int_0^\xi W(v)\,dv\big]e_z\qquad(t_e\le t\le1).
\end{aligned}
$$
Consequently \(X_s=\cos\vartheta\,e_r-\sin\vartheta\,e_z\) on the first subannulus. On the second, the increasing-\(s\) tangent is \((e_r-W e_z)/\sqrt{1+W^2}\). These maps have exactly all three prescribed Gram entries. At the cone the increasing radial tangent is \(-3e_r/4-\sqrt7\,e_z/4\) and the radial acceleration vanishes. At \(s_e\), \(W(C)=C^4/2,\ W'(C)=2C^3\), so the prescribed \(\vartheta(1)\) and \(\vartheta_s(1)=-W'(C)/[\sigma(1+W(C)^2)^{3/2}]\) give the same tangent and acceleration. At the hard outer circle \(W,W'\to0\), so both radial traces are those of the original horizontal disk in the original material coordinates. Positions and radial first derivatives agree as functions of the entire angular label at every join. This gives all first, mixed and pure angular traces there. Rotation transports this statement to the required phase labels. At \(\gamma=0\) the actual circular cone meets this exact wing.

Two restrictions guide the finite input. On \(0<y\le1\), the Bernstein control differences of the turn are \(0,\ \vartheta_+-hp/3-\vartheta_0<0,\ hp/3<0\), with \(p=\vartheta_s(1)\). Here \(0<\vartheta\le\vartheta_0<\pi\), so \(D_{ss}=-\sin\vartheta\,\vartheta_s>0\) and \(K<0\). With the *entire rotating Cauchy frame fixed at* \(s_e\), the tangential normal curvature is nonzero there. R875 then gives agreement with the rotational isometry on compact negative subbands, continuing through every \(0<y\le1\) using the nonzero angular normal curvature \(\sin\vartheta/D\). By continuity the limiting left boundary is a circle. The nonconstant physical curvature of the logarithmic port at \(\gamma\ne0\) rules out this particular pair of exact endpoint frames. Prescribing just the hard data at \(t=1\) leaves the Cauchy frame at \(t_e\) free.

There is also a quantitative cost at the middle of the rotational wing. From R895 §1,
$$
 \vartheta_s(1/2)=\frac{3(\vartheta_+-\vartheta_0)}{2h}-\frac{p}{4},
 \qquad |\vartheta_s(1/2)|>9.070.
$$
The absolute meridional principal curvature equals this number, exceeding \(1/.12\). The zero-shape exact reference alone fails the fixed .12 normal-ball test. The threshold \(.03\operatorname{diam}F_0\) uses the actual full initial image of a candidate and requires its own comparison.

A single field frees both locations while keeping the true full marked hard ends. With \(S(x)=x^3(10-15x+6x^2)\) on \([0,1]\), extend \(S\) by its constant values. Define
$$
 V=64 y^3(1-y)^3\quad(0\le y\le1),\quad V=0\ \text{elsewhere},\qquad
 \omega=
 \begin{cases}
 S(2y-1),&s_c\le s,\ t\le t_e,\\
 1-S((t-t_e)/(1-t_e)),&t\ge t_e .
 \end{cases}
$$
Use angle functions \(1,\cos\phi,\sin\phi,\cos2\phi,\sin2\phi\) and the spatial frame \(e_r,e_\phi,e_z\). For each of their fifteen products \(J\), add one independent \(v_J VJ\), and three independent \(c_{jJ}\omega(t)(t-t_e)^jJ/j!\), \(0\le j\le2\). At \(s_c\) and the hard rim, all added material traces through order two vanish. The three cutoffs multiplying \(c_{jJ}\) have the identity matrix of value, first and second \(t\) derivatives at \(t_e\). Hence the 45 actual spatial coefficients set independently the vector-valued position and first two material derivatives at this interior port, with five angular harmonics in each moving-frame component. The induced angular and mixed traces are their angular derivatives. No axisymmetry or rotating Cauchy frame is imposed there. For example, at \(y=1/2\), \(V=1,\ V_y=0,\ V_{yy}=-24\). A constant radial coefficient has zero first meridional variation there and changes the normal meridional acceleration by magnitude \(24|\sin\vartheta|/h^2\) per unit coefficient on the reference. This is a genuine curvature direction. The 15 inner rounded-shoulder coefficients remain independent. The 75 shape coefficients, 336 original spatial directions and four distinct old/new amplitude and insertion coordinates give 415 free directions on this branch. Each of the two signs of the inner rounded connector is available.

For a nonround left trace, add the quintic Hermite extension on the central turn of the *actual* differences in value, first and second \(s\)-derivatives at \(s_c\), with zero correction traces at \(s_e\) in exact arithmetic. This evaluates at every original azimuth and at every \(\gamma\) in \([-3/20,3/20]\), including the full moving-frame registration. The 45 free cut traces are added on both sides of \(t_e\). Even with \(v=c=0\), two nonmatching exact Cauchy datasets do not become an isometry by this interpolation. The full candidate is scored against the original target.

The finite representation uses the two stored directed polynomials of §7 for the signed right increments. An exact rational power-to-Bernstein conversion fixes one binary control net per increment. Its coefficient conversion debt and derivative debts are recorded. The right outer position uses \(z_B+\sigma\xi^5/10\), and its actual position and first two radial derivatives supply the Hermite differences at \(s_e\) after conversion by the common finite material clock. At the cone the incident data come directly from the finite periodic cone, including its actual \(\gamma\) variation. This gives the common finite Cauchy traces on both sides of each join. Finite evaluations retain roundoff. The uncoupled polynomial exterior, interpreted at the exact named constants and with all release coefficients zero, satisfies \(F=0,\ G=D^2\) and
$$
 \left|\frac{E}{m^2}-1\right|
 =\left|\frac{1+\xi^8/4}{1+W(\xi)^2}-1\right|
 \le64C^6=2^{-48}.
$$
This uses \(0\le W(\xi)\le 8\xi^3\) and \(\xi^8/4\le64\xi^6\). Its position error from the exact rotational reference is bounded by \(2\sigma C^4\). Nonzero release coefficients must pay their own full target errors, including in the outer collar. The numerical code separately retains endpoint roundoff, principal curvatures, all signed normal-ball pairs, phase comparisons and the remaining global tests on both grids. Neither an exact rotating subannulus nor the curvature direction certifies the complete active and stationary shell.

### The circular phase starts the same uniqueness argument from the cone

There is a second use of the R875 theorem. Its §3 needs \(C^1\) curvature on the *one-sided* closed neighborhood into which the argument proceeds. The turn is analytic from the right at \(s_c\). Here
$$
 K=\frac{\sin\vartheta\,\vartheta_s}{D},\quad K(s_c)=0,\quad
 K_s(s_c+)={\sqrt7\over4D_0}\,
 \frac{6(\vartheta_+-\vartheta_0)-2hp}{h^2}<0 .
$$
The derivative on the flat cone side can be zero. No continuation from negative curvature through a positive region is needed. On the full labelled circle at \(\gamma=0\), both \(F\) and \(F_s\) of the exact cone equal the rotational data. The angular second form there has the strictly nonzero value \(D_0\sqrt7/4\), up to a global normal choice. R875 §3 forces the rotational solution on the outer negative side and §2 continues it to the middle. Thus **every exact \(C^2\) isometric full insertion that retains this actual circular cone at any phase** has reach at most \(1/9.070\) at that phase. Changing the 45 spatial traces at the far cut cannot avoid this consequence while those hypotheses persist. This excludes the prescribed fixed .12 ball as an exact full-family certificate. It supplies neither a quantitative impossibility for a \(10^{-6}\) error allowance nor a comparison with \(.03D\) without the true \(D\). A blended field and a finite interpolated cone need their own geometry.

A further family frees the circular phase itself. Set
$$
 \gamma(\beta)=w(\beta)A+[1-w(\beta)]B,\qquad
 w(\beta)=\cos^2\beta,\qquad -3/20\le A,B\le3/20 .
$$
The two bounds imply the full all-phase port domain by convexity. The two actual amplitude directions are \(w\,\partial_\gamma F\) and \((1-w)\,\partial_\gamma F\), before the same registered rigid rotation at the phase. The R893 amplitude and insertion coordinates stay independent. The original \(B=0\) branches remain available. With \(A B>0\) this family avoids a zero log-port amplitude at every phase. For \(AB\le0\), the preceding obstruction applies to the ideal exact full insertion. When \(A\ne B\) the root satisfies \(w=-B/(A-B)\); this fraction is evaluated exactly for the two supplied binary endpoints. If both are zero every phase is circular. A sign-definite interval alone gives no reach, isometry or noncongruence qualification.

The new families have 416 free directions. Numerical measurements use both endpoint phases, the midpoint phase, and an additional phase on both complete material charts and both spatial grids. When there is an interior zero, its numerical phase is computed from the exact weight. Its realized amplitude is retained with the interval test. At other candidates the fourth measurement is at \(\pi/8\). During each Jacobian and its independent signed tests those phase labels and the geometric selectors are frozen at the current candidate. Trial qualification determines the additional phase again from the actual proposed endpoints. This tests the specified phase families and their physically registered extra surface without identifying finite observations with an all-phase certificate.


### A bound at every deep material label after release

For complete insertion of an outgoing-wing candidate, take \(t_e\le t\le1\) and all angular labels. This part consists of the explicitly stored exterior field and the three vector-valued trace releases. Both rotate together with the active body as its phase varies. Put \(L=1-t_e\), \(C=1/512\), \(R_B=\operatorname{fl}(1.02)\), \(\sigma=R_B/\operatorname{fl}(.22)\), \(m_*=\sigma C/L\), \(R_*=R_B-\sigma C\). These last two numbers are positive lower bounds for the original material speed and radius. On this interval write \(\xi=C(1-t)/L\). The genuine radial metric speed is \(m_*\sqrt{1+W(\xi)^2}\), with \(|W|\le8\xi^3\), while its angular radius is \(D=R_B-m_*(1-t)\). The released Cartesian field uses the actual binary constants \(K=\operatorname{fl}(C/L)\), \(c_r=\operatorname{fl}(\sigma)\), \(c_z=\operatorname{fl}(\sigma/10)\) in its radius \(R_B-c_rK(1-t)\) and height \(z_B+c_z K^5(1-t)^5\).

Split this whole material interval into sixteen closed equal cells. On one such cell starting at \(t_0\), put \(a=c_r K/m_*\), \(d=|c_rK-m_*|L/R_*\), \(z_1=5|c_z|K^5(1-t_0)^4/m_*\). In the true material orthonormal coordinates the two squared singular values of the unreleased body lie respectively in
$$
\left[a^2/(1+64\xi(t_0)^6),\,a^2+z_1^2\right],
\qquad [(1-d)^2,(1+d)^2].
$$
The cross term vanishes. Denote by \(e_0\) the largest distance from either interval to \(1\), using both endpoints, and check \(e_0<1\).

Each release has radial factor \(H_j=(1-S_5((t-t_e)/L))(t-t_e)^j/j!\) with \(j=0,1,2\). For each order \(i=0,1,2\), re-expand \(H_j^{(i)}\) in Bernstein form on the current cell and take its largest absolute control. A real angular wave of order \(n\) times an axial unit vector has derivative bounds \(n^k\), \(0\le k\le2\). For the rotating radial and tangential vectors the corresponding bounds are \((n+1)^k\), by the product rule. Multiply these bounds by the absolute value of each supplied binary coefficient, sum and divide by \(m_*^i R_*^k\). Call the result \(b_{ik}\). Set \(\delta=b_{10}+b_{01}\). The normalized two-column derivative has operator perturbation at most \(\delta\), hence the perturbed Gram operator error is bounded above by
$$
e_0+(2+e_0)\delta+\delta^2.
$$
Its smallest tangent singular value is at least \(s_*=1-e_0-\delta\). When \(s_*>0\), the maximal absolute principal curvature on the cell is bounded above by
$$
\frac{20|c_z|K^5(1-t_0)^3/m_*^2+(2a+1+d)/R_*+
b_{20}+2b_{11}+b_{02}}{s_*^2}.
$$
Indeed the norm of each unreleased normalized Cartesian second derivative is bounded by the corresponding pure radial, mixed and angular term in the numerator. Projecting each derivative onto the unit normal reduces its magnitude. Dividing the resulting bound for the second fundamental form by the lower bound for the first form gives the stated quotient. Derivatives of the material normalization, if included as connection terms, are tangent and have zero normal component. The formulas cover the entire exterior for the canonical binary-coefficient field and the original target, independently of the finite evaluation grid. Arithmetic errors of individual floating-point evaluations, the remainder of the active shell, all active–static contacts and the global phase separation remain separate obligations. A wide upper bound or a nonpositive \(s_*\) records an unresolved test.
