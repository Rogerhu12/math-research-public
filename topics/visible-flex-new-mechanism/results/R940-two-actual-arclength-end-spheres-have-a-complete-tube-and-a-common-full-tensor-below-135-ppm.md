# Two actual end spheres with a common full tensor below 135 ppm

**Proved with interval computation.** On one marked sphere there are two $C^2$ embeddings $F_0,F_1$ for which
$$
 D_0<2.989,\qquad \operatorname{reach}(F_i)\ge .299,\qquad
 \delta_{\rm mat}>.90670570,\qquad \delta_{\rm E}>0.
$$
Both signs of the rigid alignment are included. On **the entire sphere**, writing $A_i=F_i^*\langle\, ,\,\rangle$,
$$
 g=\frac{A_0+A_1}{2},\qquad
 -.000135 g\ \prec A_i-g\prec\ .000135 g,\quad i=0,1 .
$$
This is an endpoint theorem. The intervening placements are not included and the requested error is smaller.

## Exact fields

Use [the two-ended calculation](https://github.com/Rogerhu12/math-research-public/blob/ca195a52508cb4a680c0623da1c1e03ef9a2a41a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ca195a52508cb4a680c0623da1c1e03ef9a2a41a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48831937294 described in the [physical continuation](../notes/R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#joint-physical-solution-for-the-two-ends-without-any-comparison-truncation). Its stage 1 file is named **pair-1.npz**. Archive 16550765289 SHA-256 b353fe7d21aed09ab6571e821f97233611a05c7d25b39fa485ea7768b7dc535d. The file has SHA-256 c30e907b5c63c16cc2d5fe877a22bb253c3b41c03dcea3772c02194f05e876f4. Interpret the 2,302 output controls as their exact binary64 values. Geometric constants and spline knots in the verifier parameters are exact decimals. The proof uses only the resulting numbers, so the path of the minimizer does not enter it.

Use $v$ from waist zero to pole one, material angle $\phi$ of period $2\pi$, $h=1-v$, and physical label $\theta=\phi+i\pi/2$ at end $i$. Set $L=2.285732426255858$, $C=1.0477$, $K_0=-.25$. Let $w_j$ be the eight input arclength coefficients plus the first eight output controls. At end one add .004 to the first and the next seven output controls to the other seven. Define
$$
 \alpha=\theta+\sum_{j=1}^8 w_j\frac{\sin(2j\theta)}{2j},\quad
 N=(\cos\alpha,\sin\alpha),\quad \rho=C/\alpha',\quad
 X'=C(-\sin\alpha,\cos\alpha).
$$
Take the unique half-turn odd primitive $X$. The verifier checks positive turning everywhere. Its two coordinate reflections follow from the trigonometric formula and uniqueness. Control number 16 is the common polar determinant $K_p$. The rest are two blocks in order, one for each end, each starting with pole height $H$, log value $\eta$, angle $\beta$. Set $b_1=\exp\eta$, $b_2=K_p/b_1$ and
$$
 B(\theta)=(b_1+b_2)/2+(b_1-b_2)\cos(2\theta-2\beta)/2 .
$$
For $e(s)=1-10s^3+15s^4-6s^5$, $f(s)=s-6s^3+8s^4-3s^5$, $q(s)=s^2(1-s)^3/2$, the upper disk before the free fields has components
$$
 Y_{\rm hor}=e(v)X-K_0 L^2 q(v)\rho N + Lf(h)(\cos\theta,\sin\theta),\qquad
 Y_z=Lf(v)+H e(h)-L^2 q(h) B(\theta).
$$
For each of $x,y,z$ in turn add a scalar tensor-product expansion. Radial basis functions are the open quintic B-splines on the indicated knots (end multiplicity six) with the first and last three dropped. In each coordinate use first the 14 harmonics $2j+1$ in $x,y$ or $2j$ in $z$, $0\le j\le13$, as cosine in $x,z$ and sine in $y$. Next use the five harmonics $2j+1$ in $x,y$ or $2j+2$ in $z$, $0\le j<5$, as sine in $x,z$ and cosine in $y$. Within each of these two blocks the angular index runs fastest. All harmonics use $\theta$.

Reflect through $z=0$ for the other disk. The free fields have zero two-jets at both ends. The waist data are $Y=(X,0)$, $Y_v=Le_z$, $Y_{vv}=-K_0L^2(\rho N,0)$. Thus the mirror is $C^2$, and the waist has Gaussian curvature $K_0$. At the pole the horizontal linear term is $Lh(\cos\theta,\sin\theta)$ and the vertical quadratic term is $-L^2h^2 B(\theta)/2$. The remainder is $O(h^3)$ with the corresponding differentiated bounds through order two. This gives a regular $C^2$ pole in the Cartesian material coordinates $h(\cos\phi,\sin\phi)$.

## Whole-domain verifier

Use [the interval program](https://github.com/Rogerhu12/math-research-public/blob/cda8909dd51ecb61c24851b96fdb6530105ec1ac/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/cda8909dd51ecb61c24851b96fdb6530105ec1ac/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48838610270 with python-flint 0.8.0 at 154 bits. An earlier run 48838325232 reached the two marks but stopped on an unsupported polynomial-by-scalar division. The verifier multiplies by the enclosing scalar inverse. Its archive 16553356222 has SHA-256 220e7f9cd94d6c6611b09160d10c978579c0951f9941f0f999508db14a73fd66 and **tube-512.json** SHA-256 c892491e023984a672a8e6a4ee14d68d62e414342d7e1b90dcadbf11e40384a6.

Only a half-turn in the material variable need be checked. Cover it by 512 intervals, with local angular coordinate $\xi\in[-1,1]$ and scale $\ell=\pi/1024$. Use order 13 Taylor coefficients with all lower coefficients at the center and the last coefficient enclosing the corresponding derivative divided by its factorial on the whole interval. For sine and cosine of a linear phase the scaled derivatives are generated by rotation. For $\cos\alpha,\sin\alpha$ differentiate using $\ell\alpha'$ and the product rule for normalized coefficients. For $\rho$ use the coefficient recurrence of $\rho\alpha'=C$, checking the denominator positive. The integral for $X$ uses the degree 12 enclosure of its tangent and a centered primitive. In each component the integral over a panel is twice the sum of its odd primitive coefficients, with the last term enclosed over the whole panel. The starting point equals minus half the total integral by the half-turn relation. This also encloses the constant of the centered primitive on every panel. Formal angular differentiation through order two gives valid enclosures: apply Taylor's theorem separately to each derivative, using the same last full-interval derivative bound. No differentiation of an unknown remainder function is needed.

On each knot interval, compute the B-splines by the Cox–de Boor recurrence at six distinct interior rational fractions $(2i+1)/12$, $0\le i\le5$. The inverse Bernstein evaluation matrix recovers their degree-five control values exactly up to the ball enclosures. The same conversion applies to the five Hermite functions. Matrix multiplication now forms Bernstein coefficients with angular Taylor balls. Derivative controls use scaled forward differences. Products of degrees $m,n$ use convolution with weights
$\binom{m}{i}\binom{n}{j}/\binom{m+n}{i+j}$. In particular the **difference** of the two Gram forms is formed polynomially before evaluating the angular intervals and taking radial hulls. The two ends use the same $\xi$ at each material address. Radial bisection uses de Casteljau averages.

Use $s=1$ off the last span and $s=h$ on the last span. The physical frame and second derivative representatives are
$$
 U=Y_v/L,\quad V=Y_\phi/(Cs),\quad
 P=Y_{vv}/L^2,\quad Q=\frac{hY_{v\phi}+Y_\phi}{LC hs},\quad
 D=\frac{Y_{\phi\phi}-hY_v}{C^2s^2}.
$$
The extra terms in $Q,D$ are tangent and preserve normal contractions. On the last span the angular first numerator vanishes at the pole and both corrected second numerators vanish to order two by the polar expansion. Division by $h$ in degree $m$ on the last interval of width $d$ replaces the first $m$ controls $c_j$ by $m c_j/((m-j)d)$ and discards the known zero last control. This is the exact Bernstein identity, applied twice where needed. All pole limits are thus covered.

Let $G$ be the Gram matrix of $U,V$, $T=V\times U$ and $A=|T|$. On every accepted radial subinterval the program proves $A>0$, and positive definiteness for both signs of
$$
 A G\ \pm\ .299
 \begin{pmatrix}T\cdot P&T\cdot Q\\T\cdot Q&T\cdot D\end{pmatrix}.
$$
This gives the required absolute principal curvature bounds. It also verifies $U_z>0$ off the pole, with $U_z/h>0$ on the last span, and
$$
 A\,Y_{\rm hor}\cdot T_{\rm hor}>.299\,|T_{\rm hor}|^2
$$
away from the pole. In the last test on the final span both horizontal vectors are first divided by $h$. For $T_{\rm hor}/h$ use the cross product with $U_z/h,V_z/h$, whose removable factors follow from the quadratic polar height. The two pole heights exceed .299 in magnitude. Hence the only vertical normals are at the poles, the orientation is upward at the top, and the [cylindrical tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) gives closed embeddings and reach at least .299. On the initial upper disk the additional test $|Y|<1.4945$ proves the diameter bound by reflection.

Finally the program checks strict positivity of both diagonals and determinant for the two matrices
$$
 .000135(G_0+G_1)\ \pm\ (G_0-G_1).
$$
All frame rescalings are common at each material address. Continuity or the regular polar frame gives the same test at the poles. Reflection preserves it on the lower disks. The computation accepted **64,316** leaves at maximum radial depth six, with zero unresolved leaves. The theorem uses this specific common tensor, independently of the question of a limiting metric.

## Motion witnesses

The actual waist half-chords at the distinguished material mark $\phi=0$ are enclosed by $1.429224807015393615818926742\pm3.01\cdot10^{-28}$ and $.5225191020685682291475363387\pm8.48\cdot10^{-29}$. Their difference exceeds .90670570. Comparing both antipodes gives that lower bound on the uniform displacement after every rigid motion.

The vertical derivative and the mirror ensure that the horizontal plane meets the surface precisely at the saddle waist. Half-turn and reflection give central inversion, so [saddle recovery](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) applies. The magnitude of the first nonconstant arclength harmonic of the waist curvature is independent of the choice of origin and orientation. It differs between the two ends by $.004/C$ since the first coefficient is positive at both ends. Thus the compact images are noncongruent and their unmarked distance is positive.
