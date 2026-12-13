# A negative equator, a positive bridge and a second resonant saddle annulus

**Proved.** There is a smooth rotational reference sphere with planar equatorial geodesic of length $2\pi$, diameter below $4.15$, reach greater than $.48$ and, from equator to pole, signs $-,+,-,+$ of the Gaussian curvature. The three zeros are simple and the meridian coefficient is real analytic in neighborhoods of both closed negative regions. The final portion is exactly ellipsoidal. Both separate arithmetic tests of the [chain inverse](./R940-any-finite-number-of-separated-saddle-annuli-on-one-hemisphere.md) hold. In the even planar waist sector precisely the two positive even frequencies 2 and 4 are resonant. The coupling and the two-interval optical matrix defined below satisfy
$$
                   -.01630<I_4<-.01629,\qquad
                      .0002884<\det C<.0002886.                         \tag{1}
$$
These strict signs address the simultaneous amplitude and geometric tests on one reference, without coupling the arithmetic of the two lengths.

## Block limit

Use $f''=B f$, $p=f'$, $f(0)=1$, $p(0)=0$, $Z'=f^{-2}$, $Z(0)=0$ with radius $1/f$ and height $Z$. Put
$$
 A=11/10,\quad a=31/20,\quad t_1=53/125,\quad
            t_2=27/50,\qquad t_3=199/500 .
$$
Take successive values $-A^2,a^2,-b^2,q^2$ over lengths $t_1/A,t_2/a,t_3/b,\infty$. For $Y_j''=j^2 B Y_j$ propagate $(Y_j,Y_j'/j)$ from $(1,0)$. On a layer of signed speed $k$ ($B=k|k|$) and width $t/|k|$ its matrix has diagonal $c$, off-diagonals $s/|k|,k s$, with $c,s$ the ordinary cosine and sine at $jt$ for $k<0$ and the corresponding hyperbolic functions for $k>0$. After the first two layers denote the two frequency pairs by $(u,v)$ and $(w,z)$ for 2 and 4 respectively. Use the positive root
$$
         uw b^2\sin(2t_3)+(vw-uz)b\cos(2t_3)+vz\sin(2t_3)=0 .
$$
As in the [positive double resonance](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md) this makes the two pairs at the last finite station proportional. The bracket below and $uw<0<vz$ verify the choice. With $y=Y_2,\ \psi=Y_4$ set $q=-y'/(2y)$ there. Both modes decay exactly thereafter.

Use $I_4$ of (1) of the [reciprocity proof](./R940-exact-reciprocity-for-a-resonant-frequency-and-its-double.md) at $j=2$. Index the negative intervals $i=1,2$, including the one beginning at zero. Write $C_{i l}$ for (2) of the [optical coefficient proof](./R940-positive-optical-coefficients-of-both-resonances-and-the-two-meridian-gains.md) with frequency $l=2,4$ in that order and with endpoints those of interval $i$. In particular $Z_l$ of that calculation is integrated from the waist through the intervening positive part for both tests. Its symbol there denotes the primitive of $-fp(BY_l^2+(Y_l'/l)^2)/2$, distinct from the height $Z$. The complex primitive $J$ and optical angle are reset to zero at the start of each negative interval.

Run [the interval calculation](../scripts/r940_certify_a_negative_waist_a_positive_bridge_and_a_second_negative_interval.js) with Node. It gives
$$
 \begin{aligned}
 1.6407553457&<b<1.6407553461,\qquad 1.77883328<q<1.77883330,\\
 -.01629559&<I_4<-.01629558,\qquad
   .00028849<\det C<.00028850 .
 \end{aligned}
$$
The $C$ entries in row order are $.005762073,-.000494463,-.001561715,.05020131$ with absolute errors below $4\cdot10^{-8}$. The three finite endpoint values to absolute error $10^{-7}$ are

| layer | $f$ | $p$ | $Z$ | $Z-p/f$ |
|---|---|---|---|---|
| 1 | .91145060 | −.45255049 | .41034442 | .90686118 |
| 2 | .88216320 | .28035328 | .86500287 | .54720081 |
| 3 | .87943596 | −.30254181 | 1.16948321 | 1.51350123 |

The last values of $y,\psi$ lie in $(.26657,.26658)$ and $(-3.35067,-3.35066)$ and the polar height is in $(2.07063006,2.07063008)$.

For reproduction the small trigonometric and hyperbolic evaluations use the first twenty terms, widening by $10^{-28}$, since all arguments are at most $2.16$ and twice $2.16^{40}/40!$ is below this allowance. Root bracketing uses the signs of the quadratic. On the three finite layers the script uses the same padded binary64 interval operations and checked full-step boxes as the optical coefficient proof. There are 168 steps per normalized layer, with Taylor terms through order nine and the degree-ten coefficient from the box as remainder. The two optical integrals are read separately. For $I_4$ on a constant layer the quantity $J_0=B y^2-(y'/2)^2$ is constant and
$$
 Q=\psi'(f^2+5p^2/B)-16fp\psi,\qquad
                  I_4=-\frac1{32}\sum J_0\,\Delta Q .
$$
This uses (4) of the [embedding jet](./R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md) and $\int\psi J_0=0$ by the two Neumann resonances, as in the positive double resonance. The tail contributes zero. The height increments are the upper right entries for frequency one divided by the product of the endpoint radii reciprocals, by the constant Wronskian. With $F,P$ the third endpoint values of $f,p$, the final increment is $1/[F(qF+P)]$.

## Geometry

The solution $f$ stays positive. This follows on the first interval from the cosine, on the positive intervals from their positive minima given by $f^2-p^2/B>0$, and on the remaining negative interval from its transfer starting at $f,p>0$ with $t_3<\pi/2$. The derivative of $Z-p/f$ equals $(1+p^2-Bf^2)/f^2$ with constant numerator on each layer. The table and $Z(\infty)-q>0$ therefore show that $Z-p/f$ is positive beyond the waist. The squared distance to the origin has derivative $2(Z-p/f)/f^2$, so the diameter of the reflected limit is twice the polar height.

The angular curvature is $n=f/\sqrt{1+p^2}$ and the meridian curvature is $B n^3$. On each negative layer $n^2\le f^2-p^2/B$. On each positive layer the same bound holds since the constant $f^2-p^2/B$ is greater than $1/B$ there. In fact the four constants $1+p^2-B f^2$ have signs $+,-,+,-$ as certified by the script. The four upper bounds for the squared meridian curvature $B^2(f^2-p^2/B)^3$ are $1.465,2.392,3.815,4.132$. Also $n<1.1$ on all four intervals by the same constants.

Hence upon sufficiently close smoothing as below we can retain the absolute principal bound $2.05$ and diameter below $4.15$. To verify reach directly take the signed parallel layers through distance $.485$, using $.485\cdot 2.05<1$. The reference meridian at every such offset has positive radius off the poles because the angular factor is positive. Its height is strictly increasing from south to north since the meridian tangent is multiplied by a positive factor. At fixed height, moving along increasing offset strictly increases the radius, with derivative the reciprocal of the positive horizontal component of the exterior unit normal. This follows by cancelling the height derivative in the parallel parametrization. The heights of the two poles are the endpoints of nested height intervals, expanding as the offset increases, so the layers are disjoint also through the poles. Uniqueness of nearest points inside the tube follows by normality. This argument applies to the smooth references.

## Smoothing and two independent gaps

Take widths $\gamma_1,2\gamma_2$ as close to $t_1,t_3$ respectively as needed with $\gamma_i/\pi$ quadratic irrationals. On the first negative interval of material length $l_1$ take $B=-A^2(1-(x/l_1)^{2k})$ and on the second, of length $l_3$ in affine coordinate $u\in[0,1]$, take $B=-b^2(1-(2u-1)^{2k})$. Choose each length by dividing the corresponding width by the integral of the square root of the negative coefficient in the unit variable. Keep the bridge length $t_2/a$ and the two positive constants except in shrinking collars. Use analytic continuation of the polynomials for distance of order $k^{-2}$ on each positive side, blending by a smooth cutoff into the adjacent positive constant before twice that distance. They are positive there of size $O(k^{-1})$, so no new zero occurs. The extension at the waist is even. These choices converge to the block data in $L^1$ on compact intervals with uniform bounds and exact constant tail. Within the shrinking transition zones values lie between the adjacent limiting constants up to $o(1)$, and the convergence is uniform outside slightly larger shrinking zones (one may take distance $k^{-1/2}$ from the joins). This proves the claimed curvature persistence by uniform convergence of $f,p$, followed by the explicit constant-tail estimates. Height convergence holds uniformly also to infinity by the same tail formula.

Restore both resonances by two small changes of $B$ on a fixed compact interval of the final positive region. They exist by the independent functionals $j^2\int hY_j^2$ on that interval at the limit, for $j=2,4$. Indeed differentiating the scalar equation with its initial data fixed gives this variation of the terminal Wronskian against the decaying solution. The basis functions there are nonzero multiples of $e^{-4qx}$ and $e^{-8qx}$. The ordinary inverse function theorem applies uniformly as the coefficients converge in $L^1$, by convergence of the fundamental solutions and their derivatives in the two finite parameters. The corrections tend to zero. Both optical coefficients and the coupling converge by the integral formulas and the square-root modulus, with nonzero sine denominators in both intervals. In particular the values (1) persist.

For the arithmetic corrections write $x=\psi(t)$ for the reference change with $B(\psi)(\psi')^2=t$ on each outward half, and use $V=-\{\psi,t\}/2$ as in the [two-turn calculation](./R940-a-single-shift-and-a-single-optical-row-between-two-simple-turns.md). On the first interval, $l=-A_0$ in the Airy coordinate and $\gamma_1=2A_0^{3/2}/3$. The even waist has $B_x(0)=0$, so the coefficient $-\psi''/(2\psi')$ at $l$ equals $1/(4A_0)$. The shift $\Lambda-7/(72\gamma_1)$ of the one-turn test is therefore
$$
        \frac5{72\gamma_1}+\frac12\int_l^0 V(t)\,\frac{dt}{\sqrt{-t}}.
$$
On the second use exactly (1) of the two-turn calculation with $\gamma_2$.

On the first interval take $\chi(x)=x+\rho x(x^2-l_1^2)$, extended by $\chi(-x)=-\chi(x)$ and cut off in the positive region. On the second take $x+\sigma(x-x_-)(x-x_m)(x-x_+)$, with the two endpoints and optical midpoint, likewise cut off. Choose disjoint supports, analytic through the turns. Set $\widetilde B(\chi(x))=B(x)/\chi'(x)^2$ in each change. All optical widths stay fixed. The Schwarzian chain rule gives derivative $-3(\psi')^2$ of $V$ in its own parameter, so each of the two shifts has strictly negative derivative, independently of the other. Restore the two resonances by the same outer positive controls. They have no effect on the shifts. Both forbidden sets are discrete for the fixed widths and can be avoided by arbitrarily small changes.

## Excluding extra resonances

At this rotational reference use the ordinary round disk and the chain geometric integral system with no optical rows or controls. All coefficients and returns commute with common angular translations. Its order-zero operator is Fredholm of index zero. It follows that at most finitely many even positive frequencies can have a homogeneous Neumann solution decaying at the pole. Indeed each would give a distinct regular kernel vector by the same fixed-material equations and polar continuation as in the [positive waist proof](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md), with both traces matched across the bridge. Conversely at each nonzero frequency an element of that geometric kernel is given by the scalar Neumann equation and pole decay. The fixed physical transformations are rotational, and this equivalence applies mode by mode. In particular all sufficiently high frequencies together have a uniform lower bound in the integral norm. To see this directly use the closed range bound by distance to the kernel. A finite-dimensional invariant kernel is supported on finitely many modes by its Fourier projections. The projection off those modes is bounded on the absolute Fourier space. This gives the claimed bound on the remaining subspace, which persists under small rotational perturbations with fixed negative widths by the low-norm perturbation estimate of the chain proof. Here the additional perturbations will be supported on the positive end beyond both gap corrections.

In a still later constant positive interval the Wronskian variations for the finitely many resonant modes are independent by the distinct exponentials. Choose a direction whose variation is zero on the two required modes and nonzero on every other resonant frequency. Correct along two further directions by the implicit function theorem to keep 2 and 4 exactly, with zero first derivatives of those corrections. A sufficiently small nonzero parameter removes all other zeros, by the high-frequency bound and finite continuity on the remaining modes. The two separate arithmetic conditions are unchanged and every strict inequality above persists. This proves the reference assertion.
