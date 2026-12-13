# The actual 142-piece sphere has exact area registration and integrated half-trace excess under .562 ppm

**Proved.** On the **unchanged** [142-piece physical movie](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) of reach at least $.298773$ write $X$ for its middle, $Y_t$ for its images, $A_t=|Y_t|$, $A_*=|X|$, $\lambda_t=A_t/A_*$. Then
$$
  22.70904<A_*<23.061359,\qquad 22.7066<A_t<23.064 .
$$
There are $C^2$ registrations $G_t:X\to Y_t$ continuous in $C^2$, identity at the middle and fixing the prescribed axis correspondences, such that
$$
            G_t^*(dA_{Y_t})=\lambda_t\,dA_X,\qquad
     \frac1{A_t}\int_X\big(\tfrac12|dG_t|_{\rm HS}^2-\lambda_t\big)\,dA_X
                           <.562\cdot10^{-6}.                         \tag{1}
$$
Equivalently, scaling the targets by $c_t=\sqrt{A_0/A_t}$ and the middle by its corresponding factor gives a common exact material area form, with the same bound on the average excess over one in half the Gram trace. This is a scalar integral. It does not furnish the requested pointwise Gram estimate.

## Area enclosure

Use [the support-plane integration](https://github.com/Rogerhu12/math-research-public/blob/227b27c6bc262c58cb7acb120d8104c198db503a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/227b27c6bc262c58cb7acb120d8104c198db503a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49178310869, archive 16703322647 SHA-256 fb9c7728d0c0e5092a7f56b4b97498bce15b76e3c2b13720a09556a5ee8e0d54. Output middle.json SHA-256 cbc960d9d5eb863ba3eaa14efe9880ec307f77b9ffcd9313ebff74778c65ea58. The calculation uses the reference $W$ and exactly the $240\cdot102$ panels and twelve radial subdivisions per panel of the [frame proof](./R940-a-global-inverse-frame-and-Lipschitz-Jacobian-bound-on-the-142-real-pieces.md). On each subcell take $M$ with entries $a_0,b_0,c_0$ given by the midpoints of the enclosed entries $a,b,c$ of $W$. It is positive definite by the interval test. Set
$$
              P_M(V)=\frac{\operatorname{adj}(M):V}{2\sqrt{\det M}} .
$$
For $V=W$, the arithmetic-geometric mean inequality applied to the two eigenvalues of $M^{-1/2}WM^{-1/2}$ gives
$$
  0\le P_M(W)-\sqrt{\det W}\le
  \frac{\sqrt{(c_0a-a_0c)^2+4(c_0 b-b_0 c)(a_0 b-b_0 a)}}{2\sqrt{\det M}}.
$$
Indeed the difference is at most half the spread of the eigenvalues times $\sqrt{\det M}$. The right side is that quantity after expansion. The verifier uses absolute values for the factors in the product when bounding from above.

Integrate the linear functional on the enclosed polynomials. The physical measure factor is $8\sigma^2LC\,w\,dv\,d\theta$ in the frame proof, with $w=1$ or $1-v$ on the polar span. The degree-ten Bernstein functions on a unit subinterval have integral $1/11$ and first moment $(i+1)/(11\cdot12)$ for index $i$. This gives the two radial integration rules after subdivision. In the last span of length $\Delta$, $w=\Delta(1-(j+s)/12)$ on subinterval $j$ in its unit variable $s$. Integrate the angular polynomials using the primitive at $1$ minus its value at $-1$, restoring the angular scale. This encloses even the possibly variable highest Taylor remainders. At fixed angle the actual radial coefficients are enclosed combinations of the angular Taylor coefficients with their valid remainder values. On either half interval each monomial has fixed sign, so integrating it with any such coefficient in its interval is enclosed by the interval coefficient times its signed integral on that half. The primitive evaluations enclose these two independent half integrals. The spread bound instead uses a constant upper bound times the exact subcell weight.

The supporting integral is in $(23.0613587060190,23.0613587060191)$ and the integrated spread bound is below $.352308822$. This proves the middle estimates. With $\epsilon=.000106$ the original comparison gives $(1-\epsilon)A_*<A_t<(1+\epsilon)A_*$ in dimension two, proving the all-time estimates.

## Transport constants

Both hypotheses of the [Poisson transport result](./R940-transporting-the-Poisson-source-gives-exact-area-forms-and-sub-ppm-integrated-trace-on-the-normalized-movie.md) now hold by the area bounds above and the frame proof. We detail the improvement to (1). In sections 2 to 4 there, take the smooth approximations sufficiently close so the scaled area $A$ is below $258.4$, since $23.064/.298773^2<258.38$. The limiting source Lipschitz bound is now below $10^{250}<\exp(576)$, so the same continuation interval gives the transported bound $\exp(578)$ including approximation slack. Keep $d=.00021205$, $d_1=.00021214$. The velocity estimate has
$$
  B=(d_1/\epsilon)^2\left(1+\frac{A^2}{48(4\pi)^2}\right)<39.30,\qquad
                          \|V_s\|_\infty<.017 .
$$
The derivative estimate becomes
$$
   3.69\sqrt A\,\epsilon\sqrt B+d_1(580-\log d_1)
         +.19\sqrt A\,\epsilon\sqrt{B+1.01}+1.348(.017)<.190 .
$$
This improves the continuation threshold $.4$ throughout. Thus for the logarithmic distortion $z_t$ of the exact area registration we may use
$$
 \|z_t\|_\infty<.195,\quad
 \|z_t\|_{L^2(dA_X/A_*)}
   \le\epsilon\left(.501+\sqrt{\frac{1+d}{1-d}(39.30/2+.251)}\right)+o(1)
   <4.964\epsilon
$$
on a sufficiently close single approximation. Consequently the mean of $\cosh(2z_t)-1$ is at most $2(\sinh(.195)/.195)^2(4.964\epsilon)^2<.562\cdot10^{-6}$. This proves (1), with the regularity and exact area statements supplied by that construction.

The scaled version retains both simultaneous displacement tests as in section 5 there. Its immediate reach bound is $.2987413$ in physical units. To compare this with the initial diameter threshold one may still improve either the starting radius bound or the relative area estimate. No sampling in time was used.
