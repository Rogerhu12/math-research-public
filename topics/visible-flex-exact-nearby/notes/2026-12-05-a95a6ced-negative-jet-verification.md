# Strong Taylor-slabs, coefficient errors and the parabolic trace

This is the verification method for the all-slab strong check on the frozen R392/R395 negative surface. The run must close the R400 scalar boxes and meet the actual R399 inequalities before using it to assert an existing positive cap for the exact mixed field. Sampling a few fine slabs is a separate diagnostic.

## Exact object checked

Use $M=8184$ positive modes in the raw angle, physical frequencies $2k$. The true clock is $F=\rho\psi'$, with $F>.65$. The finite dyadic $\rho_M,F_M$ and their derivative tail enclosures come from the 156-bit integer kernel transform. For $M$ between two tabulated cutoffs, include each intervening true coefficient interval explicitly. If $R_j$ bounds the derivative-$j$ Wiener error in $\rho$ and $P_j$ is the derivative-$j$ Wiener norm of the seven-term $\psi'$, then
$$
 \|\partial_r^j(F-F_M)\|_\infty\le
 \sum_{i=0}^j {j\choose i}P_{j-i}\,[R_i+80\,2^{-52}\|\rho_M\|_{W,i}]
$$
for the finite convolution used. At this cutoff the zeroth through second radius errors are at most $6.704\,10^{-14},1.163\,10^{-9},2.105\,10^{-5}$. The corresponding clock errors are at most $1.111\,10^{-13},1.447\,10^{-9},2.617\,10^{-5}$.

For $J=12288$ equal slabs use the *exact* time $t_i=i\pi/(2J)$ and normalized coordinate $z=(t-t_i)/h$. The generator chooses arbitrary finite binary64 spectra $U_j,V_j$ of degree $M$, $j=0,\ldots,8$. The exact checked field on that slab is $\sum_{j=0}^8z^j(U_j,V_j)$ interpreting every stored number as dyadic. Subsequent dyadic left states can differ from the exact sum on the preceding right. The strong comparison always pays these finite jumps, also at independently computed shard boundaries. The check on the endpoint field refers to those final dyadics. The first slab has fixed $(0,-\rho_M)$.

Use $A=(ds/dt)/a,\ \beta=(ds/dt)a_s/a$. The true four angularly constant radial coefficients $A,AK,\beta,\beta K$ are computed as normalized order-12 Taylor intervals. The initial sine and cosine are enclosed by the real trigonometric interval routine of the continuous zero-order field check. Subsequent normalized derivatives use the exact sine/cosine two-term recurrence. Write $Z=\sum d_j x^{3j}$, $V=-2x^2\sum j d_j (x^3)^{j-1}$ and use the R392 coefficient recurrence. The last two computed coefficients have size below $10^{-24}$, and subsequent coefficients decrease by a factor below $.001$ per pair. On the complex disk of radius $.019$ the omitted series and its $x^3$ derivative have moduli below $10^{-21}$ and $10^{-19}$, so by Cauchy the corresponding normalized $j$th coefficient errors are at most these values times $(h/.019)^j$. Power-series multiplication, division and square root are performed by outward coefficient recurrences; the leading denominator and the positive square root pass their guards. The complete real remainder of the four radial polynomials is at most $11000(h/.019)^{13}/(1-h/.019)$ by the disk bound in the zero-order proof.

## Residual with a strictly finite angular degree

For the chosen real cubic angular flux and time polynomials let
$$
  L_u=F_M(u_t+\beta u+\beta u^3+\beta K uv^2)-Auu_r-AKvv_r,\quad
  L_v=F_M(v_t-\beta v+\beta u^2v+\beta K v^3)-A(uv_r-vu_r).
$$
With the midpoint radial Taylor coefficients the two numerators are finite in both variables. Each time row has raw angular degree at most $D=4M+7$. The checker evaluates the first eight time rows at $N=131072$ angles. If a time row has sample maximum $s$ and sample evaluation error $e$, the whole row and its first two raw derivatives are bounded by
$$
 (2D)^j(s+e)/[1-(\pi D/N)^2/2],\quad 0\le j\le2 .
$$
Here Bernstein applies on the full circle in $2r$; the second derivative estimate at a maximizer accounts for the off-grid error. Remaining time rows are not discarded. For nonnegative time-polynomial coefficients use the exact convolution in time and the binomial product rule on the three derivative-indexed Wiener norms. Every product of the indicated finite fields then has a computable finite upper bound for the rows of degree at least 8. The angular scalar error of replacing a true radial coefficient by its midpoint polynomial is multiplied by the corresponding differentiated norm of its smooth spatial monomial. This avoids amplifying the radial interval width by a Fourier degree. The error in using the binary64 value of $h$ in the time derivative is separately included with $20\,2^{-52}$ times the derivative coefficient norms.

The compiled kernel uses complex long-double radix-two transforms to evaluate the individual field rows and their first raw derivatives. It checks round-to-nearest, at least 64 significand bits, the grid size and the principal half-angle square residual. The roots-of-unity table is built using even/odd recursion. At each halving $c'=\sqrt{(1+c)/2}$ and $s'=s/(2c')$. The checked residual together with $c'\ge1/\sqrt2$ bounds the principal cosine error by $8\epsilon_L$; the sine recurrence contracts its preceding error by at most $.708$ and costs less than $11\epsilon_L$ at each step. Thus the principal rotation has complex error below $45\epsilon_L$, where $\epsilon_L$ is the long-double spacing at 1. Even/odd doubling uses at most $\log_2 N$ principal multiplications for any table power. A butterfly multiplication and its two additions incur at most $14\epsilon_L$ times the sum of the moduli of its inputs, apart from the rotation-table error. Block induction gives an angular evaluation error below $60\epsilon_L(\log_2 N+1)^2$ times the full input Wiener norm. One complex transform packs the real odd and real even fields. For a product with up to four factors the product-rule perturbation and the short positive majorizing convolutions are covered by $500\epsilon_L(\log_2 N+1)^2$ times the sum of the time derivative term and the absolute row monomials. Each convolution has at most eight entries. Each low-row sample error is added before taking its Bernstein derivatives. The code uses an absolute subnormal allowance. Finite nonnegative Wiener sums are accumulated in long double and enlarged before scalar binary64 operations.

The finite clock division and the true material differentiation are performed separately. Set $f=.65$, $f_m=f-\delta F_0$ and bound both clocks' raw derivative norms through order two by $K_j$. For $\Delta=F^{-1}-F_M^{-1}$, valid absolute bounds are
$$
 \begin{split}
 d_0&=\delta F_0/f_m^2,\\
 d_1&=\delta F_1/f_m^2+2K_1\delta F_0/f_m^3,\\
 d_2&=\delta F_2/f_m^2+(2K_2\delta F_0+4K_1\delta F_1)/f_m^3
                      +6K_1^2\delta F_0/f_m^4.
 \end{split}
$$
Divide the finite numerator by $F_M$, bounding the first two raw derivatives of the reciprocal by $K_1/f_m^2$ and $K_2/f_m^2+2K_1^2/f_m^3$. Add the differentiated angular flux times $\Delta$. Finally $\partial_\theta=F^{-1}\partial_r$ and $\partial_{\theta\theta}=F^{-2}\partial_{rr}-F_rF^{-3}\partial_r$ give the three actual physical residual bounds. Use the same transformation through third order for the fields in the coefficients of R400. The third derivative is $Y_{rrr}/F^3-3F_rY_{rr}/F^4+(3F_r^2/F^5-F_{rr}/F^4)Y_r$. For zeroth and first field derivatives the raw bound is the grid maximum of the sum over time rows of absolute values, inflated by the much smaller $M$-degree factor. At a maximizing angle choose all row signs there and apply the same Bernstein argument to this signed finite polynomial. The higher derivatives use their complete Wiener norms.

## Comparison

On the first constant slab, $|R_u|/n$ is bounded by $A n |v v_\theta|$ and $|R_v|$ by $\beta |v|(1+n^2|v|^2)$. Differentiate these explicit products through second order instead of using the vanishing lower endpoint for $n$. Every subsequent slab uses R400 equations (7), (8), and the two nondegenerate $v$ comparisons. Compute one nonnegative increasing right-hand side for the five errors using the enclosing field and radial values. A per-slab candidate box $X+d$ is accepted only if $d$ majorizes $h$ times this right-hand side on the whole box. The integral inequalities and first-exit principle then bound every intermediate time. At each restart use the actual high-precision sum of dyadic time coefficients and an absolute rounding bound to enclose the endpoint difference in the first three material derivatives. Its contribution in the early Riemann variables is at most $J_{u,k}/n_{\min}+J_{v,k}$, and in the late variables at most $J_{u,k}+n_{\max}J_{v,k}$. The unscaled $v$ errors acquire their own two jumps. The integer input digest must agree among shards, the first state must agree with the frozen waist, and any difference between the next shard's entering dyadics and its predecessor's exiting dyadics is measured directly and charged as an additional jump.

At the root the finite field is evaluated independently on the full grid. Its denominator is bounded away from zero by a grid-to-continuum first derivative estimate. The ratio $B=u/v$ and $B_\theta=(u_r/v-uv_r/v^2)/F$ are then enclosed between nodes by the explicit first and second derivative quotient inequalities. For the primitive, sum the left Riemann approximants of $BF_M$ over one raw period of length $\pi$, add the Lipschitz rectangle error, the remaining within-cell variation, and the full clock tail. Apply R400 (14)–(17) to the five propagated errors and the complete dyadic rim enclosure. The radius upper bound used in front of all positive absolute errors is $a_*^2<1.323$ for this frozen object.
