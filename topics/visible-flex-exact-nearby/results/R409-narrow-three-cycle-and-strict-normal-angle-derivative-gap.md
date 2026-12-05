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

## Four bounded angular derivatives for the folded characteristic flows

The finite radial regularity of the new waist gives $F^\phi,(F^\phi)^{-1}\in C^{3,1}$ and hence $G=(F^\phi)^3-\pi\in C^{3,1}$. These bounds are uniform for the R404 profiles with the fixed fold coefficients and sufficiently small scales, for $p\in[-.08,-.06]$ and the compact ranges of proposed fold locations used there. They concern the flow as a function of its angular starting point.

Use the real diagonal pairs $(P,Q)=(u/n-v,-u/n-v)$ early and $(X,Y)=(u-nv,-u-nv)$ late, as given by R400 (2) and (3). Write $Z$ for the chosen pair, with $w,z,\zeta$ as in R400 (4). For $M_j=\max_i\|\partial_\theta^j Z_i\|_\infty$ the undifferentiated singular matrix contributes at most $\zeta M_j$ after every angular differentiation. In fact the early matrix has maximum-norm logarithmic norm $\max(-q,0)$, the late one $\max(q,0)$, where $q=n_t/n$ is independent of angle. Only these adverse parts enter the integrals. They are uniformly integrable on their respective regions: the radial family is unaltered on both endpoint collars and smooth in the compact strict part. The same is true of $w$, $\lvert\beta\rvert$ and $\lvert\beta\rvert z$. Choose a common switching time in the strict interior. The new pair is exactly $n(t_s)$ times the old one at the switch, for all angular derivatives, with $n(t_s)$ uniformly bounded.

R401 gives uniform $M_0,M_1$ in these two conventions. For $2\le j\le4$ the transport commutator is bounded by $w\sum_{k=1}^j{j\choose k}M_kM_{j-k+1}$. Its terms involving $M_j$ have coefficient at most $(j+1)wM_1$. Differentiating the cubic source gives at most $|\beta|[M_j+z\sum_{k+l+m=j}j!M_kM_lM_m/(k!l!m!)]$, whose top coefficient is at most $|\beta|(1+3zM_0^2)$. The other terms are polynomials in $M_0,\ldots,M_{j-1}$ with integrable time factors. The signed characteristic maximum inequality and Gronwall now give a uniform bound for each successive $M_j$. The transformed estimates are needed here. A terminal unscaled fourth derivative of $v$ does not enter the physical velocities.

To justify the initial derivatives without imposing an extra smooth waist-jet condition, start the early system at $t=\delta>0$ with both components equal to the material waist value $-v(0)$, mollified in angle if necessary. By R404 these functions are uniformly bounded in $W^{4,\infty}$: the radii are $C^4$ with uniform bounds and the material clocks and inverses have uniformly bounded derivatives through order four. The $M_0,M_1$ inequalities for these approximations, including at most $w M_1^2$ in the first angular derivative, give uniform bounds on an initial interval $[\delta,t_0]$: take $t_0>0$ small enough that the integrals of the nonsingular coefficients preserve twice the initial bounds. The adverse $\zeta$ vanishes there. The preceding induction therefore works on this interval before identifying its limit. The actual R401 branch has $P,Q\to-v(0)$ in $C^0$ at the waist. Compare the approximate and actual pair from $\delta$ using the undifferentiated difference inequality, with either uniformly Lipschitz comparison velocity. The initial sup error tends to zero, so the constructed limit is the actual branch. Weak-star closure of the fourth derivative bound gives that bound at $t_0$. On every compact strict subinterval the differentiated inequalities apply by smooth approximation of the data and ordinary characteristic continuation. A uniformly bounded $M_0,M_1$ prevents a loss of higher regularity there by the same linear-in-$M_j$ estimates. Extend to arbitrarily late strict times with the actual R401 $M_0,M_1$ and use the integrable late bounds above. This proves the asserted uniform transformed estimates up to both ends. All comparisons can first be made for one member; the bounds depend only on the common initial norms, the common radial intervals and the R401 constants.

The physical velocity of each characteristic is $\pm w$ times a component of the corresponding pair. Its $W^{4,\infty}$ norm is integrable over the whole time interval. Differentiating the scalar angular flow through order four, or doing so after angular mollification, gives uniform bounds by Gronwall. The first derivative has the uniform positive lower bound supplied by the exponential of minus the integrated first-derivative norm. Applying the same argument in reverse time gives the inverse bounds. Composition with the initial normal-to-material clock and its inverse preserves $W^{4,\infty}\subset C^{3,1}$, including at the full return.

For a folded waist at fixed $p$ and its frozen smooth counterpart the material initial data converge uniformly in $C^3$ with the fold scale. Compare the two transformed equations with their common metric. At derivative order $0\le j\le3$ the commutator and polynomial differences are bounded by an integrable linear combination of the error norms through order $j$, with one extra angular derivative of the comparison field in the transported-speed difference. Four derivatives suffice. One may start both approximate equations at $\delta$ as above, apply these difference inequalities there with the initial $C^3$ difference, and then pass to the actual solutions; the early and late transfers have the same factor $n(t_s)$. Thus the transformed differences through order three tend uniformly to zero. Varying $p$ to a limiting $p_0$ adds terms tending uniformly to zero in $L^1_t C^3_\theta$ when the equations are tested on the frozen comparison field, since all coefficient changes have compact support in the common strict interior. Compactness gives the same conclusions for sequences of moving fold positions. Flow differences through order two tend uniformly to zero by the first two scalar variational equations and the uniform bound for a third spatial derivative of velocity. In particular a strict negative bound for $G''$ on the relevant frozen member or compact family transfers to sufficiently small self-aligned folds on the corresponding subsequence. The sign itself requires a separate verified bound.

## A second certified bracket

Two further runs of the same certified $M=2048$, $J=4096$ whole-field and corrected three-foot source above give
$$
 .00004010046<S(-.073)<.00017434042,\qquad
 -.00018703393<S(-.066)<-.00005266901.
$$
Both continuous zeroth tubes completed without exit; their terminal transformed errors were below $.000029288$ and $.000029310$, respectively. The executed waist, field and three-foot source hashes are the same as in the six-job table. The two independent endpoint jobs are [145518358050 at $-.073$](https://github.com/Rogerhu12/math-research-public/actions/runs/47470709796/job/145518358050) and [145518358003 at $-.066$](https://github.com/Rogerhu12/math-research-public/actions/runs/47470709796/job/145518358003), workflow commit 7a0f1a276f7f78946b7b70a9e4a78aa4930abc39. Thus the actual symmetric cycle and the sufficiently small self-aligned fold cycles in this result can be chosen in $(-.073,-.066)$, with the previously proved derivative bounds. The separate first-angular-derivative attempt in this workflow does not enter either endpoint sign.

## Smooth angular root rows of the frozen waist

For the smooth frozen seven-angle waist, including $p=0$ and all the R401 compact guard parameters, the actual full root functions $u,v,C,B$ and the normalized primitive $Q$ are $C^\infty$ in the material angle. This concerns pure angular regularity. No uniformity in derivative order or numerical value of a high-order bound is required.

Indeed for every fixed integer $k$ the frozen initial pair has bounded $W^{k+1,\infty}$ norms, since the material clock and its inverse are smooth and the waist radius stays positive. The preceding transformed commutator induction is valid for every $2\le j\le k+1$ with the same top coefficient $(j+1)wM_1+|\beta|(1+3zM_0^2)+\zeta$. The initial positive-time comparison and the transfer at the common switch apply identically. Thus $u$ and $nv$ have bounded angular derivatives through $k+1$ throughout the late interval. These bounds may depend on $k$ and are uniform for the indicated compact family.

Write $A$ for the positive angular-speed coefficient and $\chi_t=-Au(t,\chi)$ for the central material characteristic with $\chi(t_s,\theta)=\theta$ at a strict switching time. Its angular derivatives and those of its inverse through order $k$ have uniform bounds and limits since $A$ is integrable and the spatial velocity has the stated derivative bounds. The unscaled equation gives the exact identity
$$
 v(t,\chi(t,\theta))=v(t_s,\theta)\exp\!\left(
 \int_{t_s}^t[-A u_\theta+\beta(1-u^2+(nv)^2)](\sigma,\chi(\sigma,\theta))\,d\sigma
 \right).
$$
Every angular derivative through $k$ of the integrand is dominated by a constant depending on $k$ times $|A|+|\beta|$. Dominated integration gives a $C^k$ terminal limit, and inversion of the limiting central flow gives this limit in the original material angle. Similarly
$$
 u_t=A[u u_\theta-(nv)(nv)_\theta]-\beta u[1+u^2-(nv)^2]
$$
has integrable $C^k$ norm. Its actual root limit is $C^k$. As described in R401, the limiting $v$ is separated from zero; taking the reciprocal, quotient and angular primitive gives the asserted regularity of the physical rows in the chosen orientation. Since $k$ was arbitrary this proves the claim. The R404 finite-front input only has the earlier finite-order bounds; with the four orders available there, the same reasoning gives $C^3$ angular limits for its unscaled $u,v$.
