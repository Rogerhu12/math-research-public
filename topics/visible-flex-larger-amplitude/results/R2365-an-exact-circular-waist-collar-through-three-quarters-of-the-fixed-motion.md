# R2365. A full circular analytic isometric collar from the actual normalized R2151 waist through three quarters of the motion

**Computer-assisted geometric theorem.** Keep the original R2151 initial metric $g_*$ and its actual planar waist direction at every longitude. For $0\le t\le3/4$ these data develop to exact $g_*$-isometric, embedded, two-sided collars of a common positive material width about the entire waist circle. They vary continuously in spatial $C^2$, agree with the original initial position on this collar at time zero, and have both absolute principal curvatures below $3.0229$ after reducing the common width. The center curve at any of these times can be aligned within $2.72\cdot10^{-7}$ of the corresponding actual physical waist. This constructs a collar, without asserting a compatible extension to the poles.

### The prescribed closed Cauchy curve

Use the reflecting waist coordinate $x=0$ and the longitude $q$ of [R2217](R2217-both-principal-curvatures-on-the-entire-waist-throughout-the-redesigned-motion.md). Let $\gamma_t(q)=F_t(0,q)$ in its physical plane, $s_t=|\gamma'_t|$, and $F_{t,x}=A_t(q)e_3$ there. Define
$$
 \beta'_t=s_0\,\gamma'_t/s_t,\qquad \beta_t(0)=\gamma_t(0),\qquad
 Y_x(0,q)=A_0(q)e_3 .
$$
The derivative has zero integral over the circle: opposite waist points have opposite tangents and the same initial speed by the physical half-turn symmetry. Thus $\beta_t$ is closed. Its tangent direction and turning number are those of the embedded waist $\gamma_t$. Write $N_t=\det(\gamma_t',\gamma_t'')$. On the first two physical slabs the certificate below excludes $N_t=0$. The tangent turns monotonically through exactly one revolution. Consequently $\beta_t$ is a strictly convex Jordan curve: for any normal direction the height has only one maximum and one minimum, and the tangent at its maximum is a supporting line.

Here are the full-time bounds produced by the same calculation. Each column is a uniform angular bound on the indicated scalar, in actual material coordinates.

| Time | $\lvert A_t^2-A_0^2\rvert$ | $\lvert s_t^2-s_0^2\rvert$ | $\lvert \partial_q(s_t^2-s_0^2)\rvert$ | $\lvert \partial_q^2(s_t^2-s_0^2)\rvert$ |
|---|---:|---:|---:|---:|
| $[0,1/4]$ | $6.482\,10^{-11}$ | $1.091\,10^{-8}$ | $4.282\,10^{-7}$ | $1.914\,10^{-5}$ |
| $[1/4,3/4]$ | $7.849\,10^{-11}$ | $3.932\,10^{-8}$ | $1.334\,10^{-6}$ | $5.178\,10^{-5}$ |
| $[3/4,1]$ | $5.765\,10^{-11}$ | $1.839\,10^{-8}$ | $6.145\,10^{-7}$ | $2.384\,10^{-5}$ |

[R2159](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) gives $s_t,s_0>.22777$. Hence $|s_t-s_0|<3.932\,10^{-8}/.45554$. Integrating the speed difference from the common base point along the shorter of the two angular arcs gives the position bound. Also $\kappa_\beta=\kappa_\gamma s_t/s_0$ in absolute value; R2217 gives $|\kappa_\beta|<3.022002$.

### The second principal curvature is checked separately

The prospective second form of the exact collar has mixed entry zero along the reflecting waist. Its angular principal curvature is the nonzero signed planar curvature of $\beta_t$ up to the common normal sign. The required transverse curvature magnitude is therefore $|K_{g_*}|/|\kappa_\beta|$. In the R2217 symbols $(A,B,C,D,E,G,H)$ at time zero, put
$$
 I_0=A_0^2,\quad I_1=B_0^2+C_0^2,\quad I_2=C_0D_0-B_0E_0,\quad I_3=B_0H_0-C_0G_0 .
$$
Directly crossing the two tangent and second-derivative rows gives
$$
 |K_{g_*}|=\frac{|I_2 I_3|}{I_0 I_1^2},\qquad
 \frac{|K_{g_*}|}{|\kappa_\beta|}
   =\frac{|I_2 I_3|\,s_t^2}{I_0 I_1^{3/2}|N_t|}.
$$
The strict continuum upper bounds on the right side were $3.010318$ on $[0,1/4]$ and $3.022883$ on $[1/4,3/4]$, from 3,244 and 57,684 tested boxes respectively, each with zero unresolved boxes. At the final slab the initial test gave a grid maximum below $2.996076$ and left 137,594 boxes unresolved. The all-time speed bounds use the coefficient norm directly and are independent of this late curvature test.

### Analytic development and the waist reflection

On the first shoulder cell the frozen metric is analytic from the $x\ge0$ side and periodic analytic in $q$. Prescribe $M=B_{xq}=0$ and $N=B_{qq}=\beta''_t\cdot n$ at $x=0$, using the frame $(A_0e_3,\beta'_t,n)$ there. Since $N\ne0$, write
$$
 B_{xx}=(K_{g_*}\det g_*+M^2)/N .
$$
The two Codazzi equations solve for $\partial_x N,\partial_x M$ from $\partial_qM,\partial_q B_{xx}$ and lower order analytic terms determined by the given metric. The analytic Cauchy theorem supplies a one-sided solution on a positive width. All spatial Cauchy data are analytic on common small complex neighborhoods: the finite R2151 expansions on the first cell have this property, and the positive speed and nonvanishing $N$ persist on narrower strips by compactness. The analytic Cauchy majorant therefore gives a common width and continuous spatial derivatives as $t$ ranges over $[0,3/4]$ and $q$ over the waist. Local solutions agree by uniqueness.

Integrate the compatible Gauss–Weingarten equations to obtain the actual position on the universal cover. The initial moving frame is compatible along $q$: the tangential parts of $\beta_t''$ and $(A_0 e_3)'$ are exactly the waist Christoffel terms, since $|\beta'_t|=s_0$, $F_x\cdot F_q=0$ and the reflecting metric has $\partial_x g_{qq}=0$ there. The frame and position on the initial circle are periodic; uniqueness preserves the full monodromy. At $t=0$ the actual initial shoulder solves the same Cauchy problem with the same frame and position.

Reflect the resulting collar in its waist plane. The position is horizontal on the fixed circle, $Y_x$ is vertical, $Y_{xq}$ is vertical, and $Y_{xx}$ is horizontal there. For the last assertion $\Gamma^x_{xx}=0$ at the waist by reflection, and both the normal and $Y_q$ are horizontal. The two one-sided solutions thus join in spatial $C^2$, even if the original first native cell is only analytically given on its own side. The verified curvature margin and compactness give a smaller common positive width preserving the asserted bound. Local immersion and compactness of this family of embedded waist circles likewise give embeddedness on a common smaller collar.

### Reproduction

The [immutable workflow](https://github.com/Rogerhu12/math-research-public/blob/1ebf01485662fa366fc834d6d0f02ea9de8d1a35/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) ran as [48911088772](https://github.com/Rogerhu12/math-research-public/actions/runs/48911088772), with slab parameters 0, 1 and 2 and jobs 150426341310, 150426341558 and 150426341546. It uses the frozen R2217 data and their common positive denominator. In each slab the cleared squared speeds and crossed angular numerator have time cosine degree at most 274 and even angular Fourier degree at most 114. Exact-degree endpoint-weighted transforms at 320-bit Arb precision yield coefficient balls; binary64 conversion is checked against $2\cdot10^{-15}|a|+10^{-48}$ per coefficient. The denominator lower enclosure and the $\ell^1$ norms of the first two angular derivatives yield the speed table. For the curvature quotient, the centered sums are enlarged by the two coefficient-mass Lipschitz terms, $10^{-10}$ times the coefficient mass and $10^{-42}$ absolute; the product and quotient tests use the explicit additional allowances in the program. The SHA-256 digests of the three uncompressed result JSONs in time order are:

~~~text
4aea62a98a7a8adb280bc75ea7d897089ad29b2b401b0162ed23e1dc33a383b2
eefb002c63b1e469a47032553c74cfb1015b6703b5253b45df9c07d0d2aa2a00
c6b6427615a0fb8a9fbf11547538f057488ccb5110f51132c6f482b0150fce0b
~~~
