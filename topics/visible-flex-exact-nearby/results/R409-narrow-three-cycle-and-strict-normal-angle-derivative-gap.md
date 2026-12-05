# R409. A strict normal-angle derivative gap on an actual symmetric three-cycle

Use the frozen seven-angle waist of R392 and the radially guarded negative metrics of [R401](R401-root-jet-preserving-negative-family-and-common-three-orbit-geometry.md). In the notation of [R402](R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md) there is a parameter $-.08<p_*<-.06$ with $b_0=b_1$. Write $F^\phi$ for its return in the true waist normal angle, $c_*=\pi/2$, and $b_\phi$ for the normal angle of the material vertex $b=b_0$. On this cycle,
$$
 d=(F^\phi)'(b_\phi)=1/(F^\phi)'(c_*),\qquad .939<d<.956 .
$$
In fact the bound on the reciprocal center derivative holds for every $p\in[-.08,-.06]$. For each fixed choice of the three two-sided fold coefficients of R404, sufficiently small nonzero fold scale also gives a member of the folded family with a self-aligned orbit in this parameter interval and with the same strict bounds on $d$.

## The observable on the actual negative body

Let $h_i(t,y)$ be the forward material foot from initial normal angle $y$, with $i=L,R$ and signs as in R402. Use its regularized time $0\le t\le T=\pi/2$, $\beta=(d/dt)\log a$, and put
$$
 H_i(y)=\int_0^T\beta(t)\big[u^2-(nv)^2\big](t,h_i(t,y))\,dt .
$$
R402's transport of $v/h_{i,y}$ gives $h_{i,y}(T,y)=-v(T,h_i(T,y))\exp H_i(y)/a(T)$. In $h_L(T,F^\phi y)=h_R(T,y)$ the two values of $v$ agree. Thus
$$
 \log(1/(F^\phi)'(c_*))=H_L(F^\phi c_*)-H_R(c_*).
$$
The right forward foot from $c_*$ and the left foot traced backward from the same endpoint give these two integrals. The distinct left foot traced backward from zero gives the material value $b_0$. The physical sign in the table below is $S=\pi-F(\pi/2)-b_0$ in material coordinates. At a zero of $S$, the three-cycle and its disjointness from the full circular arc follow from R402. The involutive reflection $y\mapsto-y$ in normal angle reverses $F^\phi$. Its derivative identity at $b_\phi$ and $c_*$, using $F^\phi(b_\phi)=c_*$ and $-c_*=c_*$ modulo $\pi$, gives the asserted reciprocal.

## Uniform comparison over each parameter bin

The [field calculation](../notes/2026-12-05-a95a6ced-threecycle-clock-field.mjs) and the [three physical feet and clock integrals](../notes/2026-12-05-a95a6ced-threecycle-clock-feet.mjs) use the [frozen integer input](../notes/2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs). The center field is a cubic Hermite polynomial in each time cell with trigonometric polynomial coefficients in the raw waist angle $r$. Its ordinates are dyadic. Retain the continuous residual, degree-33 two-variable Bernstein check, real warp Taylor bounds, time rounding, and corrected cached-slope convention of R402. All divisions and oscillator disc bounds there apply over these bins, which lie strictly inside the R401 parameter domain. In particular $n<5$, $A<6$ on the real guard, from $1+pG'/b_0>.918$, $n_0<2.4$, the base formula for $A_0$ and the R401 radial boxes; the foot evaluator's real product error uses these larger constants. Here $b_0$ in the radial formulas means $(\log a)_X$ of the unperturbed meridian, independent of the angular vertex.

For center $\bar p$, radius $r_p$, write $R=1+pG'/b_0$, $E=\exp(-2pG)$. The four field coefficients $(A,AK,\beta,\beta K)$ multiply their respective base values by $(R,E,R,E)$, and $An=A_0n_0\sqrt{RE}$. The bin estimate encloses their parameter derivatives using
$$
 R_p=G'/b_0,\qquad E_p=-2GE,\qquad
 (\sqrt{RE})_p=\tfrac12\sqrt{RE}(R_p/R-2G).
$$
Multiplying the suprema of the absolute derivatives by $r_p$ gives $d_A,d_{AK},d_\beta,d_{\beta K},d_{An}$ on each cell. The real jet and analytic proxy checks concern only the center polynomials. The parameter differences use real interval arithmetic over the entire bin, including its endpoints. The radius $.002500000001$ absorbs rounding of the bin centers. For the two zero-radius runs the single parameter is enclosed by the center arithmetic.

With $U,V,U_r,V_r$ the nonnegative cell bounds for the trial quantities, and the material clock derivative $d\theta/dr>.65$, add to the center residuals respectively
$$
 \begin{split}
 & (d_A U U_r+d_{AK}V V_r)/.65+
 d_\beta U(1+U^2)+d_{\beta K}UV^2,\\
 & d_A(UV_r+VU_r)/.65+
 d_\beta V(1+U^2)+d_{\beta K}V^3 .
 \end{split}
$$
The added residuals vanish on the initial constant cell because the warp has compact support in the strict interior. Apply the zeroth comparison of R400 with the early $(u/n,v)$ and late $(u,nv)$ diagonal combinations, taking the bin ranges for $n$, $(\log n)_t$, $A$ and $\beta$. The output $E_0$ is the cell upper bound, including its entrance. The true material velocity differs from the center trial velocity at the same point by at most
$$
 D=wE_0+d_AU+d_{An}V ,
$$
where $w=A n$ in the early comparison and $w=A$ in the late comparison, in both cases bounded above on the bin. In particular no parameter derivative of a true solution is required.

For the Hermite trial foot let $r_j$ now denote its complete material residual on cell $j$, and let $\Lambda_j=wH_1$ bound the angular Lipschitz constant of the center trial velocity (using bin suprema). If $e$ bounds the entrance error in material angle, the entire cell and exit errors are bounded by
$$
 e_{\rm out}=\frac{e+h(D+r_j)}{1-h\Lambda_j}.
$$
Indeed the integral inequality along the real foot has the constant forcing $D+r_j$ and Lipschitz coefficient $\Lambda_j$, in forward or reverse time. The implementation checks $h\Lambda_j<.2$ and rounds upward. The backward second leg starts with the first leg's exit bound. The actual material angle of each trial endpoint is evaluated by integrating the finite raw-clock series and adding its uniform remainder and the floating evaluation error. The full three-foot sign uses the sum of both final angle errors.

To bound each clock integrand, use the center trial cubic at cell midpoint and at its Hermite foot midpoint. For each trial component $W=\sum_{k=0}^3 W_k z^k$, the cell variation in time from that value is bounded by $\frac12\sum k\|W_k\|_0$. The trial raw foot's change is bounded by $h\sup|r'|/2$ plus $3\,10^{-12}$, multiplied by $\sum\|\partial_rW_k\|_0$. Here the norms are Fourier Wiener norms including both real modes. Add $\sup|\partial_\theta W|e_{\rm out}$ for the real foot displacement, and the evaluator's allowance $3\,10^{-12}(M+8)(1+\sum\|W_k\|_0+\sum\|\partial_rW_k\|_0)$. The latter covers the trigonometric recurrence and Hermite sums of R402. This encloses both center trial components along the real path. Take interval absolute values. To enclose $|nv|$, multiply the trial $|v|$ range by the nonnegative full-bin interval for $n$. Each of $|u|,|nv|$ incurs an additional at-most $n_{\max}E_0$ in the early comparison, $E_0$ in the late one. Intersect with $[0,\infty)$ before squaring, subtract the two squared intervals, and multiply by the complete interval for $\beta$ and by $h$. This encloses the integral over the whole cell with no pointwise quadrature assumption. Each product/subtraction is enlarged in the code by $10^{-15}+10^{-12}$ times its indicated magnitude, and the final difference of integrals is additionally enlarged by $10^{-11}$.

## Receipts and consequences

All six jobs used the workflow at 16cbd64ea760eb8b421a0fa8c7e66a8b330ca135. Executed SHA-256 values in the order waist, field, feet were aa31f33caad3704cff405e120723597759c1e99d6fcf62954e1687a5e380f7a6, b39eedb3e20c7519ebee9e090e76b217b6fb6ed90e89a4e68d38a749230deac3 and 9ee6a29b258af15740622ab928c3e32c53ebe416fc45be790bbb6f04b18f34a7. Each job completed its continuous field tube before its three-foot computation. Endpoints use $(M,J)=(2048,4096)$, bins use $(1024,2048)$. The following decimals are rounded outward.

| $p$ or center | Enclosed quantity | Lower | Upper | Run 47467402872, job |
| --- | --- | ---: | ---: | --- |
| $-.08$ | $S$ | .00026782410 | .00040191662 | [145507504269](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504269) |
| $-.06$ | $S$ | −.00038126608 | −.00024678470 | [145507504488](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504488) |
| $-.0775$ | $\log(1/(F^\phi)'(c_*))$ | −.06176083590 | −.04654825861 | [145507504131](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504131) |
| $-.0725$ | same | −.06177339611 | −.04658475999 | [145507504264](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504264) |
| $-.0675$ | same | −.06178577349 | −.04662126477 | [145507504382](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504382) |
| $-.0625$ | same | −.06179818313 | −.04665756003 | [145507504314](https://github.com/Rogerhu12/math-research-public/actions/runs/47467402872/job/145507504314) |

Continuity of $S$ on the common true family and the endpoint signs give the narrower orbit bracket. Exponentiating $-.062<\log d<-.046$ gives the stated open bounds. For the folded family, use the compact rectangle argument of R404 with these two $p$ faces. Its waist perturbations converge in the R400 zeroth initial norm uniformly in proposed fold positions. The true partial flows consequently converge uniformly in position. In the two clock integrals the quantities $u,nv$ likewise converge uniformly in the scaled comparison. Along convergent feet the frozen integrand is continuous, and the bounded smooth factor $\beta$ is common at fixed $p$. Compactness of the parameter interval makes this comparison uniform (or take a subsequence $p_j\to p$ and compare with the fixed limiting frozen solution). Both endpoint signs, the original vertex-location faces and the strict derivative gap therefore persist simultaneously. R404's two-dimensional intermediate value theorem supplies the folded member on its own cycle. No new sign is assigned to the larger fold scales.

There is a consequence for the initial lengths of the three physical scans. In normal angle let $y_0=b_\phi$, $y_1=c_*$, $y_2=\pi-b_\phi$. Set $x_j(s)=(F^\phi)^{-j}((F_s^\phi)^{-1}y_j)$ using the lift near $b_\phi$. With $D(s)=2\int_0^s n(t)\,dt$ in meridian arclength, R402's exact inverse clock gives $(F_s^\phi)^{-1}y=y-D(s)+o(D(s))$ uniformly as $s\downarrow0$. Indeed its exponential factor tends uniformly to one. The derivatives of the three forward prefix maps at $b_\phi$ are $1,d,1$. Therefore
$$
 b_\phi-x_0=D+o(D),\qquad b_\phi-x_1=D/d+o(D),\qquad b_\phi-x_2=D+o(D).
$$
These are actual initial scan speeds in the $D$ coordinate. The second derivative or circle-wide fixed set of $(F^\phi)^3-\pi$, an inverse for the seam operator, and a closed matched surface remain open.
