# R1276. The physical radius pencil on the whole helix tube and a strict second-order volume witness for any regular bending branch

## 1. The one-parameter inputs

Keep the single closed center of R1273,
$$
\gamma(q)=(1+\tfrac14\cos2q)e_r(q)+\tfrac14\sin2q\,e_z.
$$
Use arclength $s$ of period $L$, curvature $\kappa$, torsion $\tau$ and the periodic Frenet frame $T,N,B$. Allow the constant tube radius $\rho$ to be chosen once in $[.34,.35]$ as part of the initial design. Define
$$
e=N\cos v+B\sin v,\quad E=-N\sin v+B\cos v,\quad
h=1-\rho\kappa\cos v,\quad X_\rho=\gamma+\rho e,\quad D=\partial_s-\tau\partial_v .
$$
R1273 proves directly that $\kappa<7/5$, $\tau<-.071$, the center reach exceeds $.70$ (in fact it is at least $\min(5/7,\sqrt2/2)$), and $-\int\tau ds>10.70$, $L<7.12$. Hence $\rho\kappa<.49$, the reference has reach at least $\rho$ and diameter $2(1.25+\rho)$ throughout the stated radius interval. The same explicit registered comparison movie of R1273 still has two exact metric coefficients and a macroscopic chord difference, with its third coefficient given there. Comparisons between different radii below are design comparisons. Each isometry equation uses the one chosen $g_\rho=X_\rho^*g_{\rm Eucl}$.

We prove a full necessary and sufficient linear equation with the physical periods, including both circles $\cos v=0$. Its quadratic form gives orthogonality of genuinely nonrigid modes at distinct radii and a strictly signed radius derivative at every genuine mode. It also gives a strictly negative *volume second derivative* at any nonrigid tangent of an actual smooth closed isometric branch through $X_\rho$. We exhibit why this crossing calculation does not provide a global Fredholm inverse by itself. No existence of a nonrigid full mode or finite branch is assumed in the spectral conclusions.

## 2. One scalar field and both world periods

For a smooth infinitesimal isometry $V$, there is a unique world rotation vector $Y(s,v)$ such that $dV=Y\times dX_\rho$. This is pointwise linear algebra: the map from a three-vector to its two cross products with an independent tangent pair is injective, and its image is precisely the three-dimensional space satisfying the three linearized metric equations. The frame $T,E$ represents the two material unit directions $D/h,\partial_v/\rho$. Its orientation is inward; the outward normal is $e$.

The world form $Y\times dX_\rho$ is closed exactly when both first derivatives of $Y$ are tangent to the surface and the tangential endomorphism $dY\circ(dX_\rho)^{-1}$ has trace zero. Indeed expand $Y_1\times X_2=Y_2\times X_1$ in two orthonormal tangent vectors and their cross product. The two tangential conditions on derivatives and the one trace equation are all three components of this identity.

Write $u=Y\cdot e$, $w=-Y\cdot T$. The identities $e_v=E$, $De=-\kappa\cos v\,T$ give the following **globally regular** representation:
$$
Y=u e+u_v E-wT,\qquad Du=\kappa\cos v\,w.
\tag{1}
$$
In particular $w$ extends across both zero circles; requiring only a pointwise equation away from them would lose this condition. The trace equation follows from $Y_v\cdot E=u_{vv}+u$ and $(DY)\cdot T=-Dw-\kappa(u\cos v-u_v\sin v)$. In the original periodic coordinates it is
$$
L_\rho u=B_0u+\rho A u=0,\qquad B_0u=-u_{vv}-u,\qquad
Au=Dw+\partial_v(\kappa\cos v\,u_v)+2\kappa\cos v\,u .
\tag{2}
$$
The domain of smooth periodic $(u,w)$ satisfying (1) and the two differential expressions in (2) are independent of $\rho$. The nondifferentiated $Y$ and the coordinate operators here all use the *same center*. This is why the scalar equation is affine in the physical radius even though the first fundamental form is quadratic in it.

Along a transverse circle the exact world form is
$$
(Y\times dX_\rho)_v=\rho(uT+w e).
$$
Its world period vanishes exactly when
$$
\int_0^{2\pi} u\,dv=0,\qquad
\int_0^{2\pi} w\cos v\,dv=\int_0^{2\pi}w\sin v\,dv=0 .
\tag{3}
$$
For a solution of (1)–(2) the world period is independent of the chosen generator in its homotopy class. It is useful to state (3) for every $s$, as it necessarily holds on every physically closed solution. The other period must also vanish:
$$
\int_0^L Y(s,v_0)\times[T(s)+\rho e_s(s,v_0)]\,ds=0
\tag{4}
$$
at one fixed $v_0$. For periodic $u,w$ the world vector $Y$ is already globally defined. Equations (1)–(4) are sufficient: integrate the resulting closed one-form on the universal cover; zero periods on the two generators make the primitive a single-valued infinitesimal isometry. An arbitrary constant in its primitive is a translation. This proof keeps the fold compatibility and the genuine three-vector periods of the complete torus.

## 3. Positive crossing on physical modes

All integrals in this section use $ds\,dv$ over a full period rectangle. The vector field $D$ is skew under integration because $\tau$ is independent of $v$. For two smooth pairs obeying (1), including their regular $w$ values through the two folds, one obtains
$$
\langle z,Au\rangle
=-\int \kappa\cos v\,[w_z w_u+z_vu_v-2zu]\,ds\,dv .
\tag{5}
$$
No division by zero or end term occurs. For complex fields one takes conjugates on the first argument. The remaining symmetric bilinear form is
$$
b(z,u)=\langle z,B_0u\rangle=\int (z_vu_v-zu)\,ds\,dv.
$$
On the physical subspace (3), $b(u,u)\ge0$ by the circle Wirtinger inequality. Equality occurs precisely at $u=a(s)\cos v+b_1(s)\sin v$. For such a solution regularity in (1) implies $b_1'+\tau a=0$ and $w=(a'-\tau b_1)/\kappa$ independent of $v$. Equation (2) is then $w'+\kappa a=0$. The three scalar relations say exactly that
$$
Y=-wT+aN+b_1 B
$$
is a constant ambient rotation vector. Conversely a constant world vector gives these fields. Thus every actual nonrigid mode has $b(u,u)>0$, and
$$
\langle u,(\partial_\rho L_\rho)u\rangle
=\langle u,Au\rangle=-b(u,u)/\rho<0.
\tag{6}
$$
In (6) the operator is differentiated at fixed $u$ in its common fold domain, before imposing the radius-dependent world period (4).

Suppose $u_1,u_2$ are actual solutions at distinct radii. Pair (2) in opposite orders and subtract. By (5) one gets $\langle u_1,A u_2\rangle=b(u_1,u_2)=0$. The completion of the smooth zero-mean functions modulo their two first angular harmonics in the $b$-norm is separable: it is the Fourier Hilbert space with weight $n^2-1$ on $|n|\ge2$, with the usual $L^2$ integral in $s$. Each radius having an actual nonrigid mode supplies a nonzero vector in this space, orthogonal to the vectors supplied by all the other such radii. **At most countably many radii in the whole interval can admit a smooth nonrigid infinitesimal isometry.** Neither compact resolvent nor isolation of any of those radii is used. For a true mode the scalar projection of a radius derivative onto that mode is strictly nonzero. Existence of a mode, solvability of the complementary equations, and nonlinear continuation are separate questions. This countability result concerns smooth infinitesimal isometries of the specified references; it gives no exclusion for every continuous $C^2$ movie or any positive Gram tolerance.

## 4. Any regular nonrigid branch starts with a strict volume decrease

Let $F_t$ be a smooth one-sided or two-sided isometric movie on the full torus, with $F_0=X_\rho$ and nonrigid initial velocity $V$. It suffices here to have the indicated spatial derivatives and two continuous time derivatives for the following differentiations. Let $\nu_t$ be the outward normal. Small times retain embeddedness. Use the inward offset
$$
Z_t=F_t-\rho\nu_t .
$$
Its initial map $Z_0=\gamma(s)$ collapses each transverse circle. We use the signed volume functional of a periodic parametric surface even at this singular member, with sign chosen to give the positive enclosed volume of $X_\rho$. Since the parameter orientation $(s,v)$ is inward, it is $-\frac13\int Z\cdot(Z_s\times Z_v)\,ds\,dv$.

For any oriented smooth immersion its offset at signed distance $z$ has signed volume difference from the original equal to
$$
z\,\mathrm{Area}-z^2\int H\,dA+\tfrac13 z^3\int K\,dA .
$$
This follows by differentiating the cubic volume functional in $z$; the signed area factor is $\det(I-zS)$ for $S=-d\nu$. The polynomial identity holds even beyond the first focal point. Along the isometric movie the area and Gauss integral are fixed. The total signed mean curvature is also fixed, as can be checked directly. In a local outward-oriented orthonormal frame, $d\dot F=Y\times dF$ gives $\dot{\mathrm{II}}_{ij}=\nu\cdot(Y_i\times F_j)$ and hence $2\dot H\,dA=-d(Y\cdot dF)$. Its integral on the closed surface vanishes. The same argument applies at every time. It follows that the original volume and the signed volume of $Z_t$ differ by a time-independent constant.

Write $E_1=\dot Z_0$. Since $\dot\nu=Y\times\nu$, equations (1) and the world differential give
$$
(E_1)_v=-\rho\,Y_v\times e
=\rho\,[w_v E+(u_{vv}+u)T] .
\tag{7}
$$
The first time derivative of the signed volume is zero at $Z_0$ because $(Z_0)_v=0$. Its second derivative is
$$
\mathrm{Vol}''(0)
=-\int E_1\cdot[T\times (E_1)_v]\,ds\,dv
=\int T\cdot[E_1\times (E_1)_v]\,ds\,dv .
$$
There is no acceleration term since the initial transverse derivative vanishes. At each $s$, project $E_1$ onto the normal plane of $T$ and write this projection $P$. Equation (7) says $P_v=\rho w_v E$. Let $k=P\cdot e$. Then $k_v=P\cdot E$ and $P=k e+k_v E$, so
$$
k+k_{vv}=\rho w_v,\qquad \int k\,dv=0.
$$
The last equality follows by integration, and (3) ensures that the first harmonics of $w_v$ vanish, just as required for this periodic support function. Since $e\times E=T$, integration by parts now yields the explicit second variation
$$
\mathrm{Vol}''(0)=\int (k^2-k_v^2)\,ds\,dv\ \le\ 0 .
\tag{8}
$$
For example, with the conventional Fourier coefficients $w_n(s)=(2\pi)^{-1}\int w e^{-inv}dv$, its negative is $2\pi\rho^2\int_0^L\sum_{|n|\ge2} n^2|w_n|^2/(n^2-1)\,ds$. This formula is insensitive to the arbitrary translations of each projected planar curve. Equality requires $w_v\equiv0$.

To see strictness for *every* genuine nonrigid mode, suppose $w_v=0$. At each $s$, equation (2) then reads
$$
-\partial_v(h u_v)+(2\rho\kappa\cos v-1)u=-\rho w'(s).
$$
The angular operator on the left leaves the $|n|\ge2$ subspace invariant. Indeed it sends a first harmonic under its term linear in $\rho\kappa$ to a constant, and sends constants to the low subspace. Self-adjointness gives the claimed invariance in the other direction. For the high projection $U$, its quadratic form is bounded below by
$$
(1-\rho\kappa)\int|U_v|^2-(1+2\rho\kappa)\int|U|^2
\ge (3-6\rho\kappa)\int|U|^2>0
$$
unless $U=0$. The right-hand side has zero high projection. Thus $u$ is purely first harmonic by (3), and Section 3 implies a rigid velocity. There is also a uniform bound in the physical crossing norm. Write $U=P_{\ge2}u$, $W=P_{\ge2}w$ with the projection to $|n|\ge2$. The operator $D$ commutes with that projection. By (3) the removed part of $w$ is its mean, which contributes only first harmonics to $\cos v\,w$. Hence (1)–(2) give
$
D U=\kappa P_{\ge2}(\cos v\,W),\qquad
T_s U=-\rho D W,\quad T_s=-\partial_v(h\partial_v)+(2\rho\kappa\cos v-1).
$
Integrating the second equation against $U$ over the whole torus gives $\int U T_s U=\rho\int\kappa\cos v\,W^2$. In the $B_0$-normalized positive angular Fourier basis on $n\ge2$, the matrix of $T_s-B_0$ after applying $B_0^{-1/2}$ on each side has zero diagonal and adjacent coefficient
$
-\frac{\rho\kappa}{2}\sqrt{\frac{(n-1)(n+2)}{n(n+1)}}.
$
The negative angular frequencies have the conjugate matrix. The symmetric row sums of absolute values are at most $\rho\kappa$. Consequently $(1-\rho\kappa_{\max})b(u,u)\le\rho\kappa_{\max}\|W\|_2^2$. The explicit projected-area Fourier formula in (8) now yields
$
-\mathrm{Vol}''(0)\ \ge\ \rho^2\|W\|_2^2
\ \ge\ \rho(1/\kappa_{\max}-\rho)\,b(u,u)>0
$
for every physical nonrigid mode tangent to an actual regular branch, where all norms use $ds\,dv$. In these area formulas $e\times E=T$ and the outward volume sign is the negative of the given parameter orientation. The transverse closure removes precisely the angular mean of $u$ and the first harmonics of $w$. Neither first harmonics of $u$ nor the mean of $w$ were silently discarded from the full equations. This proves that (8) is strictly negative whenever $V$ is nonrigid. For sufficiently small nonzero times a genuine such branch has smaller enclosed volume than its initial member, and hence a different image modulo all Euclidean motions, including reflections. Compactness of the rotation/reflection group and boundedness of translations in a Hausdorff-minimizing sequence give strict positivity of the quotient distance. The proof does not obtain macroscopic material amplitude from this quadratic effect; the volume conclusion applies once a real branch has been constructed.

## 5. A limitation on using a whole-domain inverse of the pencil

Even though (6) is strict, an isotropic elliptic estimate is unavailable. There is also a concrete obstruction in the angle-energy norm just used in the orthogonality proof. We give it with the physical transverse periods retained, so it cannot be removed by simply appending those periods to the operator.

Choose an interior negative point $(s_0,0)$ and let $\kappa_0,\tau_0$ be its center curvature and torsion. Select either real covector $(\xi,1)$ with
$$
\xi=\tau_0\pm\sqrt{\kappa_0(1/\rho-\kappa_0)} .
$$
It makes the second-order principal symbol of (2) zero at that point. Use a bump supported in a box of width $d_n=n^{-1/2}$ about $(s_0,0)$ with fixed smooth rescaled profile and carrier $\exp(in[\xi(s-s_0)+v])$. On this patch let $x=\tan v$. Replace the bump times carrier $\eta_n$ by
$$
u_n=n^{-3}\sec^2v\,\partial_x^3\eta_n ,
$$
extend by zero and normalize it so that $b(u_n,u_n)=1$. One may complexify first and take real and imaginary parts. The leading coefficient of this differentiating operator on the carrier is nonzero near $v=0$. This changes neither its leading covector nor its localization scale. More precisely after removing the carrier its amplitudes have $j$th derivative bounds $O_j(d_n^{-j})$ in $L^2$ relative to the $L^2$ norm of the whole field. Their leading rescaled bump has a nonzero $L^2$ limit up to normalization. In particular $\|u_n\|_2\asymp n^{-1}$ after energy normalization.

For each $s$, three exact integrations by parts in $x$ imply $\int u_n\,dv=\int u_n\tan v\,dv=\int u_n\sec^2 v\,dv=0$, since $1,x,1+x^2$ are polynomials of degree below three. Write $w_n=Du_n/(\kappa\cos v)$ on the patch, zero outside. The transverse periods (3) hold exactly: the cosine condition integrates $Du_n/\kappa$, and the sine condition integrates $(Du_n)\tan v/\kappa$, whose integral is $\kappa^{-1}[\partial_s\int u_n\tan v+\tau\int u_n\sec^2v]$. The longitudinal integral (4) at $v_0=\pi$ also vanishes, since the fields vanish there. These trial one-forms are not actual bendings; their remaining defect is precisely (2).

On the box the principal symbol at the carrier differs from its center value by $O(d_n)$. Differentiating the amplitude costs $O(d_n^{-1})$ per derivative. Thus
$$
\|L_\rho u_n\|_2\ \lesssim\ (n^2d_n+n/d_n+d_n^{-2}+n)\|u_n\|_2 .
$$
For its output frequencies $|m|\ge n/2$, applying the angular $H^{-1}$ norm gains a factor $O(1/n)$. For the lower frequencies the removed carrier is at distance at least $n/2$ in angular Fourier space. Each further amplitude derivative costs at most $O(d_n^{-1})$ relative to the displayed envelope bound, including derivatives of the varying principal symbol (its size $O(d_n)$ on the support). Fourier projection of the amplitude then gives an arbitrarily high power of $(n d_n)^{-1}$. Hence
$$
\|L_\rho u_n\|_{L^2_sH^{-1}_v}=O(n^{-1/2}),\qquad
u_n\rightharpoonup0\ \text{in the }b\text{-completion}.
\tag{9}
$$
Weak convergence follows already from shrinking support and bounded angular energy. Projection of (9) to $|m|\ge2$ gives the same conclusion in the dual of the $b$-norm. The $m=\pm1$ terms of $L_\rho u_n$ actually vanish by (3) and the angular low/high decomposition used above. The displayed full $H^{-1}$ estimate includes the mean.

This rules out an inverse estimate that controls this angle-energy norm modulo a compact remainder by the displayed residual and periods, at every one of these radii. One cannot infer finite-dimensional reduction of the whole problem from (6) or from invertibility of individual regional boundary maps. The construction does not exclude a different anisotropic estimate, global propagation bounds measuring more derivatives of the forcing, or an actual isolated smooth bending mode in another realization. There is no candidate surface sequence hidden in (9).

## 6. The associated ray condition selects different data

There is a useful distinction between a periodic broken asymptotic ray and a genuine mode of (1)–(4). Let $S_\pm$ be the lifted maps on $s$ from the lower *true* fold $v=-\pi/2$ to the upper true fold $v=\pi/2$ obtained from
$$
v'=-\tau(s)\pm\chi,\qquad
\chi=\sqrt{\kappa(s)\cos v\, [1-\rho\kappa(s)\cos v]/\rho}.
$$
The finite crossing proof of R1273 works throughout $[.34,.35]$, since $10.70/7.12-1/(2\cdot .34)>0$. At either fold the slope $-\tau$ is positive. Near the fold one may use $v$ as time and then its signed square-root distance from the fold as independent variable. The reciprocal slope stays finite; the transformed differential equation is smooth (indeed analytic in that square root, $s$, and $\rho$). It gives unique exit and entrance maps all the way to the true folds. In the compact strict interior use ordinary smooth flow and transversality at the chosen intermediate trims. The two resulting lifts are increasing circle diffeomorphisms satisfying $S_\pm(s+L)=S_\pm(s)+L$.

The plus solution reaches the upper end first from the same lower foot, by strict scalar comparison in the interior and the common positive end speeds. Increasing $\rho$ decreases $\chi$ strictly at every interior point, so it delays the plus arrival and advances the minus arrival. For a derivative proof, the variation at a fixed independent $s$ is the integral of the source $\pm\partial_\rho\chi$ times the strictly positive scalar linearized flow factor. Here $\partial_\rho\chi=-\kappa\cos v/(2\rho^2\chi)<0$. Division by the positive exit slope with a minus sign converts this to the derivative of the arrival time. At either fold the derivative of the vector field with respect to $v$ grows only as the inverse square root of the remaining distance, which is integrable by the end transversality. Equivalently one may take the limit from the square-root end charts. Thus $\partial_\rho S_+>0$ and $\partial_\rho S_-<0$ everywhere. The lifted broken return $R_\rho=S_-^{-1}S_+$ satisfies $R_\rho(s)<s$ and increases strictly with $\rho$ at every $s$.

In every open subinterval of the allowed radii there is at least one radius for which this actual double-fold return has a periodic point modulo $L$. To see this, normalize the period to one and use the translation number of an increasing circle lift. Recall the elementary facts: the largest and smallest increments of the $n$th iterate differ by at most one, and their subadditive and superadditive bounds divided by $n$ converge to the same number. Comparison gives monotonicity, finite iterates give continuity, and rational value $p/n$ forces a zero of $R^n(x)-x-p$ by periodicity and iteration of any uniform strict sign. Choose any two distinct interior radii. If the endpoint translation numbers differ, continuity gives a rational value between them. If they coincide, the common number cannot be irrational. Indeed the upper lift $g$ exceeds the lower lift $f$ by a positive uniform gap $\eta$. For irrational common number $\alpha$ choose $p,n$ with $0<p-n\alpha<\eta$. Some $x$ satisfies $f^n(x)>x+p-\eta$, since the opposite uniform bound would give $n\alpha\le p-\eta$. Monotonicity then gives $g^n(x)\ge f^n(x)+\eta>x+p$ and iteration forces its translation number to be at least $p/n>\alpha$. This contradiction proves the assertion.

The ray traverses the plus family from the lower to the upper fold and the reversed minus family back. Its two end directions coalesce at the folds. This is a statement about the actual geometric return of characteristics. It does not impose their amplitude transport, the elliptic Cauchy data, or the world periods of a bending. In contrast (1)–(6) apply to genuine modes of the complete metric, and (7)–(8) detect the shape change of an actual regular branch. Constructing such a global mode and continuing it to the required material amplitude remain open for this family.
