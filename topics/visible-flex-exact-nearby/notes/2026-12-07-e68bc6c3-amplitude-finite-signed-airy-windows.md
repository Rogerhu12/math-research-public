# Finite physical Airy matrices and the outgoing response of the two turning windows

Use the two smaller symmetric windows and the actual locked label of [R531](../results/R531-a-quantitative-two-sided-physical-turning-point-expansion-and-its-angular-first-variation.md). For $|X|\le d_e$, write $V=V_0+XV_1+E$, with the actual bounds $|V_0|<12.27,72.00$, $|V_1|<1688.981,3631.596$, $|E|\le K_e X^2$ south and north respectively. The following moments keep the boundary terms at both finite faces. For $1\le |j|,|k|\le10^6$ they give a finite separable expression for the entire first variation of $V_0+XV_1$ with half-weighted operator truncation error below $10^{-30}$. The source evaluates any individual moment by directed integer arithmetic. The true angular Fourier coefficients of $V_0,V_1$ multiply the returned weights.

For the [R523 incident and reflected test lines](2026-12-07-e68bc6c3-amplitude-matched-airy-variation.md), the direct contributions of $V_0+XV_1$ from both windows together have the following norm bounds. The second column includes the co-propagating subtraction, estimated separately so the entries can be used even when the angular coefficients are known only through their true supremum norms.

| All input and output orders $1\le |j|,|k|\le J$ | Direct homogeneous term | Including the co-propagating subtraction |
|---:|---:|---:|
| $200$ | $.006765$ | $.174846$ |
| $11700$ | $.026608$ | $.194688$ |
| $262144$ | $.082484$ | $.250564$ |
| $10^6$ | $.149606$ | $.317686$ |

The all-order response to the quadratic remainder in the explicitly defined *local outgoing Green problem* below is less than $3.60\,10^{-8}$ over the two windows. The coefficient $V_0+XV_1$ can be retained through arbitrary repeated local interactions. This local Green problem keeps the independent mean boundary data in the assembly. Its outgoing condition, the true distant cap relation, and the transfer through points outside the windows are separate inputs to a closed-sphere inverse.

## A matrix formula with the endpoints kept

For $n=3|j|$, $m=3|k|$ and $S=-\pi\alpha/3$, omit only the known unit angular origins of the two windows when writing one kernel. Let $a_p(n)$ be the coefficients of $\operatorname{Ai}(-n^{2/3}d_e y)$ in powers of $y$, and $b_q(m)$ those of $\operatorname{Bi}(-m^{2/3}d_e y)$. For either sequence,
$$
 c_{p+3}=-\frac{n^2 d_e^3}{(p+3)(p+2)}c_p,\quad c_2=0 .
$$
The initial values are $a_0=\mathrm{Ai}(0)$, $a_1=-n^{2/3}d_e\mathrm{Ai}'(0)$ and $b_0=\sqrt3\,a_0,\ b_1=-\sqrt3\,a_1$. For $\ell=0,1$, multiply $\widehat{V_\ell}(k-j)$ by the following real integral weight:
$$
 \frac{2\pi}{3}(mn)^{1/6}d_e^{\ell+1}
 \sum_{p,q\ge0}
 \frac{a_p(n)}{p+q+\ell+1}
 \left[
 a_q(m)\sin(mS)+b_q(m)\cos(mS)
 +(-1)^{p+q+\ell}a_q(m)\big(\sin(mS)+\sqrt3\cos(mS)\big)
 \right].
$$
This follows by integration of the power series over $0\le X/d_e\le1$ and $-1\le X/d_e\le0$. The last term uses the actual matched decaying extension of the test line. It retains the two-sided sign of $X V_1$. The co-propagating weight to subtract equals
$$
 \frac{2d_e^{\ell+1/2}}3
 \Im\!\left\{e^{imS}\sum_{h\ge0}
 \frac{[i(n-m)s_e]^h}{h!(3h+2\ell+1)}\right\},
 \qquad s_e=2d_e^{3/2}/3 .
$$
Indeed the product of the unit reference sine wave and the actual reference test wave has co-propagating part $\frac12\sin(mS+(n-m)s)$. Integration includes the physical factor $X^{-1/2}dX$. These formulas apply equally to equal orders, distinct orders, and opposite angular signs. For a reflected conjugate channel use its R523 unitary phase or conjugation. There is no division by a near-zero frequency difference.

For the directed truncation take $z=(3J)^{2/3}d_e$. The absolute majorant for either Airy sequence after factoring the $\sqrt3$ in the $\mathrm{Bi}$ sequence is
$$
 G=.356\sum_{r\ge0}\frac{z^{3r}}{\prod_{i=1}^r(3i)(3i-1)}
 +.26z\sum_{r\ge0}\frac{z^{3r}}{\prod_{i=1}^r(3i)(3i+1)} .
$$
The initial inequalities come from the positive gamma bounds in the [R523 integer observer](2026-12-07-e68bc6c3-amplitude-matched-airy-variation.py). After $L+1$ blocks the following tail ratio is bounded by $z^3/[(3L+3)(3L+2)]$. If the individual Ai error is at most $e$ then the reflected test error is at most $2e$. The multiplication-operator error of their product is bounded by $4Ge+2e^2$. This remains a full block bound after the two diagonal wave factors are composed with angular multiplication. For the co-propagating integral the order-$P$ centered Taylor remainder in the conjugation by the diagonal $|D_\theta|$ is bounded by $(6J s_e)^{P+1}/(P+1)!$ times the norm of the compressed multiplier. This follows by differentiating the two unitary diagonal factors, or from the integral Taylor formula and $\|[|D_\theta|,A]\|\le6J\|A\|$ on the finite block. We use $(L,P)=(10,24)$ for $J=10^6$. The receipt also gives $(18,48)$ and $(40,144)$ for $10^7$ and $10^8$. All three have operator truncation error below $10^{-30}$. The direct bounds in the table use the bound $2G^2$ for either product. The co-propagating norm separately is at most $\sum_e (2/3)\sqrt{d_e}(\|V_{0,e}\|_\infty+d_e\|V_{1,e}\|_\infty)<.168081$.

The callable evaluator returns enclosures for the truncated weights. It encloses $\Gamma(a/3)$ for $a=1,2$ by integrating the odd and even Taylor polynomials of $e^{-t}$ through degrees $699,700$ on $[0,125]$. The remaining integral is at most $e^{-125}<10^{-50}$. It prices $\pi$ by the alternating Machin formula, reduces $mS$ before using sine and cosine series, and uses $2^{240}$ integer interval arithmetic for every radial moment. Add the separate analytic truncation bound when using the moments for an untruncated block. The returned weights do not replace uncertainty in the two physical angular multipliers.

## Repeated local interactions of the actual potential

On each window take the free outgoing Green kernel for $n\ne0$ to be the Airy resolvent with the decaying left branch and the complex outgoing right branch. Its kernel, up to the Wronskian sign, is
$$
 G_n(X,t)=\pi n^{-2/3} A_n(\min(X,t))
          [B_n(\max(X,t))+i A_n(\max(X,t))],
$$
where here $A_n=\mathrm{Ai}(-n^{2/3}X)$ and $B_n=\mathrm{Bi}(-n^{2/3}X)$ throughout, including the left half. This $B_n$ defines the *Green* boundary condition; the matched first variation still uses the separate real test line above. Give the zero Fourier order the bounded Green kernel for normal derivative zero at $-d_e$ and value zero at $d_e$, namely $G_0(X,t)=\max(X,t)-d_e$. Nonzero prescribed mean data are affine lifts and can be retained as independent interface unknowns.

One has $|Xt|^{1/4}|G_n(X,t)|\le1/n$ uniformly for positive $n$, on both sides and across the turn. On the oscillatory side this follows from the squared Airy envelope used in R531. For $v>0$ on the decaying side use
$$
 \mathrm{Ai}(v)\le\frac{e^{-2v^{3/2}/3}}{2\sqrt\pi\,v^{1/4}},
 \qquad
 |\mathrm{Bi}(v)+i\mathrm{Ai}(v)|\le v^{-1/4}e^{2v^{3/2}/3}.
$$
For the second inequality start with the positive integral
$\mathrm{Ai}(v)^2+\mathrm{Bi}(v)^2=\pi^{-3/2}\int_0^\infty t^{-1/2}\exp(vt-t^3/12)\,dt$.
Putting $t=\sqrt v\,r$ and factoring out the squared exponential gives exponent $-v^{3/2}(r-2)^2(r+4)/12$. On $0\le r\le1$ the resulting scaled integral is at most $2v^{3/4}e^{-v^{3/2}/3}\le2\sqrt{3/(2e)}$. On $r\ge1$ it is at most $\sqrt{3\pi}$. Their sum is smaller than $\pi^{3/2}$. The ordering of the two positions makes the net exponential at most one. Also $|Xt|^{1/4}|G_0|\le2d_e^{3/2}<1/3$. Thus every intermediate threefold angular order, including zero, has the common bound $1/3$ after the two position weights.

For a local field use $\|u\|_*=\sup_X |X|^{1/4}\|u(X,\cdot)\|_{L^2}$. Then $G V$ has norm at most $\beta_e=(4/3)\sqrt{d_e}(\|V_0\|_\infty+d_e\|V_1\|_\infty+K_ed_e^2)$, less than $.045009$ south and $.291152$ north. The same estimate holds for the reflected or adjoint Green kernel. Both exact local series therefore converge for either $V$ or $V_{\rm lin}=V_0+XV_1$. The difference of the two full reaction operators factors as
$$
 (I+V G)^{-1}(V-V_{\rm lin})(I+G V_{\rm lin})^{-1},
$$
with the same change of signs on both sides if the opposite resolvent convention is used. Acting on a unit reference incident wave or on the adjoint test wave costs at most the original weighted wave norm times $(1-\beta_e)^{-1}$. Each original weighted wave norm is at most $\pi^{-1/2}$ after its $n^{1/6}$ normalization. The resulting half-weighted difference is at most $(8/15)K_e d_e^{5/2}/(1-\beta_e)^2$ at either face. The sum is less than $3.60\,10^{-8}$. Adding the independent change of the co-propagating linear subtraction costs $(2/15)\sum_e K_ed_e^{5/2}$, giving less than $4.06\,10^{-8}$ in total.

This last comparison prices all repeated returns *inside these two local outgoing windows*. Changing their outer boundary data to those of the entire polar caps and propagating through the rest of the intervening band requires the corresponding interface blocks. [Directed moment and operator evaluator](2026-12-07-e68bc6c3-amplitude-finite-signed-airy-windows.mjs) · [Finite operators and outgoing bounds](2026-12-07-e68bc6c3-amplitude-finite-signed-airy-windows-receipt.json)