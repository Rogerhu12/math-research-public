# Five local controls on the actual balanced meridian at fixed boost

**Status: proved for the actual balanced pair and all sufficiently small prescribed meridian changes.** Fix the R1808 tilt $b=.004$ and its balanced boost $d^*$. Vary the actual meridian potential $P$ by smooth functions compactly supported in $0<x<16/5$, with the south half obtained by the same central reflection as the original surface. The objective is to hold fixed both marked end germs on the shoulder and the total-mean-curvature balance at this same boost. In R1880 allowing the boost to vary already preserved total mean curvature. Here each positive cap and the waist, with all their material labels, can stay precisely on the original endpoint surfaces at the original boost.

## The fifth row of the response

Write $(w,a,c,I)=(u+P/2,\log r,\log h,z/L)$. The four equations are
$$
 w'=3P^2/4+wP-w^2,\quad a'=-w+P/2,\quad c'=-2P,\quad I'=e^{2a}.
$$
The baseline is real analytic on the shoulder. For $\eta=\delta P$ the linearized state $v$ satisfies $v'=Mv+B\eta$, with
$$
 M=\begin{pmatrix}P-2w&0&0&0\\-1&0&0&0\\0&0&0&0\\0&2r^2&0&0\end{pmatrix},
 \qquad B=(3P/2+w,\ 1/2,\ -2,\ 0)^T .
$$
A compact change with zero final linearized state gives a spatial field that vanishes on neighborhoods of both ends. On the corresponding two marked closed surfaces, let $N_\pm=F_{\pm,q}\times F_{\pm,x}$ be oriented area vectors. They choose the same outward convention. Since the two endpoints have the same first form, their $K$ is the same. The first variation of their total-mean-curvature difference, up to the same fixed nonzero normalization on all controls, is $\int\ell(x)v(x)\,dx$ with four entries
$$
 \ell_p(x)=\frac1{2\pi}\int_0^{2\pi} K(x,q)
 \left(N_-\cdot\partial_p F_- - N_+\cdot\partial_p F_+\right)\,dq .
$$
This uses the closed-surface first variation $\delta\int H\,dA=\pm\int K\,n\cdot\delta F\,dA$. The southern contribution equals the northern one by central inversion. All four derivatives are physical position derivatives. Before the fixed linear endpoint boost, varying $w$ affects only the axial mode $h\cos(2q)/L$, varying $a$ differentiates the horizontal components of the ambient position and the bending mode, varying $c$ differentiates the whole bending mode, and varying $I$ adds $Le_z$ to the ambient position. Thus this formula does not need a numerically differentiated second form. It applies on the kernel of the four terminal observations; its particular extension to other variations leaves the combined rank unchanged.

Adjoin the state $Y'=\ell v$. With $\mathcal M=\left(\begin{smallmatrix}M&0\\\ell&0\end{smallmatrix}\right)$ and $\mathcal B=(B,0)$, the exit response to a localized impulse at $x$ is $\mathcal U(16/5,x)\mathcal B(x)$, where $\mathcal U$ is the fundamental propagator. Its successive derivatives are $\mathcal U(16/5,x)\mathcal B_j(x)$ with $\mathcal B_{j+1}=(\partial_x-\mathcal M)\mathcal B_j$. Set $B_0=B$ and $B_{j+1}=(\partial_x-M)B_j$. The bottom coordinate has the exact expression
$$
 -\sum_{k=0}^{j-1}\partial_x^{\,j-1-k}(\ell B_k).
$$
At $x=0$ the four vectors $B_0,\ldots,B_3$ are independent by the determinant in R1880, using $I=z/L$. For $4\le j\le9$ express $B_j(0)$ in this basis, and subtract that same combination of the four five-dimensional vectors from $\mathcal B_j(0)$. Denote its last coordinate by $\kappa_j(d)$. A single nonzero $\kappa_j(d)$ at each physical $d$ is sufficient.

## Directed moment calculation on the balancing interval

The computation uses exact rational Taylor coefficients of the R1736 shoulder potential and its four-state ODE at zero. Before applying the endpoint boost the position is
$$
 X=(r\cos q,r\sin q,LI),\quad
 eY=\frac e4\big(rh(3\cos q+\cos3q),rh(\sin3q-3\sin q),4hw\cos2q/L\big),
 \qquad e=.332 .
$$
Compute $F_\pm$ by the R1808 linear map of $X\pm eY$. Every determinant is taken on the actual plus surface using
$$
 K=\frac{(N_+\cdot F_{+,xx})(N_+\cdot F_{+,qq})-(N_+\cdot F_{+,xq})^2}{(N_+\cdot N_+)^2}.
$$
Ordinary Taylor products through order eight give all angular integrands for the six $\kappa_j$. The first four columns and their elimination are exact rational arithmetic. The endpoint coefficient $L$ and all trigonometric evaluations are enclosed by Arb.

At $x=0$ both material meridian derivatives are $L\sqrt{1+b^2}\,e_z$. Thus angular singularities could only come from the squares of the two horizontal tangent components summing to zero. For complex $|\Im q|\le1/16$ the two unboosted factors $T_x\pm iT_y$ are $(\pm i-\tfrac32e\sin 2q)e^{\pm iq}$. Their modulus exceeds $e^{-1/16}(1-\tfrac32e\cosh(1/8))>.46$. The boost changes only $T_x$, replacing the unit multipliers of the horizontal raw position and bending terms by $(\sqrt{1+b^2+d^2}\pm d)/\sqrt{1+b^2}$. For every real $d$ in $[1.76,6.68]10^{-6}$ these differ from one by less than $7\,10^{-6}$. The tangential components appearing in that difference have moduli bounded by $\cosh(1/16)$ and $\tfrac32e\cosh(1/8)\cosh(1/16)$. Hence the change is below $.00002$ and there are no hidden poles inside the angular strip.

Use the 640-point periodic trapezoid at each of five equally spaced boosts. The angular means are enclosed by adding $2M/(\exp(640/16)-1)$ with $M$ certified over the entire upper boundary of the complex angular strip, all real boosts in the stated interval, in 1024 closed angular boxes. Conjugation gives the lower boundary. A second set of 1024 boxes on the real angular circle encloses the same functions with complex $d$ throughout the square of real and imaginary half-width $R=1/64$ about $d_c=4.22\,10^{-6}$, including the branch choice and the metric denominator. The square contains the required complex disk. For a holomorphic angular mean bounded there by $M_d$, Cauchy's formula for the error of its four-degree interpolant gives the uniform allowance
$$
 32M_d\left(\frac{h}{R-h}\right)^5\frac R{R-h},\qquad h=2.46\,10^{-6}.
$$
Indeed the numerator nodal product is at most $(2h)^5$ and each of the five denominator factors on the circle has modulus at least $R-h$. Evaluating the Newton polynomials plus both errors on 128 closed boost subintervals tests the actual $d^*$ without selecting a numerical root.

All 128 closed subintervals passed. In every one at least one of the six directed intervals for $\kappa_j$ excludes zero. For example, the first subinterval gives $\kappa_5\in-8.7\,10^{-6}\pm5.24\,10^{-8}$, $\kappa_7\in-.0176\pm.0000704$ and $\kappa_9\in-18.0\pm.0240$. The last gives $\kappa_5\in-2.08\,10^{-5}\pm7.40\,10^{-8}$, $\kappa_7\in-.0294\pm.0000786$ and $\kappa_9\in-14.9\pm.0155$. The intervening boxes are individually tested in the supplied aggregate. These are Taylor derivatives of transported impulses after elimination of the four true endpoint-state columns. Their signs certify a fifth response even after those four physical exits have been held fixed.

## Locality and the balanced geometry

For fixed $d$ let a linear functional annihilate the impulse response for all $x$ in a nonempty open compensation interval. By real analyticity of the unperturbed state, the boosted positions, their immersion denominators and the angular integral, this same functional annihilates every derivative of the transported impulse at $x=0$. The four-state determinant together with the fifth signed response forces the functional to be zero. Thus the impulse columns span all five dimensions in every nonempty compensation interval. Choose five interior points with independent columns and smooth normalized bumps in sufficiently small neighborhoods of them. Their integrated response determinant stays nonzero by continuity.

The first four exits define a smooth submersion on these and any additional finitely many smooth control directions. On the resulting exact four-exit manifold, differentiation of the physical total curvature is precisely the fifth observation, since the maps then agree with the original germ near each cut. The one-variable implicit function theorem there, or a five-row implicit function theorem with any smooth extension, preserves total-mean-curvature difference exactly. Any sufficiently small prescribed change on a separate compact shoulder subset can be compensated elsewhere. The same argument gives a smooth solution as a function of any finite-dimensional smooth parameter in the prescribed controls. It moves the real generating potential and can retain a nonzero change on the prescribed subset.

All perturbed potentials equal the original one on end neighborhoods. Equality of the four propagated states beyond the support then restores the entire open polar and waist germs by ODE uniqueness. With $d=d^*$ held fixed both original R1958 moving protected caps and the original moving waist can be used unchanged. Their own marked forms, metric, cap reach and their mutual normal-ball exclusion therefore survive. On the two complete perturbed endpoint surfaces, strict initial diameter, marked orbit distance, displaced endpoint volume and endpoint tubular margins persist for sufficiently small controls by strong $C^2$ dependence. For the tube, split the compact manifold pair space into near-diagonal charts governed uniformly by the strict focal bound and a complement on which the distance or ordered normal-chord inequality has positive slack at each smaller radius. This gives lower semicontinuity against the required strict radius. The endpoint surfaces and the protected patches alone do not prescribe an isometric movie through the two complementary annuli.
