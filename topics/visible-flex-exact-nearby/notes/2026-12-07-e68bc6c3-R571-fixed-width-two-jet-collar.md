# A fixed positive collar matching both full scalar two-jets

Take the ungripped R568 sixteen-mode field with the two phases fixed. The thin negative shell can be sufficiently small for the strict polar estimates below. Write $p=v_\tau$ in the increasing material clock, $H=p_c-p_a$ and $T=(v_c)_{\tau\tau}-(v_a)_{\tau\tau}$ at the old polar cuts. Subscripts $c,a$ mean genuine cap and annular solution at their common Dirichlet trace. For $e=2^{-15}$ and positive inward distance $t$ from either cut, add to the annulus the explicit scalar
$$h=\sigma e f(t/e)H+e^2g(t/e)T,\quad
 f(x)=x(1-x)^5(1+5x),\qquad g(x)=x^2(1-x)^5/2.$$
Here $\sigma=d\tau/dt$ is $+1$ in the south and $-1$ in the north. Extend $h$ by zero after $e$. At the origin $f'(0)=g''(0)=1$, $f''(0)=g'(0)=f(0)=g(0)=0$. All derivatives through order four vanish at the outer edge. Thus the modified physical field matches both full scalar two-jets at both genuine caps. The two negative-band phase values, the boundary heights and the two gauges keep their exact values. Below are bounds on the three added Hessian components in the orthonormal material frame.

| cut | $|T|/w_c^2$ | radial | mixed | angular |
|---|---:|---:|---:|---:|
| south | $.000007065$ | $.002435$ | $.00003046$ | $.000003878$ |
| north | $.000006230$ | $.001134$ | $.00002622$ | $.000003413$ |

The complete remaining raw augmented weak source is below $1.354\,10^{-8}$. Its former sixteen exactly zero body coordinates can now have aggregate weak norm below $6.816\,10^{-15}$. The full raw polar primitive vanishes identically. R571 separately gives exact sixteen-mode zeros after solving again for sufficiently narrow collars. The quantitative result of this note is the two-jet matched trial at the particular width $2^{-15}$.

## Paying the acceleration and its two angular derivatives

Use the complete full-slope Wiener bounds $h_0=\|H/w_c^2\|_{\mathcal A_{1.01}}<1.372\,10^{-8}$ and $6.372\,10^{-9}$ from the [complete source calculation](2026-12-07-e68bc6c3-R567-whole-remaining-source.md), with R568's uniform convergence on the fixed positive collars. Put $h_1=3h_0/(e_{\rm Euler}\log1.01)$ and $h_2=4 h_1^2/h_0$. These bound the first two physical angular derivatives. With $X=B_{ss}$, $C=B_{\theta\theta}$, $M=B_{s\theta}$ the cap determinant is $X_c C_c-M_c^2=KW_c$. At either shared Dirichlet cut, $C_c-C_a=uH/w_c^2$, $M_c-M_a=H_\theta/w_c^2$, and $|W_c-W_a|\le(2|p_a|+|H|)h_0$. Hence
$$|T|/w_c^2\le |u|h_0+
 \frac{|F_a|+2|M_a|h_1+h_1^2+|K|(2|p_a|+|H|)h_0+|X_a u|h_0}{|C_c|}.$$
The first outward cells (index zero at both cuts) of the [R568 directed positive calculation](2026-12-07-e68bc6c3-R568-complete-positive-graphs.mjs) give $|F_a|<.000011005,.000006486$, respectively. The actual full polar traces give
$|C_c|=(\rho/w)|Y_N|(1+a_c)>2.07,1.31$, using the R484 $|Y_N|>2.09$ at the cut, $|a_c|<.007$ and the actual two metric radii. Take $|u|<1.002$, $|K|<2.51$, $|M_a|<1.142$, $|X_a|<8.153$ and $|p_a|<1.515w_c$. This gives the first column.

On the physical strip $|\Im(3\theta)|\le.009$ one has $|T|/w_c^2<100$. Indeed $T/w_c^2=X_c-X_a+uH/w_c^2$. The eight balanced strips in the R567 complete-source calculation bound the original $|X_a|$ below $10$ at this width even after the finite-angle perturbation. The true polar formula is $X_c=-Y_N(\rho/w)(c+b_c^2)/(1+a_c)$ up to the normal convention. The complete analytic chart has $|a_c|+|b_c|<.007$, $|c|\le1$ at the physical cut and $Y_N^2=W_c$. Here $|W_c|<10$ by the same strip estimate and the full slope difference. These estimates are all strictly inside the displayed loose bound. To price derivatives split the complete Fourier series at $J=8192$. On its finite span, Parseval followed by Cauchy–Schwarz bounds the supremum of the $r$-th derivative by $(3J)^r\sqrt{2J+1}\|T/w_c^2\|_{L^2}$; its $L^2$ norm omits the square-root factor. On the tail use $200\sum_{j>J}(3j)^r e^{-.009j}$. This directly bounds $T_\theta,T_{\theta\theta}$ at their required real cut, retaining every Fourier coefficient.

## Weak price at the true ports

For each polynomial and its first two derivatives the source encloses the maximum on $[0,1]$ by 128 successive Bernstein subcells (seven binary refinements), and integrates the squared polynomials by their exact monomial moments. For example $\|f'\|_2<.373979$, $\|g'\|_2<.019711$, $\|f''\|_\infty<5.398254$, $\|g''\|_\infty\le1$. With $w_c^2/w(t)^2\le e^{2.01e}$, differentiating $h$ in the two directions gives the table. Both collars together give $\|\nabla h\|_{L^2(d\tau\,d\theta/2\pi)}<9.599\,10^{-15}$ and $\|h\|_2<5.718\,10^{-20}$.

Integrate the exact linearization of the raw density along $v+rh$, $0\le r\le1$. The boundary conormal term cancels the derivative of the raw cap primitive: the value and its angular derivatives do not move at the cut, while the true cap slope is fixed there. The auxiliary profile is frozen, both gauges are interior, and both metric and parameters are fixed. In the body the symmetric gradient matrix is the material cofactor times $J=W^{-3/2}$. The paid outer R539 coefficients are $J<.156$, $|JX|<.668,\ |JC|<.603,\ |JM|<.0111$ at the reference. The R568 first-cell field increments, the table and the determinant identity give matrix norm below $.71$ on this entire interpolation. Its zeroth coefficient $|2kJ+3w^2FJ/W|$ is less than one, using $|K|<2.51,w<.019,W>4$ and the same determinant bound $|F|<.1$. Thus the load increment is at most $.71\|\nabla h\|_2+\|h\|_2<6.816\,10^{-15}$. The original complete bound $1.353920932\,10^{-8}$ has room. Applied to this specific weak load the R568 frozen linear inverse gives a product norm below $1.651\,10^{-11}$ and one-foot linear price below $3.014\,10^{-10}$. This last pair concerns the original linearization. In the fixed-width nonlinear boundary problem the collar data depend on the new unknown Dirichlet trace.

[Directed polynomial and angular prices](2026-12-07-e68bc6c3-R571-fixed-width-two-jet-collar.mjs) · [Receipt](2026-12-07-e68bc6c3-R571-fixed-width-two-jet-collar-receipt.json)
