# R402. A genuine symmetric three-cycle outside the full circular arc of the guarded finite-amplitude waist

Use the smooth fifteen-percent frozen seven-angle waist of R392 and the whole family of negative radial metrics $p\in[-.2,0]$ in [R401](R401-root-jet-preserving-negative-family-and-common-three-orbit-geometry.md). The positive metric is the same R395 metric for every $p$. At some $-.2<p_*<0$ the actual foot return $F$ has the three distinct points $b,\pi/2,\pi-b$ modulo the material period $\pi$, with
$$
 F(b)=\pi/2,\qquad F(\pi/2)=\pi-b,\qquad F(\pi-b)=\pi+b .
$$
The material interval $[-b,b]$ strictly contains the entire original circular waist arc. The derivative of $F^3$ at each vertex is one. This result uses the smooth frozen waist. The full positive and negative second fundamental forms of the same member still have to be matched for the closed-surface problem.

## Actual observable and its signs

Let $L_+,L_-$ be the two backward waist-label maps from the negative root and take $F=L_+\circ L_-^{-1}$. Set $b_0=L_+(0)$, $b_1=\pi-F(\pi/2)$ and $S(p)=b_1-b_0$. The [continuous field and three-foot calculation at $p=0$](../notes/2026-12-05-a95a6ced-three-physical-foot-defects.md) gives $-.002513<S(0)<-.001952$. The complete cached-slope check in that calculation adds less than $6\,10^{-18}$ to its final cost.

For $p=-.2$ the [guarded field](../notes/2026-12-05-a95a6ced-guarded-negative-zero-residual.mjs) and [guarded three-foot check](../notes/2026-12-05-a95a6ced-guarded-three-foot-defects.mjs) use the same [frozen integer waist](../notes/2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs). The field is the first job below and the feet are the second. Both have $M=2048$ positive Fourier modes and $J=4096$ time slabs. The separate three-foot result that used the old cache timing in the first run is unnecessary.

| Computation | Workflow and job | SHA-256 of executed file |
| --- | --- | --- |
| Frozen integer waist, both jobs | same input | aa31f33caad3704cff405e120723597759c1e99d6fcf62954e1687a5e380f7a6 |
| Guarded whole-slab field at bb43bb4f3b732b43ec093aa6b6dc2a0892a54854 | [47462763269, job 145492064248](https://github.com/Rogerhu12/math-research-public/actions/runs/47462763269/job/145492064248) | 56e3879775729a88241f1a9db13243427c99e88f7490e35354d395437c930175 |
| Corrected whole-slab scalar feet at 7428b0c36a86c5935380a75cf8e95f6d828d4997 | [47463063864, job 145493044012](https://github.com/Rogerhu12/math-research-public/actions/runs/47463063864/job/145493044012) | 1af951bdeeb40583e2c1f41c78c911c598a2fb607879b0576df9116448475e42 |

In the physical [R400 comparison](R400-full-negative-residual-control-and-true-root-traces.md) let $\Lambda=\int w H_1$, $I=\int wE_0$, $\delta=e^\Lambda I$. The field run gave no tube exit, $E_0(T)<.0000288780$, $\Lambda<1.847945$, $I<.000003285105$, $\delta<.000020850$. The two raw residual maxima on noninitial slabs were $<.000004973,.000003863$. The initial radius and clock errors were $<6.679\,10^{-9},8.304\,10^{-9}$. The field part of the three-foot error is bounded by $\delta(2+e^\Lambda)<.000174030$. Indeed each genuine forward or backward leg with a fixed start differs from its approximate leg by at most $\delta$. In the two-leg composition, propagate the moved middle endpoint with the *approximate* leg, whose Lipschitz constant is at most $e^\Lambda$. This only needs the zeroth field comparison.

Write $I_0,I_L,I_F$ for the integrated physical defects of the backward foot from root angle zero, the forward leg from waist angle $\pi/2$, and the backward foot from the endpoint of that forward leg. The corrected run obtained the following numbers.

| Path | Final reconstructed material angle | Upper bound for the whole-path defect |
| --- | --- | --- |
| Backward, zero root angle | .6164980689017563 | $1.676\,10^{-7}$ |
| Forward, waist angle $\pi/2$ | 2.0515687326803054 | $1.682\,10^{-7}$ |
| Backward, preceding raw endpoint | 2.520766020172238 | $1.670\,10^{-7}$ |

The reconstructed signed value is $.004328564515798661$. The first and last endpoint conversion radii sum to $<2.769\,10^{-8}$. The intermediate raw endpoint passes directly to the next leg. Including its conversion radius as additional allowance and rounding $\pi/2$, the scalar-path error is bounded by
$$
 e^\Lambda(I_0+I_F+e^\Lambda I_L+1.894\,10^{-8})+2.769\,10^{-8}+10^{-12}<.000009048 .
$$
Thus $.0041454<S(-.2)<.0045117$. All inequalities here have been rounded away from the measured values.

## Certified variable metric through the nonanalytic support edges

Use $t\in[0,\pi/2]$ for the regularized time, $X=c^{1/3}\sin^2t$, $c=2/3-.0000993993685275221$, and $A=(ds/dt)/a,\ \beta=(ds/dt)a_s/a,\ n=\sqrt{-K}$. Write $A_0,\beta_0,K_0,n_0$ for the base radial functions. Set $e=\exp(.4G)$, $r=1-.2G'/(\log a_0)'$, with $G=.006\exp(4-[u(1-u)]^{-1})$ for $u=(X-.25)/.53\in(0,1)$ and zero otherwise. R401 gives the exact substitutions
$$
 (A,AK,\beta,\beta K)=(A_0r,A_0K_0e,\beta_0r,\beta_0K_0e),
 \qquad An=A_0n_0\sqrt{re},\qquad n=n_0\sqrt{e/r}.
$$
The log derivative of $n$ changes by $(.2G'-r'/(2r))X_t$. The function $G$ has flat support edges. The following real Taylor bounds apply there as well.

Put $y=1/[u(1-u)]$, $v=1-2u$. For the $j$th derivative in $u$ generate the integer monomials $e^{4-y}y^k v^l$ by the exact rule
$$
 \partial_u(e^{4-y}y^k v^l)=e^{4-y}
 \{(y^{k+2}-k y^{k+1})v^{l+1}-2l y^kv^{l-1}\}.
$$
For all $j\le14$ one has $k\le28$. The maximum and minimum of $y^ke^{4-y}$ on each positive interval are enclosed using its endpoints and the critical point $y=k$ if included. For $y>700$ the upper bound $10^{-216}$ covers all these powers, by monotonicity and $700^{28}e^{-696}<10^{-216}$. At a support edge include zero, the value of every derivative from the exterior. Multiply by $.006/.53^j$ for the derivatives with respect to $X$. In exponential evaluations repeated halving gives $|z|\le.251$; the Taylor polynomial through degree 20 incurs at most $e^{.251}(.251)^{21}/21!<10^{-29}$ before interval squaring. Integer-to-binary64 coefficient enclosures allow the conversion error even beyond $2^{53}$. The arithmetic endpoints are widened by $3\epsilon_{\rm fp}|x|+10^{-298}$ at every ordinary rounded operation, where $\epsilon_{\rm fp}=2^{-52}$; positive square roots and the value of $c^{1/3}$ are cross-checked by powering their endpoints. The omitted tail of the real sine/cosine recurrence plus argument rounding lies in the explicit $6\,10^{-14}$ widening.

For each slab and each point of it use scaled real jets $h^j\partial_t^j/j!$, $0\le j\le13$. Polynomial convolution, the reciprocal identity, the exponential derivative recurrence and the square-root coefficient recurrence in the program enclose the true jets. Interval composition of the preceding $G^{(j)}$ bounds with the nonconstant jet of $X$ gives $G$ and $G'$ in this algebra. In the oscillator $Z(X)=\sum d_j X^{3j}$ one has
$$
 d_{j+1}=\frac{2.25(-c d_j+d_{j-1})}{(3j+3)(3j+2)},\qquad |d_j|\le1/j!.
$$
The factorial estimate follows inductively, with $d_{-1}=0,d_0=1$. On any $t$-disc of radius $.01$ centered on a slab that intersects the bump, $|X|<.80$, since $|dX/dt|<.876$ there and the extra radial slab width is below $.00034$. In $Z$ and its derivative with respect to $X^3$ the tails after degree 28 are therefore below $10^{-34}$. Cauchy's inequality bounds every omitted scaled jet by $10^{-34}(h/.01)^j$. This is covered by widening each retained jet by $10^{-20}$. The divisor $-3X^2\partial_{X^3}Z$ is positive throughout the bump. The program checks every division interval. Off the bump it uses the multipliers one without dividing by this quantity.

Write $J_{13}(q)$ for the interval bound on the highest scaled derivative of $q$ on a slab. Taylor's theorem bounds the real error after degree 12 by $\|J_{13}(q)\|$. For the field use the maximum over $q=r,e$. For the feet use the maximum over $q=r,\sqrt{re}$. For the degree-12 polynomial on $|z|\le1.125$ take the sum of the first 13 coefficient interval norms weighted by $1.125^j$, as implemented in the foot code. It explicitly checks the bound two on each slab. No complex extension of $G$ is used.

For the base analytic radial functions the radius $.019$ disc bound from the [base field comparison](../notes/2026-12-05-a95a6ced-continuous-negative-zero-residual.md) is 11000 for all four coefficients. Its geometric-series remainder at degree 12 is $E_a=11000(h/.019)^{13}/(1-h/.019)$. For completeness the smaller analytic bounds used by the feet follow from $|X|<.9$, $|X-X_{\rm real}|<.017$, $|Z|\le e^{.9^3}<2.074$ and $V_X=(3/2)X(c-X^3)Z$, with $V=-2Z_X/3$. Along the real interval $0\le V\le .45c^{5/3}<.230$ by integration with $Z\le1$; $Z\ge1-\frac38c X^3>.833$. Thus $|V-V_{\rm real}|<.067$, $|H^2+V^2|\ge(.32-.067)^2$ and $|Z|>.824$ throughout the disc. In $n_0=\sin t\cos t\,H\sqrt{c^{1/3}c(1+\sin^2t+\sin^4t)}\,Z^2/(H^2+V^2)$ the radicand factor $1+\sin^2t+\sin^4t$ stays within $.065$ of a real value at least one. Direct substitution in $A_0=3c^{1/3}\sin t\cos t\sqrt{H^2+V^2}/Z$ gives $|A_0|<5$ and $|A_0n_0|<90$.

The field product of the two degree-12 polynomials has degree 24. Its real error is at most $E_a(2+E_w)+10E_w$ with the computed warp remainder $E_w$: the base coefficient has real modulus at most 10, checked per slab, and the real multipliers have modulus below 2. Indeed $e<1.003$, and the coefficient envelope checked on all slabs by the scalar verification includes the real zeroth jet of $r$ at every point. The guarded field residual has temporal degree at most $24+9=33$ after this replacement. Its real angular degree at most $4M+7$ is unchanged. On $z=(1-\cos s)/2$ the 65 nodes $s=j\pi/64$ give the Bernstein sampling factor $[1-\frac12(33\pi/128)^2]^{-1}$. In angle the independent factor is $[1-\frac12(\pi(4M+7)/(16M))^2]^{-1}$. Each radial product error is added on both sides of this polynomial sampling step. At each real node the coefficient returned by the generator is compared with the interval extension of the exact guarded coefficient, with its difference charged to the physical residual. All field Fourier evaluation, Hermite construction and differentiation bounds and the positive-constant first slab are as in the base comparison. In particular, dyadic endpoint data specify the trial field without an assumption on the forward integrator's accuracy.

For the feet, use the *exact analytic base coefficient* times each real degree-12 warp polynomial. On the Bernstein ellipse of parameter 2 the preceding check doubles the original bounds 6,100 to 12,200. The resulting analytic proxy has Chebyshev tail after degree 46 at most $2^{-45}$ times its ellipse norm. The real product error is restored both at the sampling nodes and on the complete slab using $E_w(6\|u\|+100\|v\|)$ with the row-norm allowances in the code. The 65 time nodes give the separate bound $[1-\frac12(46\pi/128)^2]^{-1}$. The three actual maxima of the proxy tail were below $2.005\,10^{-11}$. The perturbation is entirely radial, so the original positive angular Wiener budgets, symmetry, raw clock and reconstruction estimates apply. Exact joining Hermite paths use the dyadic endpoint ordinates. Their real material defect includes the true raw clock, incurring its $8.304\,10^{-9}$ error times the actual polynomial speed bound. The path checker regenerates the same RK ordinates and uses the field's right-slope timestamp $j h+h$ after every step, including the first entry of each checkpoint block; the first constant slab and the left slope at $h$ agree. Thus the two computations use the same trial field. Both check the genuine $t$-slabs: $\pi/2$ and the float grid induce a relative time scale uncertainty below $2\epsilon_{\rm fp}$, covered by the Hermite time-derivative roundoff allowance, the $3\,10^{-15}$ angular-time widening in radial evaluation, and the outward timestep in R400.

## Continuity and location of the orbit

For every $p$ the negative problem has its actual solution with the uniform R401 estimates. For two nearby parameters, use the exact first solution as the R400 comparison field for the second. The metric and data agree on the endpoint collars in the common regularized time, while on the compact strict region the radial coefficient differences are $O(|\Delta p|)$, including the scaled coefficients of both characteristic families. Its field and first angular derivatives there are bounded. The R400 zeroth comparison therefore has initial error zero, strict-interior residual $O(|\Delta p|)$, and zero residual on the end collars. The early and late diagonal changes and the integrable growth coefficients give $o(1)$ integrated angular-velocity error. The scalar flow comparison in either direction yields $\|L_{\pm,p+\Delta p}^{\pm1}-L_{\pm,p}^{\pm1}\|_\infty=o(1)$, with the base map fixed. It follows that $S$ is continuous. Opposite endpoint signs give an interior zero. Reflection gives $F(-b_0)=b_0$ and $F(b_1)=\pi/2$. The asserted three map values follow at the zero. Since $b_0>0$ and $F$ is strictly increasing, $F(b_0)>F(-b_0)=b_0$, hence $0<b_0<\pi/2$ and the three circle points are distinct. Their lift advances by exactly one full period in three steps. The reflection fixing the middle point reverses $F^3$; its positive derivative there is its own reciprocal. Conjugation by $F$ gives derivative one at the other two vertices. R401's two genuine inward-facing rays from the ends of the circular arc meet before the root, yielding the strict arc inclusion.

There is also an exact formula for the intermediate foot clock. Parametrize the starting waist by its normal angle $y$, write $h_L(s,y),h_R(s,y)$ for the forward *material* characteristics in meridional arclength, and use the speeds $c_L=(-u+nv)/a$, $c_R=(-u-nv)/a$, where $v=1/C<0$. Their initial map satisfies $h_{i,y}(0,y)=\rho(y)$ and $v(0,h_i(0,y))=-\rho(y)$; $a(0)=1$. Put $S_0=u^2+Kv^2$ and $\beta_s=a_s/a$. Along either family the actual GC equations give
$$
 (\partial_s+c_i\partial_\theta)v=v\partial_\theta c_i+\beta_s v(1-S_0).
$$
The derivative of $h_{i,y}$ divided by itself is $\partial_\theta c_i$. Consequently $v(s,h_i)/h_{i,y}=-\exp\int_0^s\beta_s(1-S_0)(t,h_i(t,y))\,dt$. In true waist normal-angle coordinates the partial return is $F_s^\phi=h_L(s,\cdot)^{-1}\circ h_R(s,\cdot)$. Differentiate $h_L(s,F_s^\phi y)=h_R(s,y)$ in $s$ and use $\int_0^s\beta_s=\log a(s)$. This gives
$$
 \partial_s F_s^\phi(y)=2n(s)
 \exp\!\left[-\int_0^s\beta_s(t)S_0(t,h_L(t,F_s^\phi y))\,dt\right].
$$
The inverse partial return has the negative of the same expression along $h_R(t,(F_s^\phi)^{-1}y)$. The foot in the integral is held fixed as $t$ varies. These formulas govern the actual partial returns. The existence of the three-cycle leaves the circle-wide return, the full mixed-curvature matching and the positive-root angular curvature open.
